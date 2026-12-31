# Matthew: notes for whoever reads this book's chunks later

Process LEAN_BOOK_PROCESS.v1 (OW-49). 202 passages over 1,071 verses of the English WEB, rows sha256 `db4e84d36d02bd103d241d89d40dfe3f5d31a06fe1dec0d377d7890c183502ac`. Confidence: high 50, medium 104, medium-low 48. This is Matthew's first division, chunking version 1; a later version may divide otherwise. The book was not yet closed when these notes were written. The closing receipt says when it was.

**What “confirmed” means here, and what it does not.** Fresh readers of another model than the writer's checked the corrected text in seven steps:

1. Six sittings read 163 passages whole, with both Greek editions and the English text. They read 37 more as a table, because only the number or a neighbour had changed. The last two, 068 and 069, had changed in nothing, nor had their neighbours. All 136 changes asked for were settled, and every passage passed.
2. One field of 126 was then corrected. A fresh reader checked that passage and its two neighbours: 108 statements, none false.
3. Ten passages had one false statement each, found by the readers of the decision record. Each was corrected, and a fresh reader read every corrected field beside the text: it called eight true and two false. One of the eight, in 093, it passed wrongly (step 5).
4. One of those two, in 181, was corrected again. The reader of step 4 found nothing false in it, but had no list of RP's and the WEB's paragraph marks to check one part; a script checked that part, and it holds. The other, in 065, still stands. It is described below.
5. The reader of step 3 had also been shown the older words of 093 and 099, so another fresh reader (`matt_fixconf_FC_a1#e5`) read those two again without them. This reading is the one that counts for 099, and it found the reason true. In 093 it found a wrong verse number: the reason let a sea crossing run to 14:33, and the crossing ends at 14:34. No break rests on that number.
6. The number was corrected. Another fresh reader (`matt_fixconf_FC_a1#e6`), who was not told that anything had changed, found the corrected words true. 14:16-20 was not among its papers, so it did not check the clause about those verses.
7. Two references were then added in one field of 150, beside two quoted Greek words, because the validator suite asks for one and found none. No word changed. The reader of step 3 had found this field true before. Another fresh reader (`matt_fixconf_FC_a1#e7`), who saw only this field beside the text, found it true as it now stands.

A script then compared who wrote and who read each of the ten corrected fields. The last reader of each had seen the words that now stand and no older ones, and had neither written them nor read them for the decision record (`decision_trail/checks/r284/who_confirmed.v3.json`). The script did not compare what those readers answered. Steps 3 to 7 say that: eight fields were found true, in 181 nothing was found false, and in 065 one clause was called false and still stands.

No span and no confidence changed after step 1. Every reader and judge is a Claude model, and nobody outside the project has read this division. A row says why the text was divided there. It doesn't say what the passage teaches.

| Step | Who | Result |
|---|---|---|
| 1 Texts, plan, word layer | claude-opus-5-5; the plan and the tools were each checked by two fresh runs | Byzantine text (RP) first, SBLGNT second, English WEB; `book_strategy_Matt.md`, `strategy_plan_Matt.json` |
| 2 Writers | claude-opus-5-5, 12 parts | 207 passages |
| 3 Checks | scripts | every verse once and in order; the validator suite; the claims about words and signs |
| 4 Two blind readers of the whole book | claude-sonnet-5-5 and claude-fable-5-2, three sittings each | each saved its own division before it was shown any of our passages (measured: `decision_trail/readers/first_marks_order.v1.json`). After reading ours, Sonnet kept 199 of 207 and Fable 186. They asked for a changed boundary at 21 passages, and never for the same change |
| 5 A judge on 13 places | claude-fable-5-2, a run of its own | see “The places that were judged” |
| 6 Fix pass | claude-opus-5-5, and the orchestrating session | 150 items; 207 passages became 202 |
| 7 Confirm pass | claude-sonnet-5-5; claude-sonnet-5-6 for steps 5, 6 and 7 | the seven steps above |
| 8 Record of the hard decisions | claude-opus-5-5 wrote the 193 stories; Claude Sonnet runs read them | see “The check of the decision record” |
| 9 Close | the closing program | written after these notes; its receipt has the result |

## What a reader of this division should know

- **Few breaks are plain.** Of the 207 first passages, the Sonnet reader called 53 very close and 116 close, and the Fable reader 49 and 111. 74 were very close for at least one of them. 193 of the 202 passages have an entry in the record of hard decisions.
- **One sentence is false and still stands.** Passage 065 (11:7-15) says, among its reasons against another division, that the call to hear is no doorway to a new saying “at 13:9 and 13:43”. At 13:9 that is right. At 13:43 it isn't: 13:44 opens a new saying at once. It was found after the last round of corrections and went to the end review (item FCROW-01). No break depends on it.
- **Two loose wordings also stand.** Passage 162 says that the command to watch closes the parable of the virgins “in the same words” at 25:13; only the opening words match (item RECORD-06). Passages 180, 181 and 183 call Gethsemane a garden; the text calls it only a place (26:36; item FCROW-02). No break rests on either: the first is given in favour of a cut that was rejected, and the second only names the place.
- **Matthew's five closing sentences follow one rule.** “When Jesus had finished these words”, at 7:28, 11:1, 13:53, 19:1 and 26:1, is the narrator's sentence, so a new passage starts before it. At 19:2/19:3 neither blind reader drew a break. The judge drew it after comparing the five places, a confirm reader who had been shown none of our breaks there drew it too, and it stays on the list for the end review.
- **The numbers do not follow the text everywhere.** A passage keeps its first number when it is joined or divided. So 002, 003, 074, 095, 107, 129, 163 and 166 are gone, and 208, 209 and 210 are new and stand far from their numbers. `chunk_index_in_book` gives the order of the text. `decision_trail/Matt_number_crosswalk.v2.json` leads from the first numbers to the final ones.
- **Verses that SBLGNT does not print.** 17:21, 18:11 and 23:14 stand in RP and the WEB, inside our passages. A boundary must rest on words that both editions print; such words are only supporting evidence, and no grade is lowered for them. Lowell, who owns the project, decided on 2026-12-21 that a passage with words the second edition brackets, doubts or omits is judged by the evidence for its breaks, with a note. The rows that speak of brackets are 091, 128, 131, 133, 134, 140, 191, 196, 198, 199, 201 and 202.
- **Disputed readings.** Where a note touches a reading that is disputed, it says so and takes no side. It names no church, teacher or tradition.
- **Greek words parsed two ways.** The parsed RP and SBLGNT texts share 17,638 words and read 44 of them differently, most often in gender. 18 of these stand in a verse at the edge of a passage. No boundary was found to rest on one (`decision_trail/greek_disagreements.v7.json`).
- **Two passages are one verse long**, 9:35 and 11:1. One passage, 5:1-2, ends on an open sentence, because it introduces the speech that follows. Both blind readers accepted that.

## What the readers' first marks are worth

Each blind reader divided Matthew for itself first. The table compares those divisions with our 201 final breaks. “Unsure” means that the reader listed the place as a possible break but didn't draw it.

| Reader | Our breaks | Drew it | Only unsure | No mark |
|---|---|---|---|---|
| Sonnet | all 201 | 147 (73%) | 28 | 26 |
| Fable | all 201 | 149 (74%) | 32 | 20 |
| Sonnet | the 18 shown beforehand | 17 (94%) | 1 | 0 |
| Fable | the 18 shown beforehand | 16 (89%) | 2 | 0 |
| Sonnet | the 183 not shown | 130 (71%) | 27 | 26 |
| Fable | the 183 not shown | 133 (73%) | 30 | 20 |

Of the 183 breaks that neither had been shown, both drew 124, one drew 15 and neither drew 44. So for about a quarter of our breaks no blind reader's own division agrees with ours. Sonnet drew 7 breaks that we don't have, and Fable 3.

**Readers had been shown 18 of our breaks before they divided the text.** That was our mistake: a page of their text began or ended there, their list of pages named it, or their instructions named its first verse. The count is strict and stands in `decision_trail/readers/shown_before.v4.json`. Without those breaks the share is 130 of 183 for Sonnet (71%) and 133 of 183 for Fable (73%). An earlier version, v3, gave 68% for both, because it compared with the 206 breaks of the first draft (126 of 186 and 127 of 186). Two cautions: a break that our papers named may also be a plainer one, so the gap doesn't measure how far the naming swayed anyone; and none of this shows that a break is wrong.

The six confirm readers each divided their own part before opening our passages. They too had been shown some of our breaks:

| Confirm reader | Our breaks in its part | Shown before | Drew, of all | Drew, of those not shown | Its breaks that we lack |
|---|---|---|---|---|---|
| C1 | 44 | 8 | 42 of 44 | 34 of 36 | 22 |
| C2 | 47 | 6 | 45 of 47 | 39 of 41 | 8 |
| C3 | 42 | 7 | 37 of 42 | 30 of 35 | 7 |
| C4 | 40 | 3 | 29 of 40 | 26 of 37 | 5 |
| C5 | 26 | 0 | 22 of 26 | 22 of 26 | 8 |
| C6 | 15 | 0 | 13 of 15 | 13 of 15 | 1 |

**Three breaks were first drawn only by readers who had been shown them:** 4:25/5:1, 9:35/9:36 and 21:46/22:1. They are sent to the end review. Three others of that kind, 13:58/14:1, 23:12/23:13 and 23:15/23:16, were answered later by a confirm reader who had been shown none of our breaks in its part: it drew each one itself and called it clear (`fable_end_review/answered_items.v1.jsonl`).

**22 breaks were drawn by no reader in its own first division:** 2:8/2:9, 3:6/3:7, 4:4/4:5, 4:7/4:8, 14:2/14:3, 14:5/14:6, 18:4/18:5, 20:23/20:24, 21:7/21:8, 21:41/21:42, 22:10/22:11, 25:23/25:24, 25:33/25:34, 25:40/25:41, 26:41/26:42, 26:50/26:51, 26:54/26:55, 26:58/26:59, 26:66/26:67, 27:20/27:21, 27:23/27:24 and 27:37/27:38. For 7 of them a blind reader had marked the place as unsure. A confirm reader drew 3 of them later (26:50/26:51, 26:54/26:55 and 26:58/26:59), but it had been shown our breaks there. Earlier papers give 23, 8 and 4, because they also counted 24:2/24:3, which the Fable reader had in fact drawn. `disputes.json` still names that earlier version, `shown_before.v3.json`, 39 times; v4 is the one to use.

**Printed editions give hints too.** Everyone read printed editions, and an edition carries its editors' own divisions. SBLGNT opens a verse with a capital letter where its editors begin a new stretch: 257 of its 1,068 verses in Matthew. The two readers drew our first breaks at these places far more often than elsewhere:

| Reader | Drew, of our 177 openings with a capital | Drew, of our 30 without | Capitals where it drew and we have no break |
|---|---|---|---|
| Sonnet | 140 of 177 | 5 of 30 | 6 of 80 |
| Fable | 142 of 177 | 1 of 30 | 8 of 80 |

The WEB repeats its opening quotation mark at each new paragraph of a running speech, and that points to a break in the same way. Readers of the English text saw it. Among the breaks of the first draft and the final ones:

| Reader | First draft, with a repeated mark (50) | First draft, other openings in a speech (40) | Final, with a repeated mark (49) | Final, others (41) |
|---|---|---|---|---|
| Sonnet | 37 of 50 | 1 of 40 | 37 of 49 | 1 of 41 |
| Fable | 39 of 50 | 0 of 40 | 39 of 49 | 0 of 41 |

So the pages gave every reader hints, and the writer too, and we can't tell how far they guided anyone. The question goes to the end review.

## The places that were judged

The two readers never asked for the same change. At 19 of the 21 passages where a change was asked for, only one of them asked; at the other two (25:41-26:2) both did, for different divisions. So a fresh run of claude-fable-5-2 ruled on 13 places: eleven where the readers differed, and 13:53 and 19:1, added so that the five closing sentences stand under one rule. It divided each place for itself before it read any argument, moved 3 of those first divisions after reading the arguments and none after seeing our rows, and called 8 of the 13 close.

| First draft | The judge's division | How close | What stands |
|---|---|---|---|
| 1:1-6, 1:7-11 and 1:12-17 | 1:1-17 | close | as the judge ruled |
| 7:24-29 | 7:24-27 and 7:28-29 | clear | as the judge ruled |
| 10:40-11:1 | 10:40-42 and 11:1 | close | as the judge ruled |
| 12:22-24, 12:25-30, 12:31-32 and 12:33-37 | 12:22-37 | close | 12:22-30, 12:31-32 and 12:33-37 |
| 13:51-53 and 13:54-58 | 13:51-52 and 13:53-58 | close | as the judge ruled |
| 14:22-27 and 14:28-33 | 14:22-33 | clear | as the judge ruled |
| 16:13-16 and 16:17-20 | 16:13-20 | clear | as the judge ruled |
| 18:23-19:2 and 19:3-9 | 18:23-35, 19:1-2 and 19:3-9 | close | as the judge ruled |
| 20:1-7 and 20:8-16 | 20:1-16 | clear | as the judge ruled |
| 24:1-3 and 24:4-8 | 24:1-2 and 24:3-8 | close | as the judge ruled |
| 24:36-42 and 24:43-44 | 24:36-44 | close | as the judge ruled |
| 25:1-5 and 25:6-13 | 25:1-13 | clear | as the judge ruled |
| 25:41-45 and 25:46-26:2 | 25:41-46 and 26:1-2 | close | as the judge ruled |

**The judge is the same model as one of the two readers.** Their agreement counts for less than two independent voices. At 12:22-37 the orchestrating session did not follow it: the judge drew one passage, which went further than either reader had asked, so only 12:22-30 was joined and the question went to the end review. The breaks at 13:52/13:53 and 18:35/19:1 were made on Lowell's answer of 2026-12-21, after the judge.

## The check of the decision record

`disputes.json` holds an entry and a short story for each of the 193 hard decisions, and `DISPUTES_Matt.md` tells the same in one page. 37 fresh Sonnet readers graded the reasons and checked the entries and stories against the records.

- **The first five readers read only part.** K1 to K5 were shown 77.0%, 89.1%, 89.2%, 94.1% and 91.7% of their papers, because they shortened the output of the viewing script. Their reports stand as earlier readings, and every passage they graded was graded again. The other 32 readers were each shown at least 99%, measured from their own runs.
- **The reasons.** Of 194 passages graded, 176 were called real and 18 thin at first. Asked once more, with the entry as it now stands, the same readers called 13 of the thin ones real. 5 are still called thin: 142, 157, 182, 194 and 204. A second answer by the same reader settles the check, but it is no independent grade.
- **The entries and stories.** The readers marked 12 entries false and 60 incomplete, and 24 stories false and 56 incomplete. Those are the marks they gave before the corrections. Their 229 findings were answered, and so were 10 of the reader who checked the corrected fields: nearly all were followed, and what was not is named in `decision_trail/trail_reader_test.v1.json`. The stories were written three times.
- **Most readers graded text that has since grown.** 2,770 values in the record changed after they were read, 1,785 of them on the word of a script alone: it proved that each value is copied from a named file or can be computed again. Our standard asks for a reader's own finding there, so this is an exception, allowed by the coordinating session (R205). The earlier grades were given before that text existed. 8 of the 193 entries stand as a reader in force last read them: 034, 070, 080, 099, 108, 113, 138 and 164.
- **Two stories are still incomplete.** 164 (24:45-51) doesn't say that the confirm reader had been shown the break at 24:44/24:45 and noted a doubt at 24:48. 099 (15:12-14) leaves out two arguments for one passage. Both points are true. They came from the last reader, so they were kept for the end review instead of changing text that had just been read (`fable_end_review/open_questions.v1.md`).
- **What the viewing script left out, by the coordinating session's ruling:** the bookkeeping fields (book, model, order number, review status, language, collection, the writer's part and run numbers, the non-authorizing marks, the Strong's number list and the red-letter field). Every verse, reason, reader, change and open question was shown whole. For K1 to K5 an earlier script was used; whether its Greek text was complete at 113, where SBLGNT has no 17:21, was not checked for them.
- **A plain passage was read too.** Nine passages have no entry. One, 032 (6:16-18), was graded by the last reader and called real. That reader could not see RP's paragraph marks and did not check the dictionary figures.
- **Finding the hardest decision took three tests.** Three newcomers were each asked to find it, with its reason, from the index alone. All three named the right passage, 106 (16:13-20). Three lookups are allowed. The first needed five and the second four, so those two tests failed and stay on record as failed. The first one's instructions held a sentence that did not belong there. That was our mistake, and it isn't shown to be the cause. The two reports showed real faults in the lookup page, and the coordinating session corrected them. The third newcomer used the corrected page, needed three lookups and passed (`decision_trail/find_tests/FT4/`).
- **What the third newcomer still found hard.** It found no statement by those who decided that this was the passage they were least sure of. One model name stands for both the judge and a blind reader. One confirm step is listed twice. Two questions were shown as open although the passages had been joined. The page with every step is very long. The index was built twice more after this test. The first time one of those two questions was marked as settled, and nothing else changed on that page. The second time the page stayed the same. Both were measured (`decision_trail/checks/r284/find_page_check.v2.json`).
- **31 entries name the wrong script version.** They say that their sentence about breaks shown beforehand was written by `p0_scripts/shown/seen_note.py`. Its second version, `seen_note.v2.py`, wrote it. The source they name is right.

## What is left for the end review

`fable_end_review/` holds 237 items in `routed_items.v1.jsonl` and its nine addenda; together they concern 139 hard decisions. 204 are open and 33 are settled. 113 of them are the blind readers' own questions, carried in their words. `open_questions.v1.md` has the two story points and one remark. 

**14 of those questions had already been answered.** They asked for a changed break, and the fix pass had made it. They are now marked as settled, each with the step that settled it. A fresh reader compared all 14 questions with the rows and said that each was answered (`decision_trail/readers/LA/`). Afterwards one phrase was made more exact in two of the 14 notes, following that reader's remark, and nobody has read those two again. Six more questions are answered only in part and stay open.

Seven points concern our tools and plan, not a passage:

- K2-D7: greek_lib.py's docstring says the skeleton removes punctuation; the code turns it into a space.
- K2-D8: Three stale comments, two in the selfcheck and one in the normalizer.
- K2-D10: With --absent-ok the numeral floor passes on as few as 5 other-book integers.
- LEX-1: 12 Abbott-Smith entries carry K_AS_LEMMA_UNNUMBERED at tier REPORTED, where Revelation's LX2-D01 makes the attachment INFERRED.
- LEX-2: Abbott-Smith's entry for νόμος tags the Hebrew word for law as H8452 in its '[in LXX' bracket and as H8451 elsewhere. That the bracket means H8451 is INFERRED.
- LEX-3: The round 2 sentences of the toolkit's layer section were never read by a second pair of eyes.
- R41-1: book_strategy_Matt.md section 8 rule 7 and check C11 tell a writer to report each disputed reading 'attributed to its tradition'. R41 says the opposite: keep the question, give the textual reason, name no church, teacher or tradition.

## Lapses and limits on record

- **A reader judged what it had not read.** The Sonnet reader's first sitting said that it had judged 76 rows, but it had been shown between 23% and 31% of three packets. It was sent back, read them whole and judged again; the second sitting was corrected while it ran. Of 87 verdicts given again, two changed: 060 and 061, from joining 10:24-33 to keeping the break. One closeness changed, at 047. Only the second verdict counts (`decision_trail/readers/RS/partial_read_verdicts.v1.json`). Since then every book measures what a reader was shown.
- **The writers' instructions held a false example.** They said that RP has a paragraph mark at 5:1. It has none there, only at 5:3. Four writer runs had it (W01's second run, W02, W03 and W04). No finished part repeats it.
- **For twelve minutes the judge's run was not registered.** On 2026-12-21, from 15:53:25Z to 16:05:41Z, the guard that protects the files of a running reader did not know of it. All 16 files the judge was given were unchanged afterwards.
- **The plan and one passage disagree in form.** 13:53-58 stands in the plan's part P30, while the plan counts 13:53 in P29. The plan was left as it is, and the row check carries a written exception.
- **One message to Lowell described the choice at 13:53 the wrong way round.** It was sent after Lowell had answered the correctly worded question, and the next message corrected it.
- **A stray copy.** `p0_scripts/gen_disputes.v_k13.py` was written by a leftover command without the usual check. It overwrote nothing and equals the filed `p0_scripts/trail/gen_disputes.v_k13.py`. It is not published.
- **Working rules broken without harm.** A few commands started Python with nothing to run or typed `rm -f` with no file named, against our own rules. Nothing was changed or deleted by them.
- **Two working papers were moved** on 2026-12-29, because a check took them for readers' reports: `literals_k14.v2.json` and `sort270.v1.json`, from `decision_trail/checks/` to `p0_scripts/trail/papers/`. A note stands in each old place, and a few older scripts still name it.
- **The numbers of corrections.** 153 items were filed in ten batches. The joined list has 150, because three later items on the two new passages 208 and 209 were folded into the two items that made those passages.
- **The record of hard decisions names some older files.** The last two corrections changed one number in passage 093 and added two references in passage 150. The entries for those two name the files made then. The other entries still name the rows file before both (`rows_fixed.b8.jsonl`), and a script showed that their rows are the same, byte for byte, in all three. The entry for 093 quotes the writer's draft, which says 14:33, and notes beside it that the number was changed. The list of end-review questions that the record names is the state from before 14 of them were marked as settled, so the ninth addendum isn't in it. The one list that changed is kept as `decision_trail/checks/r275/questions_before_r279.8f92375af65c.jsonl`. Every digest in the record's list of files was looked up again and found (`decision_trail/checks/r284/record_digests.v4.json`).
- **One reader's launch was recorded late.** The run of step 5 was entered in the list of runs only after it had finished. Its instructions and launch message were saved before it started. A first version of the instructions for step 6 was never sent. It is kept in the working folder and not published.
- **The validator suite was not run on three batches when they were made.** It passed on batches 1 to 6. Batches 7, 8 and 9 held twelve items together, and nobody ran it on them until 2026-12-29, 23:35Z. Then it failed on all three for one reason: passage 150 quoted two Greek words without the reference that the citation check looks for. The words were true. Batch 10 adds the references and passes. Since then the suite is run on every rows file (R284). The reports are `review/r1/suite_report.b7.json` to `suite_report.b10.json`.
- **Which changes a story lists.** Boundary changes stand in the story of every passage they touch. For other changes the fix log decides which entries list them.
- **All readers of the record belong to one model family**, Claude Sonnet 5.5, with 5.6 for the last ones. Their agreement counts for less than that of as many independent readers.

## Where the rest is

- The plan: `book_strategy_Matt.md` and `strategy_plan_Matt.json`.
- The hard decisions: `DISPUTES_Matt.md` for reading, `disputes.json` for programs, and the index in `decision_trail/index/`.
- Every model run with its instructions and launch message: `decision_trail/worker_runs.v7.jsonl`, 102 runs. The full record of each run stays on the computer that ran it: `close/transcripts_on_disk.v1.json` gives the place, size and digest of 102 of the 102. Whether each is complete was not measured.
- The two blind readers, the confirm readers and the readers of the record: `decision_trail/readers/` and `review/r1/confirm/`. The judge: `decision_trail/judge/`. The find tests: `decision_trail/find_tests/`.
- Each correction, with its reason and what stands against it: `review/r1/FIX_LIST.b1-b10.json` and `FIX_LOG.b1-b10.json`.
- Lowell's answers: `owner_inputs/owner_words_2026-12-21.md` and `review/r1/owner_exception_13_53.v1.json`.

## Which scripts run from the repository

Tested on 2026-12-30 (UTC) in a copy of main plus the files listed in `CARRY_LIST.v1.json`, with Python set to UTF-8 (`PYTHONUTF8=1`).

- These pass: `matt_lib.py`, both tool tests (`_test_tools_matt.py`, `_test_marks_tools_matt.py`), the whole `run_validator_suite.py`, `review/check_final_rows.py`, the tests of the correction tools and of the check on the writers' parts, the check of the plan, and the closing program (`close/run_closer_matt.py`). The WEB, RP and SBLGNT text files of Matthew are here so that they can run.
- Three scripts list wording for a person to look at, and stop with an error code whenever the list isn't empty. `check_marks.py` lists 13 places, `check_register.py` 1,504, and `check_universals.py` 502 of 615 claims.
- The check of the decision record, the viewer, the index builder and the glossary (`campaign/decision_index/`) serve every book and weren't on main that day. With them added to the copy, the page of hard decisions, the reader test and the index came out byte for byte as they are filed. The check of the decision record then finds one thing missing, `lexical_layer.py`, which both the passages and the record cite. In the working folder, where that tool is, it finds nothing missing.
- These don't run from the repository alone. `close/mk_confirm_final_matt.py` and `close/adv_confirm.py` need the papers the confirm readers were given. `who_confirmed.v3.py`, `gen_worker_runs.py` and `list_transcripts_matt.py` in `p0_scripts/trail/` need the records of the runs. In `tools/`, `_toolkit_selfcheck.py` needs files of other books, and `_test_ngram7_tags_matt.py` and `_test_ngram7_mask_matt.py` need earlier copies of the search tool. In the working folder, where all of these are, they pass or run.
- `p0_scripts/trail/gen_addendum_9.py` works only on the record as it stood before the tenth batch of corrections, and stops on the present one.
- In all, 57 of the 754 scripts here name a folder on one computer. 42 of them are small scripts kept as a record of one reader's or writer's work. The other 15 made the text files, tested a tool, helped with the corrections, or built and recorded the launches of writers, readers and the judge.
- Not in this folder: the word files built from the lexicons, and the papers the readers and writers were given, which hold much of the Greek texts. `CARRY_LIST.v1.json` names what was cited and left out, and why.

## Credit

The grammatical parsing quoted for words of the SBL edition comes from MorphGNT: SBLGNT Edition, version 6.12 (J. K. Tauber, ed., 2017; https://github.com/morphgnt/sblgnt), licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). The codes are quoted unchanged. They stand in the seven versions of `decision_trail/greek_disagreements.v*.json`, the last of which is `decision_trail/greek_disagreements.v7.json`, in the index, and in some working papers of the writers and tool reviewers.

Word meanings come from two dictionaries. 72 passages report Abbott-Smith's *Manual Greek Lexicon of the New Testament*, which is in the public domain. 13 report Liddell-Scott-Jones, and 1 a brief gloss, both from the editions of STEPBible.org (Tyndale House, Cambridge; https://STEPBible.github.io/STEPBible-Data), licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## Every changed row, for the review at the end of the campaign

98 of the 202 passages differ from what the two blind readers read in more than their number; 98 differ only in the number, and 6 in nothing. “The orchestrator's own sweep” means that no reader asked: the orchestrating session found the fault, or the same kind of fault, elsewhere. Those changes need the closest look. The item numbers are those of `review/r1/FIX_LIST.b1-b10.json`.

| Row | Verses | What changed | Asked by | Items |
|---|---|---|---|---|
| 001 | 1:1-17 | a new division, so every text field | a blind reader, then the judge | 1 |
| 004 | 1:18-25 | device_notes | the orchestrator's own sweep | 2, 3, 73 |
| 008 | 2:16-18 | observed_substrate_signals, device_notes | the orchestrator's own sweep; confirm reader C1 | 77, 125 |
| 023 | 5:21-26 | device_notes | the orchestrator's own sweep | 4, 78 |
| 025 | 5:31-32 | device_notes | the orchestrator's own sweep | 5, 79 |
| 027 | 5:38-42 | device_notes | the orchestrator's own sweep | 6, 80 |
| 028 | 5:43-48 | device_notes | the orchestrator's own sweep | 81 |
| 030 | 6:5-6 | device_notes | the orchestrator's own sweep | 82 |
| 031 | 6:7-15 | device_notes | the orchestrator's own sweep | 7, 83 |
| 032 | 6:16-18 | device_notes | the orchestrator's own sweep | 84 |
| 033 | 6:19-24 | device_notes | the orchestrator's own sweep | 85 |
| 034 | 6:25-34 | device_notes | the orchestrator's own sweep | 86 |
| 036 | 7:7-12 | device_notes | the orchestrator's own sweep | 87 |
| 037 | 7:13-14 | device_notes | the orchestrator's own sweep | 88 |
| 040 | 7:24-27 | a new division, so every text field | a blind reader, then the judge | 8 |
| 208 | 7:28-29 | a new division, so every text field | a blind reader, then the judge | 8 |
| 046 | 8:23-27 | device_notes | the orchestrator's own sweep | 9 |
| 049 | 9:9-13 | device_notes | the orchestrator's own sweep | 89 |
| 050 | 9:14-17 | device_notes | the orchestrator's own sweep | 10 |
| 051 | 9:18-26 | device_notes | the orchestrator's own sweep | 90 |
| 053 | 9:32-34 | device_notes | record reader K50 | 138 |
| 056 | 10:1-4 | device_notes | the orchestrator's own sweep | 91 |
| 059 | 10:16-23 | device_notes | the orchestrator's own sweep | 11, 92 |
| 063 | 10:40-42 | a new division, so every text field | a blind reader, then the judge | 12 |
| 209 | 11:1 | a new division, so every text field | a blind reader, then the judge; confirm reader C2 | 12 |
| 065 | 11:7-15 | strongest_rejected_alternative, device_notes | the orchestrator's own sweep; record reader K51 | 13, 93, 139 |
| 066 | 11:16-19 | device_notes | the orchestrator's own sweep; confirm reader C2 | 94, 126 |
| 071 | 12:9-14 | device_notes | the orchestrator's own sweep | 95 |
| 073 | 12:22-30 | a new division, so every text field | a blind reader, then the judge; confirm reader C2 | 14, 127 |
| 078 | 12:46-50 | device_notes | the orchestrator's own sweep | 15 |
| 082 | 13:24-30 | device_notes | the orchestrator's own sweep | 16 |
| 086 | 13:44-46 | device_notes | the orchestrator's own sweep | 96 |
| 088 | 13:51-52 | a new division, so every text field | the judge, then Lowell | 132 |
| 089 | 13:53-58 | a new division, so every text field | the judge, then Lowell; the orchestrator's own sweep | 132, 134 |
| 091 | 14:3-5 | boundary_rationale, strongest_rejected_alternative, device_notes | the orchestrator's own sweep; confirm reader C2 | 97, 128 |
| 092 | 14:6-12 | device_notes | the orchestrator's own sweep | 98 |
| 093 | 14:13-21 | strongest_rejected_alternative | record reader K54; a reader of the changed record | 140, 149 |
| 094 | 14:22-33 | a new division, so every text field | a blind reader, then the judge; the orchestrator's own sweep | 17, 76, 99 |
| 097 | 15:1-9 | boundary_evidence_refs, strongest_rejected_alternative, device_notes | the orchestrator's own sweep | 18, 100 |
| 098 | 15:10-11 | boundary_rationale | record reader K55 | 141 |
| 099 | 15:12-14 | boundary_rationale | record reader K55 | 142 |
| 102 | 15:29-31 | boundary_evidence_refs, device_notes | the orchestrator's own sweep | 101 |
| 103 | 15:32-39 | device_notes | the orchestrator's own sweep | 102 |
| 106 | 16:13-20 | a new division, so every text field | a blind reader, then the judge; the orchestrator's own sweep | 19, 20, 63 |
| 109 | 16:24-28 | strong_or_hebrew_tags_used, observed_substrate_signals | the orchestrator's own sweep | 64 |
| 110 | 17:1-8 | strongest_rejected_alternative | the orchestrator's own sweep | 21 |
| 113 | 17:19-21 | boundary_rationale, strong_or_hebrew_tags_used, device_notes | the orchestrator's own sweep | 65, 103 |
| 114 | 17:22-23 | boundary_rationale | a blind reader | 22 |
| 116 | 18:1-4 | boundary_rationale | the orchestrator's own sweep | 23 |
| 119 | 18:15-20 | boundary_rationale, device_notes | the orchestrator's own sweep | 24 |
| 120 | 18:21-22 | boundary_rationale, strongest_rejected_alternative | the orchestrator's own sweep; record reader K57 | 135, 143 |
| 121 | 18:23-35 | a new division, so every text field | the judge, then Lowell; record reader K57 | 133, 144 |
| 210 | 19:1-2 | a new division, so every text field | the judge, then Lowell | 133 |
| 122 | 19:3-9 | boundary_rationale | the orchestrator's own sweep | 136 |
| 124 | 19:13-15 | strongest_rejected_alternative | the orchestrator's own sweep | 25 |
| 126 | 19:23-26 | boundary_evidence_refs, device_notes | a blind reader; record reader K3 | 26, 137 |
| 128 | 20:1-16 | a new division, so every text field | a blind reader, then the judge; the orchestrator's own sweep | 27, 66 |
| 144 | 22:15-22 | boundary_rationale | the orchestrator's own sweep | 28 |
| 147 | 22:41-46 | strong_or_hebrew_tags_used, device_notes | the orchestrator's own sweep | 67 |
| 148 | 23:1-7 | boundary_rationale, boundary_evidence_refs, strongest_rejected_alternative, confidence | a blind reader; the orchestrator's own sweep | 29, 30 |
| 149 | 23:8-12 | boundary_evidence_refs, strongest_rejected_alternative, confidence, device_notes | the orchestrator's own sweep | 31, 32, 129 |
| 150 | 23:13-15 | observed_substrate_signals, device_notes | the orchestrator's own sweep; record reader K60; the validator suite's citation check | 104, 145, 150 |
| 153 | 23:29-36 | device_notes | the orchestrator's own sweep | 68 |
| 154 | 23:37-39 | boundary_rationale | the orchestrator's own sweep | 33 |
| 155 | 24:1-2 | a new division, so every text field | a blind reader, then the judge; the orchestrator's own sweep | 34, 105 |
| 156 | 24:3-8 | a new division, so every text field | a blind reader, then the judge; the orchestrator's own sweep | 34, 35, 106 |
| 157 | 24:9-14 | device_notes | the orchestrator's own sweep | 36 |
| 160 | 24:29-31 | boundary_rationale, observed_substrate_signals, device_notes | the orchestrator's own sweep | 37, 38, 107 |
| 161 | 24:32-35 | boundary_rationale, boundary_evidence_refs, strongest_rejected_alternative, device_notes | the orchestrator's own sweep; record reader K62 | 39, 40, 41, 74, 146 |
| 162 | 24:36-44 | a new division, so every text field | a blind reader, then the judge | 42 |
| 165 | 25:1-13 | a new division, so every text field | a blind reader, then the judge; the orchestrator's own sweep | 43, 108 |
| 168 | 25:19-23 | observed_substrate_signals | the orchestrator's own sweep | 109 |
| 170 | 25:31-33 | observed_substrate_signals | the orchestrator's own sweep | 110 |
| 172 | 25:41-46 | a new division, so every text field | a blind reader, then the judge; the orchestrator's own sweep | 44, 45, 46 |
| 173 | 26:1-2 | a new division, so every text field | a blind reader, then the judge; the orchestrator's own sweep | 44, 46 |
| 174 | 26:3-5 | boundary_evidence_refs, strongest_rejected_alternative | the orchestrator's own sweep | 75, 111 |
| 175 | 26:6-13 | observed_substrate_signals | the orchestrator's own sweep | 112 |
| 177 | 26:17-19 | observed_substrate_signals, device_notes | the orchestrator's own sweep; confirm reader C4 | 113, 130 |
| 178 | 26:20-25 | boundary_rationale, strong_or_hebrew_tags_used | the orchestrator's own sweep | 69 |
| 179 | 26:26-29 | observed_substrate_signals, device_notes | the orchestrator's own sweep | 47, 114 |
| 180 | 26:30-35 | boundary_rationale, device_notes | a blind reader; the orchestrator's own sweep | 48, 115 |
| 181 | 26:36-41 | observed_substrate_signals | record reader K64; a reader of the changed record | 147, 148 |
| 182 | 26:42-46 | strongest_rejected_alternative | the orchestrator's own sweep | 49 |
| 183 | 26:47-50 | boundary_rationale | the orchestrator's own sweep | 50 |
| 185 | 26:55-56 | strongest_rejected_alternative, observed_substrate_signals | the orchestrator's own sweep | 51, 116 |
| 186 | 26:57-58 | device_notes | a blind reader | 52 |
| 187 | 26:59-66 | boundary_rationale, strong_or_hebrew_tags_used, device_notes | the orchestrator's own sweep | 70, 117 |
| 191 | 27:3-10 | boundary_rationale, observed_substrate_signals | the orchestrator's own sweep | 53, 118 |
| 192 | 27:11-14 | boundary_rationale, boundary_evidence_refs, observed_substrate_signals | the orchestrator's own sweep; a scan, and confirm reader C4 | 119, 131 |
| 194 | 27:21-23 | observed_substrate_signals | the orchestrator's own sweep | 120 |
| 195 | 27:24-26 | boundary_evidence_refs, observed_substrate_signals, device_notes | the orchestrator's own sweep | 54, 55 |
| 196 | 27:27-31 | observed_substrate_signals | the orchestrator's own sweep | 121 |
| 199 | 27:45-50 | boundary_rationale, strong_or_hebrew_tags_used, device_notes | the orchestrator's own sweep | 56, 71 |
| 200 | 27:51-54 | boundary_rationale, device_notes | the orchestrator's own sweep | 57, 58 |
| 203 | 27:62-66 | strong_or_hebrew_tags_used, device_notes | the orchestrator's own sweep | 72 |
| 205 | 28:9-10 | observed_substrate_signals | the orchestrator's own sweep | 122 |
| 206 | 28:11-15 | observed_substrate_signals | the orchestrator's own sweep | 123 |
| 207 | 28:16-20 | boundary_rationale, strongest_rejected_alternative, observed_substrate_signals, device_notes | the orchestrator's own sweep | 59, 60, 61, 62, 124 |
