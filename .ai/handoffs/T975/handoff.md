# Task Handoff

## Task

- task_id: T975
- title: M8 desktop lane - chunk Luke under the lean process with two full readers
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude (writer claude-opus-5-5; blind full readers claude-sonnet-5-5 and claude-fable-5-2; judge claude-fable-5-2; confirm, record and find-test readers claude-sonnet-5-5)
- mode: build
- stage: final
- updated_at: 2026-12-30T13:07:17+00:00
- handoff_id: 607aeb5f2f7e45e2

## Files read

- `.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`, `data/raw/bible/eng-web/usfm/eng-web_usfm.zip` (read-only)

## Files changed

- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Luke.md`, `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Luke/` (875 files, listed with digests in `CARRY_LIST.v1.json`)
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Luke/chunks.jsonl` (149 passages), `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/Luke_lean_close.json`, `marathon_progress.yaml`, `model_manifest.yaml`
- `.ai/tasks/T975.task.yaml`, `.ai/handoffs/T975/handoff.md`, `ROADMAP_STATE.yaml`, `.ai/control/roadmap_events.jsonl`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/handoff_ledger.jsonl`

## Decisions made

- 149 passages over all 1,150 WEB verses (17:36 is an empty number there): 34 high confidence, 87 medium, 28 medium-low and none low.
- Claude Opus 5.5 wrote the book in 11 parts. Claude Sonnet 5.5 and Claude Fable 5.2 each read all of it without seeing each other's work, and divided the text before they saw any of our rows.
- The Sonnet reader then kept every boundary; the Fable reader asked for one new one, at 21:34. A separate Fable run, approved by Lowell, ruled for boundaries at 21:20 and 21:34. That made 148 passages 149.
- The new passage 21:34-36 is M8-Luke-149 and stands between 123 and 124, so that no other number changed.
- Passages with words that SBLGNT brackets, marks as doubtful or omits are graded on the evidence for their breaks, with a note, as Lowell decided on 2026-12-21.
- Every hard decision is in `sp_durable/Luke/disputes.json`, and in plain English in `sp_durable/Luke/DISPUTES_Luke.md`.
- The grammatical parsing quoted from MorphGNT carries its CC BY-SA credit in `sp_durable/Luke/NOTES.md`, as Lowell decided on 2026-12-21.
- 140 of the files hold the local Windows account name in folder paths. Lowell agreed to that on 2026-12-22.
- 45 files have Windows line endings in the working copy and are published with plain ones. `CARRY_LIST.v1.json` gives both digests.

## Validation run

- command: `lean_close_book.py --book Luke --lane desktop --close`, in a plain copy of `main` at 7efc60b9cd3b
- result: 22/22 gates
- the closer met 22 of 22 gates in a plain copy of `main` plus these files
- after the first fix round, three fresh readers read 94 passages whole and passed them. After the second and last, two fresh readers checked 89 passages against SBLGNT's signs and passed 88. One sentence, in M8-Luke-018, was false
- that sentence, and a false one in M8-Luke-072 that a reader of the record found, were corrected, and a fresh reader read and passed each passage. Neither boundary moved
- six fresh Sonnet readers read the decision record. All six gave the write-up the verdict "fail". Five of them called 110 of 117 reasons real, 6 thin and 1 false; the false one is the sentence in M8-Luke-072. After the corrections the sixth graded all 32 it was given real. Of their 148 findings, 140 were followed, some in part, and 8 were not, each with its reason in `decision_trail/trail_reader_test.v1.json`
- five newcomers in turn were given only the index and asked for the hardest decision. The first four needed 12, 8, 7 and 4 lookups, more than the three allowed; the tool, the brief and the index changed in between. The fifth needed three, on the index the book closes with. All five are on file
- the decision-trail check, a script that is not on `main` yet, reports no gap
- Luke's checking scripts were run in a copy of `main` plus these files: `luke_lib.py`, `_test_tools_luke.py`, `_test_marks_tools_luke.py` (3,481 checks), `citation_sweep.py`, `check_marks.py`, `check_web_quotes.py` (725 quotations) and `run_validator_suite.py` pass
- `check_register.py` and `check_universals.py` list sentences for a person to look at (3 and 517) and end with an error code when the list is not empty. Four further scripts don't run from the repository alone; `NOTES.md` names them and says why
- failures: none

## Known risks

- 20 boundaries were drawn by neither full reader at first, and 8 that one or both drew are not ours. The readers accepted ours after reading our reasons, which may have swayed them. All 28 are open questions for the final review.
- Some agreement is not independent: 11 of the 147 breaks had been shown to the Sonnet reader and 13 to the Fable reader before they marked the text. SBLGNT also prints a capital letter where 145 of our 149 passages begin, and every reader saw it. None of these readers divided Luke from bare text.
- The judge is the same model as the reader who asked for the boundary at 21:34, and its instructions named both places. That is one voice twice.
- Every writer, reader and judge is a Claude model.
- The word files built from the lexicons and the reading packets are not carried here; `CARRY_LIST.v1.json` names them and says why.

## Open questions

- The questions for the final review are in `sp_durable/Luke/fable_end_review/routed_items.v1.jsonl` (141) and `open_questions.v1.md` (1, on how the rows word the credit for the English text). They do not block this merge.

## Next agent instruction

Merge this pull request. Matthew and Acts follow in the desktop lane; make a new copy of `main` for each close.
