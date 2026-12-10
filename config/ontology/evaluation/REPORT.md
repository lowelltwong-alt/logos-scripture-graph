# Does the Logos taxonomy work? Evaluation, 2026-12-10 (T990)

**Result:** the taxonomy can express and keep apart what real users ask, and it beats keyword
search where it supplies curated names, themes and events. Raw Strong's-number expansion and
derived "no answer" thresholds made search worse. Two rounds of fixes from these tests are now
in `ontology_core.yaml`.

## Goals tested

The six goals are in [GOALS.md](GOALS.md): signal (G1), AI-operable (G2), graph-ready (G3),
better than keyword search (G4), interoperable (G5) and honest (G6).

## Method

Four agents worked independently on 2026-12-10:

1. **Use cases.** 71 real queries from 26 kinds of users: pastors, translators, OT and NT
   scholars, textual critics, archaeologists, historians, theologians, patristics, theological
   anthropology, ethicists, AI governance, missionaries, app builders and lay readers. 19 are
   traps and 5 should be abstentions. File: [use_cases.yaml](use_cases.yaml).
2. **Expert review.** An ontology engineer reviewed the files against SKOS, RDFS/OWL,
   CIDOC-CRM, Wikidata, Theographic, STEPBible, Louw-Nida and PROV.
3. **Test graph.** A graph engineer built a 480-node, 737-edge graph on real WEB text, using only
   ontology terms. They then ran the 28 competency questions and 20 of the use cases as SPARQL,
   with a naive string search run beside each one for comparison.
4. **Search test.** A search engineer judged 44 queries by hand before running any system. They
   compared BM25 keyword search with taxonomy-aided search. File:
   [judged_search_queries.yaml](judged_search_queries.yaml).

## Results

| Test | Result |
| --- | --- |
| Questions answered from the test graph | 43 of 48 (90%); none answered wrongly |
| Keep-apart questions (two facts that must not merge) | 6 of 6 |
| Abstain questions (no supported answer) | 6 of 6 |
| Trap questions | 6 of 6; a naive string query failed 16 questions the graph passed |
| Graph export to Turtle and CSV | No loss, once IRIs and a qualified-edge mapping were added |
| AI decision cards, 10 hard cases | 4 clear, 4 ambiguous, 2 contradictory (fixed in round 2) |
| Search: keyword BM25 (P@5 / R@20 / MRR) | .34 / .40 / .55 |
| Search: taxonomy features derived from data only | .34 / .39 / .52 (no gain) |
| Search: plus curated names, themes and lexicon | .51 / .50 / .67 |

| Goal | Review | Graph test |
| --- | --- | --- |
| G1 Signal | 3 | 3 |
| G2 AI-operable | 2 | 2 |
| G3 Graph-ready | 3 | 3 |
| G4 Better than keyword | 2 | 4 |
| G5 Interoperable | 3 | 3 |
| G6 Honest | 3 | 4 |

Scores are out of 5 and were given before the fixes below.

## What gives search its lift

- **Name and referent (`Name`, `refersTo`):** the only feature that helped with no query getting
  worse. It separated the two Rahabs and the four Herods, and it reached Hanukkah through John
  10:22.
- **Themes and event facets:** these gave the biggest gain. They were curated by the same person
  who wrote the gold answers, so the numbers are an upper bound.
- **Raw Strong's expansion made results worse.** Common words over-expand, and the WEB Strong's
  tags are misaligned at word level (Gen 1:1, 1 Tim 3:16).
- **Editorial cross-references** (340 rows) and chunk expansion added nothing.
- **Honest abstention needs explicit records** (`TraditionalClaim`, `notAttestedIn`).
  A score threshold wrongly abstained on 29 to 40 percent of answerable queries.

## Fixes applied

**Round 1, after the use cases and review:**
- `Name`, `refersTo`
- `LexicalSense`, `hasSense`, `belongsToDomain`, `expresses`
- `Work`, `citesPassage`
- `Manuscript`, `Edition`, `Reading`, `attests`
- `Chronology`, `datedTo`
- `DivinePerson`, `SpiritualBeing`, `Agent`
- `Speech`, `speaks`
- `Covenant`, `Practice`, `Festival`
- `hasTheme`
- `answer_status`, `normative_force`, `claimant`
- decision cards on every high-risk and intertextual predicate

**Round 2, after the graph and search tests:**
- `evidence_ref` and `occurrence_ref` on edges
- `isSameEntityAs`, `liesWithin`, `isFormOf`
- `classifiedAs` with `FacetValue`, and an `event_type` facet
- `commands`, `prohibits`, `commends`, plus `narrative_evaluation`
- `TraditionalClaim`, `firstAttestedIn`, `notAttestedIn`
- `TextCollection`, `Stratum`
- `typology_strength`, `interpretive_use`, `valid_during`, `alignment_confidence`
- IRIs and an ID rule
- `DivinePerson` allowed where Christ's human life needs it
- fixed decision cards for `quotesFrom` and `fulfills`
- `anabaptist` and `latin_western` tradition scopes

## Limits

- One agent wrote both the curated graph and the questions, and one wrote both the search gold
  and the themes. Pass rates show what the ontology can express, not how an uncurated graph would
  perform.
- 44 judged search queries is a small set; differences under about 0.05 are noise.
- The `data/raw/lexicon/macula-*` folders are empty, so the word-sense features could not be
  tested on real lexicon data.

## Next

1. Fill `refersTo` for ambiguous names first, since it is the cleanest win.
2. Load a licensed lexicon with senses (MACULA) and fix the WEB Strong's alignment before any
   word-based search.
3. Rerun these tests with a second, independent judge.
