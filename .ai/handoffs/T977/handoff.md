# Task Handoff

## Task

- task_id: T977
- title: M8 desktop lane - chunk Acts under the lean process with two full readers
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude (writer claude-opus-5-5; blind full readers claude-sonnet-5-5 and claude-fable-5-2; judge claude-fable-5-2; confirm readers and readers of the decision record claude-sonnet-5-5 and claude-sonnet-5-6; find-test readers claude-sonnet-5-6)
- mode: build
- stage: final
- updated_at: 2026-12-31T04:48:39+00:00
- handoff_id: a8f73ea4500a2362

## Files read

- `.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`, `data/raw/bible/eng-web/usfm/eng-web_usfm.zip` (read-only)

## Files changed

- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Acts.md`, `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/` (2327 files, listed with digests in `CARRY_LIST.v1.json`)
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Acts/chunks.jsonl` (154 passages), `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/Acts_lean_close.json`, `marathon_progress.yaml`, `model_manifest.yaml`
- `.ai/tasks/T977.task.yaml`, `.ai/handoffs/T977/handoff.md`, `ROADMAP_STATE.yaml`, `.ai/control/roadmap_events.jsonl`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/handoff_ledger.jsonl`

## Decisions made

- Acts is 154 passages over 1,004 WEB verses: 19 of high confidence, 82 medium, 53 medium-low, none low. Opus wrote it in 12 parts.
- Two readers, Sonnet and Fable, each divided the whole book before seeing our passages, and then read all 154. Each did it in three parts. Of our 153 breaks, Sonnet had drawn 105, Fable 99, both 90 and neither 39.
- Both readers wanted Stephen's speech to open at 7:1, not 7:2. That break was moved. The final review still has it as an open question, with 7:8/7:9 and 7:34/7:35.
- A separate Fable run judged one break, 21:39/21:40, which the Fable reader wanted removed. It stays, at medium-low confidence. The judge had not cut there in its own first division, and had marked the place unsure.
- No text we use prints 8:37 or 15:34, and no passage names them. SBLGNT doesn't print 28:29; RP and the WEB do, and the passage 28:23-29 ends there.
- 141 of the 154 passages have an entry in `disputes.json` and a place in `DISPUTES_Acts.md`: what was chosen, what was rejected, who said what, and what is still open. In 34 entries we say that we found no word, in the records given to the story writers, on what would change the decision. claude-opus-5-5 first wrote 137 of the entries, and claude-opus-5-6 later wrote the other four. Some reasons were corrected or added to after that.
- Word meanings are cited from Abbott-Smith, in 65 passages. No other dictionary was found in the passages. This pull request adds that credit to the shared credit file, together with the credits for Revelation.
- 610 of the files hold paths with the name of the local Windows account. The owner agreed to this on 2026-12-22.
- The record of the hard decisions and the checks around it used 81,000,909 tokens, counting stored context each time it was read again. That is not the whole book: it leaves out the setup, the writing of the passages, the two blind readings, the judge, the fixes, four of the five confirm readers and the last reader of the notes.

## Validation run

- command: `lean_close_book.py --book Acts --lane desktop --close`, in a plain copy of `main` at 584916267739
- result: 22/22 gates
- Confirming: 128 passages were changed after the two full readings. The close asks for a check of these and of their neighbours, 150 in all. Four fresh readers checked the 128, for the wording and not the breaks, and one statement of an unchanged neighbour, 5:27-32. A fifth checked 2 unchanged neighbours whole. No confirm reader tested the other 19 unchanged neighbours; they rest on the two full readers.
- **Find test: NOT MET.** A new reader must find one of the three hardest decisions, and its reason, in three lookups or fewer. Two readers tried. Both found the right passage and explained it, and both needed four lookups. The standard stays at three, and no third reader was sent. Both attempts and their receipts are kept. The closing script doesn't ask about this test, so its own receipt is silent about it; `close/receipt_sidecar.v1.json` records it. The two read earlier versions of the index and the record, which are not published, so their lookups can't be repeated exactly from these files. The final review looks at it again.
- The owner's permission covers this check and this book only. No exception was built into any script.
- The reasons: 26 readers gave 143 first grades, 122 real, 9 thin and 12 false. After corrections 20 of those 21 were graded again, by 16 of the same readers, and 19 are now real. **The record for 24:10-21 is still thin.** The reason for 2:42-47 was rewritten and nobody has graded it since. The readers saw several versions of the record, and none graded all of it on one version.
- All 27 readers who checked the reasons, one trial reader included, gave the write-up a fail. Its faults were then corrected or answered.
- The book's own suite is green. Four lists still ask for a person's look: `check_marks.py` (9 places), `check_register.py` (1), `check_universals.py` (186 of 262 claims) and `check_mark_claims_acts.py` (34 of 994 claims about paragraph marks). For the first, a record says that none of its places is new since the two readers read the rows. We found no record that a person read the other three item by item.
- failures: the find test, NOT MET: both readers needed four lookups and the standard is three. On the way: a script damaged four sentences; three were set right, and the one at 13:20 is on the list for the end review.

## Known risks

- 39 of our 153 breaks were drawn by neither blind reader in its own first division. Both had marked 17 of them as unsure, one had marked 15, and neither had marked 7.
- Both blind readers drew four breaks that we don't have: 9:31, 12:20, 13:1 and 24:24.
- Each blind reading was done in three sittings, and in all six sittings the context was compacted once along the way. The three Fable sittings each wrote verdicts after that before they had read their brief again.
- 22 statements that a reader called false still stand, in 18 passages. They were found after the last round of fixes that was allowed. `fix_pass/row_statements_called_false.v4.json` lists them.
- Three scripts have a fixed folder address written into them: `check_all_quotes_acts.py`, `check_mark_claims_acts.py` and `_test_ngram7_mask.py`. In the trial copy they passed but still read the original folder, so they were not tested from a copy. Where that folder doesn't exist they can't run until the address is changed, and the third also needs an earlier copy of `ngram7.py` that isn't in the list.
- About 200 of the 700 or so scripts name a folder on one computer and may not run elsewhere without a change.
- The published index was built in the working folder. Built again in a copy it comes out slightly different, and the published one sets 9 questions about 8 passages aside as uncertain in place. `NOTES.md` explains this.
- `DISPUTES_Acts.md` was finished before its last check. `NOTES.md` lists the corrections to read with it. Nobody has checked the lines of the notes that were changed after their second reader.
- The judge is the same model as one of the two blind readers.
- Every model here is a Claude model, so their agreement is not the agreement of independent scholars. Nobody outside the project has read this division.

## Open questions

- The end review holds 204 lines for Acts: 3 are settled and 201 are not. Some questions stand on more than one line. They don't block the merge.
- Among them are the find test, the breaks at 7:1, 7:8/7:9 and 7:34/7:35, the thin record for 24:10-21, and three points of wording, at 13:20, in 10:17-23 and at 15:41.

## Next agent instruction

Merge this pull request. Acts' open questions, the find test among them, wait for the end review in `fable_end_review/`; they don't block the merge.
