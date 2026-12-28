# Task Handoff

## Task

- task_id: T990
- title: Ontology registry, word-class naming rules, scholar scheme adapters and validator (taxonomy plan Phase 1)
- phase: phase_0
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: implement
- stage: final
- updated_at: 2026-12-09T21:20:00+00:00
- handoff_id: 4b02e7da05be93f1

## Files read

- AI_FRONT_DOOR.md, CLAUDE.md, docs/decisions/OWNER_DECISIONS_2026-12-09.md
- config/governance/predicate_registry.yaml
- .ai/control/bible_edge_taxonomy_research_program.yaml (T450), .ai/control/t494_theological_edge_taxonomy_research.yaml
- schemas: graph_edge_record, relationship_object, classification_assignment, semantic_domain, lexeme, word_token, source_language_token
- logos-governance-architecture: bible-classification-taxonomy, biblical-connection-vocabulary, scripture-taxonomy-and-ontology, ontology-discipline, controlled-schemes-and-vocabularies-policy, doctrine-genealogy-vocabulary, tag-registry, node-types, academic-extension-contract, incoming relationship-vocabulary seed
- logos-doctrine-genealogy: genealogy_edge.v1.schema.json
- LawFirm-os-semantic-substrate: world-class-ontology-criteria.md, legal-taxonomy-km-review-2026-12-01 README and DECISIONS
- Theographic Bible Metadata README (licence CC BY-SA 4.0)

## Files changed

- config/ontology/ontology_core.yaml (new): 31 node classes in 6 layers, 31 predicates (11 registered mirroring predicate_registry.yaml, 20 proposed), 13 facet axes, qualifier lists, 24 disciplines, naming rules, banned verbs
- config/ontology/legacy_term_map.yaml (new): old spellings across the Logos repos to canonical terms
- config/ontology/competency_questions.yaml (new): 16 questions across disciplines, incl. keep_apart cases
- config/ontology/scheme_adapters/_TEMPLATE.adapter.yaml, theographic.adapter.yaml (new; data-free)
- config/ontology/README.md, docs/architecture/ADR-0012-ontology-core-and-naming.md (new)
- scripts/validate_ontology_core.py (new), wired into scripts/validate_all.py
- tests/test_ontology_core.py (new, 25 tests)
- ROADMAP_STATE.yaml, .ai/control/PROJECT_STATUS.md, .ai/control/roadmap_events.jsonl, .ai/tasks/T990.task.yaml

## Decisions made

- Owner chose "Start Phase 1 with the defaults" (2026-12-09): ontology lives in scripture-graph; predicates lowerCamelCase; Theographic bridged by ID, not imported.
- File names avoid the word "registry" because validate_all treats any path naming registry as promotion-sensitive (strict profile).
- Registered names that break the rules (editorial_cross_reference, thematicallyRelatedTo) are grandfathered with proposed renames; renaming needs an owner-gated predicate-registry change.
- Theographic field-level names were not checked (GitHub docs/ page blocked to the fetcher); its adapter maps at table level and marks field mappings needs_review.

## Validation run

- command: python scripts/validate_ontology_core.py
- result: pass (31 node classes, 31 predicates, 13 facet axes, 2 adapters)
- command: python -m pytest -q tests/test_ontology_core.py
- result: 25 passed
- command: python pipelines/ingest/usfm_importer.py --canonical-66-filter, then python scripts/validate_all.py --ci-from <origin/main sha> (as CI runs it, on a full clone)
- result: pass ("Research CI checks passed")
- command: VALIDATION_BASE=<origin/main sha> python scripts/run_profiled_pytest.py (as CI runs it)
- result: 1745 passed, 270 skipped; the only 4 failures were T475 checks that need full Git history, and they pass after unshallowing the clone
- command: GitHub Actions validate on PR 232
- result: success
- failures: none. An earlier plain pytest run on a shallow clone without generated data showed 268 failures; those came from that environment (shallow history, missing canonical data, archived M7 scratch inputs that CI's profiled runner deselects), not from main or this PR.

## Evaluation round (2026-12-10)

- Owner asked for the taxonomy's goals, real-life uses and a test using subagents.
- Four agents: use cases (71 queries), ontology review, test graph (480 nodes, 43 of 48 questions passed, none wrong), search test (44 judged queries; curated names and themes lift P@5 from .34 to .51; derived Strong's expansion hurts).
- Two rounds of fixes applied to ontology_core.yaml (now 51 classes, 66 predicates); 6 new competency questions; validator rules for decision cards, deprecations, entity facets; 30 tests.
- Report and reusable query sets in config/ontology/evaluation/. Agent scripts stayed in scratch (/home/user/taxo_eval, not committed).

## Custody pack round (2026-12-14)

- Owner asked for an ontology covering faithful transmission, translation and exegesis, the history of doctrine, councils and schisms, all writings and photos, crosswalks to major Bible projects, and (later the same day) a required citation and custody record for every source.
- Owner directed the process: Fable designs, plans and checks; lower-tier agents do the work. Fable wrote the spec and checked twice; Sonnet workers implemented.
- Added: config/ontology/packs/custody.pack.yaml (23 classes, 51 predicates, 33 questions, SourceCopy and required provenance); pack loading and rules in scripts/validate_ontology_core.py; 28 crosswalk adapters with citation and verification blocks; 12 doctrine-genealogy legacy entries; scripts/validate_source_provenance.py with config/sources/source_provenance_supplement.yaml and stricter schemas/source_manifest.schema.json; the custody test graph in config/ontology/evaluation/custody/ (616 nodes, 943 edges, 63 queries, balance checks B1-B8); ADR-0013.
- Fable check 1 found two reversed attributions (Hefele/Diekamp on the 553 anathemas; the Erasmus "promise" story) and about 20 smaller defects; all fixed. Check 2 passed and confirmed all 15 evidence_checked edges against the held archives (1 John 5:7-8 in Tisch8, SBLGNT, Boyd TR, Clementine, KJV 1769; Ps 22:17 UXLC, Ps 21:17 Brenton and Clementine).
- Validation: validate_ontology_core OK; validate_source_provenance OK (31 manifests, 0 errors, 17 warnings); 215 tests in the three ontology test files pass; CI-style validate_all --ci-from passes; CI-style profiled pytest 1951 passed, 270 skipped, with 1 failure from a test racing the last fix, which passes on rerun.
- Risks: graph facts are recalled, not verified (175 of 184 source nodes are recalled_unverified); query tests are retrieval checks, not accuracy checks. No adapter is verified upstream (network blocked those hosts).
- Owner-gated: academic_historical tradition scope; core Work wording.

## Prior-work reconciliation and baseline guard (2026-12-14)

- Owner asked that the ontology build on earlier taxonomy and ontology plans, and that it never accept non-creedal (e.g. Latter-day Saint) or liberal theology as baseline or unattributed.
- Inventory of 34 prior artifacts; config/ontology/PRIOR_WORK_RECONCILIATION.yaml gives each a disposition, checked by scripts/validate_prior_work_reconciliation.py. The legacy map now has 42 sources and 805 entries (exact, close, split or none with a stated disposition). Custody fields from the trustworthiness, photo and church-fathers archives and boundary PROVENANCE.yaml all have homes (hostedBy, copyOf, rights_class, files, license_layers).
- Baseline guard: `baseline:` block in the custody pack (66-book Scripture, the 381 creed without the Filioque, closed list of three divine persons, owner-listed creedal bodies, no defaults, profiles or weightings), B-rules in validate_ontology_core.py, graph checks 23-34, and tests/test_baseline_guard.py (LDS and critical-scholarly views recorded with attribution pass; marked baseline, unattributed, self-certified or scope-borrowed fail).
- Pending owner decisions OD-1 to OD-6 (orthodoxy status, condemns, evangelical default profile, academic_historical tag, meaning of Nicene core, list of creedal bodies), recommended options implemented and marked pending.
- Validation: the five ontology test files 487 passed; validate_all --ci-from passes; profiled pytest 2211 passed, 270 skipped, 5 failures from tests racing an in-flight edit, all passing on rerun.

## Codex review response (2026-12-15)

- Owner asked to review every finding of the Codex second review of 4076b522 (four files), reproduce the adversarial tests, evaluate the proposed architecture, explain disagreements, and fix baseline and evidence-integrity defects before any specialist pack. A Fable subagent reviewed the same findings independently.
- The packet's replay matched its captured output byte for byte; H1-H6 reproduced. Fable agreed and found further holes (ungated heterodox standing, wrong creed-reception evidence, unclaimed facts as supported, attribution_basis escape, Bible verse as checked evidence for a doctrine).
- Three fix rounds (1b56a26e, 566693ea, round 3), each re-attacked by Fable; Fable's attack scripts were replayed as acceptance. New: answer_policy.py (one answer policy for all queries), evidence_binding.py (checked_quotes and assertion_sha256 re-read from held archives), validator checks 0 and 35-42, tests/test_codex_regressions.py.
- Full write-up with per-finding status, disagreements and open items: config/ontology/evaluation/custody/CODEX_REVIEW_RESPONSE.md.
- OD-1 to OD-6 unchanged; owner_confirmed_bodies empty; five bodies pending. Frozen files untouched.
- Open for the owner at the OD-6 source check: Lutheran, Reformed and Catholic receive the Western text with the Filioque; decide whether that passes the creedal test for the no-Filioque 381 node.

## Known risks

- Proposed terms could be mistaken for usable predicates; the core file and ADR state they need an owner-gated task first, and predicate_registry.yaml is unchanged.
- Governance and doctrine-genealogy vocabularies are mapped, not migrated; they can drift until they adopt the core.

## Open questions

- Owner: which phase next (3 qualifier unification, 4 word-class mapping, 5 world-layer and Theographic pilot)?
- Owner: Theographic source intake through logos-boundary-literature, and pinning a commit.

## Next agent instruction

Read config/ontology/README.md, ADR-0012 and ADR-0013 first. Put domain terms in a pack, not the core. Read config/ontology/evaluation/custody/CODEX_REVIEW_RESPONSE.md before extending the custody graph; route every new query through answer_policy.py. Before trusting the custody graph, verify its needs_review edges against held sources. Add any new node class, predicate, facet axis or qualifier to ontology_core.yaml before using it anywhere, and run python scripts/validate_ontology_core.py. Do not register proposed predicates without an owner-gated task.

## Integration follow-up · Codex · 2026-12-23

Preserve current project status, phase-zero tasks and event histories alongside the T990 proposal. GitHub Actions will validate this revision. Check the run for its exact commit before merging. The owner retains the merge decision.

### PR 232 review corrections · 2026-12-23

The earlier graph treated common topics as disagreements. The accounts of 318 bishops
and more than 250 are compatible. Both remain attributed. An explicit opposition
or incompatible assertion is required for a dispute. Candidate edges cannot supply
that opposition.

Derived answers now name the edges used to compute their status in policy.basis_edges.
An answer with no classified evidence abstains. The manuscript and custody paths
are recorded but unverified. The input graph and its source claims are unchanged.
The English bounds check uses the checksum-pinned WEB Classic archive if the generated
index is missing. An unavailable index blocks English coordinate validation.

All 70 query statuses were compared before and after this correction on the same
graph. The 16 status changes are recorded in expected.yaml. The comparison also
checked reversed edge order. Repository validation runs separately in GitHub Actions.
