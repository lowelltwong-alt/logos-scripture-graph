# Logos ontology

The shared vocabulary of the Scripture graph (T990, ADR-0012). Every node class,
edge predicate, facet axis and qualifier is named once here, with a word-class
naming rule, and validated by `python scripts/validate_ontology_core.py`.

| File | What it holds |
| --- | --- |
| `ontology_core.yaml` | Node classes, predicates (with inverse, domain, range), facet axes, shared qualifier lists, disciplines, naming rules |
| `legacy_term_map.yaml` | Every older spelling across the Logos repos and the canonical term it maps to |
| `competency_questions.yaml` | Questions from many disciplines the ontology must express, including facts it must keep apart |
| `scheme_adapters/` | Mappings from outside taxonomies (a scholar's own scheme, Theographic) to the core |

## Tags, edges and qualifiers

- **Node class:** what a thing is (`Person`, `ScripturePassage`). Singular noun, UpperCamelCase.
- **Facet (tag):** a value on one node from a controlled axis (`textual_form = lament`). snake_case.
- **Edge (predicate):** a typed link between two nodes (`quotesFrom`). Verb phrase, lowerCamelCase, with an inverse.
- **Qualifier:** metadata on an edge or facet (`assertion_mode`, `confidence`, `tradition_scope`). snake_case.

## Packs

Domain vocabularies extend the core in `packs/` (see ADR-0013). The first is
`custody.pack.yaml`: manuscripts, scribes, repositories, custody events, images and
facsimiles, editions, translations, canon lists, doctrinal positions, councils,
creeds, controversies, schisms and arguments. Positions and verdicts are always
attributed to a claimant and dated. `SourceCopy` records where each held source came
from (citation, URL, publisher, date, checksum, licence) and links it to the work it
reproduces, so custody runs from the ancient object to our copy. Its test graph and
report are in `evaluation/custody/`.

## Evaluation

`evaluation/` holds the goals, 71 real-user queries, 44 hand-judged search queries and the
2026-12-10 test report ([REPORT.md](evaluation/REPORT.md)).

## Bringing your own taxonomy

Scholars of any field (biblical studies, archaeology, theology, church history,
anthropology, ethics, AI governance and others listed under `disciplines`) can map
their own scheme without changing the core:

1. Copy `scheme_adapters/_TEMPLATE.adapter.yaml` to `<your_namespace>.adapter.yaml`.
2. Pin the source version and licence.
3. Map each of your terms to a core node class, predicate or facet axis with a SKOS
   match type, and say whether the mapping is `mapped`, `partial` or `needs_review`.
4. List terms with no core match under `unmapped_terms`, with a reason. They are kept,
   and repeated gaps are how the core learns what to add.
5. Run `python scripts/validate_ontology_core.py`.

An adapter imports no data and grants no authority. Proposed core terms still
need an owner-gated task before any edge may use them.
