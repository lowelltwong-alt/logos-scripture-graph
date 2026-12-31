# Task Handoff

## Task

- task_id: T976
- title: M8 desktop lane - chunk Matthew under the lean process with two full readers
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude (writer claude-opus-5-5; blind full readers claude-sonnet-5-5 and claude-fable-5-2; judge claude-fable-5-2; confirm readers and readers of the decision record claude-sonnet-5-5 and claude-sonnet-5-6; find-test readers claude-sonnet-5-6)
- mode: build
- stage: final
- updated_at: 2026-12-31T04:10:18+00:00
- handoff_id: 8d19c93bf208bc39

## Files read

- `.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`, `data/raw/bible/eng-web/usfm/eng-web_usfm.zip` (read-only)

## Files changed

- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Matt.md`, `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Matt/` (1979 files, listed with digests in `CARRY_LIST.v1.json`)
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Matt/chunks.jsonl` (202 passages), `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/Matt_lean_close.json`, `marathon_progress.yaml`, `model_manifest.yaml`
- `.ai/tasks/T976.task.yaml`, `.ai/handoffs/T976/handoff.md`, `ROADMAP_STATE.yaml`, `.ai/control/roadmap_events.jsonl`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/handoff_ledger.jsonl`

## Decisions made

- Matthew is 202 passages over 1,071 WEB verses: 50 of high confidence, 104 medium, 48 medium-low, none low. Opus wrote it in 12 parts as 207 passages.
- A Sonnet reader and a Fable reader each saved their own division before they were shown our passages. After reading ours, Sonnet kept 199 of the 207 and Fable 186. They asked for a changed boundary at 21 passages, and never for the same change.
- A separate Fable run ruled on 13 places and called 8 of them close. At 12:22-37 its ruling was followed only in part: 12:22-30 was joined, and the question went to the end review.
- The breaks at 13:52/13:53 and 18:35/19:1 were made on Lowell's answer of 2026-12-21.
- 17:21, 18:11 and 23:14 stand in the Byzantine text (RP) and in the WEB but not in SBLGNT. They are inside our passages, and each boundary must rest on words that both Greek editions print.
- Each hard decision has an entry in `disputes.json` and a page in `DISPUTES_Matt.md`: what was chosen, what was rejected, who said what, and what is still open.
- Word meanings are cited from Abbott-Smith (in 72 passages), LSJ (13) and the brief STEPBible lexicon (1). In 2 passages a STEPBible table was used to read a grammatical code. The lexicons are credited in the book's `NOTES.md`. This pull request adds the lexicons and the table to the shared credit file.
- 270 of the book's own files hold paths with the name of the local Windows account. Lowell agreed to this on 2026-12-22.
- Lowell approved two more changes on 2026-12-30, which join passages and take the count from 202 to 200. They are not in this pull request. They follow in a later repair.

## Validation run

- command: `lean_close_book.py --book Matt --lane desktop --close`, in a plain copy of `main` at a1c42d04e3ff
- result: 22/22 gates
- Confirming: seven steps. Fresh readers read 163 passages whole and 37 more as a table, and settled all 136 changes that were asked for. No span and no confidence changed after the first step. Fresh readers found eight of ten corrected fields true. In passage 181 the reader found nothing false, and a script checked the part the reader could not. In 065 one clause is false and still stands (see Known risks).
- The citation suite was red on three of our late versions (batches 7, 8 and 9): two Greek quotations in passage 150 (23:13-15) had no reference. We had not run the suite on those versions until 2026-12-29. Batch 10 added the two references, the suite is green on it, and a fresh reader found the text true.
- Passage 093 had a wrong verse number in its reason: a crossing that ends at 14:34 was said to end at 14:33. One confirm reader passed it, a later one found it, and another confirmed the correction. The reason of passage 099 was changed after the first readers and confirmed by a fresh one.
- The decision record was read by 37 fresh Sonnet readers. The first five were shown only 77.0% to 94.1% of their papers, and every passage they graded was graded again. The other 32 were each shown at least 99%.
- Of 194 graded reasons, 176 were called real and 18 thin. Asked once more, the same readers called 13 of the thin ones real; 5 are still thin. A second answer by the same reader is not an independent grade.
- Before the corrections the readers marked 12 entries false and 60 incomplete, and 24 stories false and 56 incomplete. Their 229 findings were answered. Nearly all were followed, and the record names those that were not.
- Three newcomers had to find the hardest decision with at most three lookups. All three named the right passage, 106 (16:13-20). The first needed five lookups and the second four, so both failed. The lookup page was corrected, and the third passed with three.
- Three script facts: three scripts list wording for a person to look at and stop with an error code (`check_register.py` lists 1,504 places, `check_universals.py` 502 of 615 claims, `check_marks.py` 13 places); `gen_addendum_9.py` works only on the record as it stood before batch 10; and some of the index tools the record relies on were not on `main` on 2026-12-30.
- failures: none at the close. On the way: the first two find tests failed, and the citation suite was red on batches 7, 8 and 9 (see above)

## Known risks

- 22 breaks were drawn by no reader, blind or confirming, in its own first division. A blind reader had marked 7 of them as unsure, and 3 were drawn later by a confirm reader who had been shown ours. Three more (4:25/5:1, 9:35/9:36 and 21:46/22:1) were first drawn only by readers who had been shown them, and are on the end-review list.
- Of the 183 breaks the blind readers had not been shown, both drew 124, one drew 15 and neither drew 44. By our mistake 18 more had been shown to them beforehand. SBLGNT's capital letters and the WEB's quotation marks also gave hints, so agreement there counts for less.
- One false sentence still stands. Passage 065 (11:7-15) says that the call to hear at 13:43 opens no new saying, but 13:44 opens one. No break depends on it. It was found after the last corrections and is on the end-review list.
- Two loose wordings also stand, in passage 162 and in passages 180, 181 and 183. No break rests on them, and both are on the end-review list.
- 2,770 values in the decision record changed after they were read. 1,785 of them stand on a script's check alone: it proved that each is copied from a named file or can be computed again. Our standard asks for a reader's own finding there, so this is an exception.
- The judge is the same model as one of the two readers. Every model here is a Claude model, so their agreement is not the agreement of independent scholars. Nobody outside the project has read this division.
- In one sitting the Sonnet reader first judged 76 passages after being shown only 23% to 31% of three packets. It was sent back, and two verdicts changed.
- Two of the stories, for passages 099 and 164, are still incomplete.
- The full records of the 102 model runs stay on one computer. All 102 were found there on 2026-12-30, and their digests are in `close/transcripts_on_disk.v1.json`. Whether each is complete was not measured, and none is in the campaign's storage.

## Open questions

- The end review holds 237 items for Matthew: 204 open and 33 settled. They don't block the merge.
- 14 of the settled items are blind readers' questions that a later change had already answered; a fresh reader checked all 14. Six more are answered only in part and stay open.

## Next agent instruction

Merge this pull request. Matthew's open questions wait for the end review in `fable_end_review/`; they don't block the merge.
