# Task Handoff

## Task

- task_id: T972
- title: Master download list
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: complete
- updated_at: 2026-12-15T02:50:00+00:00

## Files read

- Project files: manuscript-photo-archive/catalog.json (80), nas-archive-plan/logos_nas_archive_manifest.json (221), trustworthiness-archive/trust_manifest.json (122), church-fathers/nas_manifest.tsv (34)
- data/candidate/source_catalog/bible_source_library_catalog.yaml (T960)
- logos-boundary-literature docs/review-packets/T981_patristic_catalog/candidates*.yaml
- "Open Bible data projects to connect" doc; download-thread status reports of 2026-12-10 to 2026-12-15

## Files changed

- .ai/control/DATA_MAP.md (five new rows)
- data/candidate/source_catalog/master_download_list/{README.md, master_download_list.csv, image_text_pairs.csv, GROK_PROMPT.md, CODEX_PROMPT.md}
- .ai/tasks/T972.task.yaml, .ai/control/PROJECT_STATUS.md, this handoff

## Decisions made

- Owner chose (2026-12-15 decision card) to keep the master copy in this public repo. NAS network address, laptop paths and personal details are left out.
- Duplicates merged on identical specific source URLs; gap and T981 work-level rows are kept even when they share a volume URL.
- Status taken from the download threads' last reports; "Downloaded? (verify)" where the per-item log was not readable.

## Validation run

- python scripts/validate_all.py; python -m pytest -q (see PR)

## Risks introduced

- Statuses go stale as downloads proceed; licence classes are AI drafts (only the owner decides rights).
- Some gap URLs are holder landing pages rather than item pages; Grok/Codex should refine them.

## Unresolved questions

- The 35-author theologians download list of 2026-12-10 is not in any repo; some gap theologians may already be on the NAS.

## Exact next action for the next agent

Run CODEX_PROMPT.md against the list: verify URLs and licences, add gaps with `new.` IDs, and refresh statuses from the NAS `_manifest` logs.
