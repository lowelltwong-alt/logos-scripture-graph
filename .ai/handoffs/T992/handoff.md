# Task Handoff

## Task

- task_id: T992
- title: M8: reword notes that call verses a later addition or displaced, and make the automatic check stricter
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2027-01-02T05:27:32Z
- handoff_id: 4c630625af7ca911

## Files read

- The reworded files, the public wording record, the rules page and the repository's check list.

## Files changed

- `.ai/control/PROJECT_STATUS.md`
- `.ai/control/handoff_ledger.jsonl`
- `.ai/control/roadmap_events.jsonl`
- `.ai/handoffs/T992/handoff.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/1Sam/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/1Tim/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/2Sam/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Hos/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Job/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Joel/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Josh/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Ps/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Job.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Joel.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Josh.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/checks/scripture_wording_places.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/WORDING_NOTE.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/scripture_wording_T992_2027-01-02.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/scripture_wording_T992_2027-01-02_LIST.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/reviews/WORDING_NOTE.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/WORDING_NOTE.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/whole_bible_chunk_map.jsonl`
- `.ai/tasks/T992.task.yaml`
- `ROADMAP_STATE.yaml`
- `docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md`
- `scripts/validate_scripture_wording.py`
- `tests/test_validate_scripture_wording.py`

## Decisions made

- Notes on 9 passages in 8 books and 3 planning notes are reworded. They had called verses a later addition, displaced, or reconstructed.
- One sentence in an earlier wording of Hosea 6:7-7:2, kept inside M8-Hos-043, is replaced and a note beside it says so.
- Eight old working records stay as they were, with a correction note in their folders.
- The automatic wording check gets eight more rules. No exception is added. Two exceptions in the Joshua planning note are removed, because their sentences are reworded. Nothing is loosened. The public record still gave the number of listed exceptions as 88. It had been 82 since the January 2 change to hard passages, and is now 80; the number is corrected.
- The public record gets entries SW-011 to SW-014, as major issues, in `docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md`.
- No verse, division, confidence label or passage count changes. Two stored check codes (M8-Job-108 and M8-Job-128) are renewed because their passages' notes changed.

## Validation run

- The stricter check, on a full copy of `main` at 1f7505354a41 with this change: 251 files and 610,464 values read, no doubtful wording found outside the 162 listed places. Its own 98 tests pass, including planted wording that it has to catch.
- The repository's own checks (`scripts/validate_all.py`) on the same copy: 135 before and 135 after. 131 pass in both. The same four fail in both, in a copy without git and without some record folders.
- The campaign's checks for the eight changed books (57 checks): 15 pass in both and the same 42 fail in both, for older reasons that this change does not touch.
- The whole test suite: 236 test files. 190 pass in both and the same 46 fail in both, in a copy without git and without generated data. No test fails that passed before.
- The repeated-wording count (runs of seven words shared by ten or more decisions, all fields, 66 books): none is new.
- A second AI model that did not write them read the 13 new wordings and the public texts. Its findings were fixed.
- After the three full runs, only the correction notes, the public record, the receipt list and this description changed. The wording check, its tests, the form check and the handoff check were then run again and pass.

## Known risks

- The check finds words, not meaning. Doubt expressed in other words can pass it.
- The new wordings were written and read by AI models. No person has read them.
- The place of Joshua 8:30-35 in Greek and Dead Sea Scroll copies was not compared; the public record says so.

## Open questions

- None for this task.

## Next agent instruction

Merge this pull request once its checks pass.
