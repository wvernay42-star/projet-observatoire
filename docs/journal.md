# Journal de bord

Suivi de l'avancement, entrée par entrée (la plus récente en haut). Chaque session de travail
ajoute une entrée : ce qui a été fait, ce qui a été constaté, ce qui bloque, la suite.
Les décisions durables sont aussi consignées dans [decisions.md](decisions.md).

## État d'avancement (cadrage, « Premiers prompts »)

| # | Étape | État |
|---|---|---|
| 1 | Initialiser le repo, schema.sql, seeds vides | ✅ fait (20/10) |
| 2 | connectors/base.py + jsonld_crawler (AFP Factuel) | ✅ base.py ; crawler abandonné au profit de google_factcheck (21/10) |
| 3 | rating_map.csv + ratings.py | ✅ fait (21/10) — 15 propositions à valider |
| 4 | persons / parties / affiliations + attribute.py | ✅ fait (21/10) — 67 724 personnes, partis à valider pour beaucoup |
| 5 | Autres sites FR, google_factcheck, datacommons_feed, dedupe.py | ✅ fait (21/10) |
| 6 | run_daily.py + export.py, routine sur 90 jours | ✅ fait — 122 entrées exportées sur 2 ans ; planifiée chaque jour à 6 h (22/10) |
| 7 | web/beta/index.html (maquette A) | ✅ en ligne (22/10) — 119 déclarations |
| — | Page web de validation | ✅ en ligne (22/10) — 147 éléments à traiter |
| — | Sujets (familles et sujets Votona), recoupement, angles morts, données ouvertes, RSS | ✅ fait (22/10) |
| — | Pages fixes par candidat, personnalité, parti, sujet + plan du site | ✅ en production (28/10) |
| — | Hébergement préprod (`preprod`) / prod (`main`) | ✅ en ligne (26/10) — projet Vercel `votona-observatoire` ; production indexable depuis le 28/10 |
| — | Liens Votona → Observatoire | ⏳ actifs sur `draft` (test, 26/10) ; `main` sur demande du porteur |

## 2027-01-02 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 nouvel absent ; Jordan Bardella reste au statut « retiré de la liste Votona » (depuis le 21/12) ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 12 récupérées, 3 nouvelles, toutes rejetées (aucun déclarant identifié : AFP Factuel 1, franceinfo 1, TF1 Info 1) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 800 vérifications (rechargée depuis data/store : 7 797).
- Claims : auto_sure 489, validated 329, to_review 0, rejected 6 890. Exportées : 818 (inchangé), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,7 % / 36,9 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (818 déclarations), artefact republié (version 75). 100 tests passent.

## 2027-01-01 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 nouvel absent ; Jordan Bardella reste au statut « retiré de la liste Votona » (depuis le 21/12) ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 10 récupérées, 3 nouvelles, toutes rejetées (AFP Factuel, aucun déclarant identifié) ; 1 titre AFP Factuel déjà en base mis à jour par la source, verdict inchangé ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 797 vérifications (rechargée depuis data/store : 7 794).
- Claims : auto_sure 489, validated 329, to_review 0, rejected 6 887. Exportées : 818 (inchangé), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,7 % / 36,9 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (818 déclarations), artefact republié (version 74). 100 tests passent.

## 2026-12-31 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 nouvel absent ; Jordan Bardella reste au statut « retiré de la liste Votona » (depuis le 21/12) ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 11 récupérées, 6 nouvelles, toutes rejetées (aucun déclarant identifié : AFP Factuel 2, 20 Minutes 2, TF1 Info 2) ; datacommons_feed 4 récupérées, 0 nouvelle (connecteur rétabli par le correctif du 30/12, mémoire plafonnée à 6 Go). Base : 7 794 vérifications (rechargée depuis data/store : 7 788).
- Claims : auto_sure 489, validated 329, to_review 0, rejected 6 884. Exportées : 818 (inchangé), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,7 % / 36,9 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (818 déclarations), artefact republié (version 73). 100 tests passent.

## 2026-12-30 — Correctif du connecteur Data Commons (lecture au fil de l'eau)

- Constat (routine du jour) : le flux Data Commons est passé d'environ 200 Mo à 2,78 Go
  (3,8 millions d'éléments, surtout des domaines de spam). `datacommons_feed` le chargeait en
  entier (`response.json()`), ce qui épuisait les 16 Go de la routine et faisait tuer run_daily.
- Correctif : `iter_feed_elements` lit le flux pendant le téléchargement, élément par élément
  (décodage UTF-8 incrémental, `json.JSONDecoder.raw_decode`) ; seul l'élément en cours reste en
  mémoire. Un flux tronqué ou mal formé lève une erreur au lieu d'être accepté en partie. Aucune
  nouvelle dépendance. Même résultat qu'avant, même filtrage par sources.csv.
- Mesure sur le vrai flux (mémoire plafonnée à 2,5 Go) : 36 s, 41 Mo de mémoire au maximum ;
  4 vérifications retenues depuis le 01/12 (Les Décodeurs, sans date), comme la lecture faite
  à la main par la routine.
- Tests : 4 nouveaux (mêmes résultats quel que soit le découpage, accents coupés entre deux
  morceaux, flux tronqué refusé, lecture d'un fichier local par morceaux) ; 100 passent.
- Mis sur `preprod` ; `main` à la demande du porteur.

## 2026-12-30 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 nouvel absent ; Jordan Bardella reste au statut « retiré de la liste Votona » (depuis le 21/12) ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 11 récupérées, 0 nouvelle ; datacommons_feed en erreur (MemoryError), 0 récupérée. Base : 7 788 vérifications (rechargée depuis data/store : 7 788).
- Claims : auto_sure 489, validated 329, to_review 0, rejected 6 878. Exportées : 818 (inchangé), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,7 % / 36,9 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour google_factcheck (dernière nouveauté le 26/12) et datacommons_feed.
- Alerte connecteur : le flux Data Commons pèse 2,78 Go (environ 200 Mo auparavant, d'après le connecteur), 3,8 millions d'éléments, pour l'essentiel des domaines de spam. Chargé en entier par `datacommons_feed`, il a épuisé la mémoire (16 Go) et fait tuer un premier lancement de run_daily, sans rien écrire. Relance avec mémoire plafonnée à 6 Go (`ulimit -v 6000000`) : seul ce connecteur échoue. Lecture au fil de l'eau du flux, à part : pour nos sources, depuis le 20/12, seulement 4 éléments (Les Décodeurs, sans date), tous déjà en base ; aucune vérification perdue. À corriger dans le code (hors routine) : lire le flux élément par élément. Sans correctif, run_daily risque d'être tué chaque jour.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (818 déclarations), artefact republié (version 72). 96 tests passent.

## 2026-12-29 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 nouvel absent ; Jordan Bardella reste au statut « retiré de la liste Votona » (depuis le 21/12) ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 13 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 788 vérifications (rechargée depuis data/store : 7 788).
- Claims : auto_sure 489, validated 329, to_review 0, rejected 6 878. Exportées : 818 (inchangé), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,7 % / 36,9 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour google_factcheck (dernière nouveauté le 26/12) et datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (818 déclarations), artefact republié (version 71). 96 tests passent.

## 2026-12-28 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 nouvel absent ; Jordan Bardella reste au statut « retiré de la liste Votona » (depuis le 21/12) ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 13 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 788 vérifications (rechargée depuis data/store : 7 788).
- Claims : auto_sure 489, validated 329, to_review 0, rejected 6 878. Exportées : 818 (inchangé), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,7 % / 36,9 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (818 déclarations), artefact republié (version 70). 96 tests passent.

## 2026-12-27 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 nouvel absent ; Jordan Bardella reste au statut « retiré de la liste Votona » (depuis le 21/12) ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 15 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 788 vérifications (rechargée depuis data/store : 7 788).
- Claims : auto_sure 489, validated 329, to_review 0, rejected 6 878. Exportées : 818 (inchangé), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,7 % / 36,9 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (818 déclarations), artefact republié (version 69). 96 tests passent.

## 2026-12-26 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 nouvel absent ; Jordan Bardella reste au statut « retiré de la liste Votona » (depuis le 21/12) ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 17 récupérées, 1 nouvelle, rejetée (TF1 Info, sans déclarant : « nouveau coronavirus mortel » en Chine, « Faux ») ; 2 titres TF1 Info déjà en base mis à jour par la source (« VÉRIF » → « VÉRIF' »), verdicts inchangés ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 788 vérifications (rechargée depuis data/store : 7 787).
- Claims : auto_sure 489, validated 329, to_review 0, rejected 6 878. Exportées : 818 (inchangé), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,7 % / 36,9 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (818 déclarations), artefact republié (version 68). 96 tests passent.

## 2026-12-25 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 nouvel absent ; Jordan Bardella reste au statut « retiré de la liste Votona » (depuis le 21/12) ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 1 décision appliquée (parti : Jean-Noël Barrot, Q30339198, MoDem au 21/12/2026, ajouté à affiliations_manual.csv), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 19 récupérées, 1 nouvelle, rejetée (AFP Factuel, « sources multiples » : propos prêtés à Donald Trump sur Emmanuel Macron au G20, « Faux ») ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 787 vérifications (rechargée depuis data/store : 7 786).
- Claims : auto_sure 489, validated 329, to_review 0, rejected 6 877. Exportées : 818 (inchangé), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,7 % / 36,9 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (818 déclarations), artefact republié (version 67). 96 tests passent.

## 2026-12-24 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 nouvel absent ; Jordan Bardella reste au statut « retiré de la liste Votona » (depuis le 21/12) ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 20 récupérées, 5 nouvelles — 1 exportée (franceinfo Vrai ou Fake, Jean-Noël Barrot, « est-il vraiment entré dans Gaza ? », « Plutôt Faux », auto_sure ; parti à valider), 4 rejetées (AFP Factuel 3 — mosquées en Pologne, vidéo de Donald Trump sur Emmanuel Macron au G20 générée par IA, ministre ivoirien de la Communication ; TF1 Info 1 — « un million » de « clandestins », « Plutôt faux », déclarant non renseigné par la source alors que le titre cite Sarah Knafo) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 786 vérifications (rechargée depuis data/store : 7 781).
- Claims : auto_sure 489, validated 329, to_review 0, rejected 6 876. Exportées : 818 (+1), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 1 (Jean-Noël Barrot), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,7 % / 36,9 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (818 déclarations), artefact republié (version 66). 96 tests passent.

## 2026-12-23 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 1 modifié (Bernard Cazeneuve, La Convention : « déclaré ou pressenti » → « retiré »), 0 nouvel absent ; Jordan Bardella reste au statut « retiré de la liste Votona » (depuis le 21/12) ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 18 récupérées, 4 nouvelles, toutes rejetées (AFP Factuel 2 — Cyril Hanouna, absent du référentiel des personnalités politiques, sur le « million d'euros » versé aux candidats ayant 500 signatures, « Faux » ; vaccin et rougeole aux États-Unis, « sources multiples » ; TF1 Info 2, sans déclarant identifié — David Lisnard et l'eau de Javel sur les plages de Cannes ; le « million d'euros » après 500 parrainages) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 781 vérifications (rechargée depuis data/store : 7 777).
- Claims : auto_sure 488, validated 329, to_review 0, rejected 6 872. Exportées : 817 (inchangé), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,8 % / 37,0 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (817 déclarations), artefact republié (version 65). 96 tests passent.

## 2026-12-22 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 nouvel absent ; Jordan Bardella reste au statut « retiré de la liste Votona » (depuis le 21/12) ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 19 récupérées, 2 nouvelles, toutes deux rejetées (AFP Factuel, pas de personnalité politique attribuable : maladie de Charcot et vaccins contre le Covid-19, « sources multiples » ; vidéo prêtée à Emmanuel Macron et Félix Tshisekedi aux obsèques de Jose Chameleone) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 777 vérifications (rechargée depuis data/store : 7 775).
- Claims : auto_sure 488, validated 329, to_review 0, rejected 6 868. Exportées : 817 (inchangé), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,8 % / 37,0 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (817 déclarations), artefact republié (version 64). 96 tests passent.

## 2026-12-21 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 1 absent de Votona (Jordan Bardella, statut passé à « retiré de la liste Votona ») ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 1 décision appliquée (parti : Mathieu Lefèvre, Q112654129, sans parti au 17/12/2026, ajouté à affiliations_manual.csv), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 19 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 775 vérifications (rechargée depuis data/store : 7 775).
- Claims : auto_sure 488, validated 329, to_review 0, rejected 6 866. Exportées : 817 (inchangé), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,8 % / 37,0 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur. Jordan Bardella absent de la liste Votona (à vérifier côté Votona).
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (817 déclarations), artefact republié (version 63). 96 tests passent.

## 2026-12-20 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 20 récupérées, 2 nouvelles — 1 exportée (franceinfo Vrai ou Fake, Mathieu Lefèvre, porte-parole du gouvernement, sur les « 2,5 millions d'emplois créés » depuis 2017, « C'est plus compliqué », auto_sure ; parti à valider), 1 rejetée (TF1 Info — maladie de Charcot et vaccin contre le Covid, sans déclarant identifié) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 775 vérifications (rechargée depuis data/store : 7 773).
- Claims : auto_sure 488, validated 329, to_review 0, rejected 6 866. Exportées : 817 (+1), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 1 (Mathieu Lefèvre), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,8 % / 37,0 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 213 personnes, 213 traitées (105 ok, 79 sans photo, 4 non libres, 25 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (817 déclarations), artefact republié (version 62). 96 tests passent.

## 2026-12-19 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 22 récupérées, 5 nouvelles — 1 exportée (TF1 Info, Jordan Bardella sur les nouveaux billets européens qui auraient « effacé des monuments anciens », « Faux », auto_sure), 4 rejetées (pas de personnalité politique attribuable : AFP Factuel 3 — vidéo IA d'une députée allemande et poupée AfD, entraînement des forces de l'AES, propos prêtés à Donald Trump sur Emmanuel Macron au G20 ; TF1 Info 1 — Instagram et le suivi du regard) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 773 vérifications (rechargée depuis data/store : 7 768).
- Claims : auto_sure 487, validated 329, to_review 0, rejected 6 865. Exportées : 816 (+1), dont 260 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 28,9 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (816 déclarations), artefact republié (version 61). 96 tests passent.

## 2026-12-18 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 20 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 768 vérifications (rechargée depuis data/store : 7 768).
- Claims : auto_sure 486, validated 329, to_review 0, rejected 6 861. Exportées : 815 (inchangé), dont 259 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,4 % ; franceinfo 28,9 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (815 déclarations), artefact republié (version 60). 96 tests passent.

## 2026-12-17 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 23 récupérées, 3 nouvelles, toutes rejetées (pas de personnalité politique attribuable : AFP Factuel 1 — image IA de l'interpellation de Kodda Sall, « sources multiples » ; TF1 Info 2 — refus de payer l'impôt au nom de la Déclaration des droits de l'homme, « divers réseaux sociaux » ; propos prêtés à Donald Trump sur Emmanuel Macron au G20, sans déclarant identifié) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 768 vérifications (rechargée depuis data/store : 7 765).
- Claims : auto_sure 486, validated 329, to_review 0, rejected 6 861. Exportées : 815 (inchangé), dont 259 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,4 % ; franceinfo 28,9 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (815 déclarations), artefact republié (version 59). 96 tests passent.

## 2026-12-16 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 24 récupérées, 8 nouvelles — 1 exportée (TF1 Info, Marine Le Pen sur le vote du budget pluriannuel européen, « Plutôt faux », auto_sure), 7 rejetées (pas de personnalité politique attribuable : AFP Factuel 3 — marché de Noël allemand, vaccin contre la grippe, interpellation de Kodda Sall ; franceinfo 1 — Le Canon français ; TF1 Info 3 — Gabriel Zucman (économiste), Vladimir Poutine sur les missiles français, Mélenchon et l'aide à l'Ukraine sans déclarant identifié) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 765 vérifications (rechargée depuis data/store : 7 757).
- Claims : auto_sure 486, validated 329, to_review 0, rejected 6 858. Exportées : 815 (+1), dont 259 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,6 % / 40,4 % ; franceinfo 28,9 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (815 déclarations), artefact republié (version 58). 96 tests passent.

## 2026-12-15 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 1 modifié (Marine Tondelier, Les Écologistes : déclaré ou pressenti → retiré), 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 17 récupérées, 1 nouvelle, rejetée (20 Minutes Fake Off, « Il plonge à 800 mètres de hauteur… et survit », auteur X : pas de personnalité politique) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 757 vérifications (rechargée depuis data/store : 7 756).
- Claims : auto_sure 485, validated 329, to_review 0, rejected 6 851. Exportées : 814 (inchangé), dont 258 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,6 % / 40,5 % ; franceinfo 28,9 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (814 déclarations), artefact republié (version 57). 96 tests passent.

## 2026-12-14 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 17 récupérées, 9 nouvelles, toutes rejetées (pas de personnalité politique attribuable : TF1 Info 6 — prime de Noël, impôts, coût d'un enfant, El Niño, Vladimir Poutine sur l'avancée russe, Zelensky ; franceinfo 1 — Dominique Schelcher (dirigeant d'entreprise) ; 20 Minutes 1 ; AFP Factuel 1) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 756 vérifications (rechargée depuis data/store : 7 747).
- Claims : auto_sure 485, validated 329, to_review 0, rejected 6 850. Exportées : 814 (inchangé), dont 258 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,6 % / 40,5 % ; franceinfo 28,9 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,8 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (814 déclarations), artefact republié (version 56). 96 tests passent.

## 2026-12-13 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 9 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 747 vérifications (rechargée depuis data/store : 7 747).
- Claims : auto_sure 485, validated 329, to_review 0, rejected 6 841. Exportées : 814 (inchangé), dont 258 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,6 % / 40,5 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour google_factcheck et datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (814 déclarations), artefact republié (version 55). 96 tests passent.

## 2026-12-12 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 1 décision appliquée (parti : Éric Coquerel, déclaration du 09/12 → LFI), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 16 récupérées, 0 nouvelle (API de nouveau disponible, rattrapage depuis le 03/12 sans nouveauté) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 747 vérifications (rechargée depuis data/store : 7 747).
- Claims : auto_sure 485, validated 329, to_review 0, rejected 6 841. Exportées : 814 (inchangé), dont 258 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,6 % / 40,5 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (814 déclarations), artefact republié (version 54). 96 tests passent.

## 2026-12-11 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 2 décisions appliquées (attribution : Éric Coquerel, TF1 Info, budget voté sans vote pour la 5e année → validée ; parti : Natacha Polony, déclaration du 06/12 → sans étiquette), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck en erreur (503 Service Unavailable sur factchecktools.googleapis.com, deux tentatives), 0 récupérée ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 747 vérifications (rechargée depuis data/store : 7 747).
- Claims : auto_sure 485, validated 329, to_review 0, rejected 6 841. Exportées : 814 (+1, Éric Coquerel), dont 258 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 1 (Éric Coquerel, LFI ou Parti de Gauche au 09/12), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,6 % / 40,5 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : google_factcheck indisponible (503, l'API Google Fact Check a refusé toutes les requêtes ; collecte rattrapée au prochain passage, fenêtre de 9 jours) ; aucun résultat nouveau depuis 3 jours pour datacommons_feed.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (814 déclarations), artefact republié (version 53). 96 tests passent.

## 2026-12-10 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 21 récupérées, 6 nouvelles (TF1 Info 4 : Natacha Polony, accord Ukraine-Russie d'avril 2022, « Plutôt faux » → mostly_false, auto_sure ; Éric Coquerel, budget voté sans vote pour la 5e année, « Vrai » → true, to_review (attribution à confirmer) ; 2 rejetées : Thomas Brail (militant), vidéo de drones ; AFP Factuel 3, rejetées : pas de personnalité politique) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 747 vérifications (rechargée depuis data/store : 7 741).
- Claims : auto_sure 485, validated 328, to_review 1, rejected 6 841. Exportées : 813 (+1), dont 258 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 1 (Éric Coquerel), partis 1 (Natacha Polony), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,6 % / 40,4 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (813 déclarations), artefact republié (version 52). 96 tests passent.

## 2026-12-09 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 20 récupérées, 1 nouvelle (TF1 Info – Les Vérificateurs : Marine Tondelier, 06/12, « La chasse à courre est interdite dans quasiment tous les pays d'Europe », « En partie vrai » → half_true, auto_sure) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 741 vérifications (rechargée depuis data/store : 7 740).
- Claims : auto_sure 484, validated 328, to_review 0, rejected 6 837. Exportées : 812 (+1), dont 257 de personnes liées à un candidat Votona (comptage sur `person.votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,6 % / 40,5 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (812 déclarations), artefact republié (version 51). 96 tests passent.

## 2026-12-08 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 25 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 740 vérifications (rechargée depuis data/store : 7 740).
- Claims : auto_sure 483, validated 328, to_review 0, rejected 6 837. Exportées : 811 (inchangé), dont 256 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,6 % / 40,6 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (811 déclarations), artefact republié (version 50). 96 tests passent.

## 2026-12-07 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 26 récupérées, 2 nouvelles (20 Minutes Fake Off 2, rejetées : contenus TikTok, pas de personnalité politique) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 740 vérifications (rechargée depuis data/store : 7 738).
- Claims : auto_sure 483, validated 328, to_review 0, rejected 6 837. Exportées : 811 (inchangé), dont 256 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,6 % / 40,6 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (811 déclarations), artefact republié (version 49). 96 tests passent.

## 2026-12-06 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 1 modifié (Karim Bouamrane, La France Humaine et Forte : « déclaré ou pressenti » → « retiré »), 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 1 décision appliquée (parti : Christine Pirès-Beaune, déclaration du 01/12 → Parti socialiste), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 26 récupérées, 4 nouvelles (TF1 Info 2, AFP Factuel 2, toutes rejetées : pas de personnalité politique) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 738 vérifications (rechargée depuis data/store : 7 734).
- Claims : auto_sure 483, validated 328, to_review 0, rejected 6 835. Exportées : 811 (inchangé ; la déclaration de Christine Pirès-Beaune porte désormais le parti PS), dont 256 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,6 % / 40,6 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (811 déclarations), artefact republié (version 48). 96 tests passent.

## 2026-12-05 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 1 décision appliquée (attribution validée : Christine Pirès-Beaune, niches fiscales, TF1 Info « Plutôt vrai »), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 29 récupérées, 3 nouvelles (TF1 Info 3, dont 1 attribuée à Mathilde Panot) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 734 vérifications (rechargée depuis data/store : 7 731).
- Claims : auto_sure 483, validated 328, to_review 0, rejected 6 831. Exportées : 811 (+2 : Christine Pirès-Beaune, niches fiscales, « Plutôt vrai » ; Mathilde Panot, journalistes belges et extrême droite, « Plutôt vrai »), dont 256 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 1 (Christine Pirès-Beaune, affiliation PS sans dates), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,6 % / 40,6 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (811 déclarations), artefact republié (version 47). 96 tests passent.

## 2026-12-04 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 2 décisions appliquées (partis : Jean-Luc Mélenchon, déclaration du 25/10, et Manuel Bompard, déclaration du 24/11 → La France insoumise), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 30 récupérées, 3 nouvelles (TF1 Info 2, AFP Factuel 1) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 731 vérifications (rechargée depuis data/store : 7 728).
- Claims : auto_sure 482, validated 327, to_review 1, rejected 6 829. Exportées : 809 (inchangé ; Mélenchon et Bompard portent désormais le parti LFI), dont 256 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 1 (Christine Pirès-Beaune, niches fiscales, TF1 Info « Plutôt vrai »), partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (809 déclarations), artefact republié (version 46). 96 tests passent.

## 2026-12-03 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 35 récupérées, 7 nouvelles (TF1 Info 6, AFP Factuel 1) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 728 vérifications (rechargée depuis data/store : 7 721).
- Claims : auto_sure 482, validated 327, to_review 0, rejected 6 827. Exportées : 809 (+2 : Jean-Luc Mélenchon, 25/10, propriété du multi-logement, « En partie vrai » ; Manuel Bompard, 24/11, 100 % Sécu en Alsace-Moselle, « En partie vrai »), dont 256 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 2 (Jean-Luc Mélenchon et Manuel Bompard, rattachement ambigu LFI / Parti de Gauche), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,3 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour (aucune personne restante), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (809 déclarations), artefact republié (version 45). 96 tests passent.

## 2026-12-02 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 1 décision appliquée (parti : Clémence Guetté, déclaration du 26/11 → La France insoumise), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 34 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 721 vérifications (rechargée depuis data/store : 7 721).
- Claims : auto_sure 480, validated 327, to_review 0, rejected 6 822. Exportées : 807 (inchangé ; la déclaration de Clémence Guetté porte désormais le parti LFI), dont 255 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,4 % / 40,5 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 7 traités ce jour (5 portraits ajoutés), Wikimedia n'a pas limité l'accès ; 212 personnes, 212 traitées (105 ok, 79 sans photo, 4 non libres, 24 sans visage détecté), 0 restante.
- Beta : build_beta exécuté (807 déclarations), artefact republié (version 44). 96 tests passent.

## 2026-12-01 (nuit) — Tri des listes, « BÊTA » retiré de la barre

- Candidats 2027, Partis et Sujets : liste déroulante « Trier » (ordre par défaut : par nom, ou ordre du test Votona pour les sujets ; les plus vérifiés ; vérifiés récemment). Le tri garde la recherche.
- Pastille « BÊTA » retirée de la barre du haut (pages fixes et app). La mention « Version bêta » du pied de page reste.

## 2026-12-01 (soir) — Barre d'onglets unique

- À la demande du porteur : plus de sous-onglets. La barre principale devient « Faits vérifiés · Candidats 2027 · Partis · Sujets » (libellés courts sur mobile : Faits, Candidats, Partis, Sujets) ; l'onglet « Accueil » est retiré, le logo mène à l'accueil. Onglet actif : fiche d'un candidat → Candidats 2027 ; fiche d'une autre personnalité et liste des personnalités → Faits vérifiés ; page d'un parti → Partis.
- Accueil, « Explorer » : l'entrée « Personnalités » devient « Tous les faits » (déclarations et personnalités), en tête, vers « Faits vérifiés ».
- Correctif : la page Personnalités débordait sur mobile (champs de recherche et de tri trop larges).

## 2026-12-01 (fin) — Retours du porteur sur la refonte

- Recherche globale retirée (bouton de la barre d'onglets, `web/beta/search.js`, index `recherche.json`) : la recherche des listes suffit.
- Page Candidats 2027 : boutons « Tous les faits » et « Les faits par sujet » retirés.
- Recherche de la page Partis corrigée : les tuiles masquées restaient affichées (règle `[hidden]` absente des pages fixes) ; une section sans résultat se masque aussi.

## 2026-12-01 (suite) — Refonte UX en 7 lots (analyse ergonomique du jour)

1. « Tous les faits » : filtres repliés (Sujet, Parti, Personne avec suggestions + « Plus de filtres » ; tout derrière « Filtrer » sur mobile), pastilles de filtres actifs supprimables, « Tout effacer ». Premier fait : 1 936 → 833 px sur mobile.
2. Résumé des verdicts compact (une barre + une légende cliquable qui filtre la liste) ; faits avant les statistiques sur les fiches, partis (tableau « Par personne » replié) et sujets ; « À propos de cette fiche » en bas (texte, partis, crédit photo).
3. Recherche globale (personnalités, candidats, partis, sujets) : bouton dans la barre d'onglets, touche « / », index `donnees/recherche.json`, script `web/beta/search.js`.
4. Fil d'Ariane complet (Accueil › Rubrique › Page), grand logo de l'accueil masqué sur mobile, en-tête resserré sous 400 px.
5. Un seul composant de fait (pastille de verdict, libellés d'origine, liens discrets) dans les pages fixes et l'app ; pastilles bordées pour le contraste.
6. Personnalités : index A–Z collant, tri (nom, plus vérifiées, récentes), filtre par parti, liste groupée par lettre ; sous-onglets retirés de cette page.
7. Badge « Nouveau » (vérification des 2 derniers jours) ; « cette semaine » de l'accueil cliquable (`/#faits-semaine`).
- Non fait, à décider par le porteur : page propre à chaque fait (partage), « Suivre une personne » (lien au compte Votona). `rating_map.csv` non modifié.

## 2026-12-01 — « Faits vérifiés » : filtre Périmètre retiré

- À la demande du porteur : le filtre « Périmètre » (Candidats 2027 / Leurs partis / Toute la vie politique) est retiré de « Tous les faits », qui montre désormais toute la vie politique (807 déclarations). Les sous-onglets « Tous les faits / Candidats 2027 / Partis » restent ; « Réinitialiser » revient à toute la vie politique. `rating_map.csv` non modifié.

## 2026-12-01 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 1 décision appliquée (parti : Olivier Galzi, déclaration du 24/11 → sans étiquette), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 40 récupérées, 7 nouvelles (AFP Factuel 4, TF1 Info 3, dont une déclaration de Clémence Guetté) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 721 vérifications (rechargée depuis data/store : 7 714).
- Claims : auto_sure 480, validated 327, to_review 0, rejected 6 822. Exportées : 807 (+1, la déclaration de Clémence Guetté du 26/11 sur l'alcool pendant la grossesse), dont 255 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 1 (Clémence Guetté, déclaration du 26/11, rattachement ambigu LFI / Parti de Gauche), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,4 % / 40,5 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (7e passage de suite) ; 212 personnes, 205 traitées (100 ok), 7 restantes.
- Beta : build_beta exécuté (807 déclarations), artefact republié (version 43). 96 tests passent.

## 2026-11-30 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 2 décisions appliquées (attribution : déclaration du 24/11 sur les agressions de maires → Olivier Galzi ; parti : Christophe Béchu, déclaration du 26/11 → sans étiquette), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 33 récupérées, 1 nouvelle (20 Minutes, publication sur Ursula von der Leyen) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 714 vérifications (rechargée depuis data/store : 7 713).
- Claims : auto_sure 479, validated 327, to_review 0, rejected 6 816. Exportées : 806 (+1, la déclaration d'Olivier Galzi), dont 255 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 1 (Olivier Galzi, déclaration du 24/11, aucun parti connu), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,6 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 1 traité ce jour (Olivier Galzi, pas de photo libre), puis lot interrompu car Wikimedia limite l'accès (6e passage de suite) ; 212 personnes, 205 traitées (100 ok), 7 restantes.
- Beta : build_beta exécuté (806 déclarations), artefact republié (version 42). 96 tests passent.

## 2026-11-29 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 34 récupérées, 9 nouvelles (AFP Factuel, TF1 Info, 20 Minutes) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 713 vérifications (rechargée depuis data/store : 7 704).
- Claims : auto_sure 479, validated 326, to_review 1, rejected 6 815. Exportées : 805 (+2), dont 255 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 1 (Olivier Galzi, maire d'Avignon, déclaration du 24/11, toujours en attente), partis 1 (déclaration du 26/11 sur les dépenses de personnel de Cannes, attribuée à Christophe Béchu, aucun parti connu ; attribution à vérifier au passage), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,5 % / 40,4 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (5e passage de suite, reprise au prochain passage) ; 211 personnes, 204 traitées (100 ok), 7 restantes.
- Beta : build_beta exécuté (805 déclarations), artefact republié (version 41). 96 tests passent.

## 2026-11-28 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 2 décisions appliquées (partis : Natacha Polony, déclaration du 24/11 → sans étiquette ; Clémentine Autain, déclaration du 19/11 → La France insoumise), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 33 récupérées, 3 nouvelles (toutes TF1 Info, dont 2 publications de réseaux sociaux) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 704 vérifications (rechargée depuis data/store : 7 701).
- Claims : auto_sure 477, validated 326, to_review 1, rejected 6 808. Exportées : 803 (inchangé), dont 254 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 1 (Olivier Galzi, maire d'Avignon, déclaration du 24/11 sur les agressions de maires), partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,4 % / 40,1 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (4e passage de suite, reprise au prochain passage) ; 211 personnes, 204 traitées (100 ok), 7 restantes.
- Beta : build_beta exécuté (803 déclarations), artefact republié (version 40). 96 tests passent.

## 2026-11-27 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 40 récupérées, 21 nouvelles (surtout TF1 Info, puis franceinfo, AFP Factuel, Poligraph, 20 Minutes) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 701 vérifications (rechargée depuis data/store : 7 680).
- Claims : auto_sure 477, validated 326, to_review 0, rejected 6 806. Exportées : 803 (+7), dont 254 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 2 (Natacha Polony, déclaration du 24/11, aucun parti connu ; Clémentine Autain, déclaration du 19/11, rattachement ambigu), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,3 % / 40,1 % ; franceinfo 29,0 % / 37,2 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 20,8 % / 24,4 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur. La collecte google_factcheck a repris après 4 passages sans nouveauté.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (3e passage de suite, reprise au prochain passage) ; 211 personnes, 204 traitées (100 ok), 7 restantes.
- Beta : build_beta exécuté (803 déclarations), artefact republié (version 39). 96 tests passent.

## 2026-11-26 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 24 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 680 vérifications (rechargée depuis data/store : 7 680).
- Claims : auto_sure 470, validated 326, to_review 0, rejected 6 794. Exportées : 796 (inchangé), dont 250 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,2 % ; franceinfo 29,1 % / 37,5 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 21,0 % / 24,7 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour google_factcheck et datacommons_feed (aucune vérification nouvelle depuis 4 passages ; dernière vérification publiée le 20/11). Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (2e passage de suite, reprise au prochain passage) ; 211 personnes, 204 traitées (100 ok), 7 restantes.
- Beta : build_beta exécuté (796 déclarations), artefact republié (version 38). 96 tests passent.

## 2026-11-25 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 29 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 680 vérifications (rechargée depuis data/store : 7 680).
- Claims : auto_sure 470, validated 326, to_review 0, rejected 6 794. Exportées : 796 (inchangé), dont 250 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,2 % ; franceinfo 29,1 % / 37,5 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 21,0 % / 24,7 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour google_factcheck et datacommons_feed (aucune vérification nouvelle depuis 3 passages). Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (reprise au prochain passage) ; 211 personnes, 204 traitées (100 ok), 7 restantes.
- Beta : build_beta exécuté (796 déclarations), artefact republié (version 37). 96 tests passent.

## 2026-11-24 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 36 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 680 vérifications (rechargée depuis data/store : 7 680).
- Claims : auto_sure 470, validated 326, to_review 0, rejected 6 794. Exportées : 796 (inchangé), dont 250 de personnes liées à un candidat Votona (comptage sur `votona_id` dans data/export/facts.json).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,2 % ; franceinfo 29,1 % / 37,5 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 21,0 % / 24,7 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed ; aucune vérification nouvelle depuis 2 passages, toutes sources confondues. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 15 personnes traitées ce jour (11 portraits ajoutés), lot interrompu car Wikimedia limite l'accès (reprise au prochain passage) ; 211 personnes, 204 traitées (100 ok), 7 restantes.
- Beta : build_beta exécuté (796 déclarations), artefact republié (version 36). 96 tests passent.

## 2026-11-23 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 1 ajouté (Dominique de Villepin, La France humaniste), 2 modifiés (François Ruffin et Lydie Massard passent à « retiré »), 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 3 décisions appliquées (partis : Clémentine Autain, déclaration du 18/11 → L'Après ; Yannick Jadot, déclaration du 18/11 → Les Écologistes ; Manuel Bompard, déclaration du 17/11 → La France insoumise), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 37 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 680 vérifications (rechargée depuis data/store : 7 680).
- Claims : auto_sure 470, validated 326, to_review 0, rejected 6 794. Exportées : 796 (inchangé), dont 249 de candidats 2027 d'après la liste mise à jour.
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,2 % ; franceinfo 29,1 % / 37,5 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 21,0 % / 24,7 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : 1 créée (`web/beta/og/candidats/villepin.jpg`).
- Portraits : 20 personnes traitées ce jour (19 portraits ajoutés), Wikimedia n'a plus limité l'accès ; 211 personnes, 189 traitées (89 ok), 22 restantes.
- Beta : build_beta exécuté (796 déclarations), artefact republié (version 35). 96 tests passent.

## 2026-11-22 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 45 récupérées, 18 nouvelles (surtout TF1 Info, puis AFP Factuel, 20 Minutes, Poligraph) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 680 vérifications (rechargée depuis data/store : 7 662).
- Claims : auto_sure 470, validated 326, to_review 0, rejected 6 794. Exportées : 796 (+4), dont 250 de candidats 2027 (+3 : Raphaël Glucksmann ×2, Bruno Retailleau) ; autre nouvelle : Clémentine Autain.
- Files déposées dans Supabase : libellés 0, attributions 0, partis 3 (Clémentine Autain, nouvelle ; Yannick Jadot et Manuel Bompard, toujours en attente), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,2 % ; franceinfo 29,1 % / 37,5 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 21,0 % / 24,7 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 10,9 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (4e passage de suite, reprise au prochain passage) ; 211 personnes, 169 traitées (70 ok), 42 restantes.
- Beta : build_beta exécuté (796 déclarations), artefact republié (version 34). 96 tests passent.

## 2026-11-20 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 31 récupérées, 18 nouvelles (surtout TF1 Info, puis AFP Factuel, 20 Minutes, Poligraph, franceinfo) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 662 vérifications (rechargée depuis data/store : 7 644).
- Claims : auto_sure 466, validated 326, to_review 0, rejected 6 781. Exportées : 792 (+5), dont 247 de candidats 2027 (+2 : Marine Tondelier, Jordan Bardella) ; autres nouvelles : Yannick Jadot, Manuel Bompard, Sébastien Lecornu.
- Files déposées dans Supabase : libellés 0, attributions 0, partis 2 (Yannick Jadot, Manuel Bompard), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,5 % ; franceinfo 29,1 % / 37,5 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 21,2 % / 25,0 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (3e jour de suite, reprise au prochain passage) ; 210 personnes, 169 traitées (70 ok), 41 restantes.
- Beta : build_beta exécuté (792 déclarations), artefact republié (version 33). 96 tests passent.

## 2026-11-19 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 16 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 644 vérifications (rechargée depuis data/store : 7 644).
- Claims : auto_sure 461, validated 326, to_review 0, rejected 6 768. Exportées : 787 (inchangé), dont 245 de candidats 2027.
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,3 % ; franceinfo 29,2 % / 37,7 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 21,2 % / 25,0 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed ; aucune vérification nouvelle depuis 2 jours, toutes sources confondues. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (2e jour de suite, reprise au prochain passage) ; 210 personnes, 169 traitées (70 ok), 41 restantes.
- Beta : build_beta exécuté (787 déclarations), artefact republié (version 32). 96 tests passent.

## 2026-11-18 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 20 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 644 vérifications (rechargée depuis data/store : 7 644).
- Claims : auto_sure 461, validated 326, to_review 0, rejected 6 768. Exportées : 787 (inchangé), dont 245 de candidats 2027.
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,3 % ; franceinfo 29,2 % / 37,7 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 21,2 % / 25,0 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (reprise au prochain passage) ; 210 personnes, 169 traitées (70 ok), 41 restantes.
- Beta : build_beta exécuté (787 déclarations), artefact republié (version 31). 96 tests passent.

## 2026-11-17 — Nouveau logo de l'Observatoire

- Logo choisi par le porteur (dessin Gemini), redessiné en vectoriel par `scripts/logo.js` : cercle indigo ouvert (même famille que le logo de Votona), œil, loupe dont le manche sort du cercle, courbe et étincelles. Fichiers : `web/beta/logo-mark.svg`, `logo-mark-white.svg` (fonds sombres), `favicon.svg` puis icônes PNG et `favicon.ico` (`scripts/favicons.js`).
- Accueil : le logo et « VOTONA OBSERVATOIRE » au-dessus du titre, comme l'accueil de votona.fr (logo + « VOTONA »).
- Images de partage : logo blanc dans l'en-tête et en grand à droite (à la place de l'ancienne loupe cochée).
- Lien « Le test 2027 » : le logo de Votona à la place du pictogramme de liste ; votona.fr montre en retour le logo de l'Observatoire sur son lien « Observatoire ».
- Couleur des liens alignée sur l'indigo (`--link`). `pytest` : 96 réussis.

## 2026-11-17 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 1 décision appliquée (parti : Sébastien Chenu, déclaration du 09/11 → Rassemblement national), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 25 récupérées, 1 nouvelle (AFP Factuel, Elon Musk / Starlink, non attribuée) ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 644 vérifications (rechargée depuis data/store : 7 643).
- Claims : auto_sure 461, validated 326, to_review 0, rejected 6 768. Exportées : 787 (inchangé), dont 245 de candidats 2027 ; les 8 déclarations de Sébastien Chenu ont désormais leur parti (RN).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,3 % ; franceinfo 29,2 % / 37,7 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 21,2 % / 25,0 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 20 personnes traitées ce jour (18 portraits ajoutés) ; 210 personnes, 169 traitées (70 ok), 41 restantes. Wikimedia n'a pas limité l'accès.
- Beta : build_beta exécuté (787 déclarations), artefact republié (version 30). 96 tests passent.

## 2026-11-17 — Charte graphique alignée sur la nouvelle identité de Votona

- Couleur principale : l'indigo du nouveau logo de Votona (`#463BB1`, mode sombre `#9A93EC`) à la place du violet `#7C3AED` ; texte bleu nuit `#1E1946` ; logo loupe, favicon et images de partage recolorés.
- Titres en Montserrat (plus de Baloo 2), comme votona.fr.
- Couleurs des 7 familles plus sombres, identiques à celles des insignes de Votona (`#C98A00`, `#2F6FD6`, `#D9534F`, `#13A27A`, `#5B4BD1`, `#D9488A`, `#1196B8`).
- Accessoires des oursons (`web/beta/props/*.webp`) remplacés par les emblèmes vectoriels de Votona (`web/beta/props/*.svg`, copiés depuis `votona/assets/insignes/`) ; personnages (`web/beta/characters`) et `logo-head.webp` (tête d'ourson) supprimés, `SHOW_CHARACTERS` reste à False.
- En-têtes sans personnage : plus d'espace réservé vide sous le titre (classe `solo`).
- Nouveau `scripts/favicons.js` : icônes PNG et `favicon.ico` refaites depuis `web/beta/favicon.svg`.
- Images de partage refaites (`node scripts/og-images.js --force`), titres réduits pour Montserrat. `pytest` : 96 réussis.

## 2026-11-16 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 24 récupérées, 7 nouvelles ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 643 vérifications (rechargée depuis data/store : 7 636).
- Claims : auto_sure 461, validated 326, to_review 0, rejected 6 767. Exportées : 787 (inchangé), dont 245 de candidats 2027 ; de nouvelles vérifications Poligraph s'ajoutent à des déclarations déjà exportées (Éric Zemmour, Marine Le Pen, Sébastien Chenu).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 1 (Sébastien Chenu, déclaration du 09/11 : RN ou Rassemblement Bleu Marine, toujours en attente), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,3 % ; franceinfo 29,2 % / 37,7 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 21,2 % / 25,0 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 20 personnes traitées ce jour (14 portraits ajoutés) ; 210 personnes, 149 traitées (52 ok), 61 restantes. Wikimedia n'a pas limité l'accès.
- Beta : build_beta exécuté (787 déclarations), artefact republié (version 29). 96 tests passent.

## 2026-11-15 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 19 récupérées, 7 nouvelles ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 636 vérifications (rechargée depuis data/store : 7 629).
- Claims : auto_sure 461, validated 326, to_review 0, rejected 6 763. Exportées : 787 (786 la veille, +1 : Sébastien Chenu, 09/11, TVA à 0 %, « plutôt faux » selon franceinfo, parti en attente), dont 245 de candidats 2027.
- Files déposées dans Supabase : libellés 0, attributions 0, partis 1 (Sébastien Chenu, déclaration du 09/11 : RN ou Rassemblement Bleu Marine), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,3 % ; franceinfo 29,0 % / 37,7 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 22,0 % / 26,0 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 210 personnes, 129 traitées (38 ok), 81 restantes ; 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (aucun portrait traité depuis le 06/11 au moins).
- Beta : build_beta exécuté (787 déclarations), artefact republié (version 28). 96 tests passent.

## 2026-11-14 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 2 décisions appliquées (partis, affiliations_manual.csv : Q288477 Éric Zemmour → Q109932430 au 10/11 ; Teddy Riner → sans étiquette au 18/09/2024), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 14 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 629 vérifications (rechargée depuis data/store : 7 629).
- Claims : auto_sure 460, validated 326, to_review 0, rejected 6 757. Exportées : 786 (inchangé), dont 245 de candidats 2027 (244 la veille : la déclaration d'Éric Zemmour du 10/11 a désormais un parti). L'export reclasse les déclarations sur les 32 nouveaux sujets de Votona (refonte du 13/11), d'où de nombreuses pages du site régénérées.
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,3 % ; franceinfo 29,1 % / 37,8 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 22,0 % / 26,0 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed ; aucune nouvelle vérification ce jour pour google_factcheck. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 210 personnes, 129 traitées (38 ok), 81 restantes ; 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (aucun portrait traité depuis le 06/11 au moins).
- Beta : build_beta exécuté (786 déclarations), artefact republié (version 27). 96 tests passent.

## 2026-11-13 — Sujets de Votona : nouvelle liste (refonte du questionnaire)

- Votona a refondu son questionnaire le 13/11/2026 : 32 sujets simples (15 retirés, 18 reformulés, 7 nouveaux : 35 heures, régularisation des travailleurs sans papiers, voitures thermiques en 2035, sortie de l'UE, cannabis, voile dans l'espace public, service national obligatoire), avec de nouvelles adresses `votona.fr/sujets/<slug>/` (les anciennes redirigent en 301).
- `data/seeds/themes.csv` réécrit sur ces 32 sujets : mots-clés repris des sujets gardés, nouveaux mots-clés pour les 10 sujets qui n'en avaient pas (dont RIC, droit du sol, éoliennes), « régularisation » et « sans papiers » déplacés vers le sujet dédié. Les familles ne changent pas ; le sujet retraites passe en « Protection sociale ».
- Test `test_themes` mis à jour (nouvelle adresse du sujet dépenses publiques). `pytest` : 96 réussis.
- Les déclarations déjà exportées gardent leurs anciens sujets jusqu'au prochain export de la routine quotidienne, qui les reclassera.

## 2026-11-13 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 1 ajouté (Teddy Riner, sans étiquette, « déclaré ou pressenti », non rattaché au référentiel), 0 modifié, 0 absent ; 3 à confirmer (Selma Labib, Antoine Mikolajczak, Teddy Riner).
- Décisions de l'admin (Supabase) : 1 décision appliquée (parti de Q109969696 Clémence Guetté → Q27978402 LFI au 09/11, affiliations_manual.csv), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 23 récupérées, 5 nouvelles ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 629 vérifications (rechargée depuis data/store : 7 624).
- Claims : auto_sure 460, validated 326, to_review 0, rejected 6 757. Exportées : 786 (784 au dernier passage, +2), dont 244 de candidats 2027.
- Files déposées dans Supabase : libellés 0, attributions 0, partis 2 (Éric Zemmour, déclaration du 10/11 : Reconquête ! à confirmer ; Teddy Riner, déclaration du 18/09/2024 : aucun parti connu), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,3 % ; franceinfo 29,1 % / 37,8 % ; AFP Factuel 0,4 % / 2,7 % ; Poligraph 22,0 % / 26,0 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : 1 créée (web/beta/og/candidats/riner.jpg).
- Portraits : 210 personnes, 129 traitées (38 ok), 81 restantes ; 0 traité ce jour, lot interrompu car Wikimedia limite l'accès (pas de portrait traité depuis le 06/11 au moins).
- Beta : build_beta exécuté (786 déclarations, page candidat Teddy Riner créée), artefact republié (version 26). 96 tests passent.

## 2026-11-11 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 20 récupérées, 4 nouvelles ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 624 vérifications (rechargée depuis data/store : 7 620).
- Claims : auto_sure 458, validated 326, to_review 0, rejected 6 756. Exportées : 784 (783 la veille, +1), dont 243 de candidats 2027.
- Files déposées dans Supabase : libellés 0, attributions 0, partis 1 (Clémence Guetté, déclaration du 09/11 : LFI ou PG), sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,5 % ; franceinfo 29,1 % / 37,8 % ; AFP Factuel 0,4 % / 2,8 % ; Poligraph 21,2 % / 25,0 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 210 personnes, 129 traitées (38 ok), 81 restantes ; 0 traité ce jour, lot interrompu car Wikimedia limite l'accès. À noter : aucun portrait traité depuis le 06/11 au moins ; les quatre hôtes sont autorisés par la politique réseau, mais commons.wikimedia.org et fr.wikipedia.org répondent 429 dès la première requête (query.wikidata.org et upload.wikimedia.org répondent 200).
- Beta : build_beta exécuté (784 déclarations), artefact republié (version 25). 96 tests passent.

## 2026-11-10 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Décisions de l'admin (Supabase) : 1 décision appliquée (parti de Q127256695 → Q27978402, affiliations_manual.csv), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 17 récupérées, 2 nouvelles ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 620 vérifications.
- Claims : auto_sure 457, validated 326, to_review 0, rejected 6 755. Exportées : 783 (782 la veille, +1), candidats 2027 inclus dans ce total.
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,1 % / 40,4 % ; franceinfo 29,1 % / 37,8 % ; AFP Factuel 0,4 % / 2,8 % ; Poligraph 20,6 % / 24,3 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 210 personnes, 129 traitées (38 ok), 81 restantes ; lot interrompu car Wikimedia limite l'accès (normal).
- Beta : build_beta exécuté, artefact republié (version 24). 96 tests passent.

## 2026-11-09 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Décisions de l'admin (Supabase) : 0 décision appliquée, 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 15 récupérées, 3 nouvelles ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 618 vérifications.
- Claims : auto_sure 456, validated 326, to_review 0, rejected 6 754. Exportées : 782 (781 la veille, +1), dont candidats 2027 inclus dans ce total.
- Files déposées dans Supabase : libellés 0, attributions 0, partis 1, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,2 % / 40,5 % ; franceinfo 29,1 % / 37,8 % ; AFP Factuel 0,4 % / 2,8 % ; Poligraph 20,6 % / 24,3 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 210 personnes, 129 traitées (38 ok), 81 restantes ; lot interrompu car Wikimedia limite l'accès (normal).
- Beta : build_beta exécuté, artefact republié (version 23). 96 tests passent.

## 2026-11-08 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Décisions de l'admin (Supabase) : 1 décision appliquée (parti de Q3085763 → Q62079328, affiliations_manual.csv), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 17 récupérées, 4 nouvelles ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 615 vérifications.
- Claims : auto_sure 455, validated 326, to_review 0, rejected 6 752. Exportées : 781 (781 la veille, +0), dont candidats 2027 inclus dans ce total.
- Files déposées dans Supabase : libellés 0, attributions 0, partis 0, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,1 % / 40,5 % ; franceinfo 28,9 % / 37,6 % ; AFP Factuel 0,4 % / 2,8 % ; Poligraph 20,6 % / 24,3 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 209 personnes, 129 traitées (38 ok), 80 restantes ; lot interrompu car Wikimedia limite l'accès (normal).
- Beta : build_beta exécuté, artefact republié (version 22). 96 tests passent.

## 2026-11-06 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié, 0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Décisions de l'admin (Supabase) : 1 décision appliquée (parti de Q984375 : Q173152 → Q20012759, affiliations_manual.csv), 0 ignorée. `rating_map.csv` non modifié.
- Collecte : google_factcheck 15 récupérées, 5 nouvelles ; datacommons_feed 4 récupérées, 0 nouvelle. Base : 7 611 vérifications.
- Claims : auto_sure 455, validated 326, to_review 0, rejected 6 748. Exportées : 781 (780 la veille, +1).
- Files déposées dans Supabase : libellés 0, attributions 0, partis 1, sources 7.
- Part de verdicts positifs (toutes / attribuées) : TF1 Info 20,1 % / 40,5 % ; franceinfo 28,9 % / 37,6 % ; AFP Factuel 0,4 % / 2,8 % ; Poligraph 20,6 % / 24,3 % ; Les Décodeurs 1,6 % / 4,2 % ; 20 Minutes 11,0 % / 31,8 % ; Libération CheckNews 0 % / —.
- Alertes : aucun résultat nouveau depuis 3 jours pour datacommons_feed. Aucune erreur de connecteur.
- Images de partage : rien à créer.
- Portraits : 209 personnes, 129 traitées (38 ok), 80 restantes ; lot interrompu car Wikimedia limite l'accès (normal).
- Beta : build_beta exécuté, artefact republié (version 21). 96 tests passent.

## 2026-11-16 — Accueil simplifié et nouvelle vignette (favicon)

- Accueil (HTML et app, même structure) : héros court avec deux boutons (« Voir les faits vérifiés », « Candidats 2027 »), bandeau de 4 chiffres, 5 dernières vérifications en liste (verdict en pastille), « Explorer » (4 entrées : candidats, partis, personnalités, sujets), « Comment lire une vérification » en 3 étapes numérotées, appel au test. Retirés : les 7 tuiles de familles (redondantes avec l'onglet Sujets), les trois encadrés « Toutes les rédactions / Le parti à la date / Relié au programme », la liste à puces en double.
- Vignette des résultats de recherche : nouveau favicon plein cadre (loupe cochée blanche épaisse sur fond violet, adaptée au recadrage rond de Google), déclaré en 48 et 192 px, `favicon.ico` à la racine et icône tactile 180 px (l'Observatoire n'en déclarait qu'une de 48 px). `rating_map.csv` non modifié.

## 2026-11-05 (nuit, fin) — Lot 7 de la veille UX : libellés, sitemap, filtre, méthode

- Libellés harmonisés : retours en fil d'Ariane « ‹ Candidats 2027 / Partis / Sujets / Personnalités » (plus de « Tous les … »), « Tous les faits » (sans « avec filtres »), « Les faits par sujet », « Personnalités vérifiées (n) ».
- Sitemap : `lastmod` par page (vérification la plus récente de la personne, du parti ou de la famille) au lieu de la date du jour partout.
- Pages longues : filtre par verdict (liste déroulante avec effectifs) ; lien « Haut de page » sur toutes les pages fixes.
- Méthode : section « Libellés d'origine par rédaction », calculée d'après la base (libellé, niveau commun, nombre). `rating_map.csv` non modifié.

## 2026-11-05 (nuit, fin) — Lot 6 de la veille UX : parcours d'entrée et page 404

- Accueil (HTML et app) : section « Comment lire une vérification » (le verdict est celui de la rédaction ; une vérification ne résume pas une personne ; plusieurs rédactions, plusieurs avis) avec liens vers la méthode, le guide de Votona et le flux RSS.
- Page 404 dédiée (`site/404.html`, noindex) avec des chemins utiles. Libellés de navigation inchangés (choix laissé au porteur). `rating_map.csv` non modifié.

## 2026-11-05 (nuit, fin) — Lot 5 de la veille UX : images de partage par type de page

- 5 images de partage ajoutées (`web/beta/og/pages/` : candidats, personnalités, partis, sujets, méthode), générées par `scripts/og-images.js` ; les 35 pages de partis partagent la leur, les 210 personnalités aussi ; les candidats gardent leur image individuelle. Aucun chiffre ni verdict dessus. `rating_map.csv` non modifié.
- Non fait : harmonisation des libellés de navigation (« Faits vérifiés » / « Candidats 2027 »), en attente de l'avis du porteur.

## 2026-11-05 (nuit, suite) — Lot 4 de la veille UX : liste des candidats, titres, maillage

- Page Candidats : deux sections titrées (« 21 candidats avec au moins une vérification », « 17 candidats sans vérification à ce jour », avec rappel que l'absence ne dit rien de l'exactitude des propos). Page Personnalités : titre de liste (masqué visuellement) pour le plan de titres.
- Pages candidat/personnalité et parti : ligne « Pour aller plus loin » vers deux articles du guide de Votona (vérifier une information, glossaire) et la méthode. Aucun verdict ajouté ; `rating_map.csv` non modifié.

## 2026-11-05 (nuit) — Lots 2 et 3 de la veille UX : pages longues et affichage d'un fait

- Pages candidat, parti et sujet : 10 faits affichés, les suivants repliés dans « Voir les N autres faits » (restent dans le HTML, donc indexables). Hauteur mobile : parti LR 27 332 → 5 946 px, Bardella 11 502 → 5 518 px.
- Un fait vérifié par une seule rédaction n'affiche plus son niveau deux fois (page et app) : « libellé d'origine » selon la rédaction. Avec plusieurs rédactions, le niveau de chacune reste affiché. Zones cliquables des liens « Lire sur… » et « Signaler une erreur » agrandies. `rating_map.csv` non modifié.

## 2026-11-05 (soir) — Accueil rendu côté serveur (lot 1 de la veille UX/SEO)

- Constat : l'accueil était entièrement construit par JavaScript (HTML de 949 Ko, 88 caractères de texte, aucun `<h1>` pour les moteurs).
- Fait : l'accueil du site contient maintenant son contenu en HTML (titre, chiffres clés, 6 dernières vérifications, familles de sujets, liens, appel au test), puis l'app le remplace au chargement ; le script de l'app est sorti du HTML (`assets/app.<empreinte>.js`, différé, cache immuable) : HTML ≈ 58 Ko. Données structurées `WebSite`, `Organization`, `Dataset` ajoutées (pas de `ClaimReview` : l'Observatoire ne produit aucun verdict). `rating_map.csv` non modifié.
- Suite (veille) : pages longues (pagination, filtres), refonte de l'affichage d'un fait, libellés, images de partage, maillage.

## 2026-11-05 (journée) — Diagnostic de la routine : boucle Wauquiez corrigée

- Collecte saine : l'API Google Fact Check ne voit rien de plus récent que la base (Poligraph et
  20 Minutes : rien depuis le 27 et le 26 octobre côté API) ; les quelques liens « absents » viennent
  d'un miroir (defacto-observatoire.fr), correctement exclu. Peu de nouveautés publiables : la plupart des
  entrées récentes ont pour auteur « Sources multiples », « Publications X » ou une personne hors
  référentiel (Donald Trump) ; 1 à 5 vérifications publiables par semaine ces dernières semaines,
  dernière le 31/10. L'export reste à 780 entrées depuis le 02/11.
- Boucle de l'élément « Laurent Wauquiez, 12 janv. 2025 » : une ancienne décision manuelle (21/10) l'avait
  rattaché à l'UMP, dissoute en 2015, donc ignorée par le calcul du parti (l'élément restait « parti non
  daté ») ; la nouvelle décision (LR), pour la même (personne, date), était jetée en silence par
  `validation_sync.apply` (« 0 appliquée, 0 ignorée ») puis supprimée de Supabase. Correction : la
  dernière décision de l'admin REMPLACE l'ancienne pour une même (personne, date) ; le résultat distingue
  « replaced » (remplacée) et « already » (déjà enregistrée). Vérifié sur une copie des données :
  Wauquiez passe à « Les Républicains / ok » et rejouer la décision ne change plus rien. 96 tests OK.
- Reste une ligne manuelle impossible (Wauquiez, UMP, 15/11/2024), sans vérification rattachée : sans effet.

## 2026-11-05 — Routine quotidienne

- Candidats : synchronisation avec https://votona.fr/ — 0 ajouté, 0 modifié, 0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Décisions de l'admin (Supabase) : 1 décision lue, 0 appliquée, 0 ignorée ; `rating_map.csv` inchangé.
- Collecte : google_factcheck 13 récupérées / 2 nouvelles ; datacommons_feed 4 / 0 nouvelle.
- Base : 7 606 vérifications ; claims : auto_sure 454, validated 326, rejected 6 744, to_review 0. Exportées : 780 (dont 241 liées à un candidat Votona).
- Files déposées dans le back-office : libellés 0, attributions 0, partis 1, sources 7.
- Part de verdicts positifs (sources.json, toutes déclarations) : TF1 Info 20,1 %, franceinfo Vrai ou Fake 28,9 %, AFP Factuel 0,4 %, Poligraph 20,6 %, Les Décodeurs 1,6 %, 20 Minutes 11,0 %, Libération CheckNews 0,0 %.
- Alerte : aucun résultat nouveau depuis 3 jours pour datacommons_feed.
- Images de partage : rien à créer. Portraits : Wikimedia a limité l'accès, lot interrompu (0 traité) ; restantes 80 sur 209.
- Beta régénérée (780 déclarations) et artefact republié (version 20). 95 tests OK.

## 2026-11-04 — Routine quotidienne

- Candidats : synchronisation avec https://votona.fr/ — 0 ajouté, 0 modifié, 0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Décisions de l'admin (Supabase) : 1 décision lue, 0 appliquée (0 libellé, 0 attribution, 0 parti), 0 ignorée ; `rating_map.csv` inchangé.
- Collecte : google_factcheck 17 récupérées / 1 nouvelle ; datacommons_feed 4 / 0 nouvelle.
- Base : 7 604 vérifications ; claims : auto_sure 454, validated 326, rejected 6 742, to_review 0. Exportées : 780 (dont 241 liées à un candidat Votona).
- Files déposées dans le back-office : libellés 0, attributions 0, partis 1, sources 7.
- Part de verdicts positifs (sources.json, toutes déclarations) : TF1 Info 20,1 %, franceinfo Vrai ou Fake 28,9 %, AFP Factuel 0,4 %, Poligraph 20,6 %, 20 Minutes 11,0 %, Les Décodeurs 1,6 %.
- Alerte : aucun résultat nouveau depuis 3 jours pour datacommons_feed.
- Images de partage : rien à créer. Portraits : Wikimedia a limité l'accès, lot interrompu (0 traité) ; restantes 80 sur 209.
- Beta régénérée (780 déclarations) et artefact republié (version 19). 95 tests OK.

## 2026-11-03 — Routine quotidienne

- Candidats : synchronisation avec https://votona.fr/ — 0 ajouté, 0 modifié, 0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Décisions de l'admin (Supabase) : 125 appliquées (124 partis, 0 libellé, 0 attribution), 0 ignorée ; `rating_map.csv` inchangé.
- Collecte : google_factcheck 21 récupérées / 0 nouvelle ; datacommons_feed 4 / 0 nouvelle.
- Base : 7 603 vérifications ; claims : auto_sure 454, validated 326, rejected 6 741, to_review 0. Exportées : 780 (data/export/facts.json).
- Files déposées dans le back-office : libellés 0, attributions 0, partis 1, sources 7.
- Part de verdicts positifs (sources.json, toutes déclarations) : TF1 Info 20,1 %, franceinfo Vrai ou Fake 28,9 %, AFP Factuel 0,4 %.
- Alerte : aucun résultat nouveau depuis 3 jours pour datacommons_feed.
- Images de partage : rien à créer. Portraits : Wikimedia a limité l'accès, lot interrompu (0 traité) ; restantes 80 sur 209 (38 retenus, 78 sans photo, 4 non libres, 9 visages inutilisables).
- Beta régénérée (780 déclarations) et artefact republié (version 18). 95 tests OK.

## 2026-11-02 — Identité visuelle plus sobre : logo loupe, sans mascotte

- Après un retour utilisateur (« l'ourson n'est pas assez sérieux pour le sujet »), l'Observatoire
  quitte la mascotte de Votona : logo `web/beta/logo-mark.svg` (loupe cochée sur fond violet, le
  pictogramme du lien « Observatoire » de votona.fr) dans le bandeau, favicon refait, plus de tête
  d'ourson dans les boutons (`MASCOT`, `mascot()`), plus de personnages costumés dans les en-têtes
  (`SHOW_CHARACTERS = False` dans `build_pages.py`, repris par `build_beta.py`), plus d'ourson dans
  les en-têtes des pages Méthode, « Vous êtes cité ? » et Crédits photos.
- Images de partage refaites (`node scripts/og-images.js --force`) : nouveau logo, et la loupe à la
  place du personnage costumé sur les images des familles de sujets.
- Votona garde l'ourson dans l'app (test, résultats, Starter Pack) ; ses pages d'information sont
  allégées de la même façon (réglage `SOBER_INFO_PAGES` de son générateur).
- Poussé sur `preprod` pour validation ; `main` à la demande du porteur.

## 2026-11-03 — Portraits des autres personnalités : collecte étalée par la routine

- Wikimedia limite fortement les adresses partagées des environnements cloud (429, ou 403 « robot
  policy ») : une collecte d'un seul tenant n'aboutit pas. Nouveau module `pipeline/portraits_sync.py` :
  traite au plus 20 photos par passage, enregistre chaque décision (retenue, sans photo, non libre,
  visage inutilisable) dans `data/seeds/portraits_state.json`, s'arrête proprement au premier refus
  et reprend au passage suivant. Image principale Wikidata (P18), licence libre obligatoire, un seul
  visage net et centré (OpenCV, dépendance ajoutée), recadrage 192×192 WebP dans `web/beta/portraits/`,
  crédits dans `data/seeds/portraits.json`.
- Point de départ : 209 personnes hors candidats ; 129 traitées (38 portraits retenus, 78 sans photo
  Wikidata, 4 non libres, 9 visages inutilisables), 80 à traiter (environ 4 passages).
- Affichage coupé (`build_pages.OTHERS_PORTRAITS = False`) tant que tout n'est pas traité : à passer à
  True avec l'accord du porteur quand `--status` affiche 0 restante. Le site ne publie que les
  portraits affichés. La routine quotidienne lance `portraits_sync --max 20` avant la régénération ;
  hôtes à autoriser dans l'environnement « Observatoire » : query.wikidata.org, commons.wikimedia.org,
  upload.wikimedia.org, fr.wikipedia.org. 95 tests OK.

## 2026-11-02 (journée) — Navigation : Personnalités et Partis dans « Faits vérifiés »

- Barre du haut ramenée à trois entrées : Accueil · Faits vérifiés · Sujets. Personnalités et
  Partis deviennent des vues de « Faits vérifiés », avec une barre d'onglets commune : Tous les
  faits · Candidats 2027 · Personnalités · Partis (libellés raccourcis sur mobile). « Faits
  vérifiés » reste allumée sur les listes, les fiches de personne et les pages de parti.
- Dans la foulée (demande du porteur) : l'onglet « Personnalités » est retiré ; onglets restants :
  Tous les faits · Candidats 2027 · Partis. La liste de toutes les personnalités (`/personnalites/`,
  adresse inchangée) s'ouvre par un bouton en bas de « Candidats 2027 », avec un retour « ‹ Candidats 2027 ».
- Adresses inchangées (`/candidats/`, `/personnalites/`, `/partis/`, fiches) : référencement et
  liens partagés intacts. Appliqué aux pages fixes (`facts_tabs`) et à l'application (`factsTabs`).
- Prêt, non publié : photos des autres personnalités (pastille devant chaque nom, photo sur la fiche,
  crédits sur `/credits-photos/`) ; la collecte des images est ralentie par Wikimedia (36 sur 127).
  88 tests OK.

## 2026-11-02 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié,
  0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Décisions de l'admin (Supabase) : 166 décisions appliquées (165 attributions, 0 note, 0 parti), 0 ignorée.
  rating_map.csv inchangé.
- Collecte : google_factcheck 22 récupérées, 0 nouvelle ; datacommons_feed 4 récupérées, 0 nouvelle.
- Base : 7 603 vérifications ; claims : auto_sure 454, validated 326, to_review 0, rejected 6 741.
- Export : 780 entrées (+153 par rapport à la veille, issues des 165 attributions validées) ;
  241 concernent des candidats 2027.
- Files déposées dans Supabase : attributions 0, partis 125, notes 0, sources 7.
- Part de verdicts positifs (toutes vérifications / attribuées) : TF1 Info 20 % / 40 % ; franceinfo
  Vrai ou Fake 29 % / 38 % ; AFP Factuel 0,4 % / 2,8 % ; Poligraph 21 % / 24 % ; Décodeurs 1,6 % / 4,2 % ;
  20 Minutes 11 % / 32 % ; CheckNews 0 % / sans attribution.
- Alerte : aucun résultat nouveau depuis 3 jours pour datacommons_feed (attendue, voir 30/10).
- Images de partage : rien à créer. Beta republiée (version 17 de l'artefact). 88 tests OK.

## 2026-11-01 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié,
  0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Décisions de l'admin (Supabase) : 1 décision appliquée, 0 note/attribution/parti modifié, 0 ignorée.
  rating_map.csv inchangé.
- Collecte : google_factcheck 23 récupérées, 5 nouvelles ; datacommons_feed 4 récupérées, 0 nouvelle.
- Base : 7 603 vérifications ; claims : auto_sure 454, validated 173, to_review 165, rejected 6 741.
- Export : 627 entrées (identique à la veille, aucune nouvelle déclaration exportée ; candidats 2027 inchangés).
- Files déposées dans Supabase : attributions 165, partis 1, notes 0, sources 7.
- Part de verdicts positifs (toutes vérifications / attribuées) : TF1 Info 20 % / 35 % ; franceinfo
  Vrai ou Fake 29 % / 38 % ; AFP Factuel 0,4 % / 2,8 % ; Poligraph 21 % / 23 % ; Décodeurs 1,6 % / 4,2 % ;
  20 Minutes 11 % / 29 % ; CheckNews 0 % / sans attribution.
- Alerte : aucun résultat nouveau depuis 3 jours pour datacommons_feed (attendue, voir 30/10).
- Images de partage : rien à créer. Beta republiée (artefact). 88 tests OK.

## 2026-10-31 — Routine quotidienne

- Candidats : synchronisation depuis https://votona.fr/ (pas de clone Votona) : 0 ajouté, 0 modifié,
  0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Décisions de l'admin (Supabase) : 1 décision appliquée, 0 note/attribution/parti modifié, 0 ignorée.
  rating_map.csv inchangé.
- Collecte : google_factcheck 23 récupérées, 3 nouvelles ; datacommons_feed 4 récupérées, 0 nouvelle.
- Base : 7 598 vérifications ; claims : auto_sure 454, validated 173, to_review 163, rejected 6 738.
- Export : 627 entrées (identique à la veille, aucune nouvelle déclaration exportée).
- Files déposées dans Supabase : attributions 163, partis 1, notes 0, sources 7.
- Part de verdicts positifs (toutes vérifications / attribuées) : TF1 Info 20 % / 35 % ; franceinfo
  Vrai ou Fake 29 % / 38 % ; AFP Factuel 0,4 % / 2,8 % ; Poligraph 21 % / 23 % ; Décodeurs 1,6 % / 4,2 % ;
  20 Minutes 11 % / 29 % ; CheckNews 0 % / sans attribution.
- Alerte : aucun résultat nouveau depuis 3 jours pour datacommons_feed (attendue, voir 30/10).
- Images de partage : rien à créer. Beta republiée (version 15 de l'artefact). 88 tests OK.

## 2026-10-30 (soir) — Portraits libres des candidats

- 30 des 38 candidats ont un portrait sous licence libre (Wikimedia Commons : Wikidata P18 et
  catégorie du candidat), le plus récent où un seul visage net occupe le cadre (détection OpenCV),
  validé par le porteur sur planche. Recadrage carré sur le visage, 192×192 WebP (≈ 6 Ko chacun) dans
  `web/beta/portraits/`, crédits (auteur, licence, lien, date) dans `data/seeds/portraits.json`.
  Les 8 autres (Guedj, Egger, Labib, Mikolajczak, Royal, Mathieu, Bouamrane, Markovic) : initiales.
- Pages fixes et application : pastilles de la liste des candidats, en-tête des fiches (84 px, ligne
  « Photo : auteur, licence, via Wikimedia Commons »), page `/credits-photos/` (pied de page, plan du
  site), images de partage des candidats avec le visage. Artefact : initiales (poids).
- Même jeu de photos et de crédits côté Votona (`assets/portraits/`, `data/portraits.json`, section
  « Crédits photos » de /a-propos/). 88 tests OK.

## 2026-10-30 (suite) — Ancienne page de validation retirée, images de partage

- Routine : étapes de repli sur l'ancienne page Claude de validation supprimées (lecture des
  décisions, dépôt des files) ; l'onglet « Observatoire » de l'admin Votona est le seul
  back-office. docs/validation.md et docs/decisions.md mis à jour.
- Images de partage 1200×630 sur le modèle de Votona (`scripts/og-images.js`, Node + Playwright) :
  une par candidat 2027 (couleur du candidat, initiales, parti, loupe) et une par famille de
  sujets (couleur et personnage de la famille), sans chiffre ni verdict. Rangées dans
  `web/beta/og/`, copiées par build_beta dans `site/assets/og/`, utilisées par les fiches
  (`og:image`, `twitter:image`) ; image générale sinon. La routine crée celles qui manquent
  (nouveau candidat) avant la régénération du site. 86 tests OK.

## 2026-10-30 — Couverture : diagnostic et attributions récupérées

- Diagnostic des rédactions manquantes : l'API Google Fact Check n'a plus rien du Monde depuis
  janvier 2021 ni de Libération depuis octobre 2023, rien des Surligneurs ni de Science Feedback.
  Leurs articles ne portent pas de balisage ClaimReview (Le Monde, Les Surligneurs) ou refusent
  les robots (Libération) : pas de verdict structuré à reprendre, donc pas de connecteur possible
  sans déduire un verdict du texte (interdit). Aucun autre éditeur français dans l'API ; le flux
  Data Commons n'ajoute que des sites belges et un ancien lot du Monde (alerte « rien de nouveau
  depuis 3 jours » normale). Piste restante : écrire aux rédactions (reprise du balisage).
- Attribution : « Le député LFI X », « L'ancien Premier ministre X » (nom complet en fin de
  libellé) et « X et Y » vont en validation (`to_review`) au lieu d'être rejetés comme libellés
  vagues. Estimation sur la base actuelle : 162 vérifications à valider (148 TF1 Info), dont
  15 concernant un candidat 2027. Jamais attribuées automatiquement. 85 tests OK.
- Hors périmètre volontaire : les personnalités sans fonction depuis 2017 (ex. Nicolas Sarkozy)
  restent hors référentiel.

## 2026-10-30 — Routine quotidienne

- Candidats : synchronisation avec votona.fr, 0 ajout, 0 modification, 0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Collecte : google_factcheck 23 récupérées / 3 nouvelles ; datacommons_feed 4 / 0. Aucune erreur de connecteur.
- Décisions appliquées : 0 (admin Votona : aucune ; ancienne page : aucune). rating_map.csv non modifié.
- Claims : auto_sure 454, validated 173, to_review 0, rejected 6 898. Exportées : 627 déclarations (data/export/facts.json), inchangé.
- Files de validation : 0 libellé, 0 attribution, 1 parti, 7 sources ; déposées sur Supabase (obs_queues, back-office admin Votona).
- Part de verdicts positifs (toutes entrées / attribuées) : TF1 Info 20 % / 35 % ; franceinfo Vrai ou Fake 29 % / 38 % ; AFP Factuel 0,4 % / 3 % ; Poligraph 21 % / 23 % ; Les Décodeurs 1,6 % / 4 % ; 20 Minutes Fakeoff 11 % / 29 % ; Libération CheckNews 0 % / —.
- Alertes : « aucun résultat nouveau depuis 3 jours : datacommons_feed ». Beta republiée (artefact version 14), site statique régénéré. 80 tests OK.

## 2026-10-29 — Routine quotidienne

- Candidats : synchronisation avec votona.fr, 0 ajout, 0 modification, 0 absent ; 2 à confirmer (Selma Labib, Antoine Mikolajczak).
- Collecte : google_factcheck 25 récupérées / 1 nouvelle ; datacommons_feed 4 / 0. Aucune erreur de connecteur.
- Décisions appliquées : 2 de l'admin Votona (1 parti, 0 libellé, 0 attribution), 0 ignorée ; ancienne page : aucune décision. rating_map.csv non modifié (affiliations_manual.csv : 1 ligne ajoutée, validation manuelle d'un parti).
- Claims : auto_sure 454, validated 173, to_review 0, rejected 6 895. Exportées : 627 déclarations (data/export/facts.json).
- Files de validation : 0 libellé, 0 attribution, 1 parti, 7 sources ; déposées sur Supabase (obs_queues, back-office admin Votona).
- Part de verdicts positifs (toutes entrées / attribuées) : TF1 Info 20 % / 35 % ; franceinfo Vrai ou Fake 29 % / 38 % ; AFP Factuel 0,4 % / 3 % ; Poligraph 21 % / 23 % ; Les Décodeurs 1,6 % / 4 % ; 20 Minutes Fakeoff 11 % / 29 % ; Libération CheckNews 0 % / —.
- Alertes : aucune. Beta republiée (artefact version 13), site statique régénéré. 80 tests OK.

## 2026-10-29 — Même ergonomie que les pages de votona.fr

- Composants de `generate-candidate-pages.js` repris à l'identique (`template.html`, `build_pages.py`) :
  en-tête illustré (`.vhero`, personnages de Votona copiés dans `web/beta/characters/`, pastilles de
  chiffres), fil d'Ariane « ‹ Tous les … / … › », titres de section à 20 px, espacements, boutons.
- Fiches personnes : en-tête `.cand-header` de Votona (avatar, parti, pastille du nombre de
  vérifications, accessoires des familles les plus vérifiées), bouton principal « Ses positions
  sur Votona », tuiles « Ses sujets vérifiés ».
- Listes : cartes candidats de votona.fr (carte entière cliquable), recherche sur les pages
  Candidats, Personnalités et Partis, légende des verdicts ; bouton « Et toi ? » vers le test sur
  la page Sujets ; en-tête coloré avec le personnage de la famille sur chaque page de sujet.
- Application (accueil, faits, et vues de l'artefact) alignée de la même façon. « 1er » pour le
  premier jour du mois. 80 tests OK. En préproduction.

## 2026-10-28 (nuit) — Encart sur les fiches Votona, mesure d'audience

- `site/donnees/votona.json` (`build_pages.votona_summary`) : par candidat, nombre de déclarations
  vérifiées, rédactions, date de la dernière vérification et adresse de la fiche ; par famille,
  nombre et adresse. Jamais de verdict (test). En-tête CORS sur `/donnees/`.
- Votona (sur `draft`) : encart « Ses déclarations vérifiées » en bas des fiches candidats qui en
  ont, avec la mention « hors classement » ; copie du résumé dans `data/observatoire.json`,
  rafraîchie par `pages.yml`. Liens des pages sujets vers `/sujets/<famille>/`.
- Vercel Web Analytics : balise ajoutée (pages fixes et application) ; à activer dans le projet
  Vercel `votona-observatoire`. 80 tests OK. En préproduction.

## 2026-10-28 (soir, suite) — En production, indexation ouverte

- Mise en production : Observatoire (`main` avancé sur `preprod`) et Votona (fusion `draft` → `main`).
- Indexation ouverte (`INDEXABLE = True`) : plus de balise noindex en production, `robots.txt`
  ouvert avec le plan du site. La préproduction reste en noindex (en-tête `vercel.json`).
- Conformité mise en veille (décision du porteur) jusqu'à un trafic important ; voir
  `docs/conformite.md`. 79 tests OK.
- Suite : déclarer le site dans Google Search Console et Bing Webmaster Tools.

## 2026-10-28 (soir) — Méthodes réunies : deux onglets communs aux deux sites

- `/methode/` de l'Observatoire et de votona.fr ouvrent sur les mêmes onglets « Le test Votona » |
  « L'Observatoire » ; chaque page reste sur son domaine. Même en-tête (mascotte, titre, chapeau),
  sommaire en pastilles, même largeur que la page de Votona ; ancres sur chaque section.
- Vue Méthode de l'application : mêmes onglets. 79 tests OK.
- En préproduction (preview.observatoire.votona.fr) et sur le `draft` de Votona ; mise en
  production à la demande.

## 2026-10-28 (après-midi) — Compte dans la barre, conformité, interrupteur d'indexation

- Barre du haut de l'Observatoire : icône « Mon compte » (vers le compte Votona), comme sur Votona.
- Conformité (étape 1) : `docs/conformite.md` (état de la liste du cadrage, registre de
  traitement, projet d'AIPD, licences des sources à compléter, user-agent à décider) ; page
  « Vous êtes cité ? » (`/vous-etes-cite/`, pied de page et Méthode) ; côté Votona (branche
  `draft`) : sections Observatoire dans les mentions légales, la confidentialité (personnalités
  citées : finalité, base légale, sources, droits, délais) et À propos. À relire par le porteur,
  idéalement avec un avocat.
- Indexation (étape 2) préparée : interrupteur `INDEXABLE` (encore `False`), noindex par en-tête
  limité aux domaines hors production, robots.txt et balises liés à l'interrupteur ; tests.
- En préproduction ; 224 liens internes vérifiés ; tests : 79.

## 2026-10-28 — En production : pages fixes, couleurs des candidats, nom actuel des partis

- À la demande du porteur, mise en production de la préproduction : pages par candidat,
  personnalité, parti et sujet, couleurs des candidats (Votona), noms de partis.
- Partis renommés : affichés partout sous leur **nom actuel** (Rassemblement national pour le
  FN, Renaissance pour EM/LREM), c'est la même organisation. Le nom à la date reste dans
  l'export (`name_at_date`, `short_name_at_date`) et dans les données ouvertes
  (`party_name_at_date`). Méthode mise à jour.
- Base locale reconstruite depuis data/store avant export (627 déclarations, comme la routine).
  Vérifié : aucune mention « FN » / « LREM » affichée, 223 liens internes, aucun cassé. Tests : 77.

## 2026-10-28 — Routine quotidienne (3e passage, après ajout de l'identifiant Supabase)

- **Supabase : accès fonctionnel.** `supabase_sync apply` : 0 décision de l'admin Votona à appliquer. `supabase_sync push` : déposé dans l'onglet « Observatoire » — 0 verdict, 0 attribution, 2 partis, 7 sources. Ancienne page : aucune décision en attente, non utilisée pour le dépôt.
- Candidats : synchronisation avec https://votona.fr/ (0 ajouté, 0 modifié, 0 absent) ; 2 à confirmer : Selma Labib, Antoine Mikolajczak.
- Collecte : google_factcheck 24 récupérées / 0 nouvelle ; datacommons_feed 4 / 0 nouvelle. Aucune erreur de connecteur.
- Base : 7 591 vérifications ; claims : auto_sure 454, validated 173, to_review 0, rejected 6 894.
- Exportées : 627 entrées (inchangé). rating_map.csv inchangé.
- Part de verdicts positifs (toutes vérifications) : TF1 Info 20,1 %, franceinfo 29,0 %, Poligraph 20,8 %, AFP Factuel 0,4 % (échelle partielle), Décodeurs 1,6 % (partielle), 20 Minutes 11,0 %, CheckNews 0 % (partielle).
- Alertes : aucune. 73 tests réussis. Beta republiée (artefact, version 12) ; site statique et flux régénérés.

## 2026-10-28 — Routine quotidienne (2e passage, lancement manuel)

- Candidats : synchronisation avec https://votona.fr/ (0 ajouté, 0 modifié, 0 absent) ; 2 à confirmer : Selma Labib, Antoine Mikolajczak.
- **Supabase : accès refusé** (`supabase_sync apply` et `push` : « identifiant API Supabase manquant dans l'environnement Observatoire »). Les files n'ont donc pas pu être déposées dans l'onglet « Observatoire » de l'admin Votona ; repli sur l'ancienne page.
- Décisions (ancienne page, 62 documents) : 61 appliquées (0 libellé, 1 attribution, 60 partis), 0 ignorée ; documents supprimés de la collection « decisions ». Aucune décision de l'admin Votona (Supabase inaccessible). rating_map.csv inchangé.
- Collecte : google_factcheck 24 récupérées / 0 nouvelle ; datacommons_feed 4 / 0 nouvelle. Aucune erreur de connecteur.
- Base : 7 591 vérifications ; claims : auto_sure 454, validated 173, to_review 0, rejected 6 894.
- Exportées : 627 entrées (626 la veille).
- Files de validation : 0 verdict, 0 attribution, 2 partis ; déposées sur l'ancienne page uniquement. Part de verdicts positifs (toutes vérifications) : TF1 Info 20,1 %, franceinfo 29,0 %, Poligraph 20,8 %, AFP Factuel 0,4 % (échelle partielle), Décodeurs 1,6 % (partielle), 20 Minutes 11,0 %, CheckNews 0 % (partielle).
- Alertes : aucune hors accès Supabase. 73 tests réussis.
- Beta republiée (artefact, version 11) ; site statique et flux régénérés.

## 2026-10-28 — Back-office dans l'admin Votona

- Décision du porteur : le back-office devient un onglet « Observatoire » de l'admin Votona,
  visible seulement connecté avec le compte admin.
- Supabase (projet Votona) : tables `obs_queues` et `obs_decisions`, RLS réservée à l'email
  admin (même règle que `relance_news_queue`). Aucune nouvelle alerte de sécurité.
- `pipeline/supabase_sync.py` (push / apply, tests) : les décisions s'appliquent sur les files
  vues par l'admin. Corrige au passage un défaut : l'ancienne application lisait des files
  locales non versionnées.
- Votona (branche `draft`) : onglet « Observatoire » (élément à traiter, choix, suite de la file,
  historique avec annulation, suivi des rédactions) ; écran renommé « Administration ».
  Testé dans le navigateur avec les vraies files (ordinateur et mobile). Production sur demande.
- Routine mise à jour : Supabase d'abord, ancienne page en repli tant que l'identifiant API
  « Supabase » n'est pas ajouté à l'environnement « Observatoire » (action du porteur).
- Incident clos : une fonction temporaire d'écriture créée pour charger les files a été refusée
  par la protection de la session, puis supprimée par le porteur (vérifié : 0 restante).

## 2026-10-28 — Routine quotidienne

- Candidats : synchronisation avec https://votona.fr/ (0 ajouté, 0 modifié, 0 absent) ; 2 à confirmer : Selma Labib, Antoine Mikolajczak.
- Collecte : google_factcheck 29 récupérées / 9 nouvelles ; datacommons_feed 4 / 0 nouvelle. Aucune erreur de connecteur.
- Décisions du tableau de validation : 354 documents rapatriés, 353 appliquées (22 libellés, 113 attributions, 218 partis), 0 ignorée, documents supprimés de la collection « decisions ». **rating_map.csv modifié : 22 lignes ajoutées** (AFP Factuel : Incomplet, Presque, A nuancer, Pas que, contexte manquant, Non prouvé, missing context, Attention, Erroné, X, Propos sortis de leur contexte, Simplification trompeuse, « Il n'y a pas d'interdiction de prendre l'avion pour les vaccinés », « Le Covid tue, les vaccins protègent du Covid » ; Les Décodeurs : C'est très exagéré, C'est contestable, C'est exagéré, C'est discutable, C'est compliqué, C'est plutôt vrai ; Poligraph : Contestable, C'est très exagéré). Décisions du porteur, reprises telles quelles.
- Base : 7 591 vérifications ; claims : auto_sure 454, validated 172, to_review 1, rejected 6 894.
- Exportées : 626 entrées (data/export/facts.json ; 522 la veille), dont 229 de candidats 2027.
- Files de validation : 0 verdict, 1 attribution, 61 partis ; files déposées sur la page. Part de verdicts positifs (toutes vérifications) : TF1 Info 20,1 %, franceinfo 29,0 %, Poligraph 20,8 %, AFP Factuel 0,4 % (échelle partielle), Décodeurs 1,6 % (partielle), 20 Minutes 11,0 %, CheckNews 0 % (échelle partielle).
- Alertes : aucune. 70 tests réussis.
- Beta republiée (artefact, version 10) ; site statique et flux régénérés.
- Préproduction non mise à jour : changements en attente sur preprod.

## 2026-10-27 — Routine quotidienne

- Candidats : synchronisation avec https://votona.fr/ (0 ajouté, 0 modifié, 0 absent) ; 2 à confirmer : Selma Labib, Antoine Mikolajczak.
- Collecte : google_factcheck 25 récupérées / 0 nouvelle ; datacommons_feed 4 / 0 nouvelle. Aucune erreur de connecteur.
- Décisions du tableau de validation : aucune à rapatrier (0 appliquée, 0 ignorée). rating_map.csv inchangé.
- Base : 2 135 vérifications ; claims : auto_sure 122, validated 67, to_review 0, rejected 1 916.
- Exportées : 189 entrées (data/export/facts.json), inchangé depuis la veille.
- Files de validation : 0 verdict, 0 attribution, 51 partis ; 6 sources suivies (part de verdicts positifs, toutes vérifications : TF1 Info 15,3 %, franceinfo 23,1 %, Poligraph 17,4 %, AFP Factuel 0 % (échelle partielle), 20 Minutes 4,5 %, Décodeurs 0 % sur 4).
- Alertes : aucune. 70 tests réussis.
- Beta republiée (artefact, version 8) ; site statique et flux régénérés.

## 2026-10-27 — Historique 2017-2024 : 189 → 522 déclarations publiées

- Rattrapage `run_daily --connector google_factcheck --days 3587` (depuis le 1er janvier 2017) :
  7 562 vérifications récupérées, 5 463 nouvelles (dont Les Décodeurs 2017-2021 et CheckNews
  2020-2023, absents jusqu'ici). Base : 7 582 vérifications ; claims auto_sure 455, validated 67,
  to_review 113, rejected 6 883 (surtout des rumeurs virales, jamais publiées).
- Export : **522 déclarations** (189 avant), dont 208 de **20 candidats 2027** sur 38
  (Le Pen 35, Mélenchon 25, Bardella 25, Philippot 17, Attal 16, Dupont-Aignan 16, Zemmour 13…).
- Files de validation : la file des libellés ne montre plus que ceux qui touchent une
  déclaration attribuée (23 au lieu de 484 ; ceux des rumeurs ne changent rien à ce qui est
  publié). Attributions et partis : candidats 2027 en tête (21 et 63 éléments), puis du plus
  récent au plus ancien. Files déposées sur la page de validation. rating_map.csv non modifié.
## 2026-10-27 — Une vraie page par candidat, personnalité, parti et sujet

- `pipeline/build_pages.py` (lancé par `build_beta`, donc par la routine) : pages HTML fixes
  `/candidats/<id Votona>/` (38, mêmes identifiants que votona.fr), `/personnalites/<nom>/`,
  `/partis/<sigle>/`, `/sujets/<famille>/`, pages d'index, `/methode/`, `sitemap.xml` ; titre,
  description, adresse canonique, image de partage (`web/beta/og.jpg`), fil d'Ariane (données
  structurées BreadcrumbList). Lisibles sans JavaScript ; feuille de style extraite du gabarit
  (`site/assets/observatoire.css`), donc même rendu que l'app. « Signaler une erreur » sans script.
- 136 pages, 113 au plan du site (candidat sans vérification : page publiée, hors plan, comme
  sur Votona). Toujours `noindex` (constante `INDEXABLE`) jusqu'au feu vert conformité.
- L'app (site) envoie vers ces pages (personne, parti, sujet, Méthode) ; les anciennes adresses
  `#personne-…`, `#candidat-lepen` (liens de votona.fr) redirigent. Dans l'artefact, tout reste
  dans l'app. Adresses des homonymes stables (ordre nom puis identifiant).
- Vérifié dans le navigateur : 138 liens internes, aucun cassé ; pas de débordement sur mobile.
  Tests : 73 passent. Poussé sur `preprod` seulement.

## 2026-10-26 (fin de journée) — Même largeur que Votona, violet foncé dans le bandeau

- Largeurs : l'Observatoire comptait les marges en plus de la largeur (contenu 880 px au lieu
  de 800, bandeau 1 260 au lieu de 1 180). Corrigé (`box-sizing: border-box`) : mesures
  identiques à Votona à 1 440 px (bandeau 1 180, contenu 800).
- Bandeau : violet foncé #7C3AED (`--masthead-accent`) pour « PRÉSIDENTIELLE 2027 » /
  « OBSERVATOIRE », le trait du bas et les survols, y compris en mode sombre, sur les deux sites
  (Votona : index.html et pages générées). Étiquette « BÊTA » lisible en mode sombre.

## 2026-10-26 (après-midi) — Une seule identité Votona / Observatoire, lien dans la barre de Votona

- **Votona** (en production à la demande du porteur) : lien « Observatoire » dans la barre du haut
  de l'app (écrans d'accueil, tableau de bord, compte ; pas pendant le questionnaire) et de toutes
  les pages générées ; icône seule sous 480 px. Liens vers l'Observatoire dans le même onglet.
- **Observatoire** aligné sur Votona : bandeau `header.topbar` identique (même largeur 1180 px,
  marges, lavande y compris en mode sombre, mascotte, « Votona » + « OBSERVATOIRE » en Plex Mono),
  lien « Le test 2027 » symétrique, icône « ? » pour la Méthode (comme la FAQ de Votona), onglets
  sous le bandeau ; boutons `.btn-accent` / `.btn-ghost` de Votona ; pied de page `.gfoot`
  (pages légales et réseaux de Votona) ; couleurs et accessoires des 7 familles (`web/beta/props/`,
  copiés de Votona) sur les tuiles et pages sujets ; appel « Faire le test » sur l'accueil.
- Ergonomie : cartes de l'accueil plus courtes (détail dans Faits vérifiés), chiffres clés en deux
  colonnes et onglets courts sur mobile, « OBSERVATOIRE » toujours visible ; corrigé un conflit de
  classe CSS (`.tag`) qui donnait un fond à l'étiquette du logo.

## 2026-10-26 — Mise en ligne, routine réparée, liens Votona sur draft

- **Routine** : le porteur a ajouté le dépôt (écriture) à la routine Observatoire et `votona.fr`
  aux domaines autorisés de l'environnement « Observatoire ». Test lancé à 10h16 : réussi (voir
  entrée suivante) ; accès à votona.fr vérifié (38 candidats lus). La routine Votona n'est pas
  modifiée : deux boucles, deux environnements, deux dépôts.
- **Hébergement** : projet Vercel `votona-observatoire` (équipe Votona) ; `observatoire.votona.fr`
  (production, `main`) et `preview.observatoire.votona.fr` (branche `preprod`) vérifiés, CNAME
  chez OVH ; déploiements prêts. Protection Vercel « Standard » : les domaines personnalisés,
  préproduction comprise, restent publics (mais en noindex).
- **Liens Votona → Observatoire** : `OBSERVATOIRE_URL` renseignée et pages régénérées sur la
  branche `draft` de Votona (38 candidats, 37 sujets, inchangés). Passage sur `main` (votona.fr)
  uniquement à la demande du porteur.

## 2026-10-26 — Routine quotidienne

- **Candidats** : synchronisation non faite (votona.fr inaccessible depuis la routine : proxy 403 ; pas de clone votona). Liste inchangée.
- **Collecte** : google_factcheck 38 récupérées / 16 nouvelles ; datacommons_feed 4 / 0. Aucune erreur de connecteur.
- **Décisions du tableau** : aucune (0 appliquée, 0 ignorée). rating_map.csv non modifié.
- **Claims** : auto_sure 122, validated 67, rejected 1 916, to_review 0. Base : 2 135 vérifications.
- **Export** : 189 déclarations (188 à la dernière entrée), fichiers data/export/ régénérés. Pas d'alerte d'export.
- **Files de validation** : verdicts 0, attributions 0, partis 51, sources 6 (déposées dans le tableau).
- **Part de verdicts positifs (vrai + plutôt vrai)** : TF1 Info 15,3 % (875) ; franceinfo Vrai ou Fake 23,1 % (121) ; Poligraph 17,4 % (46) ; AFP Factuel 0 % (780) ; 20 Minutes Fake Off 4,5 % (309) ; Les Décodeurs 0 % (4).
- **Beta** : régénérée (189 déclarations) et republiée (artefact version 5). Tests : 70 passent.

## 2026-10-22 — Onglets sans redondance, sujets, recoupement, données ouvertes, préprod/prod

**Demande du porteur** : contenu des onglets redondant ; enrichir pour se démarquer de Poligraph ;
relier Votona et l'Observatoire sans les confondre ; hébergement préprod + prod.

- **Architecture de la beta** : Accueil (chiffres clés, couverture des candidats 2027, dernières
  vérifications, tuiles par sujet, ce qui distingue l'Observatoire ; plus de barre de filtres) ;
  **Faits vérifiés**, seul écran à filtres complets (+ sujet, + « vérifié par plusieurs
  rédactions ») ; Personnalités (onglets Candidats 2027 / Toutes, recherche) ; Partis (partis des
  candidats d'abord, répartition en barre) ; **Sujets** (nouveau) ; Méthode. Les fiches personne,
  parti et sujet n'ont plus de filtres : un lien « Filtrer ces faits » ouvre Faits vérifiés
  pré-filtré. « Faire le test Votona » dans le bandeau.
- **Sujets** : `data/seeds/themes.csv` (37 sujets de Votona + 7 familles, mots-clés à la main),
  `pipeline/themes.py` ; l'export ajoute `theme` et `votona_topics` à chaque fait (indicatif,
  jamais un jugement). 137/188 faits ont une famille, 73 un sujet de Votona.
  **Angles morts** : 17 des 37 sujets de Votona sans aucune vérification pour les candidats 2027
  et leurs partis.
- **Recoupement** : badge « Vérifié par N rédactions » (28 faits), « Verdicts divergents » quand
  les rédactions ne placent pas la déclaration au même niveau ; aucun arbitrage.
- **Données ouvertes** (site seulement) : `site/donnees/facts.json`, `facts.csv` (une ligne par
  vérification), flux RSS `site/flux.xml` (50 dernières).
- **Liens Votona** : voir [liens-votona.md](liens-votona.md). Routes entrantes `#candidat-<id>` et
  `#sujet-<famille>`. Côté Votona, branche `claude/liens-observatoire` (constante
  `OBSERVATOIRE_URL` vide : pages générées inchangées, vérifié).
- **Hébergement** : `preprod` → preview.observatoire.votona.fr, `main` → observatoire.votona.fr,
  tous deux en noindex jusqu'au feu vert conformité ([hebergement.md](hebergement.md)). La routine
  commite les données sur `main` et avance `preprod` seulement en avance rapide.
- Tests : 70 passent. rating_map.csv non modifié.

**Suite** : le porteur configure Vercel (deux domaines) et le DNS OVH, et ajoute le dépôt à la
routine ; Science Feedback comme source ; module B finances publiques.

## 2026-10-21 (soir) — Votona Observatoire : liste commune, charte, vue 2027, site

**Décisions du porteur** : nom **Votona Observatoire** ; mise en avant des candidats 2027 et de
leurs partis ; site sur un sous-domaine de votona.fr, d'abord en préproduction.

- Analyse du dépôt `wvernay42-star/votona` (lecture seule) : site statique Vercel, `draft` →
  votona.vercel.app, `main` → votona.fr ; charte : fond crème #fbfaf7, encre #191d2b, violet
  #7C3AED, bandeau #F6F2FE souligné de violet, Baloo 2 / Work Sans / IBM Plex Mono, largeur 880 px,
  mascotte ourson, charte de neutralité des intitulés.
- **Liste commune** `data/seeds/candidates_2027.csv` : 38 candidats de Votona (5 retirés), 36 reliés
  à Wikidata (Labib et Mikolajczak « à confirmer » ; Mathieu et Markovic sans fiche Wikidata),
  23 reliés à un parti du référentiel. Les candidats absents des fonctions suivies (Arthaud,
  Kazib, Branco, Polony…) rejoignent le référentiel d'attribution.
- **Beta** : charte Votona appliquée ; vue « Candidats 2027 » (38 fiches, ordre alphabétique du
  nom, « aucune vérification publiée à ce jour » affiché tel quel, lien vers les positions sur
  Votona) ; sélecteur de périmètre Candidats 2027 / Leurs partis / Toute la vie politique
  (défaut : candidats) ; badge et lien Votona sur les fiches ; méthodologie : les vérifications
  n'entrent jamais dans le classement de Votona. Contact : contact@votona.fr.
- 188 déclarations, dont 65 de 15 candidats.
- **Synchronisation** `pipeline/sync_candidates.py` : Votona est la source de la liste (ajouts,
  retraits) ; jamais de suppression ; la routine du matin la lance (dépôt Votona en lecture seule).
- **Site** : `site/` + `vercel.json` (noindex) + `.vercelignore`, procédure dans `docs/hebergement.md`
  (préproduction `preview.observatoire.votona.fr`, puis `observatoire.votona.fr`).

## 2026-10-21 (fin d'après-midi) — couverture de l'API Google au-delà des 8 rédactions

Recherche par nom de 360 personnalités (gouvernement, présidents, chefs de parti + personnes
déjà exportées), toutes rédactions, langue fr, 2 ans : 337 vérifications uniques, dont ~90 % déjà
couvertes par nos sources (TF1 Info 166, franceinfo 47, AFP 48, Poligraph 35, 20 Minutes 7).
Non suivies : DE FACTO (20, observatoire collectif qui reprend des vérifications de ses membres,
dont l'AFP → risque de doublons), dpa-factchecking (9, surtout réseaux sociaux), Science Feedback (2,
dont une déclaration de Jordan Bardella), RTBF (2, Belgique). Le Monde, Libération et Les Surligneurs
ne déclarent pas leurs vérifications à Google.
Pistes : ajouter Science Feedback ; un balayage hebdomadaire par nom pour repérer les nouvelles
rédactions (rapport, jamais d'ajout automatique) ; DE FACTO seulement avec dédoublonnage par URL d'origine.

## 2026-10-21 (après-midi) — validations appliquées, partis datés, suivi des sources

**Validations du porteur** : 144 décisions appliquées (12 libellés, 75 attributions, 57 partis
dont 6 « sans étiquette »), aucune ignorée. rating_map.csv : 12 lignes ajoutées (decided_by = human) :
« En partie vrai » TF1 Info et Poligraph → à moitié vrai ; « En partie vrai » 20 Minutes → plutôt vrai ;
« C'est plus compliqué » franceinfo et Poligraph → à moitié vrai ; « Infondé » AFP → faux ;
« Partiellement faux », « Vidéo manipulée », « Photo manipulée » AFP et « FAUSSE LÉGENDE » Décodeurs
→ plutôt faux ; « Image générée par IA » et « 1 » AFP → non classable.
→ 186 déclarations exportées (80 personnalités) : vrai 23, plutôt vrai 31, à moitié vrai 42,
plutôt faux 47, faux 38, non classable 5.

**Partis selon la date** (demande du porteur) :
- Contrôle d'existence : une affiliation (Wikidata ou manuelle) n'est jamais retenue avant la
  création du parti ni après sa dissolution (parties.csv : colonnes inception / dissolved).
  Cas trouvé : 2 validations « UMP » pour Laurent Wauquiez en 2024-2025 (UMP dissoute en 2015) →
  écartées, de retour en file. Le tableau ne propose plus que des partis existant à la date.
- Noms à la date : `party_names.csv` (noms officiels datés, Wikidata P1448) et
  `party_names_manual.csv` (sigles FN, EM, LREM complétés à la main) : FN avant le 1/06/2018,
  En marche ! → LREM (8/05/2017) → Renaissance (22/09/2022).
- `python -m pipeline.referential --parties-only` met à jour cet historique sans tout reconstruire.

**Corrections** : « sans étiquette » validé ne revient plus en file ; l'alerte « connecteur muet »
compte des jours (3) et non des exécutions.

**Module A, suivi des sources** (onglet du tableau de validation) — part de vrai/plutôt vrai sur
les déclarations de personnalités : TF1 Info 35 % (104), franceinfo 30 % (60), Poligraph 21 % (28),
AFP 0 % (23). 20 Minutes : aucune déclaration de personnalité.

**Décisions du porteur** : capacité de validation ≈ 100 éléments par jour ; thème pilote du
module B (V2) : finances publiques.

## 2026-10-22 (suite 3) — beta publique en ligne

- Page de la beta : https://claude.ai/artifact/19UnNBtaqC927nk4tZR419 (privée tant qu'elle
  n'est pas partagée depuis le menu Partager). Gabarit `web/beta/template.html` (maquette A),
  page générée `web/beta/index.html` par `python -m pipeline.build_beta` (export embarqué).
- Écrans : accueil (compteurs + dénominateur + mention de périmètre), faits vérifiés, personnalités
  (ordre alphabétique, aucun classement), partis, fiche personne (frise), fiche parti,
  méthodologie (principes, sources, échelle, limites, contestation sous 48 h).
- Filtres : période (7 j, 30 j, 12 mois, année, personnalisée), date de déclaration / de
  vérification, pays, parti, personne, source, verdicts. Liens partageables seulement par vue
  (#faits, #personne-Q…, #parti-Q…) : les filtres ne passent pas dans l'adresse (limite des artefacts).
- « Signaler une erreur » : affiche l'adresse de contact et la référence de l'entrée, avec copie.
- Dédoublonnage : fenêtre élargie à ±10 jours quand une date est une date de repli
  (cas Le Pen logement social : 3 vérifications regroupées, Panot « Octobre rose » : 2).
  119 déclarations exportées.
- La routine du matin régénère et republie la beta (étape ajoutée à la tâche planifiée).

## 2026-10-22 (suite 2) — routine quotidienne planifiée

- Tâche planifiée « Routine quotidienne Observatoire » (id `trig_012mCuwXsnbSw8LrjxuAjyhN`),
  chaque jour à 5 h 59 (heure de Paris), première exécution le 22/10/2026.
- Chaque exécution démarre une nouvelle session cloud qui : rattache et clone le repo,
  applique les décisions du tableau de validation, lance `run_daily`, redépose les files,
  lance les tests, ajoute une entrée « Routine quotidienne » à ce journal, commite et pousse.
- Aucun connecteur claude.ai n'est nécessaire (API Google via le secret réseau de
  l'environnement, base de la page via les outils d'artefact).

## 2026-10-22 (suite) — tableau de validation en ligne

- Page privée : https://claude.ai/artifact/At6BYDaT6SbwLv5P2LuSLU (option A retenue).
  Base partagée : `queues` (déposées par Claude) et `decisions` (écrites par la page,
  réservées aux éditeurs — vérifié : un simple lecteur ne peut pas écrire).
- `pipeline/validation_sync.py` : `seed` (prépare les files) et `apply` (écrit les décisions
  dans rating_map.csv, attributions.csv, affiliations_manual.csv ; idempotent).
- Les partis validés à la main sont prioritaires sur Wikidata à la date validée seulement.
- Files déposées : 12 libellés, 75 attributions, 60 partis. Procédure : docs/validation.md.

## 2026-10-22 — plus de déclarations exactes : historique 2 ans + Poligraph

**Demande du porteur** : recueillir davantage de déclarations vérifiées « vraies » (sans jamais
modifier un verdict). Recherche par nom de 30 personnalités sur 2 ans dans l'API Google :
TF1 Info (26 vrai/plutôt vrai sur 99) et franceinfo (13 sur 35) vérifient beaucoup de
déclarations exactes ; l'AFP quasiment jamais ; Poligraph (non suivi jusque-là) publie toute l'échelle.

**Décisions** : Poligraph ajouté (`poligraph_fr`, full_scale = 1, licence à vérifier) avec les
règles du cadrage dans `rating_map.csv` (signalé : 16 lignes ajoutées pour cette source) ;
historique de collecte porté à 2 ans (`--days 730`).

**Résultat** : 2 116 vérifications ; 122 déclarations exportées (51 personnalités) ;
verdicts : plutôt faux 35, faux 27, plutôt vrai 15, vrai 12, non classable 33 (surtout
« En partie vrai » ×80 et « C'est plus compliqué » ×37 en attente) ; file : 75 attributions,
60 partis, 12 libellés.

**À garder en tête** : les fact-checkers choisissent ce qu'ils vérifient (souvent les propos
douteux) ; même avec ces sources, la répartition ne mesure pas la sincérité globale d'une
personne. D'où la mention obligatoire du module C.

## 2026-10-21 (nuit, suite) — dédoublonnage, routine quotidienne, export

**Question du porteur : « trop peu de vrais »**. Les verdicts ne sont pas modifiables (règle 1).
Analyse : l'écart vient des rumeurs virales (AFP, 20 Minutes : 180 faux / 4 vrais sur 211),
qui ne sont rattachées à personne et ne seront jamais affichées. Sur les 31 déclarations de
personnalités : 6 vrai/plutôt vrai, 14 faux/plutôt faux, 11 intermédiaires en attente de
validation (« En partie vrai », « C'est plus compliqué »). Leviers légitimes : valider ces
libellés, ajouter des sources à échelle complète (module A), afficher le dénominateur (module C).

**Code** :
- `normalize.py` : dates à leur précision, horodatages UTC ramenés au jour de Paris
  (« 2026-10-12T22:00:00Z » = 13 octobre), repli sur la date de vérification.
- `dedupe.py` : même personne, ±3 jours, similarité ≥ 80, ou ≥ 55 avec les mêmes chiffres
  (cas Le Pen 13/09, « 70 % éligibles / 11 % » formulé différemment par franceinfo et TF1 Info).
  Verdict d'un claim = le plus fréquent ; égalité → non classable.
- `run_daily.py` : collecte depuis le dernier succès − 7 jours, upsert par URL, claims recalculés
  à chaque fois (idempotent), validations manuelles appliquées
  (`data/validations/attributions.csv`, `data/seeds/affiliations_manual.csv`, `rating_map.csv`),
  files de validation dans `data/review_queue/*.json`, alerte après 3 exécutions sans nouveauté.
- `export.py` : `data/export/facts.json` + `stats.json` (par personne, parti, pays, mois).

**Exécution réelle** (`python -m pipeline.run_daily --days 90`) :
- 246 vérifications (Google 242, Data Commons 4), 2ᵉ exécution : 0 nouvelle (idempotence OK).
- Claims : 24 exportés (`auto_sure`), 6 attributions à valider, 215 écartés.
- Verdicts exportés : non classable 9 (en attente de libellé), plutôt faux 7, faux 4, vrai 2,
  plutôt vrai 2. Parti sûr pour 15 entrées sur 24.
- File de validation : 6 attributions, 9 partis, 7 libellés.

## 2026-10-21 (nuit) — connecteur google_factcheck, premières données récentes

**Décision** : TF1 Info (Les Vérificateurs) et 20 Minutes (Fake Off) ajoutés aux sources ;
toutes les sources passent par `google_factcheck` (sources.csv, colonne `connector`).
`full_scale = 1` pour TF1 Info, franceinfo et 20 Minutes (verdicts positifs observés).

**rating_map.csv modifié** : ajout, pour les 7 sources, des libellés donnés en exemple dans le
tableau « Échelle de verdicts » du cadrage (Vrai, Correct, Plutôt vrai, À moitié vrai, Imprécis,
Plutôt faux, Trompeur, Exagéré, Faux, Inventé, Manque de contexte, Satire, Montage, Invérifiable)
→ 112 règles. « TROMPEUR » (Décodeurs) retiré des propositions puisque couvert par le cadrage.
Nouvelles propositions à valider : « En partie vrai » (TF1), « C'est plus compliqué » (franceinfo),
« Image générée par IA », « Photo manipulée », « Vidéo manipulée », « Infondé » (AFP).

**Collecte réelle sur 90 jours** (`python -m pipeline.connectors.google_factcheck --days 90`) :
- 242 vérifications : AFP 96, TF1 Info 97, 20 Minutes 41, franceinfo 8.
- Verdicts : faux 150, plutôt faux 44, vrai 6, plutôt vrai 4, non classable 38
  (dont 37 en attente de validation de libellé). Le déséquilibre vers « faux » prévu au
  cadrage se confirme.
- Attribution : 25 `auto_sure`, 6 `to_review` (nom + fonction, ex. « Julien Odoul, député RN »),
  211 écartées (166 libellés vagues : « Sources multiples », « X », publications de réseaux
  sociaux… ; 33 hors référentiel, surtout des comptes étrangers ; 12 sans claimant).
- 31 déclarations de personnalités au total : Le Pen, Mélenchon, Retailleau, Bardella,
  Tondelier, Panot, Macron, Glucksmann, Knafo, Bergé, Lecornu, Hollande, Philippot…
- 76 vérifications sur 242 n'ont pas de date de déclaration → repli sur la date de vérification.
- AFP et 20 Minutes vérifient surtout des contenus viraux ; TF1 Info et franceinfo
  apportent l'essentiel des déclarations de personnalités.

**Autres éditeurs vus dans l'API** (non suivis) : Poligraph (poligraph.fr), DE FACTO
(defacto-observatoire.fr).

## 2026-10-21 (soir) — clé Google, référentiel des personnalités

**Clé API Google** : configurée en « Network secret » (en-tête `X-goog-api-key` injecté
automatiquement vers `factchecktools.googleapis.com`) ; fonctionne. Accès `www.franceinfo.fr` ouvert.

**Ce que remonte l'API Google Fact Check** (filtre par site éditeur) :

| Éditeur | 90 jours | 365 jours | Plus récente |
|---|---|---|---|
| factuel.afp.com | 93 | ≥ 200 | 20/10/2026 |
| tf1info.fr (Les Vérificateurs) | 97 | ≥ 200 | 19/10/2026 |
| 20minutes.fr (Fake Off) | 41 | 191 | 20/10/2026 |
| franceinfo.fr | 8 | 24 | 17/10/2026 |
| lemonde.fr, liberation.fr, lessurligneurs.eu | 0 | 0 | — |

→ Proposition : ajouter TF1 Info et 20 Minutes aux sources suivies (à valider).

**Étape 4 — référentiel** (`python -m pipeline.referential`, ~25 min, source Wikidata) :
- 67 724 personnes : députés (15e–17e législatures, 1 628), sénateurs (691), eurodéputés
  français (202), gouvernement (127), présidents de la République (2), dirigeants de parti (195),
  maires depuis 2014 (65 595). 269 partis, 3 915 affiliations.
- Dates d'affiliation gardées à leur précision réelle (Wikidata note souvent « 2015-01-01 »
  pour « 2015 ») : jamais de 1er janvier inventé.
- Seulement ~19 % des affiliations ont une date de début ; beaucoup de personnes n'ont aucune
  affiliation connue (maires surtout).

**Étape 4 — attribution** (`python -m pipeline.attribute`) sur les 89 vérifications FR du flux :
- 24 attribuées `auto_sure` (15 personnalités, toutes correctes), 65 écartées (internautes,
  médias, sites, personnes hors référentiel : Jean-Pierre Pernault, Ursula von der Leyen…).
- Parti à la date du fait : sûr pour 7 personnes sur 15 (Le Pen, Bardella, Bay → RN ;
  Ciotti → LR ; Macron → RE ; Asselineau → UPR ; Monot → DLF).
- Règle ajoutée : une affiliation **sans aucune date** n'est jamais utilisée automatiquement
  (cas Jacques Maire : Wikidata ne connaît que le PS, sans date, alors qu'il était LREM en 2020).
  Ces cas (8 personnes) passent en validation avec les partis candidats.

**Limites connues** :
- Noms de parti : Wikidata donne le nom actuel (« Renaissance » pour LREM en 2020,
  « Rassemblement national » pour le FN en 2017). À traiter : nom en vigueur à la date (P1448 daté).
- Les affiliations validées à la main devront être stockées à part
  (ex. `data/seeds/affiliations_manual.csv`) pour survivre à une reconstruction du référentiel.
- Grand nombre d'homonymes chez les maires (1 900+ noms partagés) : ils passeront en validation.

**Prochaines étapes proposées** : connecteur `google_factcheck` (AFP, TF1 Info, 20 Minutes,
franceinfo), puis `dedupe.py`, puis tableau de validation.

## 2026-10-21 (suite) — accès réseau ouvert, test des sources

**Accès** : Le Monde, Libération, Les Surligneurs, Assemblée nationale, Sénat, Wikidata, ParlGov : OK.
- `www.francetvinfo.fr` redirige désormais vers `www.franceinfo.fr` : domaine à ajouter à
  l'environnement (sources.csv mis à jour).
- `api.insee.fr` : toujours inaccessible (utile seulement en V2, module B).
- **AFP Factuel** : refusé par le site lui-même (protection Akamai, 403 même avec un
  navigateur standard). Pas de contournement.
- **Libération CheckNews** : flux RSS accessible, mais les articles renvoient 403 (anti-robot).

**robots.txt** : notre robot est autorisé sur Le Monde (Décodeurs), Libération et Les Surligneurs.

**Constat majeur** : sur 20 articles récents des Décodeurs et 6 des Surligneurs, **aucun ne
contient de balisage ClaimReview**. Le connecteur `jsonld_crawler` prévu au cadrage ne
collecterait rien sur ces sites. Les fact-checkers déclarent plutôt leurs vérifications
directement à Google (outil Fact Check Markup), ce qui les rend visibles via l'API
Google Fact Check Tools sans balisage dans la page.

**Conséquence proposée** : faire de `google_factcheck` la source principale de la beta
(clé API à créer), garder `datacommons_feed` en complément, et ne coder `jsonld_crawler`
que pour un site qui balise effectivement ses pages. À trancher par le porteur du projet.

## 2026-10-21 — maquettes, repo GitHub, conversion des verdicts

- Repo GitHub `wvernay42-star/projet-observatoire` créé et alimenté.
- Maquettes (3 variantes + tableau de validation) : variante **A « Jauge »** retenue.
- User-agent du robot : `g.nevert/0.1 (…; +mailto:guillaume.nevert@outlook.com)`.
- Étape 3 : `rating_map.csv` limité aux libellés sans ambiguïté (Vrai / C'est vrai / Faux /
  C'est faux, pour les 5 sources) ; 15 propositions de conversion dans
  `data/review_queue/rating_proposals.csv`, en attente de validation. Règle numérique
  désactivée (notes ratingValue incohérentes chez Les Décodeurs).
- Sur les 89 vérifications FR du flux : 57 converties, 32 en attente.

## 2026-10-20 — démarrage

- Environnement cloud : Python 3.12 (uv), dépendances, hook de démarrage de session.
- Étape 1 faite. Connecteur `datacommons_feed` codé et testé.
- Constat : le flux Data Commons ne contient que 89 fact-checks FR, tous de 2017 à 2020.
