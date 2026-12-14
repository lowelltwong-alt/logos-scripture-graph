# Task Handoff

## Task

- task_id: T971
- title: M8 - lean closer refuses a dropped review change or a missing disputes record
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2026-12-14T16:50:47+00:00
- handoff_id: 3b44ee64246cf9b9

## Files read

- `.ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_close_book.py`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`
- `.ai/handoffs/T970/handoff.md` (Known risks: CRLF writes on Windows)
- The review, reviewed rows and final rows of 22 closed lean books on `main`, plus Obadiah's

## Files changed

- `.ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_close_book.py`: new check under G5 for requested changes; new gate G8 and `--draft-disputes` for the disputes record; `--lane desktop`; LF line endings in the files it writes.
- `.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`: steps 5 and 6 describe both checks and the new lane value. The disputes record leaves the once-per-batch list.
- `tests/test_m8_lean_close_owed_changes.py`: regression tests.
- `tests/test_m8_lean_process.py`: the older tests of this tool now save a complete disputes record before each close, so every refusal still comes from the gate under test. The wrong-lane test also names the one gate that must refuse. Rows are written with LF, because one test failed on Windows.
- `.ai/tasks/T971.task.yaml`, `.ai/handoffs/T971/handoff.md`, `.ai/control/handoff_ledger.jsonl`.

## Decisions made

- The owner approved the requested-change fix in the M8 orchestrator session on 2026-12-14, and ordered the same day, in the M8 Revelation session, that the missing disputes record must not happen again.
- OW-17 (2026-09-15) had ordered that record for every book. This restores it as a check, not a promise.
- A requested change may be declined only in a confirm record that passes, is bound to the final rows, gives a reason, and comes from a model other than the writer.
- An entry covers one dispute, unless a boundary moved and the old and new units belong together.
- Renumbering a row, or changing only its `decision_id`, does not count as making the change.

## Validation run

- command: `python -m pytest -q tests/test_m8_lean_close_owed_changes.py tests/test_m8_lean_process.py` (in a temporary folder holding both test files, both lean tools, the Ruth chunks and the WEB zip)
- result: 36 passed. Twenty-two deliberately broken copies of the closer were each caught.
- command: a one-off script ran the old and new closers on 23 finished lean books, with the coverage check stubbed
- result: both gave the same verdict on all 23 real closes (run before the disputes gate was added; that gate alone refuses them now, because they have no record). When the unfixed rows were handed in as final, the old closer raised no G5 objection on any of the 20 books whose review asked for changes, and the new one refused all 20.
- command: a second script ran the disputes gate on the same 23 books
- result: 155 of their 432 rows need an entry, 2 to 14 a book. A blank draft was refused for all 23, a completed one accepted for all 23, and dropping any single entry was refused 155 times out of 155.
- failures: the first version of this pull request failed five tests in `tests/test_m8_lean_process.py` on CI (run 49337092135). Those tests were missed before it was opened. They add a lane after the tool is loaded, and the new version had fixed the lane list at load time. Reproduced locally, then fixed.

## Known risks

- The check shows that a row changed, not that it changed in the way the reviewer asked. The confirm reviewer still judges that.
- A lane that declines a requested change must now list it under `declined` in `confirm.json`, or the close is refused.
- Any lean book not yet closed, in any lane, now needs `disputes.json`. Already closed books are not affected; their missing records are on the after-chunking list.
- The gate refuses a blank, very short, copied or verse-less reason. It can't tell whether a reason is true. The owner asked on 2026-12-14 for reasons that are "real and easy to find. not thin check the box answers"; a fuller standard, with a fresh reader who grades them, is being drafted.
- The difficulty atlas, low-confidence register, escalation queue and method-proposal log name none of the 26 lean books either. They stay batched and unenforced in this pull request.

## Open questions

- none

## Next agent instruction

Before closing a lean book, run `lean_close_book.py --draft-disputes`, state every ruling in `disputes.json`, then run the closer without `--close` and read every UNMET line. For Heb, Matt, Mark, Luke and Acts use `--lane desktop` and leave out `--next-book`.
