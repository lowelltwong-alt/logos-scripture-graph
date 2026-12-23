# Task Handoff

## Task

- task_id: T960
- title: Save owner-approved open Bible translations, editions and manuscript transcriptions (source library, Group A)
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude (claude-opus-5-5)
- mode: build
- stage: final
- updated_at: 2026-12-09T20:00:00+00:00

## Files read

- CLAUDE.md, AI_FRONT_DOOR.md, docs/decisions/OWNER_DECISIONS_2026-12-09.md
- data/raw/README.md, data/raw/bible/eng-web/source_manifest.yaml, data/raw/original_language/*/*/source_manifest.yaml
- data/candidate/source_catalog/primary_bible_witnesses/* (T481 rights review, Sinaiticus packet, storage ledger)
- scripts/scan_raw_sources.py, scripts/validate_raw_coverage.py, scripts/validate_original_language_raw_sources.py
- logos-boundary-literature LICENSE_POLICY.md and T006 source-intake handoff

## Files changed

- data/raw/library/ (22 sources: source_manifest.yaml + raw/<archive>), data/raw/library/README.md, data/raw/README.md
- data/candidate/source_catalog/bible_source_library_catalog.yaml (Groups A, B, C; no text)
- docs/decisions/T960_SOURCE_LIBRARY_OWNER_DECISIONS.md
- scripts/validate_source_library.py, tests/test_validate_source_library.py, scripts/validate_all.py (new gate)
- scripts/scan_raw_sources.py (skip data/raw/library/)
- .ai/control/PROJECT_STATUS.md, .ai/control/roadmap_events.jsonl, task and handoff files

## Decisions made

- Owner (Ama) decisions on 2026-12-09, recorded in docs/decisions/T960_SOURCE_LIBRARY_OWNER_DECISIONS.md:
  Group A saved in Git; Group B (non-commercial) only in C:\LogosExternal; ESV verse kept with Crossway notice (governance repo).
- IGNTP Pauline archives mix CC BY and CC BY-NC-SA files: stored as licence-filtered subsets (file bytes unchanged,
  fixed zip timestamps); manifests record the upstream sha256 and every excluded file. John and Philemon stored verbatim (all CC BY).
- Library is not pipeline input. The raw-source scanner skips it, so the pinned marker-coverage registry and the
  chunking family knowledge hashes are untouched. Promotion needs a new task (move out of library/, re-scan, classify 23 new markers).

## Validation run

- command: python scripts/validate_all.py ; python -m pytest -q
- result: all T960 gates pass (validate_source_library, task scope, raw coverage, inventory --check, chunking family).
- failures: validate_t464_multi_model_decision_docket.py and validate_whole_bible_candidate_workflow.py fail identically on unchanged origin/main (M8/M7 completeness prerequisites), not caused by T960.

## Known risks

- Licence facts checked on 2026-12-09; not legal advice. KJV carries a UK Crown patent caveat; LSV is share-alike.
- eBible.org rebuilds archives often; re-downloading will give a different sha256. The stored archive is the evidence.

## Open questions

- Approved but not fetched (GitHub archive downloads outside the session repo scope are blocked): Westcott-Hort, Nestle 1904,
  CNTR BHP, STEPBible TAHOT/TAGNT; Swete LXX needs OCR cleanup; Codex Bezae licence to confirm.
- Group B private-folder copies are done on the owner's laptop, outside this repository.

## Next agent instruction

To fetch the remaining Group A items, download them on the owner's laptop (or with GitHub access to those repos), add one
data/raw/library/<id>/ directory per source with the same manifest shape, and run python scripts/validate_source_library.py.
Do not move any library text into a pipeline without a new task and a raw-source check.

---

## Handoff refresh: final

- agent_name: claude
- mode: 
- updated_at: 2026-12-09T19:32:56+00:00
- handoff_id: b235b1e1dd0c898f
