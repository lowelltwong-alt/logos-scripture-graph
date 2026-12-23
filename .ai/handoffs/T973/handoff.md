# Task Handoff

## Task

- task_id: T973
- title: M8 desktop lane - chunk Hebrews under the lean process with two full readers
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude (writer claude-opus-5-5; two full readers who did not see each other's work, claude-fable-5-2 and claude-sonnet-5-5; confirm, record and bare-text readers claude-sonnet-5-5)
- mode: build
- stage: final
- updated_at: 2026-12-23T14:54:23+00:00
- handoff_id: b3c44ca2e0e730c8

## Files read

- `.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`, `data/raw/bible/eng-web/usfm/eng-web_usfm.zip` (read-only)

## Files changed

- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Heb.md`, `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/` (760 files, listed with digests in `CARRY_LIST.v1.json`)
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Heb/chunks.jsonl` (63 passages), `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/Heb_lean_close.json`, `marathon_progress.yaml`, `model_manifest.yaml`
- `.ai/tasks/T973.task.yaml`, `.ai/handoffs/T973/handoff.md`, `ROADMAP_STATE.yaml`, `.ai/control/roadmap_events.jsonl`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/handoff_ledger.jsonl`

## Decisions made

- 63 passages over all 303 verses: 3 high confidence, 33 medium, 26 medium-low and 1 low (13:10-13:17).
- Claude Opus 5.5 wrote the book in 8 parts. Claude Fable 5.2 and Claude Sonnet 5.5 then judged every passage without seeing each other's work. Both were shown every row and all of the Byzantine text. Sonnet missed 13 lines of the English, and of the second Greek edition (SBLGNT) as running text they were shown 33.8% (Sonnet) and 20.0% (Fable).
- Neither asked to move a boundary, and in the end both kept every one. That is not independent agreement: the book plan and their instructions had already printed 47 of our 62 breaks. Of the 15 not printed, Fable drew 9 in the division it wrote before it saw ours. Sonnet had listed all our passages before it read the letter, so its agreement can't be counted.
- A fresh Sonnet reader then divided the letter from the bare text alone, without the plan, our passages, headings, chapters or capital letters. It made 39 passages. Of our 62 breaks it drew 37, weighed 14 and left them out, and made no mark at 11; it drew one we do not have, 13:16/13:17. No passage was changed for it. All these breaks go to the final Fable review.
- Two rounds of fixes changed wording or labels in 24 of the 63 rows, and one confidence grade. No boundary moved.
- Three Sonnet confirm readers checked the changed rows, and each gave its own verdict as "fail". None called a boundary wrong. The first two were shown only part of the verses, so the result rests on the third, which was shown all of them: 39 of 41 changes right, 31 of 45 rows without a fault, and most faults in the evidence labels. The recorded "pass" means only that no boundary was called wrong and no statement was shown to be false. 33 points, nearly all labels, wait for the final review, because both fix rounds were used. The owner accepted the updated record on these terms on 2026-12-22.
- SBLGNT opens a verse with a capital letter at 56 of our 63 passage openings, probably its own paragraph marks (inferred). Our records do not show whether the writers noticed them, so closeness to a printed edition is not independent support.
- Every hard decision is in `sp_durable/Heb/disputes.json`, and in plain English in `sp_durable/Heb/DISPUTES_Heb.md`.
- 28 words that the two Greek editions' data parse differently are answered one by one. One boundary question rests on such a word in part: whether Sarah has a passage of her own at 11:11, where the Byzantine text makes her the subject.
- The owner approved on 2026-12-14, and again on 2026-12-22, that these files may be published with a local folder path in them.
- This pull request was opened as T972. Main then took T972 for the master download list, so Hebrews is now T973; the branch keeps its old name.
- The owner decided on 2026-12-21 to keep the MorphGNT grammar codes and add the full credit their licence asks for. The shared credit file, SOURCE_TEXT_ATTRIBUTION.md, now has it. The same correction names the two Greek editions this lane has quoted since 1 Corinthians (SBLGNT, CC BY 4.0, and the Byzantine text, public domain), which that file had left out.

## Validation run

- command: `lean_close_book.py --book Heb --lane desktop --close`, in a plain copy of `main` at 0de82406e233
- result: 22/22 gates
- Three Sonnet readers checked the decision record, one after another. Each gave its own verdict as "fail", for faults in the record and never for a boundary. The third was shown all of the record: it graded 58 reasons, called all 58 real, and found two false statements in the record, which were corrected
- a fourth fresh reader checked those corrections: of 67 statements it called 56 true, 9 unsupported and 2 false. The last corrections after it were checked by script only (`sp_durable/Heb/decision_trail/readers/K3/AFTER_K3.v1.md`)
- one finding of the second record reader was not followed, because the book plan contradicts it; the reason is in `decision_trail/findings_not_followed.v1.json`
- three readers in turn were given only the index and asked for the hardest decision. The first failed, because the index ranked decisions wrongly; that was fixed, and the next two found it. All three tries are on file
- the decision-trail check, a script that is not on `main` yet, reports no gap
- the Hebrews checking scripts were run in a copy of `main` plus these files: the library's self-check is green, and two of its three test suites pass (458 and 830 checks). The third, `_test_ngram7_mask.py`, has a fixed path to the writer's computer, so it can't run elsewhere as it stands. This answers the automatic review's finding on the first version, which had left out `verse_inventory.json`, `web_greek_verse_check.json` and `pmarks_Heb.json`
- failures: none among the gates; the confirm and record readers' own "fail" verdicts are described above and kept as they gave them

## Known risks

- The closest calls are 13:10-13:17, 11:40/12:1 against 12:3/12:4, and 2:10-2:18 as one passage or two.
- Seven of our breaks were drawn neither by Fable in its first division nor by the bare-text reader: 2:13/2:14, 4:5/4:6, 5:4/5:5, 5:14/6:1, 7:14/7:15, 7:22/7:23 and 10:14/10:15. The final review should weigh them first.
- What Hebrews quotes from the Old Testament was never compared with an Old Testament text, because none is in these files. The rows say so.
- The confirm readers were Sonnet by a ruling of the coordinating session.
- For 34 of the 37 worker runs the model that served the run was not recorded, so the list gives the model ordered at launch.
- The Byzantine text, SBLGNT and the shared Greek helper script are already on `main`. The MorphGNT parsing file is not public here; the record names it.
- The index file prints "NOT RECORDED" where it means "no separate step of that kind"; `NOTES.md` explains where each item is.
- Five side notes say how a tradition tends to read a passage, without a source: 6:4-6:8, 10:26-10:31 and 12:14-12:17 (Reformed and Arminian, the first also Wesleyan), 13:10-13:17 (Catholic, Orthodox and Protestant) and 10:19-10:25 (water baptism or an inward cleansing). Each is marked ASSUMED, and none stands among the reasons for a break. They go to the final review, to be sourced or cut.

## Open questions

- 14 open questions about the division are listed in `sp_durable/Heb/disputes.json` (still_open) and in `NOTES.md`. They wait for the final Fable review and do not block this merge.

## Next agent instruction

Merge this pull request. Mark, Luke, Matthew and Acts follow in the desktop lane; make a new copy of `main` for each close.

## Integration follow-up · Codex · 2026-12-23

Locate the Hebrews scanner relative to the checkout. Refuse the comparison if the original pre-mask scanner is unavailable. The missing baseline remains an open replay limitation. GitHub Actions will validate this revision. Check the run for its exact commit before merging. The owner retains the merge decision.
