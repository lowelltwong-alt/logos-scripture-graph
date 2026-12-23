# Mark: notes for whoever reads this book's chunks later

Process LEAN_BOOK_PROCESS.v1 (OW-49). 121 chunks over 678 WEB verses, rows sha256 `4464980a9ae3d984f9157cdb17241e9232332b8c7e9d2cc55a191b02056aa540`. Not closed when this was written.

**What "confirmed" means here, and what it does not.** Two fresh readers passed 92 rows: the 64 that were changed, their neighbours, and any row where a change was refused. The other 29 rows didn't change after the two full reads.
Every reader and judge is a Claude model, and nobody outside the project has read this division. A row says why the text was divided there. It doesn't say what the passage teaches.

| Step | Who | Result |
|---|---|---|
| 1 Text check, strategy, word layer | claude-opus-5-5 lanes | Byzantine text (RP) first, SBLGNT second, English WEB; `book_strategy_Mark.md`, `strategy_plan_Mark.json`; the checks and reviews are in `phase0_records/` |
| 2 Writers | claude-opus-5-5, 11 parts (OW-25, OW-48) | 121 rows |
| 3 Checks | scripts | tiling exact; the validator suite, the repeated-wording check, 727 statements of place and 541 about paragraph marks were tested; what was wrong went onto the fix list |
| 4 Two full readers, each working alone | Fable (claude-fable-5-2) and Sonnet (claude-sonnet-5-5) | Fable asked for changes in 3 rows and Sonnet in 1; they disagreed about two boundaries |
| 5 Judge | Fable (claude-fable-5-2) | 11:1-7 and 11:8-11 joined; 13:1-4 divided after 13:2 |
| 6 Fix pass | claude-opus-5-5 | 71 changes in 64 rows: 3 asked for by the review, 68 by the coordinating session's own sweep; boundaries changed only as the judge ruled |
| 7 Confirm pass | Sonnet, two fresh readers | **pass**: 92 of 92 rows, 71 of 71 changes settled |
| 8 Record of the hard decisions | Written by claude-opus-5-5; read in two rounds by four fresh Sonnet readers; then a newcomer given only the index | 97 hard decisions. **All four readers gave the write-up the verdict fail**, and none of them called a boundary wrong. Round one graded 100 reasons, all real, and found 61 faults in the write-up; all are corrected. Round two read the 69 entries that had changed: 68 reasons real and one thin, and 59 findings, of which 12 were followed and 47 were not, each with its reason (`decision_trail/trail_reader_test.v1.json`). Two newcomers tried to find the hardest decision and its reason. The first reached 6:30 in four steps, one more than allowed, because our brief gave it one file more and counted reading it. The second, with only the index and the lookup script, needed three: passed. |
| 9 Close | `checks/lean_close_book.py` | written after these notes: the result is in its receipt, `receipts/Mark_lean_close.json` |

Confidence: high 29, medium 64, medium_low 27, low 1 (6:30). The hard decisions, each with a short story, are in `DISPUTES_Mark.md` and `disputes.json`; every worker run, with its instructions and launch message, is in
`decision_trail/worker_runs.v4.jsonl`; what is left for the review at the end of the campaign is in `fable_end_review/`.

## What the readers' first marks are worth

Each reader marked its own divisions before any text of our rows was shown to it. That is measured from the times in its record, not taken from its word (`decision_trail/seen_before_dividing/`). **But their papers had already named most of our breaks, so most of these marks are not independent.** This was found on 2026-12-21, after all the reads. `decision_trail/named_first.py` measured it on each reader's own record, up to the moment it saved its division of a part. Five things showed them our breaks:
- **The book plan, by far the most.** Before they marked anything from 2:1 on, the Fable reader had read its sections 3 and 5 to 7. The Sonnet reader and both confirm readers had read all of it.
- **An example of the answer's form** in both full readers' briefs, by our mistake: 7:30/7:31, 8:9/8:10 and 8:13/8:14. A second example ended at 8:21/8:22.
- **The list of their eleven parts,** which showed the ten breaks where the parts meet and how many rows each part had.
- **The word "(context)"** in the confirm readers' pages, beside the verses outside each stretch. It began or ended exactly at a break of ours.
- **The rows of earlier parts,** which now and then name a verse range further on.

The count is strict: a break counts as shown when any of these wrote it as a break, or gave it as the start or end of a verse range, even in a list of evidence. A verse number alone doesn't count.

| Both full readers | Breaks | Both drew first | Both drew, neither unsure | Neither drew |
|---|---|---|---|---|
| All | 120 | 87 (72%) | 66 | 15 |
| Named in a paper of one or both | 76 | 62 (82%) | 47 | 4 |
| Named in no paper of either | 44 | 25 (57%) | 19 | 11 |

| Each reader alone, 2:1 to the end | Breaks | Drew | Unsure only | No mark |
|---|---|---|---|---|
| Fable: named in the plan | 66 | 57 (86%) | 9 | 0 |
| Fable: not named in the plan | 44 | 34 (77%) | 7 | 3 |
| Sonnet: named in the plan | 74 | 65 (88%) | 4 | 5 |
| Sonnet: not named in the plan | 36 | 20 (56%) | 8 | 8 |

| The two confirm readers | Breaks | Drew | Unsure only | No mark |
|---|---|---|---|---|
| All | 98 | 74 (76%) | 21 | 3 |
| Shown in one of their papers | 73 | 62 (85%) | 11 | 0 |
| Shown in none of them | 25 | 12 (48%) | 10 | 3 |

So at most 25 of 44 can count as independent agreement of the two full readers, not 87 of 120. For the confirm readers it is at most 12 of 25, not 74 of 98. Two cautions: a break that a plan names may also be a plainer one, so the gap doesn't measure how far the naming swayed anyone; and none of this shows that a break is wrong. Of the 120 breaks, 41 were drawn first by at least one reader who had not been shown them, 65 only by readers who had, and 14 by no reader (`decision_trail/shown_breaks.v1.json` lists them). The disputes record says at every entry what had been named.

**So one more reader divided the whole book from bare text.** It was a new Claude Sonnet reader. It got the verses numbered 1 to 678, with no chapters, no capital letters, no critical signs, no plan and no rows; it read all of all three texts (measured), and Lowell chose the run on 2026-12-21. It made 92 passages where we have 121.

| Our breaks | Number | It drew | It was unsure, leaning to no break | It did not draw |
|---|---|---|---|---|
| All | 120 | 89 (74%) | 9 | 22 |
| First drawn only by readers whose papers had named them | 65 | 56 | 3 | 6 |
| First drawn by no reader | 14 | 2 | 3 | 9 |

By chance, 91 marks over the 677 places between its verses would hit about 16 of our breaks; it hit 89. Of the 44 breaks that no paper of the two full readers had named, it drew 28.

That makes 99 of 120 breaks drawn by at least one reader whose papers had not named them. **The other 21 rest on our own reasons, as far as these tests show**: 1:11/1:12, 3:21/3:22, 4:12/4:13, 4:32/4:33, 5:13/5:14, 6:16/6:17, 6:20/6:21, 6:30/6:31, 6:34/6:35, 7:8/7:9, 8:13/8:14, 9:27/9:28, 10:9/10:10, 10:27/10:28, 10:40/10:41, 13:4/13:5, 13:23/13:24, 14:21/14:22, 14:50/14:51, 14:54/14:55 and 14:59/14:60. No row was changed because of this reader; the breaks it didn't draw are a question for the end review (`fable_end_review/bare_text_reader.v1.md`). It drew two breaks that we don't have, 6:33/6:34 and 8:12/8:13, and one of the confirm readers had drawn the second too.

It never saw a capital letter. It drew 87 of our 109 breaks that stand at a capital of SBLGNT and 2 of the 11 that don't. At the 26 verses after 1:1 where SBLGNT has a capital and we have no break, it drew none, and at 7 of them it was unsure and leaned to no break. So where our rows and the printing part, it sided with our rows at every capital where we have no break, but drew only 2 of our 11 breaks that have no capital.

Its limits: it is the same model as the Sonnet full reader, and it says that printed chapter divisions came to its mind; it drew all 14 of our breaks that open a chapter. Its passages are somewhat longer than ours, 92 against 121. So it is independent of our papers, but not of what Claude models have learned. At the 22 places where it drew nothing, that is no judgment against our break, and no support for it either.

**The text pages themselves held three more hints.** SBLGNT opens 136 of Mark's 673 verses with a capital letter, probably where its paragraphs open (inferred). 109 of our 120 breaks stand at one of them, and only 26 other verses after 1:1 have one. RP opens 585 verses with a capital, so it gives no such hint.

| Drew first | At our 109 breaks with a capital | At our 11 breaks without one | At the 26 capitals where we have no break |
|---|---|---|---|
| Fable | 95 | 4 | 1 |
| Sonnet | 86 | 7 | 1 |

The one capital outside our breaks that both drew is 15:40. All 25 breaks that both drew and no paper had named are at a capital. The WEB repeats its opening quotation mark at a new paragraph inside a running speech: that is so at the head of 10 verses, and 5 of our passages open there (9:42, 13:9, 13:14, 13:28, 13:32). Of our breaks at these verses Fable drew 5 of 5 first and Sonnet 3; neither drew any of the other 5. The chapter numbers stood on the page too, and 14 of the 15 chapters after the first open at a break of ours. At the only 2 breaks with no hint that we know of (1:3/1:4 and 14:59/14:60) the two never both drew one.

So the pages gave every reader hints, and the writer too, and we can't tell how far they guided anyone. The plan forbids the WEB's capitals and quotation marks and all chapter divisions as evidence; it doesn't mention the capitals of SBLGNT. The fresh reader's papers leave out all three.

Neither full reader drew 15 of the 120 first; they kept all 15 afterwards. Both drew 15:39/15:40, where our rows have no break. The confirm readers also drew 6:5/6:6, 8:12/8:13 and 15:39/15:40, where our rows have none.

**The Sonnet full read is weak evidence on facts.** It read everything, but it looked words up in only two calls, left 66 of the 120 rows it kept without a note and asked for no factual change. Its judgement on the boundaries is worth more. Three things answer for
the gap: the Fable reader had to name on every row a statement it tested and the words it read; every changed row was read again; and statements of place, counts and paragraph marks were tested by script.

## The two boundaries that were judged, and what went wrong on the way

Lowell's order was that Fable decides where the two readers disagree on a boundary. The order of events:
1. The first judge was launched with a case file that said which division was in our rows and what each reader had marked first. That could sway a judge. It was stopped, and its ruling was sealed unread.
2. A new case was written with neutral labels, and a fresh judge ruled: join 11:1-11, divide 13:1-4 after 13:2.
3. Only then was the sealed ruling opened. It had decided both places the same way.
A second fault stayed: the judge's papers listed 13:3 under one of the book's own rules, and it said that without that rule 13:1-4 would be close. The first judge hadn't seen that list. Because of this both halves are held at medium_low, although the judge gave one of them medium.
**Both judges are the same model, and so is one of the two readers.** Their agreement counts for less than two independent voices.

## 16:9-20

Decided by Lowell on 2026-12-14 (`owner_inputs/owner_words_2026-12-14.md`): these rows are graded on boundary evidence like any other row, with a note of SBLGNT's double brackets, and the passage stays one parent section. Whether the passage belongs to
Mark is never used as a reason for a boundary, a grade or a lower confidence.

## Known limits

- One sentence is loose and was left for the end review, so that the rows that were checked are the rows that are published: 5:1-13 says that 5:14 "changes cast and scene at once", though the shore stays the same.
- 92 of the 97 hard decisions say UNAVAILABLE under what would change them, because nobody was asked. A question for the end review.
- RP and SBLGNT parse 25 shared words differently (`decision_trail/greek_disagreements.v4.json`). No boundary was found to rest on one of them.
- Where a sentence names a word without claiming to list all its places, a script listed the other places and a model read the sentence. Wording that the search didn't foresee isn't covered.
- Not in this folder: the word files built from the lexicons, and the reading packets, which hold nearly the whole of both Greek texts. `CARRY_LIST.v1.json` names what was left out and why.
- The WEB, RP and SBLGNT text files of Mark are here so that the checking scripts can run. Tested on 2026-12-23 in a copy of main plus these files, with Python set to UTF-8 (`PYTHONUTF8=1`): `mark_lib.py`, both tool tests (`_test_tools_mark.py`, `_test_marks_tools_mark.py`), `citation_sweep.py` and `run_validator_suite.py` pass.
- `check_marks.py` stops on two rows, 13:24-27 and 16:19-20. Both were read against the paragraph marks on 2026-12-23, and what they say is right.
- Four scripts don't run from this folder. `_stage_phase0_mark.py`, which made the text files, names a folder on one computer and needs the SBLGNT apparatus files. `tools/_test_ngram7_mask.py` and `tools/_test_ngram7_tags.py` need earlier copies of the search tool. `tools/_toolkit_selfcheck.py` needs the setup files of five other books; where it has them, it stops only on the number 121 in a comment of `ngram7.py`, which is Mark's own count of rows.
- **The first two readers of the record had no English text.** Our own script told them, at every verse, that the WEB doesn't print it. They graded the reasons from the two Greek texts. No entry or story names the WEB, and the statements about its paragraphs were tested by script.
- The one reason called thin is at 14:12-16. After the entry was corrected with two sentences of that reader's own, the same reader called it real when asked once more. That settles the check, but it is no independent grade, and the reader says so too (`review/r1/record_K4_out/later_answer_K4.json`).
- Three findings of the last reader call something false that is true. The fault was in the packet: a script gave one field the label of another. The marks stay as given.
- Those first two readers used different rules for what is still open. One counted a first doubt that a reader dropped after reading the reasons; the other didn't, and took back seven findings to hold to one rule (`review/r1/record_K2_out/withdrawn.json`).
- Four more questions about wording and four about how the readers divided stand in `fable_end_review/open_questions.v1.md`, points G to N.
- Many files hold the local Windows account name in folder paths.

## Source and licence of the grammatical parsing

The grammatical parsing quoted for words of the SBL edition comes from MorphGNT: SBLGNT Edition, version 6.12 (J. K. Tauber, ed., 2017; https://github.com/morphgnt/sblgnt), licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). The codes are quoted unchanged.
