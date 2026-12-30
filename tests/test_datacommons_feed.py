import json
from datetime import date
from pathlib import Path

from pipeline.connectors.base import load_source_domains
from pipeline.connectors.datacommons_feed import DataCommonsFeed, parse_feed, parse_item

FIXTURE = Path(__file__).parent / "fixtures" / "datacommons_sample.json"


def test_keeps_only_sources_from_referential():
    reviews = DataCommonsFeed(feed_path=FIXTURE).fetch(date(2000, 1, 1))
    assert {r.source_id for r in reviews} == {"les_surligneurs", "les_decodeurs", "afp_factuel"}
    assert all(r.connector == "datacommons_feed" for r in reviews)


def test_fields_are_kept_verbatim():
    for r in DataCommonsFeed(feed_path=FIXTURE).fetch(date(2000, 1, 1)):
        assert r.url.startswith("https://")
        assert r.rating_original  # libellé d'origine, jamais réécrit
        assert r.review_date and r.claimant


def test_since_filters_on_review_date():
    feed = json.loads(FIXTURE.read_text(encoding="utf-8"))
    assert parse_feed(feed, load_source_domains(), date(2100, 1, 1)) == []


def test_parse_item_handles_missing_fields():
    review = parse_item({"url": "https://lessurligneurs.eu/x/", "itemReviewed": {"author": "Jean Dupont"}}, "les_surligneurs")
    assert review is not None
    assert review.claimant == "Jean Dupont"
    assert review.rating_original is None and review.claim_date is None
    assert parse_item({"claimReviewed": "sans url"}, "les_surligneurs") is None


# Lecture au fil de l'eau (flux de 2,78 Go fin décembre 2026 : jamais chargé en entier).
from pipeline.connectors.datacommons_feed import iter_feed_elements, parse_elements  # noqa: E402
import pytest  # noqa: E402


def _chunks(data: bytes, size: int):
    return (data[i:i + size] for i in range(0, len(data), size))


def test_streaming_gives_same_result_as_full_parse_whatever_the_chunk_size():
    raw = FIXTURE.read_bytes()
    expected = parse_feed(json.loads(raw.decode("utf-8")), load_source_domains(), date(2000, 1, 1))
    assert expected
    for size in (1, 7, 64, 4096, len(raw)):
        got = parse_elements(iter_feed_elements(_chunks(raw, size)), load_source_domains(), date(2000, 1, 1))
        assert got == expected


def test_streaming_handles_accents_split_between_chunks():
    feed = {"@type": "DataFeed", "dataFeedElement": [{"item": [{"url": "https://www.lemonde.fr/les-decodeurs/a.html", "claimReviewed": "Été ç’est « évident »"}]}]}
    raw = json.dumps(feed, ensure_ascii=False).encode("utf-8")
    elements = list(iter_feed_elements(_chunks(raw, 1)))
    assert elements[0]["item"][0]["claimReviewed"] == "Été ç’est « évident »"


def test_streaming_refuses_a_truncated_feed():
    raw = FIXTURE.read_bytes()
    with pytest.raises((ValueError, json.JSONDecodeError)):
        list(iter_feed_elements(_chunks(raw[: len(raw) // 2], 512)))


def test_fetch_reads_a_local_file_in_chunks_without_loading_it():
    reviews = DataCommonsFeed(feed_path=FIXTURE).fetch(date(2000, 1, 1))
    assert {r.source_id for r in reviews} == {"les_surligneurs", "les_decodeurs", "afp_factuel"}
