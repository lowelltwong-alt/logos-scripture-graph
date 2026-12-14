# Brief: fix a disputes record from the fresh checker's findings (owner rule 2026-12-14, step 4)

A fresh Sonnet checker (claude-sonnet-5-5, wrote nothing on these books) graded every entry of
`sp_durable/<Book>/disputes.json` against the saved records. Its result is
`sp_durable/<Book>/decision_trail/disputes_check.v1.json` (`entries[].grade/problems/fix`, `missing_entries`).
Do not edit that file.

You fix `sp_durable/<Book>/disputes.json` only. Do not edit rows, review, confirm, tools or anything else. Do not commit or push.

1. Read `sp_durable/campaign/disputes_tools/DISPUTES_WRITER_BRIEF.md` (field rules, allowed sources, check command).
2. For every entry graded `thin` or `false`, and every `minor` wording problem listed, apply the fix after verifying it
   yourself against the saved record it cites (rows.reviewed.jsonl, rows.jsonl, review.json, confirm.json, NOTES.md,
   book_strategy, worker prompts in `sp_durable/campaign/disputes_tools/worker_prompts_part*.py`). If the checker's fix
   is itself not supported by a record, do not apply it: write the supported version, or UNAVAILABLE.
   Remove any clause that no record supports. Never make up a reason afterward.
3. For every item in `missing_entries`, add an entry following the writer brief (full final span, listed_because,
   positions, escalation, ruling, outcome, story, story_by, story_date, still_open, would_change_it). If it is a
   different reason on a span that already has an entry and the decision is the same, extend that entry instead.
4. Keep every drafted entry's `spans` and `listed_because` (short-form spans such as "3.1-3.8" stay as they are).
   For edited or added entries set `story_by` to "claude-opus-5-5 (disputes record fixer)" where you rewrote the story.
5. Add a top-level `"checker_fixes"` list: one item per change, {"spans", "checker_grade", "change": one line,
   "source": record and field you verified against}, and `"checker_result_file": "decision_trail/disputes_check.v1.json"`.
6. Run the check command from the writer brief (no --close). Every G8 line must be MET (Habakkuk's G6 UNMET is expected;
   ignore it only). Validate JSON.

Report: entries fixed (span and one line each), entries added, any checker fix you declined and why, final entry count, G8 result.
