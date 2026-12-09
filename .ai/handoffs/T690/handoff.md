# Task Handoff

## Task

- task_id: T690
- title: M8 batch audit 1 - five lean books, the 41 earlier open ends, lane drift check
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- model: claude-opus-5-5 (judge; writer of all audited rows was claude-fable-5-2)
- mode: build
- stage: end
- updated_at: 2026-12-09T19:45:00+00:00
- handoff_id: e35cc6cef71fb29a

## Files read

- AI_FRONT_DOOR.md, .ai/control/MASTER_CONTEXT.md (read only), .ai/control/PROJECT_STATUS.md
- docs/decisions/OWNER_DECISIONS_2026-12-09.md
- .ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md
- M8_fable/checks/lean_quality_check.py, lean_close_book.py, lean_quality_baseline_2026-12-09.json
- M8_fable/book_chunks/*/chunks.jsonl (all 34 books)
- M8_fable/sp_durable/{Rom,2Cor,Gal,Hos,Joel}/NOTES.md, review.json; sp_durable/Hos/Hos_work.txt
- data/raw/bible/eng-web/usfm/eng-web_usfm.zip (read only, through lean_quality_check.web_verses)

## Files changed

- M8_fable/book_chunks/{Num,Deut,Josh,Judg,Ezra,Neh,Esth,Job,Ps,Prov,Eccl,Jer,Ezek}/chunks.jsonl:
  31 rows flagged `continuation: true` + `continuation_note`; 7 boundary moves (14 rows);
  4 merges (Josh-103, Prov-004, Prov-432, Prov-484 retired into the row before them);
  `audit_revisions` added to every changed row; chunk_index_in_book renumbered in Josh and Prov;
  final_sha256 recomputed on changed rows only (Neh, Esth, Job carry that key).
- M8_fable/book_chunks/Rom/chunks.jsonl: review_status `draft` -> lane A's lean wording (asked for by Rom NOTES.md).
- M8_fable/sp_durable/campaign/batch_audit_2026-12-09/: AUDIT_REPORT.md, open_end_rulings.json,
  apply_open_end_rulings.py, sample_rows.json, lane_stats.json
- .ai/tasks/T690.task.yaml, ROADMAP_STATE.yaml, .ai/control/roadmap_events.jsonl, .ai/control/PROJECT_STATUS.md

## Decisions made

- All 41 baseline open ends ruled: 30 flagged, 7 moved, 4 merged (reasons per row in open_end_rulings.json).
  One extra keyword-only pass (Job 29:6, M8-Job-113) flagged.
- Hosea 8:1-6/8:7-10/8:11-14 and 12:7-10/12:11-14 kept (medium_low stays).
- Lean sample: 37 of 189 rows (all 17 medium_low/low + 20 random, seed 20261209); 0 boundary defects,
  so no lean book returns to steps 4-6.
- Task ID T690 chosen clear of T680 (next free) and of the T7xx/T8xx lane ranges.

## Validation run

- command: python .ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_quality_check.py
- result: 34 books, coverage OK, chunks=4866, unflagged_open_ends=0
- command: python scripts/validate_whole_bible_chunk_map.py --model-id M8_fable --book <B> --python-only (13 changed books)
- result: OK for each
- command: python scripts/validate_all.py
- failures: validate_t464_multi_model_decision_docket.py and validate_whole_bible_candidate_workflow.py
  fail identically on unchanged main (M5_gemini_thinking 66-book agreement; stale M7_sol digest). Not caused here.
- command: python -m pytest -q (see PR)

## Known risks

- Receipts written at earlier book closes record chunks_sha256 of the old bytes for the 13 changed
  books and Romans. They are historical receipts; this handoff and AUDIT_REPORT.md explain the change.
- whole_bible_chunk_map.jsonl (4681 rows) was already stale before this task and was not rebuilt.
- The judge and the lean per-book reviewer were the same model (claude-opus-5-5).

## Open questions

- Whether to tighten lean_quality_check.py (field-only continuation, next-row dependent-clause warning)
  between books; recommended in AUDIT_REPORT.md section 5.

## Next agent instruction

Next batch audit after five more closed books (Amos and the first Opus-written books included):
use a judge that is neither the writer nor the per-book reviewer, and check the watch list in
AUDIT_REPORT.md section 4 first, starting with Ephesians 1:3-14, 2:1-7 and 3:1/3:14.
