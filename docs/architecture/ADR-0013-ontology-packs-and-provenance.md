# ADR-0013: Ontology packs, crosswalk adapters and required source provenance

- Status: proposed (T990, 2026-12-14)
- Extends: ADR-0012 (ontology core and naming)

## Context

The archive is growing past the Bible text to cover how Scripture was transmitted,
translated and interpreted (manuscripts, scribes, repositories, custody, photos,
editions, canon lists) and how doctrine changed over time (positions, councils,
creeds, controversies, schisms, communions). The owner asked for its own ontology on
top of the core, tested, crosswalked to the major Bible data projects, and on
2026-12-14: "every one of these sources needs the source cited where we got it from.
For custody too, stored in its metadata."

## Decision

1. **Packs.** Domain vocabularies live in `config/ontology/packs/<namespace>.pack.yaml`.
   A pack extends `ontology_core.yaml` and may not redefine it (no naming rules,
   layers, identifiers or facet axes). Pack terms are `proposed`, non-authorizing,
   and checked by the same naming, inverse, domain/range, lane and decision-card
   rules as the core, plus pack-only rules: no collision with core or other packs,
   `required_qualifiers` on every predicate (always `assertion_mode` and
   `evidence_ref`), `claimant` required on high-risk and creedal or polemic edges,
   `valid_during` on time-indexed edges, no verdict words in predicate names or
   facet values, and every class and predicate used by a competency question.
2. **The custody pack** (`custody`) is the first pack (historical counts at the time of writing: 23 classes, 51 predicates,
   33 competency questions; the pack file and validators hold the current counts). Positions, receptions, condemnations and council
   standing are always attributed to a claimant and dated. The graph never stores
   an orthodoxy verdict; "ecumenical" exists only as a claimant-bound qualifier.
3. **Required provenance.** A `SourceCopy` node mirrors one
   `data/raw/**/source_manifest.yaml`: citation, source URL, publisher, download
   date, sha256, licence, attribution and manifest path are required. It
   `reproduces` the work or edition, is `obtainedFrom` its provider and is `hostedBy`
   this repository (a copy never uses `keptAt`, which is physical custody only), with a `downloaded` custody event, so the custody chain runs from
   the ancient object to our copy. Every source-type node needs a `citation` and a
   `source_access` value (held copy, consulted online or in print, second-hand,
   recalled and unverified, convention, project record). Packs declare this with
   `required_node_properties`, `node_property_types` and `provenance`.
4. **Manifest check.** `scripts/validate_source_provenance.py` (run by
   `validate_all.py`) requires every manifest to carry id, title, https source URL,
   publisher, download date, sha256 and licence or attribution, and checks the
   archive's checksum. Gaps are filled only through
   `config/sources/source_provenance_supplement.yaml`, which may fill a missing field
   from the manifest's own data, never override one; `data/raw` is not edited.
5. **Crosswalks.** 28 data-free adapters (TEI, IIIF, CIDOC-CRM, LRMoo, INTF Liste,
   Pinakes, Trismegistos, Syriaca, Beta maṣāḥǝft, Wikidata, STEPBible TIPNR and
   TVTMS, Copenhagen versification, MACULA, OpenBible, Pleiades, Bible Ontology, Clear,
   OpenScriptures, CNTR, MorphGNT, unfoldingWord, ACAI, BHSA, Sefaria) plus
   Theographic. Each carries a licence lane, a citation and a `verification` block;
   none is verified upstream yet (the session's network blocked those hosts), so most
   rows are `needs_review`. MACULA's permission-only fields are `excluded_fields`.

## Consequences

- New domains (archaeology, liturgy, modern reception) can add packs without touching
  the core or the owner-gated predicate registry.
- The custody test graph (616 nodes, 943 edges) shows the model answers, keeps apart
  and abstains as intended, but its facts are recalled, not checked; only 15 edges are
  confirmed against held archives. Its query tests are retrieval checks, not accuracy
  checks.
- Owner-gated gaps: an `academic_historical` tradition scope, and the core Work
  definition ("outside Scripture"), which the pack reads as "outside the 66-book Book
  class", not as a canon verdict.
