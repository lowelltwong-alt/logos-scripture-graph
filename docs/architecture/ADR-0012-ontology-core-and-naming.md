# ADR-0012: One ontology registry, word-class naming rules, and scholar scheme adapters

## Status

Proposed, 2026-12-09 (T990). Phase 1 of the taxonomy and ontology plan. The owner
chose "Start Phase 1 with the defaults" on 2026-12-09. This ADR grants no predicate,
edge, import or theology authority; `config/governance/predicate_registry.yaml`
remains the only list a `RelationshipObject` may use.

## Context

On 2026-12-09 the Logos-family repos held at least eight edge and tag vocabularies
that name the same ideas differently: the scripture-graph predicate registry
(`quotesFrom`), the governance connection vocabulary (`quotes`), classification
Axis 6 (`quotes_from`), the incoming research seed (`cites`), T450 proposals,
doctrine-genealogy edge verbs, the governance scripture ontology, and the early
fractal claim files (`grounds`, `informs`). Trust zone, assertion mode, confidence
and tradition scope each had two to five different value lists. Tokens had a free
`morphology` string and no controlled part of speech. Nothing let an outside
scholar's own taxonomy, or a dataset such as Theographic, be mapped in without
editing the core.

The owner also asked that the ontology serve every kind of scholar who works with
the Bible and Christianity (biblical scholars, archaeologists, theologians,
anthropologists, and modern application such as AI governance) and that each may
bring a taxonomy of their own to adapt.

## Decision

1. **One registry** at `config/ontology/ontology_core.yaml` names every node
   class, predicate, facet axis and shared qualifier, each with a status of
   `registered`, `proposed` or `deprecated`. Registered predicates must equal the
   live predicate registry exactly; the validator fails on any drift.
2. **Word-class naming rules.** Node classes are singular nouns in UpperCamelCase.
   Predicates are present-tense verb phrases read subject to object, in
   lowerCamelCase, and each declares an inverse, a domain and a range. Facet axes,
   facet values and qualifiers are snake_case nouns or adjectives. Namespaces are
   lowercase. Vague verbs (`relatedTo`, `influences`, `associatedWith`, `linkedTo`)
   are banned. Two registered names that break the rules are grandfathered with a
   proposed rename, pending an owner-gated registry change.
3. **Six layers** keep text, language, the world of the text, literary
   classification, interpretation and theology, and modern application apart. Text
   nodes never depend on interpretation nodes. Application is always prudential.
4. **Legacy term map** at `config/ontology/legacy_term_map.yaml` records every old
   spelling and its canonical term, as `exact`, `close` or `split`. Nothing is
   renamed in place.
5. **Scheme adapters** in `config/ontology/scheme_adapters/` let any scholar or
   dataset map its own taxonomy to the core. An adapter keeps its own codes, labels
   and definitions; maps each term with a SKOS match type (`exact_match`,
   `close_match`, `broad_match`, `narrow_match`, `related_match`) and a status
   (`mapped`, `partial`, `needs_review`); keeps unmatched terms under
   `unmapped_terms`; and cannot redefine a core term, use a reserved namespace, map
   to a banned verb, or import data. This follows the governance academic extension
   contract (`docs/governance/academic-extension-contract.md`): packs extend the
   shell through their own namespace and mappings.
6. **Competency questions** at `config/ontology/competency_questions.yaml` list
   questions from sixteen disciplines that the ontology must express, including
   `keep_apart` cases where merging two facts would be an error (a name and the
   person it means; an editorial cross-reference and an allusion; an event and one
   chronology's date for it). The validator fails if a question names a term the
   registry lacks.
7. **Theographic** gets a data-free table-level adapter. Bridge by ID, not import:
   its data is CC BY-SA 4.0 and its dates follow one chronology.

## Lessons carried over from the law-firm taxonomy work

The LawFirm OS semantic substrate (`docs/governance/world-class-ontology-criteria.md`
and `docs/legal-taxonomy-km-review-2026-12-01/`) tested a SALI-first legal
taxonomy against real searches. Four lessons apply here:

- Keep a small canonical core and add depth through bounded, mapped extensions.
- Preserve each source's own codes and record exact, partial and unresolved
  mappings honestly instead of forcing every meaning into the core.
- Pin the exact external version mapped; a newer edition needs a reviewed diff.
- Treat "no supported match" and "these two facts differ" as first-class test
  outcomes, not failures to hide.

## Standards

| Standard | Use | Why |
| --- | --- | --- |
| SKOS | Adopt now | Facet schemes, concept hierarchies and match types; `semantic_domain` already uses SKOS `broader`. |
| OSIS references | Adopt now | Already the repo's verse identity. |
| W3C PROV terms | Adopt now | Provenance fields already follow its shape. |
| RDFS domain and range | Selective | Checked by the validator; no reasoning engine. |
| Linked Places Format | Selective | Places, when a gazetteer is admitted; Theographic exports it. |
| CIDOC-CRM | Watchlist | Archaeology and museum objects, if an archaeology pack is admitted. |
| SHACL | Watchlist | Shape checks once graph data exists. |
| OWL reasoning | Watchlist | Too heavy for the current stage. |

## Consequences

- `scripts/validate_ontology_core.py` runs in `validate_all.py`; new terms
  must be registered before use, in the right word class and style.
- Later phases (owner-gated): move schemas to the shared qualifier lists (Phase 3);
  map source morphology codes to `word_class` (Phase 4); add world-layer schemas
  and a Theographic crosswalk pilot after source intake (Phase 5); promote T450 and
  T494 lanes one at a time (Phase 6).
- Cross-repo vocabularies are mapped, not changed; governance and doctrine-genealogy
  can adopt the registry through their own PRs.
