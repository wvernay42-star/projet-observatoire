"""Flux ClaimReview quotidien de Data Commons (CC BY).

Le flux complet (toutes langues) est lu au fil du téléchargement, élément par élément, puis
filtré : seules les vérifications publiées par une source listée dans sources.csv sont gardées.
Il ne doit jamais être chargé en entier en mémoire : passé d'environ 200 Mo à 2,78 Go fin
décembre 2026 (3,8 millions d'éléments, surtout des domaines de spam), son chargement complet
épuisait les 16 Go de la routine (journal du 30/12/2026).
"""

import codecs
import json
from collections.abc import Iterable, Iterator
from datetime import date
from pathlib import Path
from typing import Any

import httpx

from pipeline.connectors.base import Connector, RawReview, domain_of, load_source_domains

FEED_URL = "https://storage.googleapis.com/datacommons-feeds/claimreview/latest/data.json"


def _name(obj: Any) -> str | None:
    if isinstance(obj, dict):
        return (obj.get("name") or "").strip() or None
    if isinstance(obj, str):
        return obj.strip() or None
    return None


def _str(value: Any) -> str | None:
    if value is None:
        return None
    value = str(value).strip()
    return value or None


def parse_item(item: dict[str, Any], source_id: str) -> RawReview | None:
    url = _str(item.get("url"))
    if not url:
        return None
    reviewed = item.get("itemReviewed") or {}
    rating = item.get("reviewRating") or {}
    appearances = reviewed.get("appearance") or []
    if isinstance(appearances, dict):
        appearances = [appearances]
    return RawReview(
        url=url,
        source_id=source_id,
        connector=DataCommonsFeed.name,
        claim_text=_str(item.get("claimReviewed")),
        claimant=_name(reviewed.get("author")),
        claim_date=_str(reviewed.get("datePublished")),
        review_date=_str(item.get("datePublished")),
        rating_original=_str(rating.get("alternateName")),
        rating_value=_str(rating.get("ratingValue")),
        best_rating=_str(rating.get("bestRating")),
        worst_rating=_str(rating.get("worstRating")),
        title=_str(item.get("name")),
        lang=_str(item.get("inLanguage")),
        appearance_urls=tuple(u for a in appearances if (u := _str(a.get("url")))),
    )


# Un élément du flux ne fait que quelques kilo-octets : au-delà de cette taille sans pouvoir
# en décoder un, le flux est mal formé (et on évite de remplir la mémoire).
MAX_PENDING_CHARS = 50_000_000


def iter_feed_elements(chunks: Iterable[bytes]) -> Iterator[dict[str, Any]]:
    """Donne un à un les objets du tableau « dataFeedElement », sans charger tout le flux.

    `chunks` = morceaux d'octets successifs (téléchargement ou fichier). Seul l'élément en cours
    de lecture reste en mémoire.
    """
    decoder = json.JSONDecoder()
    utf8 = codecs.getincrementaldecoder("utf-8")()
    buf, pos, state = "", 0, "seek"  # seek -> items -> done

    def feed(chunk: bytes, final: bool = False) -> Iterator[dict[str, Any]]:
        nonlocal buf, pos, state
        buf = buf[pos:] + utf8.decode(chunk, final)
        pos = 0
        if state == "seek":
            i = buf.find('"dataFeedElement"')
            if i < 0:
                buf = buf[-32:]
                return
            j = buf.find("[", i)
            if j < 0:
                buf = buf[i:]
                return
            pos, state = j + 1, "items"
        while state == "items":
            n = len(buf)
            while pos < n and buf[pos] in " \t\r\n,":
                pos += 1
            if pos >= n:
                return
            if buf[pos] == "]":
                state = "done"
                return
            try:
                obj, pos = decoder.raw_decode(buf, pos)
            except json.JSONDecodeError:
                if final or n - pos > MAX_PENDING_CHARS:
                    raise
                return  # élément incomplet : attendre le morceau suivant
            if isinstance(obj, dict):
                yield obj

    for chunk in chunks:
        yield from feed(chunk)
        if state == "done":
            return
    yield from feed(b"", final=True)
    if state != "done":
        raise ValueError("flux Data Commons incomplet : tableau dataFeedElement non refermé")


def parse_elements(elements: Iterable[dict[str, Any]], source_domains: dict[str, str], since: date) -> list[RawReview]:
    reviews: list[RawReview] = []
    for element in elements:
        for item in element.get("item") or []:
            if not isinstance(item, dict):
                continue
            source_id = source_domains.get(domain_of(item.get("url") or ""))
            if source_id is None:
                continue
            review = parse_item(item, source_id)
            # Sans date de vérification, on garde : la normalisation signalera la date manquante.
            if review and (review.review_date is None or review.review_date[:10] >= since.isoformat()):
                reviews.append(review)
    return reviews


def parse_feed(feed: dict[str, Any], source_domains: dict[str, str], since: date) -> list[RawReview]:
    return parse_elements(feed.get("dataFeedElement") or [], source_domains, since)


class DataCommonsFeed(Connector):
    name = "datacommons_feed"

    def __init__(self, feed_path: Path | None = None, source_domains: dict[str, str] | None = None):
        self.feed_path = feed_path  # fichier local (tests, rejeu) au lieu du téléchargement
        self.source_domains = source_domains if source_domains is not None else load_source_domains()

    def _elements(self) -> Iterator[dict[str, Any]]:
        if self.feed_path:
            with self.feed_path.open("rb") as f:
                yield from iter_feed_elements(iter(lambda: f.read(1 << 20), b""))
            return
        with httpx.Client(timeout=300, follow_redirects=True) as client:
            with client.stream("GET", FEED_URL) as response:
                response.raise_for_status()
                yield from iter_feed_elements(response.iter_bytes(1 << 20))

    def fetch(self, since: date) -> list[RawReview]:
        return parse_elements(self._elements(), self.source_domains, since)


def main(argv: Iterable[str] | None = None) -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Aperçu du connecteur Data Commons")
    parser.add_argument("--since", type=date.fromisoformat, default=date(2000, 1, 1))
    parser.add_argument("--feed", type=Path)
    args = parser.parse_args(argv)
    reviews = DataCommonsFeed(feed_path=args.feed).fetch(args.since)
    print(f"{len(reviews)} vérifications retenues")
    for r in sorted(reviews, key=lambda r: r.review_date or "", reverse=True)[:5]:
        print(f"- {r.review_date} · {r.source_id} · {r.claimant} · {r.rating_original!r}\n  {r.url}")


if __name__ == "__main__":
    main()
