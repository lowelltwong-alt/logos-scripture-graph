# Task Handoff

## Task

- task_id: T961
- title: Fetch the remaining approved Group A texts into the source library
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude (claude-opus-5-5)
- mode: build
- stage: final
- updated_at: 2026-12-14T15:40:00+00:00

## Files changed

- data/raw/library/grc-westcott-hort1881/, grc-nestle1904/, grc-cntr-bhp/ (manifest + git archive of the upstream commit)
- data/raw/library/README.md, data/candidate/source_catalog/bible_source_library_catalog.yaml
- docs/decisions/T960_SOURCE_LIBRARY_OWNER_DECISIONS.md (follow-up section), .ai/control/PROJECT_STATUS.md, .ai/control/DATA_MAP.md

## Decisions made

- Owner approved fetching the four missing texts on 2026-12-14.
- STEPBible TAHOT/TAGNT kept on the owner's laptop (C:\LogosExternal\bible-sources-open-private\) instead of this public repo,
  because STEPBible asks that copies not be reposted and that mirrors stay current. The CC BY-NC TTESV file was not taken.
- Nestle 1904 licence recorded as CC BY-SA 4.0 (its XML markup); component licences are listed in the manifest.

## Validation run

- command: python scripts/validate_source_library.py ; python scripts/validate_task_scope.py --task-id T961 ; python scripts/generate_data_map.py --check
- result: pass

## Next agent instruction

Nothing pending for the library. Promoting any library text into a pipeline needs a new task and a raw-source check.
