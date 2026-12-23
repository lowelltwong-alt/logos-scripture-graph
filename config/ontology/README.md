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
reproduces (a copy is `hostedBy` its host, never `keptAt`), so custody runs from the ancient object to our copy. Its test graph and
report are in `evaluation/custody/`.

## Built on prior work

The custody pack and the legacy map reconcile this ontology with earlier ontology and
taxonomy work across the Logos repos (the scripture predicate registry, T450 edge
proposals, governance node types and heresy classification, the logos-doctrine-genealogy
verbs, the evidence-provenance spine, the translation-trust fields, the boundary
literature PROVENANCE files, and the trust, photo and church-fathers archives). Each
artifact has an id (`PW01` to `PW34`) in `PRIOR_WORK_RECONCILIATION.yaml`, with its
disposition (adopted, partly adopted, mapped, out of scope, superseded or owner
decision). Nothing is adopted silently: a term the pack did not adopt is mapped, or
mapped to `none` with a stated reason. Six owner decisions (OD-1 to OD-6) are recorded as decided in the reconciliation file; the first three, as first stated (historical wording), are each reversible in one place: OD-1 (a position's standing is a
dated claim, the `doctrinal_standing` qualifier on `receives` and `rejects`, never a node
label), OD-2 (`condemns` is kept, tied to a Council or Decree, never exported as a
genealogy edge) and OD-3 (the broad evangelical default profile is retired).

## Legacy map format

`legacy_term_map.yaml` (schema `logos_legacy_term_map.v1`, additive) lists `sources`
(each with `id`, `path` and `artifact: PWnn`, which must exist in the reconciliation
record), `terms` and optional `vocabularies`. A term entry has:

| Key | Meaning |
| --- | --- |
| `legacy`, `source` | the legacy spelling and its source id |
| `kind` | kind of the canonical target: `predicate`, `node_class`, `qualifier`, `qualifier_value` (needs `qualifier`), `facet_axis`, `facet_value` (needs `axis`), `node_property` |
| `canonical`, `match` | the target and `exact`, `close`, `split` or `none`; `close` and `split` need a `note` |
| `match: none` | `canonical` is null; `disposition` is one of `out_of_scope`, `stays_in_source_repo`, `core_gap_deferred`, `claimant_edge_only`, `verdict_name`, `derived_view`, `owner_decision`, `superseded`; a `note` says why |
| `targets` | on a split: every target (a name in the same kind, or `{kind, id}`); `canonical` is the first |
| `direction: inverse` | predicates only: the legacy verb reads the other way round |
| `do_not_export`, `decision_ref` | never exported as an edge verb; the owner decision it depends on (`OD-n`) |
| `legacy_kind` | free label: `field`, `verb`, `node_type`, `enum_value`, `record_type`, `tag` |

An entry is unique by (`legacy`, `source`, `qualifier`, `axis`). A `vocabularies` entry
(`id`, `source`, `field`, `values`) requires a term entry for every listed value, so a
whole source vocabulary is covered. `python scripts/validate_ontology_core.py
--crosswalk <qualifier-or-axis>` prints a canonical value set against the legacy values
of each source (for example `rights_class` or `assertion_mode`); the tables are generated,
not hand-kept.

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
