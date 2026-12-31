# Packet N2: the changed lines of the notes for Acts, the opening of its page of hard decisions, and the records behind them

Read BRIEF.md first. "001" to "154" are the passages. "counted" means that the script that made this packet counted it in the file named. "[E5 E7]" after a number says where to look first; other letters may matter too. File digests are of the text with plain line endings, and long ones are cut to 12 or 16 characters.

# PART 1: THE NOTES (NOTES.md, draft v4), whole and in order

Lines with an S-number changed since the first draft and are yours to judge. Lines that begin with "same" did not change; they are here for the context.

same 1| # Acts: notes for whoever reads this book's chunks later
-- line 3:
S001 [E1 E16 E21] Process LEAN_BOOK_PROCESS.v1 (OW-49).
S002 [E1 E16 E21] 154 chunks over 1,004 WEB verses, rows sha256 `7072d9c1cd0585e84dc7e0c790e8e9edb1a14397b472f59117f3c1c28873ceac`.
S003 [E1 E16 E21] This is the first division of Acts, chunking version 1; a later version may divide otherwise.
S004 [E1 E16 E21] The book was not yet closed when these notes were written.
S005 [E1 E16 E21] The closing receipt says when it was.
-- line 5:
S006 [E2 E16] **One check is NOT MET.**
S007 [E2 E16] A new reader, given only the index and the lookup script, must find one of the three hardest decisions, and why it was made so, in three lookups or fewer.
S008 [E2 E16] Two readers tried, one after the other.
S009 [E2 E16] Both found the right passage (7:1-8) and explained it, and both used four lookups.
S010 [E2 E16] What failed is the number of lookups, not the finding.
S011 [E2 E16] Both attempts are kept whole in `decision_trail/find_tests/`.
S012 [E2 E16] The limit was not changed and no third reader was sent.
-- line 6:
S013 [E3 E4] Lowell, the owner of the project, authorized Acts to close with this one check recorded as NOT MET.
S014 [E3 E4] The full words, and what the permission depends on, are in `fable_end_review/routed_items.find_test.v1.jsonl`.
S015 [E3 E4] It covers this check and this book only; every other requirement still had to be met.
S016 [E3 E4] No exception was built into any script.
S017 [E3 E4] The closing script doesn't ask about this check, so its own receipt is silent about it: read `close/receipt_sidecar.v1.json` with it.
S018 [E3 E4] The end review looks at the check again (`Acts-FIND-TEST`, campaign candidate 168).
-- line 8:
S019 [E5 E6] **What "confirmed" means here, and what it does not.**
S020 [E5 E6] Two readers, each working alone, read all 154 rows.
S021 [E5 E6] After that, 128 rows were changed.
S022 [E5 E6] The closing script asks that each changed row, and the row on either side of it, was checked in its final form: 150 rows.
S023 [E5 E6] No one reader checked them all.
S024 [E5 E6] A script joined it from three kinds of reading, and its record, `close/confirm.final.v2.json`, says for each row which kind it had:
-- line 9:
S025 [E5 E6] - **129 rows**, the 128 changed ones and one unchanged neighbour, 5:27-32: four fresh readers checked them against the change list.
S026 [E5 E6] They judged the wording and were not asked about the boundaries.
-- line 10:
S027 [E5 E7] - **2 unchanged neighbours, 7:51-53 and 15:36-41**: a fifth fresh reader checked every statement and both edges of each.
-- line 11:
S028 [E5] - **19 unchanged neighbours**: no confirm reader tested them.
S029 [E5] They rest on the two full readers, who had read these same rows and kept each one, and on a further reader who read three fields of each.
-- line 12:
S030 [E5 E6 E12 E14 E24] The joined verdict is "pass", and it covers that one thing.
S031 [E5 E6 E12 E14 E24] It does not mean that no fault was found.
S032 [E5 E6 E12 E14 E24] 22 statements that a reader called false still stand in 18 rows, two of them in 15:36-41, where the fifth confirm reader had called nothing false.
S033 [E5 E6 E12 E14 E24] Two points of wording were left for the end review (13:20, and one in 10:17-23).
S034 [E5 E6 E12 E14 E24] All 27 readers who checked the reasons gave the write-up the verdict "fail"; its faults were then corrected or answered (see below).
same 13| Every reader and judge is a Claude model, and nobody outside the project has read this division. A row says why the text was divided there. It doesn't say what the passage teaches.
same 15| | Step | Who (model as measured) | Result |
same 16| |---|---|---|
same 17| | 1 Text check, strategy, word layer | claude-opus-5-5 lanes | Byzantine text (RP) first, SBLGNT second, English WEB; `book_strategy_Acts.md`, `strategy_plan_Acts.json`; the checks and reviews are in `phase0_records/` |
same 18| | 2 Writers | claude-opus-5-5, 12 parts, and one repair run for statements about signs, places and counts | 154 rows; two parts needed a second sitting |
same 19| | 3 Two full readers, each working alone | Fable (claude-fable-5-2) and Sonnet (claude-sonnet-5-5), three parts each | Both asked for the speech of Stephen to open at 7:1 instead of 7:2, and both called one word number at 20:37 wrong. Fable alone asked for a correction of fact in 20:28-35 and wanted 21:37-39 joined to 21:40-22:5 |
same 20| | 4 Judge | Fable (claude-fable-5-2) | One contested seam, 21:39/21:40: the break stays, at medium_low |
same 21| | 5 Fix pass | claude-opus-5-5, three lanes, and scripts | 128 rows changed; one break moved, from 7:1/7:2 to 6:15/7:1 |
-- line 22:
S035 [E5 E6 E7] | 6 Confirm pass | Sonnet (claude-sonnet-5-5), four fresh readers, two of them with a second sitting; later a fifth (claude-sonnet-5-6) for two unchanged neighbours | The four checked 129 rows and flagged 5 sentences. Four came from a fault of a script: three were set right and confirmed in the second sittings, and one (13:20) went to the end review. The last, a question of wording, also went to the end review. The fifth reader found 89 statements true and none false, was unsure of 2, and found all four edges right |
-- line 23:
S036 [E13 E14 E17] | 7 Record of the hard decisions | Written by claude-opus-5-5 (four entries later by claude-opus-5-6); checked by readers of claude-sonnet-5-5 and claude-sonnet-5-6 | 141 passages written up. **Every reader who graded the write-up gave it the verdict fail**; see below |
-- line 24:
S037 [E2] | 8 A newcomer finds a hard decision | claude-sonnet-5-6, twice | **NOT MET**: four lookups each time, limit three (`decision_trail/find_tests/`) |
-- line 25:
S038 [E4 E16] | 9 Checks before the close | scripts | Validator suite on a copy of the rows: GREEN. Trail check: one item not met, the find test, and no other. Closing script, dry run: 22 of 22 gates met |
-- line 26:
S039 [E16] | 10 Close | the closing program | Run after these notes were written; its receipt has the result |
-- line 28:
S040 [E1 E11 E17 E24] Confidence: high 19, medium 82, medium_low 53, low 0.
S041 [E1 E11 E17 E24] The rows are in `fix_pass/applied/rows_after_fix_lanes.v3.jsonl`.
S042 [E1 E11 E17 E24] The hard decisions, each with a short story, are in `disputes.json`; `DISPUTES_Acts.md` is the same on one page, hardest first.
S043 [E1 E11 E17 E24] Every worker run, with its measured model, instructions and launch message, is in `decision_trail/worker_runs.v4.jsonl` (104 runs); `worker_runs.v5.jsonl` is the same list with the second reader of these notes added.
S044 [E1 E11 E17 E24] What is left for the review at the end of the campaign is in `fable_end_review/` (204 lines; 3 of them were settled by the fix pass and say so).
S045 [E1 E11 E17 E24] 13 passages have no entry among the hard decisions: 1:12-14, 3:1-10, 7:51-53, 10:34-43, 10:44-48, 11:27-30, 15:22-29, 16:11-15, 17:16-21, 18:12-17, 20:7-12, 22:22-29, 28:7-10.
same 30| ## How to look something up
same 32| The index `decision_trail/index/decision_index_Acts.v1.jsonl` is read with `campaign/decision_index/show_decision.py`. Without a passage it lists the hardest decisions; with `--unit M8-Acts-028` it shows one passage: what was decided, why, the rival, and what is still open. Two of its labels can mislead:
same 33| - In the longer view (`--trail`), every question sent to the end review is headed "left open", also one that the fix pass has settled. The answer stands on the next line.
same 34| - The page of one passage may show questions that also concern its neighbour.
same 36| ## What the readers' first marks are worth
same 38| Each full reader divided a stretch of text before opening any row of ours or the book plan. Their Greek was in small letters only. The table compares those first marks with our breaks.
same 40| | | Breaks | Sonnet drew | Fable drew | Both drew | Neither drew |
same 41| |---|---|---|---|---|---|
same 42| | Rows as the readers got them | 153 | 104 | 98 | 89 | 40 |
same 43| | Rows now, after the one move | 153 | 105 | 99 | 90 | 39 |
same 45| Sonnet met 10:17 in two of its text files. It made a break there in one and marked the place unsure in the other. It is counted as drawn; without it Sonnet's figure is one lower.
same 47| **39 of our breaks were drawn first by no reader.** After reading our reasons both readers kept 38 of them, and the reasons may have swayed them; Fable asked for the break at 21:40 to go (see below). At 17 of them both had marked the place unsure, at 15 one had, and at 7 neither had: 8:18, 11:4, 11:11, 13:32, 22:6, 23:16, 23:31. All 39 begin at: 1:6, 2:29, 3:17, 5:33, 7:23, 7:30, 8:9, 8:18, 8:36, 11:4, 11:11, 12:6, 12:12, 12:18, 12:25, 13:26, 13:32, 13:38, 15:13, 16:25, 18:5, 19:11, 19:28, 19:35, 20:22, 20:28, 20:36, 21:15, 21:31, 21:40, 22:6, 22:17, 23:6, 23:16, 23:31, 25:6, 26:9, 26:19, 27:33. Each is an open question for the end review.
same 49| **Four breaks that both readers drew are not ours**: 9:31, 12:20, 13:1 and 24:24. Eight more were drawn by Sonnet alone: 4:36, 5:40, 12:24, 14:27, 15:3, 15:5, 21:10, 23:11. All stand as open questions too.
same 51| What could have shown them our breaks:
-- line 52:
S046 [E9] - **The edges of their text files** (`decision_trail/readers/places_for_the_parent.v1.json`).
S047 [E9] Each file began 3 to 5 verses after one of our breaks and ended 2 to 4 verses after another.
S048 [E9] Both readers drew 61% of the 23 breaks near an edge and 58% of the others, so this shows no strong effect.
S049 [E9] Because a reader could have guessed them from the pattern, the record does not count these 23 as independent agreement, though the table above includes them.
S050 [E9] No reader made a break at a file's first verse.
-- line 53:
S051 [E9] - **Nothing pointed them to a break at 7:1.**
S052 [E9] A script looked through everything each reader had been given before it divided the text (`decision_trail/readers/seven_one_not_shown.v1.json`).
same 54| - **SBLGNT's capitals were taken out of their text.** SBLGNT prints a capital letter where it begins a sentence group of its own (inferred), and our writers saw those capitals. Of our 135 breaks at such a capital both readers drew 86 (64%). Of our 18 without one they drew 3 (17%). Of the 71 capitals where we have no break they drew 5 (7%). These counts are from the rows before the move at 7:1.
-- line 56:
S053 [E11] How close each reader called the boundaries of each of the 154 passages, Sonnet first: clear / clear 8, clear / close 7, close / clear 7, close / close 81, close / very close 26, very close / close 9, very close / very close 16.
same 58| ## The break that moved: 7:1
same 60| The rows first put 7:1, the high priest's question, at the end of the passage before (6:8-7:1) and opened Stephen's speech at 7:2, where the speaker changes. Both readers had drawn the break at 7:1 before they saw that. Both then asked for the change, because Stephen's reply names no speaker and leans on the question. Both said that the other end, 7:8/7:9, holds. The passages are now 6:8-15 and 7:1-8, both at medium_low as before. Still open for the end review: 7:1 or 7:2, and the breaks at 7:8/7:9 and 7:34/7:35.
same 62| ## The break that was judged: 21:39/21:40
-- line 64:
S054 [E8 E24] Fable wanted 21:37-39 and 21:40-22:5 as one passage; Sonnet kept them apart.
S055 [E8 E24] A fresh Fable judge divided the text itself first and did not cut there, but marked the place unsure.
S056 [E8 E24] It then set 24:10 and 26:1, where Acts opens a speech in a like form (though with no request before it, as 21:39 has), beside 21:40, and ruled that the break stays, at medium_low.
S057 [E8 E24] It also leaned on a like repeated word across 22:5/22:6, a break it called undisputed, though neither reader had drawn it on their own.
S058 [E8 E24] **The judge is the same model as the reader who asked for the join.**
S059 [E8 E24] It ruled against that reader, but its own first division leaned the same way.
S060 [E8 E24] The place is on the end-review list with that fact.
same 66| ## Verses that the texts print differently
same 68| - 8:37 and 15:34: none of our three texts prints them. No row names them. The passages 8:36-40 and 15:30-35 run across the gaps.
-- line 69:
S061 [E10] - 24:7: RP has it only in a separate file (our working copy of RP adds it), SBLGNT has no such verse, and WEB keeps an empty marker.
S062 [E10] The row for 24:1-9 quotes it to disclose it, never as a reason.
S063 [E10] The word layer has no grammar data for its 13 words (`decision_trail/acts_24_7_word_data.v1.md`).
same 70| - 19:41: SBLGNT prints these words at the end of its 19:40.
same 71| - 28:29: SBLGNT doesn't print it. RP and WEB do, and **28:23-29 ends there**: the visitors leaving at 28:29 is one of the reasons for that end. In SBLGNT the same break would stand after 28:28.
same 72| - RP and SBLGNT parse 23 shared words differently (`decision_trail/acts_greek_parse_disagreements.v2.json`). Each was checked: no boundary rests on one of them.
-- line 74:
S064 [E12] ## Twenty-two statements in the rows that a reader called false
-- line 76:
S065 [E12 E7] They stand in 18 rows.
S066 [E12 E7] **The rows were not changed**, so that the rows that were read are the rows that are published.
S067 [E12 E7] Each one is set right in the entry of its passage in `disputes.json` and is a question for the end review.
S068 [E12 E7] None of the readers asked for a different break because of them.
S069 [E12 E7] Readers can differ: of the two in 15:36-41, the fifth confirm reader was unsure of the first and called the sentence with the second true.
S070 [E12 E7] The full list is `fix_pass/row_statements_called_false.v4.json`.
same 78| | Passage | The row says | The reader says |
same 79| |---|---|---|
same 80| | 14:8-18 (075) | A new cast and place give the onset | The cast is new, but the place is not: Lystra is named at 14:6 and the preaching of 14:7 is there; 14:8 only narrows the setting. The onset rests mainly on the new cast. |
same 81| | 14:21-28 (077) | What is done on the way is care for people already won | At 14:25 they speak the word in Perga, where no preaching had been recorded. |
-- line 82:
S071 [E12 E7] | 15:36-41 (083) | he does there what 15:36 had proposed | 15:36 proposes the cities where they had proclaimed the word; Syria and Cilicia at 15:41 are not those cities (Cilicia is not in the earlier journey). |
-- line 83:
S072 [E12 E7] | 15:36-41 (083) | 15:41 goes on from 15:40 with the same unnamed subject | 15:40 names its subject, Paul. |
same 84| 20:22-27 (111): (a row of the same table, unchanged; its two texts are in E12)
same 85| 20:28-35 (112): (a row of the same table, unchanged; its two texts are in E12)
same 86| 21:1-6 (114): (a row of the same table, unchanged; its two texts are in E12)
same 87| 23:6-11 (126): (a row of the same table, unchanged; its two texts are in E12)
same 88| 23:31-35 (130): (a row of the same table, unchanged; its two texts are in E12)
same 89| 24:1-9 (131): (a row of the same table, unchanged; its two texts are in E12)
same 90| 24:1-9 (131): (a row of the same table, unchanged; its two texts are in E12)
same 91| 24:10-21 (132): (a row of the same table, unchanged; its two texts are in E12)
same 92| 25:6-12 (135): (a row of the same table, unchanged; its two texts are in E12)
same 93| 25:23-27 (137): (a row of the same table, unchanged; its two texts are in E12)
same 94| 26:9-18 (139): (a row of the same table, unchanged; its two texts are in E12)
same 95| 27:27-32 (146): (a row of the same table, unchanged; its two texts are in E12)
same 96| 27:27-32 (146): (a row of the same table, unchanged; its two texts are in E12)
same 97| 27:39-44 (148): (a row of the same table, unchanged; its two texts are in E12)
same 98| 27:39-44 (148): (a row of the same table, unchanged; its two texts are in E12)
same 99| 28:1-6 (149): (a row of the same table, unchanged; its two texts are in E12)
same 100| 28:11-16 (151): (a row of the same table, unchanged; its two texts are in E12)
same 101| 28:30-31 (154): (a row of the same table, unchanged; its two texts are in E12)
same 103| ## The write-up of the hard decisions, and what its readers found
-- line 105:
S073 [E13 E24] - Before the graders, six runs of claude-sonnet-5-5 (CD1 to CD6) compared the write-up with its sources (`decision_trail/confirm/`).
S074 [E13 E24] They asked whether the record bears each statement out, not whether the reason is good.
S075 [E13 E24] The first four read 514 written fields and flagged 81.
S076 [E13 E24] Most of those flags came from a mistake of ours: the first papers left out the two readers' own evidence.
S077 [E13 E24] We checked every flag and corrected the real mistakes.
S078 [E13 E24] The fifth run then read 103 flagged or listed fields again and flagged 4; two of these were real mistakes (8:1-3 and 14:19-20) and were corrected.
S079 [E13 E24] The sixth read the last 4 changed fields and flagged 1 (10:9-16), which is on the end-review list.
-- line 106:
S080 [E14 E11] - 26 readers graded the reasons of 143 passages (one more, P1, tried the method on four passages first; those grades are kept apart): the 141 with an entry, and two without (1:12-14 and 10:34-43).
S081 [E14 E11] 122 were real, 9 thin and 12 false at first.
S082 [E14 E11] Together with P1 and four readers of the prose they made 325 findings; 33 were not followed, each with its reason (`decision_trail/trail_reader_test.v1.json`, which also lists thirteen changes that came from rulings or from us).
-- line 107:
S083 [E14 E24] - After the corrections, 16 of the same readers looked again at 20 of the 21 thin or false ones. 19 are now called real.
S084 [E14 E24] One, 24:10-21, is still thin and is on the end-review list.
S085 [E14 E24] The last of the 21, 2:42-47, was settled by following its reader's own words.
same 108| - The readers saw several versions of the record, and none graded all of it on one version.
-- line 109:
S086 [E14 E15] - A separate wording check by another Claude reader (claude-sonnet-5-6), which grades nothing, called six sentences hard to read (in 014, 037, 071, 119, 121 and 130).
S087 [E14 E15] They were replaced in its own words, and nobody has read those six since.
-- line 110:
S088 [E14 E15] - After the first of the two newcomers' tests, nine more sentences were corrected, all about 7:1 or 7:2 and 7:8/7:9: they still called the break at 7:1 open as if it had not moved.
S089 [E14 E15] One separate check by another Claude reader (claude-sonnet-5-6), which grades nothing, found no fault.
same 111| - Four of these readers (K4, K5, K6, K8), and two of the four who read only the prose (V1, V2), were cut short in some parts by the length of their own reading. Those parts don't count and were read again by others.
same 112| - Two readers (K25 and K29) broke a rule of their brief. Their work stands by a ruling, each with a receipt.
same 113| - 34 entries say UNAVAILABLE under what would change the decision.
same 115| ## Known limits
-- line 117:
S090 [E18] - **Who has read these notes.**
S091 [E18] One reader read the whole first draft (claude-sonnet-5-6; 8 faults, all corrected).
S092 [E18] The lines changed since then were written by claude-opus-5-6.
S093 [E18] A second fresh reader checked those lines and the opening paragraphs of `DISPUTES_Acts.md` against the evidence: [the second reader's result goes here].
same 118| - **The third fix lane ran twice.** The first run was refused, because it had not read its instructions whole. The second counts. The two differ in 13 items: 6 that the first run fixed and the second left (rows 023, 024, 031, 063, 085, 107), and 7 that they fixed in different words. The confirm readers judged the six against their verses.
same 119| - **A script damaged four sentences.** It rewrote 112 sentences about SBLGNT's critical signs (`fix_pass/confirm/v2/sign_sentences.jsonl`), and in four rows (008, 068, 113, 120) it doubled or lost words. The confirm readers found all four, and a search over all 154 rows found only one more, a harmless repeat in row 043. Three were set right; the one in 068 (13:20) is on the end-review list.
same 120| - Many files hold the local Windows account name in folder paths.
-- line 122:
S094 [E19] ## What is not in this folder
-- line 124:
S095 [E19] `CARRY_LIST.v1.json` lists every published file of the book with its digest, says how many files were left out and for which reason, and names each left-out file that a published file cites. These stay out:
-- line 125:
S096 [E19 E21] - the papers that the readers and writers were given, because together they hold nearly the whole of both Greek texts; the scripts that made them are here;
-- line 126:
S097 [E19 E22] - the word files built from the lexicons, and every other file that holds lexicon entries;
-- line 127:
S098 [E19] - the writers' working files that no record names, trial files that were never sent, and earlier copies kept when a file was replaced;
-- line 128:
S099 [E19] - the orchestrating session's own scratch files and run log, and saved copies of them.
-- line 130:
S100 [E20] ## Which scripts run from the repository
-- line 132:
S101 [E20 E21] Tested on 2026-12-30 (UTC) in a copy of main plus the files listed in `CARRY_LIST.v1.json`, with Python set to UTF-8 (`PYTHONUTF8=1`).
-- line 133:
S102 [E20] - These pass there: the check of the rows (`tools/run_validator_suite.py`), of the verse cover (`tools/check_tiling.py`), of the quotations (`tools/check_web_quotes.py`, `p0_scripts/check_all_quotes_acts.py`) and of the strategy; and the tests `_test_tools_acts.py`, `_test_marks_tools_acts.py` and `_test_ngram7_mask.py` in `tools/`.
S103 [E20] The closing program's dry run meets 22 of 22 gates.
-- line 134:
S104 [E20] - These notes, their figures and `close/receipt_sidecar.v1.json` come out the same, byte for byte, when their scripts are run there.
-- line 135:
S105 [E20] - Three scripts in `tools/` list wording for a person to look at, and stop with an error code whenever the list isn't empty: `check_marks.py` (9 places), `check_register.py` (1) and `check_universals.py` (186 of 262 claims).
S106 [E20] `p0_scripts/check_mark_claims_acts.py` passes, but leaves 34 of 994 claims about punctuation marks for a person to read.
-- line 136:
S107 [E20 E21] - The tools in `campaign/decision_index/` serve every book and weren't on main that day.
S108 [E20 E21] `show_decision.py`, the index, `DISPUTES_Acts.md` and the check of the decision record need them.
S109 [E20 E21] They were added to the copy for the next three points.
-- line 137:
S110 [E20 E16] - The check of the decision record then finds eight things missing. One is the find test.
S111 [E20 E16] The other seven are five files that Acts' records name and that belong to other books or to the lexicon tools: `lexical_layer.py`, `gen_toolkit_rom.py`, `_test_tools_rom.py`, `greek_lib.py` and `spec_t1.py`.
S112 [E20 E16] In the working folder, where those are, only the find test is missing.
-- line 138:
S113 [E20 E2] - **The index comes out slightly different there.**
S114 [E20 E2] The published index was built in the working folder.
S115 [E20 E2] There the index program also read 69 made-up test files in the scratch folder as if they were earlier versions of the book, and for that reason it set 9 questions about 8 passages aside, in `unplaced_records_Acts.v1.jsonl`, as records whose place is uncertain.
S116 [E20 E2] The lookup script still points to them at those 8 passages.
S117 [E20 E2] Without the test files the program ties all 9 to their passages.
S118 [E20 E2] The published index was kept, because both find tests used it.
-- line 139:
S119 [E20] - `DISPUTES_Acts.md` comes out there with the same words, but three of its passages stand at another place in the order (5:27-32, 21:1-6 and 28:17-22), because the order comes from the index.
-- line 140:
S120 [E20] - These don't run from the repository alone.
S121 [E20] `close/mk_confirm_final_acts.py` and its test `close/adv_confirm_acts.py` need the papers the confirm readers were given and the coordinating session's rulings.
S122 [E20] `p0_scripts/integrity_acts.py` needs the run log.
S123 [E20] `tools/_toolkit_selfcheck.py` needs files of John and Daniel.
S124 [E20] In the working folder, where all of these are, they pass.
S125 [E20] Some tests of single tools in `fix_pass/tools/`, `p0_scripts/` and `tools/` need left-out files too and were not tried in the copy.
-- line 141:
S126 [E20] - About 700 scripts are here.
S127 [E20] Roughly 200 of them name a folder on one computer and may not run elsewhere without a change.
same 143| ## Source and licence of the grammatical parsing
same 145| The grammatical parsing quoted for words of the SBL edition comes from MorphGNT: SBLGNT Edition, version 6.12 (J. K. Tauber, ed., 2017; https://github.com/morphgnt/sblgnt), licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). The codes are quoted unchanged.
-- line 147:
S128 [E22] ## Source of the word meanings
-- line 149:
S129 [E22] 65 of the 154 rows and 8 of the write-ups in `disputes.json` name a dictionary, G. Abbott-Smith's *A Manual Greek Lexicon of the New Testament* (1922). They name no other.
S130 [E22] The text used is the file `abbott-smith.tei.xml` of https://github.com/translatable-exegetical-tools/Abbott-Smith.
S131 [E22] It is in the public domain according to that project's README; the file itself carries no licence statement.

# PART 2: DISPUTES_Acts.md, everything above its first passage

-- line 1:
S132 [E1] # Acts: the hard decisions, and why they went the way they did
-- line 3:
S133 [E1 E2 E11 E14 E17] The book of Acts is divided into 154 passages.
S134 [E1 E2 E11 E14 E17] Claude Opus 5.5 wrote them.
S135 [E1 E2 E11 E14 E17] Two reviewers, Claude Sonnet 5.5 (“the Sonnet reader” below) and Claude Fable 5.2 (“the Fable reader”), then each read the whole book alone.
S136 [E1 E2 E11 E14 E17] This page lists the 141 passages where the choice was hard: our confidence is medium low, the lowest grade given in this book; a reader objected; a reader first divided the text differently, could go either way or called the boundary very close; a boundary moved; or a question about the passage was sent on.
S137 [E1 E2 E11 E14 E17] They stand hardest first, in the order the campaign's index gives them.
S138 [E1 E2 E11 E14 E17] The other 13 are in the rows file with their reasons.
S139 [E1 E2 E11 E14 E17] What was done with this book, step by step, is in `NOTES.md`.
-- line 5:
S140 [E1] **Our confidence.**
S141 [E1] It is high for 19 passages, medium for 82 and medium low for 53.
-- line 7:
S142 [E5 E9 E8] **What moved.**
S143 [E5 E9 E8] One break: Stephen's speech now opens with the high priest's question at 7:1, no longer at 7:2, so the passages are 6:8-15 and 7:1-8.
S144 [E5 E9 E8] Both readers had drawn that break before they saw ours, and both asked for it.
S145 [E5 E9 E8] The coordinating session (Claude Opus 5.5) ruled it.
-- line 9:
S146 [E8 E9] **What a judge ruled.**
S147 [E8 E9] The Fable reader wanted 21:37-39 joined to 21:40-22:5; the Sonnet reader kept them apart.
S148 [E8 E9] A fresh run of Claude Fable 5.2 ruled that the break at 21:39/21:40 stays, at medium low.
S149 [E8 E9] The judge is the same model as the reader who asked for the join, so its ruling is weaker evidence than a third model's would be.
-- line 11:
S150 [E5 E8] In all the other passages the writer's boundaries stood after both readers had weighed them.
-- line 13:
S151 [E9 E11] **What the readers' first marks are worth.**
S152 [E9 E11] Each reader divided the text for itself before it opened our rows.
S153 [E9 E11] Of our 153 breaks the Sonnet reader had drawn 105, the Fable reader 99, both 90, and neither 39.
S154 [E9 E11] Both drew 4 that we do not have: 9:31, 12:20, 13:1 and 24:24.
S155 [E9 E11] `NOTES.md` says what could have shown them our breaks.
-- line 15:
S156 [E12 E5] **Statements in the rows that a reader called false.**
S157 [E12 E5] There are 22, in 18 passages.
S158 [E12 E5] The rows were not changed, so that the rows that were read are the rows that are published.
S159 [E12 E5] Each such statement is shown at its passage below, with what the reader said against it, and is a question for the end review.
S160 [E12 E5] No reader asked for a different break because of them.
-- line 17:
S161 [E24 E11] **What is open.**
S162 [E24 E11] 113 of these passages have a question on the list for the review of the whole book at the end of the campaign (`fable_end_review/`, 204 items, 3 of them already settled in the fix pass and marked so).
S163 [E24 E11] Under “What would change it”, 34 passages say UNAVAILABLE: nobody on record had said what would change the decision, and we did not make an answer up.
-- line 19:
S164 [E2 E3] **One check is not met.**
S165 [E2 E3] A new reader, given only the index and the lookup script, must find one of the three hardest decisions, and why it was made so, in three lookups or fewer.
S166 [E2 E3] Two readers tried; both found it and both used four lookups.
S167 [E2 E3] The limit stands and the check is recorded as not met; `NOTES.md` says on whose word the book may close with it.
-- line 21:
S168 [E12] Every side's own words are in `disputes.json`.

# PART 3: THE EVIDENCE

## E1. The 154 rows, the verse count, the strategy
From: sp_durable/Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl (sha256 7072d9c1cd0585e8…)
From: sp_durable/Acts/verse_inventory.json (sha256 5c62c3a6e173893f…)
counted: rows 154; whole sha256 of the file 7072d9c1cd0585e84dc7e0c790e8e9edb1a14397b472f59117f3c1c28873ceac; confidence {"medium_low": 53, "medium": 82, "high": 19}
verse_inventory.json, top: {"book": "Acts", "total_verses": 1004, "numbering_face": "WEB", "numbering_face_basis": "MEASURED, not asserted: every per-chapter count in this file is the WEB count parsed from the pinned WEB member and equals greek_lib.load_web()'s count for the same chapter. Divergent chapters against RP/SBL: [19, 24, 28] (web_greek_verse_check.json). Declared at staging under the Ezek #e13 ruling R2, which the Daniel staging script omitted and had to amend.", "numbering_face_obligation_on_consumers": "Any tool that does verse arithmetic from these counts MUST assert the face it expects rather than infer it. Adjacency near a divergent chapter computed on the wrong face is simply the wrong verse, and the consumer cannot detect it.", "declared_at": "2026-12-09T18:39:46.054800+00:00"}
strategy file, first lines: # Acts book strategy (Phase 0, lane S, attempt acts_strategy_a1, execution acts_strategy_a1#e1) / Face: WEB. Witnesses (OW-31): RP (Robinson-Pierpont Byzantine Textform) is primary, SBLGNT secondary, and the WEB is the English face. Model: claude-opus-5-5. grader_role: controlling agent, grader_fallback (OW-25), a recorded downgrade from the Fable role, not an equivalence. Authority: OW-48. / Version a2 (lane A2, attempt acts_strategy_a2_a1, execution #e2, 2026-12-09; fix-up round 1 under OW-40): a1 corrected by the 18 exact corrections of blind checks C1 (8) and C2 (10), each applied by make_a2_acts.py from the check's own JSON and count-asserted; by working answers on C1 D01, D08 and D11 a … (cut here by the script; 1350 characters in the file)
passages: 001 1:1-1:5; 002 1:6-1:11; 003 1:12-1:14; 004 1:15-1:22; 005 1:23-1:26; 006 2:1-2:4; 007 2:5-2:13; 008 2:14-2:21; 009 2:22-2:28; 010 2:29-2:36; 011 2:37-2:41; 012 2:42-2:47; 013 3:1-3:10; 014 3:11-3:16; 015 3:17-3:26; 016 4:1-4:4; 017 4:5-4:12; 018 4:13-4:22; 019 4:23-4:31; 020 4:32-4:37; 021 5:1-5:11; 022 5:12-5:16; 023 5:17-5:26; 024 5:27-5:32; 025 5:33-5:42; 026 6:1-6:7; 027 6:8-6:15; 028 7:1-7:8; 029 7:9-7:16; 030 7:17-7:22; 031 7:23-7:29; 032 7:30-7:34; 033 7:35-7:43; 034 7:44-7:50; 035 7:51-7:53; 036 7:54-7:60; 037 8:1-8:3; 038 8:4-8:8; 039 8:9-8:13; 040 8:14-8:17; 041 8:18-8:25; 042 8:26-8:35; 043 8:36-8:40; 044 9:1-9:9; 045 9:10-9:19; 046 9:20-9:25; 047 9:26-9:31; 048 9:32-9:35; 049 9:36-9:43; 050 10:1-10:8; 051 10:9-10:16; 052 10:17-10:23; 053 10:24-10:33; 054 10:34-10:43; 055 10:44-10:48; 056 11:1-11:3; 057 11:4-11:10; 058 11:11-11:18; 059 11:19-11:26; 060 11:27-11:30; 061 12:1-12:5; 062 12:6-12:11; 063 12:12-12:17; 064 12:18-12:24; 065 12:25-13:3; 066 13:4-13:12; 067 13:13-13:15; 068 13:16-13:25; 069 13:26-13:31; 070 13:32-13:37; 071 13:38-13:41; 072 13:42-13:43; 073 13:44-13:52; 074 14:1-14:7; 075 14:8-14:18; 076 14:19-14:20; 077 14:21-14:28; 078 15:1-15:5; 079 15:6-15:12; 080 15:13-15:21; 081 15:22-15:29; 082 15:30-15:35; 083 15:36-15:41; 084 16:1-16:5; 085 16:6-16:10; 086 16:11-16:15; 087 16:16-16:24; 088 16:25-16:34; 089 16:35-16:40; 090 17:1-17:9; 091 17:10-17:15; 092 17:16-17:21; 093 17:22-17:31; 094 17:32-17:34; 095 18:1-18:4; 096 18:5-18:11; 097 18:12-18:17; 098 18:18-18:23; 099 18:24-18:28; 100 19:1-19:7; 101 19:8-19:10; 102 19:11-19:20; 103 19:21-19:22; 104 19:23-19:27; 105 19:28-19:34; 106 19:35-19:41; 107 20:1-20:6; 108 20:7-20:12; 109 20:13-20:16; 110 20:17-20:21; 111 20:22-20:27; 112 20:28-20:35; 113 20:36-20:38; 114 21:1-21:6; 115 21:7-21:14; 116 21:15-21:16; 117 21:17-21:26; 118 21:27-21:30; 119 21:31-21:36; 120 21:37-21:39; 121 21:40-22:5; 122 22:6-22:16; 123 22:17-22:21; 124 22:22-22:29; 125 22:30-23:5; 126 23:6-23:11; 127 23:12-23:15; 128 23:16-23:22; 129 23:23-23:30; 130 23:31-23:35; 131 24:1-24:9; 132 24:10-24:21; 133 24:22-24:27; 134 25:1-25:5; 135 25:6-25:12; 136 25:13-25:22; 137 25:23-25:27; 138 26:1-26:8; 139 26:9-26:18; 140 26:19-26:23; 141 26:24-26:32; 142 27:1-27:8; 143 27:9-27:12; 144 27:13-27:20; 145 27:21-27:26; 146 27:27-27:32; 147 27:33-27:38; 148 27:39-27:44; 149 28:1-28:6; 150 28:7-28:10; 151 28:11-28:16; 152 28:17-28:22; 153 28:23-28:29; 154 28:30-28:31

## E2. The two newcomers' tests
From: sp_durable/Acts/decision_trail/find_tests/FT1/find_test_FT1.json (sha256 db7da74dd260a2d9…)
From: sp_durable/Acts/decision_trail/find_tests/FT1/verify_FT1.json (sha256 ea6401ca828b633d…)
From: sp_durable/Acts/decision_trail/find_tests/FT2/find_test_FT2.json (sha256 983435d56e1803b2…)
From: sp_durable/Acts/decision_trail/find_tests/FT2/verify_FT2.json (sha256 9d029260e85442e9…)
From: sp_durable/Acts/decision_trail/index/decision_index_Acts.v1.jsonl (sha256 216593ee9e3128da…)
- FT1 report: {"reviewer_model": "claude-sonnet-5-6", "index_sha256": "7e0706139ff9…", "disputes_sha256": "26bc55159f2a…", "answer_decision_id": "M8-Acts-028", "span": "Acts.7.1-Acts.7.8", "who_decided": "The coordinating session (claude-opus-5-5), on both blind readers' request (Fable and Sonnet), without a judge; the fix lane FX1 (claude-opus-5-5) made the move, and a confirming reader accepted the changed fields. The writer (claude-opus-5-5) had written the first version at 7:2-8."} steps: ["\\campaign\\decision_index\\show_decision.py --index SP\\Acts\\decision_trail\\index\\decision_index_Acts.v1.jsonl --hardest 10", "ign\\decision_index\\show_decision.py --index SP\\Acts\\decision_trail\\index\\decision_index_Acts.v1.jsonl --unit M8-Acts-028", "ision_index\\show_decision.py --index SP\\Acts\\decision_trail\\index\\decision_index_Acts.v1.jsonl --unit M8-Acts-028 --open", "sion_index\\show_decision.py --index SP\\Acts\\decision_trail\\index\\decision_index_Acts.v1.jsonl --unit M8-Acts-028 --trail"] answer: The least-sure division the index ranks first is the opening of Stephen's speech, 7:1-8 (confidence medium_low). At stake was where the speech begins: the writer first opened it at 7:2, where Stephen starts to speak and addresses the council, with the high priest's question at 7:1 closing the previous passage; both blind readers … (cut here by the script; 688 characters in the file)
- FT1 check by script: {"three_hardest": ["M8-Acts-028", "M8-Acts-027", "M8-Acts-069"], "steps_as_the_standard_counts": 4, "steps_by_its_own_report": 4, "limit": 3, "fits": {"three_steps_or_fewer": false, "one_of_the_three_hardest": true, "gives_a_reason": true, "index_is_the_one_given": true, "rows_named_right": true, "record_named_right": true, "every_quote_in_the_index": true}, "passed": false, "models": {"claude-sonnet-5-6": 22}, "index_sha256_named": "7e0706139ff9…"}
- FT2 report: {"reviewer_model": "claude-sonnet-5-6", "index_sha256": "eee93582935d…", "disputes_sha256": "6f02bc4ee5d0…", "answer_decision_id": "M8-Acts-028", "span": "Acts.7.1-Acts.7.8", "who_decided": "The writer (claude-opus-5-5) set the first version (7:2-8). The two blind readers (claude-fable-5-2 and claude-sonnet-5-5) both asked for 7:1; the coordinating session (claude-opus-5-5) ruled it on their request without sending it to a judge, and fix lane FX1 (claude-opus-5-5) made the change. A confirm reader accepted the changed fields."} steps: ["\\campaign\\decision_index\\show_decision.py --index SP\\Acts\\decision_trail\\index\\decision_index_Acts.v1.jsonl --hardest 10", "ign\\decision_index\\show_decision.py --index SP\\Acts\\decision_trail\\index\\decision_index_Acts.v1.jsonl --unit M8-Acts-028", "sion_index\\show_decision.py --index SP\\Acts\\decision_trail\\index\\decision_index_Acts.v1.jsonl --unit M8-Acts-028 --trail", "ision_index\\show_decision.py --index SP\\Acts\\decision_trail\\index\\decision_index_Acts.v1.jsonl --unit M8-Acts-028 --open"] answer: The passage is the high priest's question and the start of Stephen's speech, the Abraham history; it is rated medium_low and ranks first on the index's hardest list (by score, among several medium_low passages). The writer first opened it at 7:2, where Stephen begins to speak and addresses the council; both blind readers asked f … (cut here by the script; 716 characters in the file)
- FT2 check by script: {"three_hardest": ["M8-Acts-028", "M8-Acts-027", "M8-Acts-069"], "steps_as_the_standard_counts": 4, "steps_by_its_own_report": 4, "limit": 3, "fits": {"three_steps_or_fewer": false, "one_of_the_three_hardest": true, "gives_a_reason": true, "index_is_the_one_given": true, "rows_named_right": true, "record_named_right": true, "every_quote_in_the_index": true}, "passed": false, "models": {"claude-sonnet-5-6": 19}, "index_sha256_named": "eee93582935d…"}
- the index as it is now (listed for publishing): sha256 216593ee9e31…; earlier copies in the same folder: decision_index_Acts.v1.jsonl.pre_7e0706139ff9, decision_index_Acts.v1.jsonl.pre_eee93582935d, unplaced_records_Acts.v1.jsonl.pre_c302a65c39c5
- the standard (able/sp_durable/campaign/decision_index/STANDARD_DRAFT.v1.md, a877e2f3368db8a8…): | `trail_reader_test.v<N>.json` | `reader` and its `grades` (real, thin or false, with a reason) for every hard decision and a tenth of the rest; and `find_test` by **another** run, which was `given` only the index, its README, its lookup script and the glossary beside that script (`GLOSSARY.v1.md`), and reached one of the three hardest decisions, with its reason, in three steps or fewer. A step is one run of the lookup script; reading or searching the file that run saved is part of that run. Opening the README or the glossary isn't a step. Hardest means: lowest confidence first; then a question sent on and not yet ruled on; then a boundary a reader called very close or drew elsewhere; then the score; then how many readers drew the break elsewhere; then how often readers called it very close or said it could go either way; last, the order of the verses. The index, its lookup script and t … (cut here by the script; 932 characters in the file)
- the first five headings of the page DISPUTES_Acts.md, in order: ["## 1. Acts 7:1-8", "## 2. Acts 6:8-15", "## 3. Acts 13:26-31", "## 4. Acts 24:22-27", "## 5. Acts 13:32-37"]; the five hardest the index program named when it built the index listed for publishing: ["Acts.7.1-Acts.7.8", "Acts.6.8-Acts.6.15", "Acts.13.26-Acts.13.31", "Acts.24.22-Acts.24.27", "Acts.13.32-Acts.13.37"]

## E3. The permission to close with the find test not met, whole
From: sp_durable/Acts/fable_end_review/routed_items.find_test.v1.jsonl (sha256 56f0b3ffe4bd1e22…)
{"id": "Acts-FIND-TEST", "book": "Acts", "kind": "find_test_not_met", "status": "open", "decision_ids": [], "what": "Acts closes with its find test NOT MET. A new reader must reach one of the three hardest decisions, and say why it was decided so, in three lookups or fewer. Two readers tried, each on the index then in force. Both reached the hardest decision and gave the reason, and both took four lookups: the list of the hardest, the passage's page, its open items and its trail. The question for the end review: is the find test of Acts to stand as not met, or is it to be run again once the lookup script and the index have been improved?", "standard_unchanged": "The limit stays at three lookups (sp_durable/campaign/decision_index/STANDARD_DRAFT.v1.md).", "runs": [{"run": "acts_find_FT1_a1#e1", "reader_model": "claude-sonnet-5-6", "record": "sp_durable/Acts/decision_trail/find_tests/FT1/find_test_FT1.json", "record_sha256": "db7da74dd260…", "index_read_sha256": "7e0706139ff9…", "lookups": 4, "lookups_in_order": ["the list of the hardest", "the passage's page", "its open items", "its trail"], "limit": 3, "result": "NOT MET", "reached": "the hardest decision on the list, with the reason it was decided so"}, {"run": "acts_find_FT2_a1#e1", "reader_model": "claude-sonnet-5-6", "record": "sp_durable/Acts/decision_trail/find_tests/FT2/find_test_FT2.json", "record_sha256": "983435d56e18…", "index_read_sha256": "eee93582935d…", "lookups": 4, "lookups_in_order": ["the list of the hardest", "the passage's page", "its trail", "its open items"], "limit": 3, "result": "NOT MET", "reached": "the hardest decision on the list, with the reason it was decided so"}], "owner_words": {"who": "Lowell, the owner", "words": ["Yes, I authorize Acts to close with this specific find test recorded as NOT MET.", "* Preserve both failed attempts and their original receipts.", "* Keep the three-lookup standard unchanged.", "* If necessary, implement and regression-test an exception restricted to this exact Acts finding. Verify that every other unmet requirement still blocks closure.", "* Record the exception, its justification and its dependencies in the audit trail.", "* Investigate why both readers required four lookups and improve the navigation and indexing for subsequent books. Use deterministic preflight checks wherever possible before spending reader tokens.", "* Carry this issue into the final campaign review for reassessment.", "No third reader is necessary now. This authorization does not extend to other books, semantic quality checks, passage decisions, merging or publishing.", "Proceed with Acts closure once all remaining requirements are verified. Continue the other authorized work without unnecessary interruption."], "copied_from": "ORCHESTRATOR_RULINGS.md, R282 (2026-12-29T23:28Z), in the coordinating session's notes folder", "section_sha256": "1cd7833b0ab4…"}, "covers": "Acts only, and this one finding only. It covers no other book, no other requirement, no passage, no merge and no publishing.", "depends_on": ["both records above, byte for byte", "the limit of three lookups", "the owner's words above", "every other requirement being met: the go to close is given only when the trail check on the final rows shows this one item unmet and no other (ruling R284)"], "no_exception_in_code": "The closer Acts uses asks nothing about the find test, so no exception was built or installed (ruling R284). Its silence is not a pass: the trail check still says not met.", "why_four": "Being looked into by the coordinating session (R282, point 3), for the books after Acts and Matthew.", "campaign_candidate": 168, "routed_by": "the Acts orchestrator, by rulings R282 (point 2) and R284"}

## E4. The receipt sidecar, whole; and does the closing script name the find test?
From: sp_durable/Acts/close/receipt_sidecar.v1.json (sha256 450c57eacd18fdd3…)
From: sp_durable/Acts/close/run_closer_acts.py (sha256 d3d5bf35670b751f…)
{"book": "Acts", "stands_beside": "receipts/Acts_lean_close.json", "receipt_sha256": null, "receipt_note": "Not made when this was written. Whoever runs the close puts the receipt's digest here.", "read_this_first": "Acts' find test is NOT MET. The closing script does not ask about it, so the receipt says nothing about it; that silence is not a pass.", "rows": {"path": "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl", "sha256": "7072d9c1cd0585e84dc7e0c790e8e9edb1a14397b472f59117f3c1c28873ceac"}, "find_test": {"result": "NOT MET", "limit": 3, "standard_unchanged": "The limit stays at three lookups (sp_durable/campaign/decision_index/STANDARD_DRAFT.v1.md).", "attempts": "THE SAME, word for word, as in E3 (compared by the script)", "third_attempt": "none", "owner_authorization": {"ruling": "R282", "who": "Lowell, the owner", "words": "THE SAME, word for word, as in E3 (compared by the script)", "copied_from": "ORCHESTRATOR_RULINGS.md, R282 (2026-12-29T23:28Z), in the coordinating session's notes folder", "section_sha256": "1cd7833b0ab4…"}, "covers": "Acts only, and this one finding only. It covers no other book, no other requirement, no passage, no merge and no publishing.", "depends_on": ["both records above, byte for byte", "the limit of three lookups", "the owner's words above", "every other requirement being met: the go to close is given only when the trail check on the final rows shows this one item unmet and no other (ruling R284)"], "no_exception_in_code": "The closer Acts uses asks nothing about the find test, so no exception was built or installed (ruling R284). Its silence is not a pass: the trail check still says not met.", "end_review_item": "Acts-FIND-TEST", "campaign_candidate": 168}, "trail_check": {"mode": "lean", "unmet": ["UNMET T10: the find test must reach one of the three hardest decisions (M8-Acts-028, M8-Acts-027, M8-Acts-069) in three steps or fewer, and say why it was decided so"], "accepted": 10, "tool": {"path": "campaign/decision_index/check_minimum_trail.py", "sha256": "17e3430cde90…"}, "output": {"sha256": "b5cacdb11405…"}}, "validator_suite": {"hard_status": "GREEN", "on": "a copy of the rows, byte for byte", "output": {"sha256": "5a819ee4e3fa…"}}, "closing_script_dry_run": {"gates_met": 22, "of": 22, "output": {"sha256": "b4f72c5ad871…"}}, "statements_in_the_rows_called_false_by_a_reader_and_not_changed": {"statements": 22, "passages": 18, "list": {"path": "Acts/fix_pass/row_statements_called_false.v4.json", "sha256": "9805613b3714…"}}, "confirm_record": {"path": "Acts/close/confirm.final.v2.json", "sha256": "1bace23675e1…", "covers": "that every changed row and its two neighbours were checked in their final form; it does not mean that no fault was found"}, "merge_and_publishing": "not covered by the owner's words above", "made_by": "Acts/close/mk_sidecar_acts.py"}
counted: "find_test" or "find test" stands 0 times in run_closer_acts.py
counted: "find_test" or "find test" stands 0 times in closer_dry_run.v3.out

## E5. The joined confirm record (without its long list of rows, which is counted instead)
From: sp_durable/Acts/close/confirm.final.v2.json (sha256 1bace23675e15de6…)
- verdict: pass; reviewer_model: claude-fable-5-2 + claude-sonnet-5-5 + claude-sonnet-5-6
- verdict_rests_on: [{"ruling": "R285", "words": "**Yes** to counting the 19 unchanged neighbours on the round 1 evidence, and yes to filing both end-review items before the close.", "section_sha256": "618edebf87d4…"}, {"ruling": "R285", "words": "**1.** The confirm record gives the evidence row by row: which rows a confirm lane tested, and which 19 rest on the two full readers of round 1 plus the record reader's three fields. It does not say a confirm reader tested those 19. It names both round 1 readers, their model, their file hashes and their \"keep\" verdicts.", "section_sha256": "618edebf87d4…"}, {"ruling … (cut here by the script; 1394 characters in the file)
- note: No single reader checked everything here; this record joins the readers' own files and says which reader checked what. Step 1: two readers, claude-sonnet-5-5 and claude-fable-5-2, each read all 154 rows whole beside the text and judged both edges of every row, before the last fixes. They asked for changes in 6 rows. Step 2: the fixes changed 128 rows (163 fields). 6 sittings of claude-sonnet-5-5 checked every changed field in its final form: 162 accepted, 6 more statements true, 5 flagged. Of the flagged, 3 were put right and accepted by a reader, and 2 stand as they were and are on the end-review list. These sittings were not asked about edges. The edges rest on step 1: one break moved, from 7:1/7:2 to 6:15/7:1, which both readers of step 1 had asked for; every other edge is the one they read. One of the two readers, claude-fable-5-2, also asked that 21:37-39 and 21:40-22:5 be joined; claude-fable-5-2 ruled as judge that the break stays, with medium_low confidence. Step 3: 27 readers of the decision record (claude-sonnet-5-5, claude-sonnet-5-6) tested 143 rows in their final form, on the three fields they were given: the reason for the break, the rejected rival, and the kind of writing. Every one of these 27 reports ends in "fail", for faults in the entries of the decision record. (Those readers and 4 readers of its prose made 325 findings; 33 were not followed, and the reason for each stands in Acts/decision_trail/trail_reader_test.v1.json.) None calls a break wrong. Together they call 22 statements in 18 rows false. Those statements still stand in the rows: they were found after the last fix round allowed. Each is listed below with its end-review item. (The count comes … (cut here by the script; 3738 characters in the file)
- counted: 19 rows, unchanged, confirm readers none, rests_on the two full readers of round 1, and the record readers for the three fields they had; no confirm reader tested this row: 001 004 005 030 032 037 039 044 046 048 049 061 070 074 076 080 099 103 130
- counted: 26 rows, changed, confirm readers CR1, rests_on a confirm reader tested every changed field; the fields that did not change rest on the two full readers: 002 003 006 007 009 010 011 012 013 014 015 016 017 018 019 020 021 022 023 025 026 027 028 029 031 033
- counted: 1 rows, changed, confirm readers CR1+CR1_e2, rests_on a confirm reader tested every changed field; the fields that did not change rest on the two full readers: 008
- counted: 1 rows, unchanged, confirm readers CR1, rests_on the two full readers of round 1, and the record readers for the three fields they had; a confirm reader tested one statement of it: 024
- counted: 34 rows, changed, confirm readers CR2, rests_on a confirm reader tested every changed field; the fields that did not change rest on the two full readers
- counted: 1 rows, unchanged, confirm readers none, rests_on every statement and both edges tested by CR5: 035
- counted: 1 rows, unchanged, confirm readers none, rests_on every statement and both edges tested by CR5; K35, a reader of the decision record, then called two of its statements false; they were not changed (ru … (cut here by the script; 160 characters in the file): 083
- counted: 32 rows, changed, confirm readers CR3, rests_on a confirm reader tested every changed field; the fields that did not change rest on the two full readers
- counted: 2 rows, changed, confirm readers CR3+CR3_e2, rests_on a confirm reader tested every changed field; the fields that did not change rest on the two full readers: 113 120
- counted: 33 rows, changed, confirm readers CR4, rests_on a confirm reader tested every changed field; the fields that did not change rest on the two full readers
- step_1: {"rows_sha256": "497a55dd3987…", "review": {"path": "Acts/close/review.json", "sha256": "7522d0798d4b…"}, "readers": [{"reader": "RS", "reader_model": "claude-sonnet-5-5", "record": {"path": "Acts/decision_trail/readers/RS/review_sonnet.json", "sha256": "f7da46aa4b295dc1d14fc1332517c77098c2d01cd86 … (cut here by the script; 784 characters in the file)
- step_2 sittings: [["CR1", "claude-sonnet-5-5"], ["CR1_e2", "claude-sonnet-5-5"], ["CR2", "claude-sonnet-5-5"], ["CR3", "claude-sonnet-5-5"], ["CR3_e2", "claude-sonnet-5-5"], ["CR4", "claude-sonnet-5-5"]]
- step_2 flags: [{"item": "I006", "decision_id": "M8-Acts-008", "field": "device_notes", "what_the_reader_said": "The script left «⸀πάντες» named twice (the old 'and on «⸀πάντες»' tail survived); SBLGNT 2:14 has only two signs, ⸀ὁ (Στ … (cut here by the script; 269 characters in the file)"}, {"item": "I053", "decision_id": "M8-Acts-052", "field": "observed_substrate_signals", "what_the_reader_said": "Quote is byte-exact, but OLD named the hit 'the morning departure' and the quoted words are the lodging clause that prec … (cut here by the script; 267 characters in the file)"}, {"item": "I069", "decision_id": "M8-Acts-068", "field": "device_notes", "what_the_reader_said": "All quoted words match SBLGNT, but after '13:20' a verse tag '(sbl:Acts.13.20)' stands with no quotation before it (the  … (cut here by the script; 241 characters in the file)"}, {"item": "I113", "decision_id": "M8-Acts-113", "field": "device_notes", "what_the_reader_said": "Quotations are exact but the sentence has lost its predicate: OLD said SBLGNT turns two words round, NEW has no verb and … (cut here by the script; 227 characters in the file)"}, {"item": "I127", "decision_id": "M8-Acts-120", "field": "device_notes", "what_the_reader_said": "The verse tag is doubled and the sentence now says the one word ⸀τι stands for RP's whole clause. The witness line shows … (cut here by the script; 266 characters in the file)"}]
- step_4 unchanged_neighbours: 22 rows: 001 004 005 024 030 032 035 037 039 044 046 048 049 061 070 074 076 080 083 099 103 130
- step_4 how_much_the_readers_of_step_1_read: {"share_seen": 1.0, "measures": [{"path": "Acts/review/measures/S1/coverage.json", "sha256": "15ff800bff72…"}, {"path": "Acts/review/measures/S2/coverage.json", "sha256": "96dbbb6afb75…"}, {"path": "Acts/review/measures/S3/cover … (cut here by the script; 944 characters in the file)
- step_4 checked_statement_by_statement: {"rows": ["M8-Acts-035", "M8-Acts-083"], "record": {"path": "Acts/fix_pass/confirm/v5_neighbours/CR5/confirm_CR5.json", "sha256": "717da549a54d…"}, "reader_model": "claude-sonnet-5-6", "verdicts": {"TRUE": 89, "UNSURE": 2}, "edges": "all four right", "could_not_decide": [{"decis … (cut here by the script; 1260 characters in the file)
- step_3 what_these_readers_had_of_each_row: boundary_rationale, strongest_rejected_alternative and literature_type_guess
- statements_called_false_count: {"marks_in_the_reports_lists": 24, "statements_in_those_lists": 21, "passages_in_those_lists": 17, "statements_with_the_one_in_a_finding": 22, "passages_with_the_one_in_a_finding": 18, "counted_from": {"path": "Acts/fix_pass/row_statements_called_false.v4.json", "sha256": "9805613b3714…"}}
- declined: [{"decision_id": "M8-Acts-120", "span": "Acts.21.37-Acts.21.39", "asked_by": "claude-fable-5-2", "asked": "join the two passages into one, 21:37 to 22:5", "kept_by": "claude-sonnet-5-5", "decided_by": "claude-fable-5-2", "confidence": "medium_low", "reason": "The question was whether Paul's short talk with the Roman officer on the stairs belongs to the same unit as the opening of his speech to the crowd, or stands just before it. One side said the two cannot be parted, because the talk ends with Paul asking leave to speak and the next verse opens with that leave being given. The other side said that at that verse everything about the scene changes: Paul turns from one officer to the whole pe … (cut here by the script; 2955 characters in the file)

## E6. The first confirm pass, as joined
From: sp_durable/Acts/review/confirm.json (sha256 205f6d4c64f9b5b0…)
- reviewer_model: claude-sonnet-5-5
- pass_means: The confirm lane checked every changed field of the fix round (and the orchestrator's three byte fixes) against RP, SBLGNT and WEB, with neighbours as context; it was not asked about boundaries.
- counts_as_written: {"ACCEPT": 162, "FLAG": 5, "TRUE": 6}
- edges_asked: false
- sources: [["CR1", "acts_confirm_CR1_a1#e1"], ["CR2", "acts_confirm_CR2_a1#e1"], ["CR3", "acts_confirm_CR3_a1#e1"], ["CR4", "acts_confirm_CR4_a1#e1"], ["CR1_e2", "acts_confirm_CR1_a1#e2"], ["CR3_e2", "acts_confirm_CR3_a1#e2"]]
- left_behind: [{"item": "I006", "decision_id": "M8-Acts-008", "field": "device_notes", "found_by": "CR1", "what": "The script left «⸀πάντες» named twice (the old 'and on «⸀πάντες»' tail survived); SBLGNT 2:14 has only two signs, ⸀ὁ (Σταθεὶς δὲ ⸀ὁ Πέτρος) and ⸀πάντες, so the sentence reads as three. Each quote is real but the duplicate misstates the count; drop the second «⸀πάντες».", "settled": true, "settled_by": "orchestrator fix (OW-40 byte-error route), accepted at CR1_e2/I171"}, {"item": "I053", "decision_id": "M8-Acts-052", "field": "observed_substrate_signals", "found_by": "CR2", "what": "Quote is byte-exact, but OLD named the hit 'the morning departure' and the quoted words are the lodging clause that precedes it; the transition (Τῇ δὲ ἐπαύριον ... ἐξῆλθεν) is the next sentence, so the new quote may not be the hit's words and the true gloss was lost.", "settled": false, "routed_to": "Acts/fable_end_review/routed_items.confirm.v1.jsonl Acts-CONFIRM-I053", "ruling": "coordinating session, 2026 … (cut here by the script; 2505 characters in the file)
- counted: checked_decision_ids 129

## E7. The fifth confirm reader
From: sp_durable/Acts/fix_pass/confirm/v5_neighbours/CR5/confirm_CR5.json (sha256 717da549a54d302a…)
- top: {"attempt_id": "acts_confirm_CR5_a1", "reviewer_model": "claude-sonnet-5-6", "view_sha256": "ea039355b417…", "last_line_read": "END OF VIEW CR5"}
- counted verdicts: {"TRUE": 89, "UNSURE": 2}
- {"n": "S048", "verdict": "UNSURE", "words": "speech_with_frame", "reason": "7:51-53 is direct speech with no narrator's frame inside the span; the unit_type vocabulary would be needed to know whether the label covers this."}
- {"n": "S057", "verdict": "UNSURE", "words": "he does there what 15:36 had proposed", "reason": "15:36 proposes visiting cities where they had proclaimed the word, 15:41 names Syria and Cilicia; 13:4-14:26, not in the view, would be needed, and from my own knowledge of it those regions are not the tour's preaching cities."}
- one of the two sentences in 15:36-41: {"n": "S057", "verdict": "UNSURE", "words": "he does there what 15:36 had proposed", "reason": "15:36 proposes visiting cities where they had proclaimed the word, 15:41 names Syria and Cilicia; 13:4-14:26, not in the view, would be needed, and from my own knowledge of it those regions are not the tour's preaching cities."}
- edges: [{"row": "M8-Acts-035", "begins": "RIGHT", "ends": "RIGHT", "rival": "7:44-53 as one section: it has continuous speech and no connective at 7:51 in its favour; decisive against is the turn at 7:51 from narrated history and quotation to vocative, second-person rebuke, marked by RP and WEB."}, {"row": "M8-Acts-083", "begins": "RIGHT", "ends": "RIGHT", "rival": "End at 15:40: decisive against is that 15:41 continues 15:40 with the same subject and no new onset, and completes Paul's departure; 16:1 brings new places and a new person."}]

## E8. The judge
From: sp_durable/Acts/decision_trail/ruling/ruling.json (sha256 ec19b2a3aaf47e84…)
From: sp_durable/Acts/decision_trail/ruling/FIRST.json (sha256 b94bcd8e90a37e81…)
- judge_model claude-fable-5-2; first_division_cuts_the_seam {"21:39/21:40": false}; final_cuts {"21:39/21:40": true}
- FIRST seams: ["21:26/21:27", "21:30/21:31", "21:36/21:37", "22:5/22:6", "22:11/22:12", "22:16/22:17", "22:21/22:22", "22:24/22:25"]; unsure: ["21:25/21:26", "21:30/21:31", "21:36/21:37", "21:39/21:40", "22:11/22:12", "22:21/22:22", "22:22/22:23", "22:24/22:25"]
- FIRST why, on 21:36-22:6: {"21:30/21:31": "Before: the temple riot (cry 21:28, narrator's ground 21:29) ends with Paul dragged out and RP 21:30 «καὶ εὐθέως ἐκλείσθησαν αἱ θύραι», a closing of the place; after: RP 21:31 «ζητούντων δὲ αὐτὸν ἀποκτεῖναι, ἀνέβη φάσις τῷ χιλιάρχῳ τῆς σπείρης» opens with a genitive absolute and a new chief actor, the tribune, whose rescue, chaining, inquiry and order run to the crowd's cry of 21:36.", "21:36/21:37": "Before: the tribune's intervention ends on the stairs with the crowd's cry RP 21:36 «αἶρε αὐτόν», the cry that returns at 22:22 «αἶρε ἀπὸ τῆς γῆς τὸν τοιοῦτον» and so brackets what lies between; after: RP 21:37 «ὁ παῦλος λέγει τῷ χιλιάρχῳ, εἰ ἔξεστίν μοι εἰπεῖν πρός σε;» makes  … (cut here by the script; 1329 characters in the file)
- ruling before it saw the rows: [{"seam": "21:39/21:40", "cut": true, "confidence": "medium_low", "ruling_in_plain_words": "The question was whether Paul's short talk with the Roman officer on the stairs belongs to the same unit as the opening of his speech to the crowd, or stands just before it. One side said the two cannot be parted, because the talk ends with Paul asking leave to speak and the next verse opens with that leave being given. The othe … (cut here by the script; 1075 characters in the file)", "decided_by": "Three things together. (1) Syntax of 21:40: the grant is a three-word genitive absolute subordinate to the main verbs «κατέσεισεν» and «προσεφώνει», so the text itself places the grant inside the frame sentence, as its background, rather than as the last turn of the dialogue; the tribune is given no reply in direct speech. (2) T … (cut here by the script; 1738 characters in the file)", "best_case_against": "21:39 ends on a request that is still open, and the only thing that settles it is the first clause of 21:40; a unit 21:37-39 therefore stops without its outcome, and a unit that begins at 21:40 begins with a pronoun and a participle that are unintelligible without the tribune of 21:37-39. The place is the same stairs, the main a … (cut here by the script; 639 characters in the file)", "why_it_did_not_win": "The dependence is real but is of the ordinary narrative kind that undisputed seams in this stretch also carry: 21:37 itself needs 21:34 for «εἰς τὴν παρεμβολὴν» and 21:31 for «τῷ χιλιάρχῳ», and 22:6 needs 22:5 for the journey. The outcome of the request is not withheld from the reader by the cut, because the text has chosen to t … (cut here by the script; 696 characters in the file)", "what_would_change_it": "A showing that in Acts a request and its grant by genitive absolute are regularly kept in one unit where a change of hearers follows; or a showing that the book's own rule counts the winning of leave as part of a speech's introduction; or evidence that the units on both sides of comparable frames (13:15/13:16, 24:9/24:10) are jo … (cut here by the script; 429 characters in the file)", "still_open": "How far 24:10 and 26:1 govern 21:40, since neither has a preceding request by the speaker; and whether a three-verse dialogue that ends on a request is better held as the tail of the tribune's scene (21:31-36), which the fixed edge at 21:36/21:37 puts outside this ruling."}]
- after the rows: {"ruling_changes": false, "why": "The rows give the same grounds I had weighed (the change of hearers, gesture, language and verb of address at 21:40, against the request and grant across 21:39/21:40) and add the return of the tribune's wish to know at 22:30, which bears on the edge at 21:36/21:37 and not on this seam. Nothing in them is a reason from the text that I had not weighed, so the ruling and its confidence stand.", "wrong_in_the_rows": [{"where": "21:40-22:5, boundary_rationale", "what … (cut here by the script; 2019 characters in the file)

## E9. What the two full readers asked for; the edges of their text files; was 7:1 shown?
From: sp_durable/Acts/decision_trail/readers/places_for_the_parent.v1.json (sha256 c10b8ae4ff50c36c…)
From: sp_durable/Acts/decision_trail/readers/seven_one_not_shown.v1.json (sha256 8b3f63c0fe43cc9a…)
- verdicts, both_readers_change: [{"id": "M8-Acts-027", "span": "6:8-7:1", "sonnet": "change/boundary", "fable": "change/boundary", "sonnet_note": "Boundary, but I hold it at 'very close' and a boss may rule the other way. Move the edge so that 7:1 leaves row 027 and opens row 028. 027 becomes Acts 6:8-6:15 (Stephen's signs, the dispute, the secret charge, arrest, false witnesses, the council's stare), 028 becomes Acts 7:1-7:8 (question, addres", "fable_note": "Move the seam from 7:1/7:2 to 6:15/7:1, so that the accusation row is 6:8-6:15 and the first speech row is 7:1-7:8. Reasons from the text. (1) 7:2 begins with an article used as a pronoun plus a particle and a verb of saying, with no noun; it cannot be read without 7:1, which supplies the other spea", "proposed": {"sonnet": ["Acts.6.8-Acts.6.15", "Acts.7.1-Acts.7.8"], "fable": ["Acts.6.8-Acts.6.15", "Acts.7.1-Acts … (cut here by the script; 2376 characters in the file)
- verdicts, one_reader_changes: [{"id": "M8-Acts-112", "span": "20:28-20:35", "sonnet": "keep", "fable": "change/fact", "sonnet_note": "", "fable_note": "Edges hold. One statement about the text is wrong: in observed_substrate_signals the row places the prayer of 20:36 'on the shore'. Acts 20:36 says only that Paul knelt and prayed with them all; 20:38 then has them escort him to the ship, so the prayer is not set at the water. The beach prayer is Ac", "proposed": {"sonnet": null, "fable": null}}, {"id": "M8-Acts-120", "span": "21:37-21:39", "sonnet": "keep", "fable": "change/boundary", "sonnet_note": "Three-verse row, held with low confidence by the row itself. The seam 21:36/21:37 is firm (my own seam too); 21:39/21:40 I marked unsure. The row's grounds for putting the frame verse 21:40 with the speech are good.", "fable_note": "Join M8-Acts-120 and M8-Acts-121 into o … (cut here by the script; 1672 characters in the file)
- text_file_edges: {"why": "each reader file begins 3-5 verses after one of our breaks and ends 2-4 verses after another, so a reader that guessed the pattern could find these breaks; they are named here and not counted as independent agreement", "places": ["3:1", "3:17", "5:17", "5:33", "7:54", "8:18", "9:26", "10:24", "11:19", "12:6", "14:21", "15:6", "17:10", "17:22", "19:28", "20:22", "21:7", "21:17", "23:23", "24:1", "26:9", "26:24", "28:30"], "rate_at_these": {"places": 23, "sonnet_cut": 14, "fable_cut": 16, "both_cut": 14, "both_cut_share": 0.609}, "rate_at_our_other_breaks": {"places": 130, "sonnet_cut": 90, "fable_cut": 82, "both_cut": 75, "both_cut_share": 0.577}, "a_reader_cut_at_a_files_first_verse": false}
- capitals: {"note": "Acts' readers saw both Greek texts in small letters and the WEB without its repeated opening marks; Luke's and Matthew's readers saw the capitals. A cut is what the reader drew blind, before it saw the rows.", "SBLGNT_our_breaks_at_a_capital": {"places": 135, "sonnet_cut": 100, "fable_cut": 94, "both_cut": 86, "both_cut_share": 0.637}, "SBLGNT_our_breaks_without_one": {"places": 18, "sonnet_cut": 4, "fable_cut": 4, "both_cut": 3, "both_cut_share": 0.167}, "SBLGNT_capitals_where_we_have_no_break": {"places": 71, "sonnet_cut": 8, "fable_cut": 5, "both_cut": 5, "both_cut_share": 0.07}, "RP_our_breaks_at_a_capital": {"places": 153, "sonnet_cut": 104, "fable_cut": 98, "both_cut": 89, "both_cut_share": 0.582}, "RP_capitals_where_we_have_no_break": {"places": 646, "sonnet_cut": 13, "fab … (cut here by the script; 1102 characters in the file)
- 7:1 not shown: {"places_found": 0, "editions_at_7:1": {"pmarks_keys_holding_7:1": {"web_paragraph_starts": true, "sbl_variant_sites": true, "rp_sbl_differences": true}, "sblgnt_first_letter_capital": true, "rp_first_letter_capital": true}}
- 7:1, lanes looked at: S1, S2, S3, F1, F2, F3
- 7:1, who ruled it (disputes.json, entry 028): {"escalation": "Not sent to a judge: both readers asked for the same move (7:1 to open the speech passage), so the coordinating session (claude-opus-5-5) ruled it and the fix lane FX1 made it.", "ruling": {"by": "the coordinating session (claude-opus-5-5), on both readers' request; made by the fix lane FX1 (claude-opus-5-5)", "decision": "move the boundary to 6:15/7:1: 7:1-8, confidence medium_low", "reason": "Both readers asked that the passage open at 7:1, because Stephen’s reply at 7:2 names no speaker and leans on the high priest’s question, so question and reply make one exchange; the end at 7:8/7:9 holds because the patriarchs and Joseph take over the action and the place moves to Egypt.", "reason_written_by": "the story writer (claude-opus-5-5), in plain words, from the records on file"}}

## E10. 24:7 in the three texts, in the row and in the word data
From: sp_durable/Acts/Acts_rp.txt (sha256 ec19d4afc3a3d5b0…)
From: sp_durable/Acts/Acts_sbl.txt (sha256 8460ad4a9c9a79e5…)
From: sp_durable/Acts/Acts_web_clean.txt (sha256 d7414d13711c5e00…)
From: sp_durable/Acts/decision_trail/acts_24_7_word_data.v1.md (sha256 ccb73c49aac7c74b…)
- RP working copy 24:7: Παρελθὼν δὲ Λυσίας ὁ χιλίαρχος μετὰ πολλῆς βίας ἐκ τῶν χειρῶν ἡμῶν ἀπήγαγεν,
- SBLGNT 24:7: NO SUCH VERSE
- WEB, 24:6 to 24:8: ["[v] 6 He even tried to profane the temple, and we arrested him.[fn]", "[v] 7 [fn]", "[v] 8 [fn]By examining him yourself you may ascertain all these things of which we accuse him.”"]
- word data note, whole: # Acts 24:7: why the original-language layer has no data for it, and how that was settled

Version 1, 2026-12-14. Written by the Acts orchestrator. This is about the word data only; no boundary rests on it yet,
because no Acts unit has been written.

## The problem
- RP prints 24:7 (13 words). SBLGNT has no such verse, and WEB keeps only an empty marker. (EXTRACTED: Acts_rp.txt,
  Acts_sbl.txt, Acts_web_clean.txt)
- RP prints it in a separate file, ACT24.csv. The parsed RP file the layer reads, ACT.csv, does not hold it. (MEASURED:
  the layer's selftest found 13 of 18684 RP words with no match, all in 24:7)
- The publisher has no parsed copy of ACT24 at the pinned commit 27a45ff1b7be: it appears only in two unparsed forms.
  (MEASURED: a listing of the whole upstream tree, names only, nothing downloaded)
- So the layer's selftest, which wants every RP word matched, could never pass for Acts.

## What was considered
1. Download a parsed copy. Not possible: none exists upstream.
2. Let the selftest ignore unmatched words. Not proposed: a real fault elsewhere would then pass unseen.
3. Leave the selftest failing and install by ruling alone. Put to the main session as the alternative.
4. A selftest-only option that names the one verse and is listed in the verdict. Recommended by the … (cut here by the script; 3204 characters in the file)
- row 131 field device_notes, around 24:7: ὃν καὶ ἐκρατήσαμεν» (rp:Acts.24.6), where SBLGNT has «ὃν καὶ ⸀ἐκρατήσαμεν» (sbl:Acts.24.6), and at 24:8, «παρ’ οὗ δυνήσῃ» (rp:Acts.24.8) [EXTRACTED]. RP prints 24:7 in a separate file and not in its main one: «Παρελθὼν δὲ Λυσίας ὁ χιλίαρχος» (rp:Acts.24.7) [EXTRACTED]. Reading 24:6, 24:7 and 24:8 in a line therefore joins  … p:Acts.24.8) [EXTRACTED]. RP prints 24:7 in a separate file and not in its main one: «Παρελθὼν δὲ Λυσίας ὁ χιλίαρχος» (rp:Acts.24.7) [EXTRACTED]. Reading 24:6, 24:7 and 24:8 in a line therefore joins two RP files [EXTRACTED]. That separate file also has its own wording of 24:6 and 24:8, which cannot be read here [UNAVAILAB … erefore joins two RP files [EXTRACTED]. That separate file also has its own wording of 24:6 and 24:8, which cannot be read here [UNAVAILABLE]. SBLGNT prints no 24:7, and the WEB leaves a bare verse marker with a footnote [EXTRACTED]. Who is to be questioned at 24:8 depends on this: with 24:7 it can be Lysias, without it Pa
- row 131 field provenance, around 24:7: ["Acts_rp.txt: Tertullus's speech, the assent, and the separate-file verse 24:7", "Acts_sbl.txt: the elders, the reforms and the riots as SBLGNT words them", "Acts_web_clean.txt: Felix's promise at 23:35 and the English of the assent", "we … ots as SBLGNT words them", "Acts_web_clean.txt: Felix's promise at 23:35 and the English of the assent", "web_greek_offset_map.json: the kinds of zone at 24:6, 24:7 and 24:8", "pmarks_Acts.json: pilcrow inside 24:2, sign verses from the elders to the arrest", "lexical_layer.py: verse 24.1 and 24.10, lemma entries for accus

## E11. Figures counted by a script
From: sp_durable/Acts/close/notes_figures.v2.json (sha256 4a24d735a3df6ede…)
- rows_sha256: 7072d9c1cd0585e84dc7e0c790e8e9edb1a14397b472f59117f3c1c28873ceac
- rows: 154
- confidence: {"medium_low": 53, "medium": 82, "high": 19}
- hard_decisions: 141
- no_entry: ["003", "013", "035", "054", "055", "060", "081", "086", "092", "097", "108", "124", "150"]
- would_change_it_UNAVAILABLE: 34
- worker_runs: 104
- worker_runs_by_model: {"[\"claude-opus-5-5\"]": 48, "[\"claude-sonnet-5-5\"]": 18, "[\"claude-fable-5-2\"]": 4, "[\"claude-sonnet-5-5\", \"claude-sonnet-5-6\"]": 1, "[\"claude-sonnet-5-6\"]": 33}
- first_divisions_before_fix: {"breaks": 153, "sonnet": 104, "fable": 98, "both": 89, "neither": 40}
- first_divisions_final: {"breaks": 153, "sonnet": 105, "fable": 99, "both": 90, "neither": 39, "both_drew_we_lack": ["9:31", "12:20", "13:1", "24:24"], "one_drew_we_lack": ["12:24", "14:27", "15:3", "15:5", "21:10", "23:11", "4:36", "5:40"], "neither_list": ["1:6", "2:29", "3:17", "5:33", "7:23", "7:30", "8:9", "8:18", "8:36", "11:4", "11:11", "12:6", "12:12", "12:18", "12:25", "13:26", "13:32", "13:38", "15:13", "16:25", "18:5", "19:11", "19:28", "19:35", "20:22", "20:28", "20:36", "21:15", "21:31", "21:40", "22:6", "22:17", "23:6", "23:16", "23:31", "25:6", "26:9", "26:19", "27:33"]}
- neither_unsure: {"both": 17, "one": 15, "none": ["8:18", "11:4", "11:11", "13:32", "22:6", "23:16", "23:31"]}
- closeness_sonnet_fable: {"clear / clear": 8, "clear / close": 7, "close / clear": 7, "close / close": 81, "close / very close": 26, "very close / close": 9, "very close / very close": 16}
- end_review_lines: 204
- end_review_status: {"None": 196, "open": 5, "settled_in_the_fix_pass": 3}
- record_readers: 26
- prose_readers: 4
- findings: 338
- not_followed: 33
- find_tests: [{"steps": 4, "lookups": null, "passed": null, "unit": null}, {"steps": 4, "lookups": null, "passed": null, "unit": null}]
- parse_disagreements: 23
- parse_boundary_rests: 0
- chapters_not_opened_by_a_passage: [13, 22, 23]

## E12. The statements in the rows that a reader called false
From: sp_durable/Acts/fix_pass/row_statements_called_false.v4.json (sha256 9805613b37148c86…)
From: sp_durable/Acts/disputes.json (sha256 44c33ec223a4f41e…)
- what: Every statement in the closed rows that a record reader called false. The marks in items stand in the reports' own lists (row_statements_false); a statement called false only in a finding stands under also_called_false_in_a_finding. No row has been changed (rulings R253, point 2, and R288, point 1).
- {"statements": 21, "passages": 17, "marks": 24, "statements_with_those_in_findings": 22, "passages_with_those_in_findings": 18}
- 135 (K4): row: "Paul appeals from in front of it at 25:10"; reader: "The appeal to Caesar is spoken at 25:11; 25:10 only says that he stands before the judgment seat."
- 111 (K8): row: "bonds that wait in city after city (20:23)"; reader: "At 20:23 'in every city' goes with the Holy Spirit's testifying, not with where the bonds wait."
- 075 (K19): row: "A new cast and place give the onset"; reader: "The cast is new, but the place is not: Lystra is named at 14:6 and the preaching of 14:7 is there; 14:8 only n … (169 characters in the file)"
- 077 (K19): row: "What is done on the way is care for people already won"; reader: "At 14:25 they speak the word in Perga, where no preaching had been recorded."
- 112 (K22): row: "The hearers, the care of the weak and the appeal to Paul's own example are the same before and after 20:32"; reader: "The care of the weak is named only at 20:35."
- 111 (K22): row: "bonds that wait in city after city (20:23)"; reader: "20:23 says the Spirit testifies city by city that bonds wait; it does not say the bonds wait in city after cit … (112 characters in the file)"
- 114 (K23): row: "Greeting the brothers and staying with them is what 21:7 tells of Ptolemais and what 21:8 goes on to tell of Caesarea"; reader: "21:8 has no greeting and no brothers; it tells only of entering Philip's house and staying with him."
- 126 (K25): row: "At 23:6 the audience shifts from one man to two parties"; reader: "At 23:5 Paul is answering the bystanders, addressed in the plural."
- 130 (K26): row: "Confidence is high because time, place and cast move at both edges"; reader: "At 23:35/24:1 the place does not move: Paul and the governor stay at Caesarea and the accusers come to them."
- 131 (K27): row: "Tertullus is called before he speaks"; reader: "At 24:2 the one called is in the genitive, apart from Tertullus, who is the subject who begins to accuse; the  … (136 characters in the file)"
- 131 (K27): row: "the summons of Tertullus at 24:2"; reader: "24:2 does not report a summons of Tertullus."
- 135 (K28): row: "Paul appeals from in front of it at 25:10"; reader: "The appeal «Καίσαρα ἐπικαλοῦμαι» is at 25:11; 25:10 only says he stands before the judgment seat. I graded the … (146 characters in the file)"
- 137 (K28): row: "What tells against it is the verb at the end of 26:1"; reader: "In RP ἀπελογεῖτο is followed by ἐκτείνας τὴν χεῖρα; only SBLGNT ends the verse on it. The argument from the ve … (127 characters in the file)"
- 139 (K29): row: "The ten verses run on one verb, persecute, G1377"; reader: "The verb stands in only three of the ten verses, 26:11, 26:14 and 26:15, in both editions; it is absent from t … (172 characters in the file)"
- 146 (K30): row: "Without 27:27-29 the reader would not know why the boat was within reach"; reader: "No boat is mentioned in 27:27-29; it is secured at 27:16 and next named at 27:30."
- 146 (K30): row: "It is settled when the soldiers cut the boat loose"; reader: "'It' is the suspicion of land that the six verses are said to follow; cutting the boat does not settle it, for … (153 characters in the file)"
- 148 (K31): row: "anchors dropped and foresail raised at 27:40"; reader: "The anchors are cast off and left in the sea, not dropped."
- 148 (K31): row: "some float in on pieces of the hull"; reader: "The text says planks and things from the ship."
- 149 (K31): row: "the people called natives at 28:2 need a country before they can be natives of it"; reader: "The Greek calls them barbarians, non-Greek speakers; natives is the WEB's word."
- 151 (K31): row: "the subject of 28:16 is still the travelling party, its verb is the arrival"; reader: "The party and the arrival verb belong to the when-clause; the main verbs have the centurion and Paul's permiss … (114 characters in the file)"
- 154 (K32): row: "one day with invited hearers becomes two years with whoever comes"; reader: "28:23 says the visitors appointed the day and came in greater number; it does not say they were invited."
- 114 (K34): row: "Greeting the brothers and staying with them is what 21:7 tells of Ptolemais and what 21:8 goes on to tell of Caesarea"; reader: "21:8 has no greeting and no brothers; it tells of entering Philip's house and staying with him."
- 083 (K35): row: "he does there what 15:36 had proposed"; reader: "15:36 proposes the cities where they had proclaimed the word; Syria and Cilicia at 15:41 are not those cities  … (150 characters in the file)"
- 083 (K35): row: "15:41 goes on from 15:40 with the same unnamed subject"; reader: "15:40 names its subject, Paul."
- 132 (K4): row: "Paul denies the temple charge twice in the same words"; reader: "The two verses share the words for found me; the rest of each sentence differs, so the denial is not made in t … (124 characters in the file)"
- counted over the 25 marks above, does the statement stand there? word for word in the row: all; at its passage on the page DISPUTES_Acts.md: all; the reader's own words against it there too: all but 111 (K22), 135 (K28); in a line of the end-review list that names the passage: all
- entry 083, still_open: Both full readers called the boundary close. The writer’s own doubt about the end also stands: 16:1 leaves Paul unnamed too, and the road of 15:41 leads into it without a pause. No question about an edge of this passage was sent on to the end review. What was sent there is two points of wording in the writer’s reasons. The first is that Paul at 15:41 does what 15:36 had proposed. The Sonnet reader gave the same reason against the rival; CR5, the reader who checked every statement of the row after the fix round, could not decide whether it is true, because 15:36 speaks of the cities where they had preached and 15:41 names Syria and Cilicia; record reader K35 calls it false. The second is that … (cut here by the script; 1020 characters in the file)
- entry 083, end_review_items: [{"item": "Acts-ROWS-083", "words": "Two points of wording in the passage's own reasons, not a question about its edges. FIRST, at 15:41. In its reason for the end the writer says: “The end gives Paul his road as 15:39 gave Barnabas his, «Διήρχετο δὲ τὴν Συρίαν» (rp:Acts.15.41), and he does there what 15:36 had proposed, “strengthening the assemblies” (web:Acts.15.41) [INFERRED].” Confirm reader CR5 (claude-sonnet-5-6) could not decide whether the last part is true: “15:36 proposes visiting cities where they had proclaimed the word, 15:41 names Syria and Cilicia; 13:4-14:26, not in the view, would be needed, and from my own knowledge of it those regions are not the tour's preaching cities.” CR5 did not call it false, and found both edges of the passage right. Record reader K35 (claude-sonn … (cut here by the script; 2461 characters in the file)

## E13. The six runs that compared the write-up with its sources (CD1 to CD6)
From: sp_durable/Acts/decision_trail/confirm/v1/landed/CD1/verdicts_CD1.jsonl (sha256 04fc10760f231ab6…)
From: sp_durable/Acts/decision_trail/confirm/v1/landed/CD2/verdicts_CD2.jsonl (sha256 0c1ecc20cd963244…)
From: sp_durable/Acts/decision_trail/confirm/v1/landed/CD3/verdicts_CD3.jsonl (sha256 889e167e1f30d434…)
From: sp_durable/Acts/decision_trail/confirm/v2/landed/CD4_e2/verdicts_CD4_e2.jsonl (sha256 b087f4b261b2de83…)
From: sp_durable/Acts/decision_trail/confirm/f1/landed/CD5/verdicts_CD5.jsonl (sha256 4f33222786865166…)
From: sp_durable/Acts/decision_trail/confirm/f2/landed/CD6/verdicts_CD6.jsonl (sha256 bf7dab3d124de48b…)
- counted, CD1: 114 fields, {"ACCEPT": 85, "FLAG": 29}
- counted, CD2: 141 fields, {"ACCEPT": 98, "FLAG": 43}
- counted, CD3: 137 fields, {"ACCEPT": 134, "FLAG": 3}
- counted, CD4: 122 fields, {"ACCEPT": 116, "FLAG": 6}
- counted, CD5: 103 fields, {"ACCEPT": 99, "FLAG": 4}
  - CD5 not accepted: {"entry": "M8-Acts-007", "field": "still_open", "verdict": "FLAG", "reason": "Nothing in the writer's position or rival in this record says the sound of 2:6 can be read two ways (writer only has 'συνῆλθεν τὸ πλῆθος' at 2:6); the claim about the writer is unsupported here."}
  - CD5 not accepted: {"entry": "M8-Acts-028", "field": "still_open", "verdict": "FLAG", "reason": "This entry's items are RF-06, RS-06 and two reader-drew items; the 7:8/7:9 question (RF-08) is not among them, and 'a fresh address, a citation or a turn to accusation' appears nowhere in this record."}
  - CD5 not accepted: {"entry": "M8-Acts-037", "field": "story", "verdict": "FLAG", "reason": "Only Sonnet gives that reason ('a trouble that falls on the assembly in Jerusalem...'); Fable says 'a trouble the death scene does not contain' and adds Saul's name framing, so attributing it to both overreaches."}
  - CD5 not accepted: {"entry": "M8-Acts-076", "field": "still_open", "verdict": "FLAG", "reason": "Writer says it and Sonnet says the break falls inside 14:20, but Fable only reports that 'the row says where the real break is' and neither reader says a span cannot divide a verse, so 'both readers say so' overreaches."}
- counted, CD6: 4 fields, {"ACCEPT": 3, "FLAG": 1}
  - CD6 not accepted: {"entry": "M8-Acts-051", "field": "still_open", "verdict": "FLAG", "reason": "It says each reader drew a break at 10:16/10:17, then says the Sonnet reader's own reading was 10:9-23, which does not cut there (record my_reading_first: Sonnet 'Acts.10.9-Acts.10.23'); the end-review item Acts-DISPUTES-I … (cut here by the script; 413 characters in the file)
- counted, CD1 to CD4 together: {"ACCEPT": 433, "FLAG": 81}
- decision_trail/confirm/v1/triage/triage_E1.v1.md (d216700ab6d48078…): # E1 triage: 106 items in 61 entries (scripted; read whole) ## M8-Acts-001 (Acts.1.1-Acts.1.5) ### ITEM still_open | FLAG by CD1: The rival is the wri … (cut here by the script; 273198 characters in the file)
- decision_trail/confirm/v1/triage/triage_E1b.v1.md (c439fcbea008a498…): # E1 triage: 6 items in 4 entries (scripted; read whole) ## M8-Acts-120 (Acts.21.37-Acts.21.39) ### ITEM still_open | FLAG by CD4_e2: The first half m … (cut here by the script; 26891 characters in the file)
- decision_trail/confirm/v1/triage/pattern_u.v1.summary.txt (b0a86ed04baf172c…): {"sentences": 185, "with_a_false_claim": 7, "no_span": 102, "ambiguous_who": 17} NOSPAN 004 still_open ? [] [('F', 'Acts.1.15-Acts.1.26', 'very close' … (cut here by the script; 11359 characters in the file)
- decision_trail/confirm/v1/triage/fixes_after_CD5.v1.json (29514f107e0fe23e…): [{"entry": "M8-Acts-037", "field": "story", "old": "and turned it down because the persecution of 8:1 falls on the assembly in Jerusalem, which the scene outside the city does not contain.", "new": "and turned it down: the Fable reader because the day of 8:1 brings a trouble the death scene does not contain, and the Sonnet reader because 8:1 turns to a trouble that falls on the assembly in Jerusalem, which the scene  … (cut here by the script; 2085 characters in the file)
- fable_end_review/routed_items.disputes_after_confirm.v1.jsonl: {"id": "Acts-DISPUTES-I051", "book": "Acts", "kind": "record_disagreement", "decision_ids": ["M8-Acts-051"], "verse": "10:16/10:17", "field": "positions (view) / readers' my_reading_first", "what": "Record disagreement, routed by the coordinating session's answer (received by 2026-12-22T10:18Z) to questions_for_orchestrator/Acts_2026-12-22T1016Z_CD5_landed_two_faults_and_my_triage_errors.md, item B. In M8-Acts-051, both readers' views say the reader drew a break at 10:16/10:1 … (cut here by the script; 2169 characters in the file)

## E14. The readers of the write-up
From: sp_durable/Acts/decision_trail/trail_reader_test.v1.json (sha256 28f7413d6ed58515…)
- readers of the record: name (model, version read): own verdict; passages graded (deci), real, thin, false, findings (find)
- K1 (sonnet-5-5, v 1): fail; deci 16 real 12 thin 4 fals 0 find 19
- K2 (sonnet-5-5, v 1): fail; deci 16 real 16 thin 0 fals 0 find 10
- K3 (sonnet-5-5, v 1): fail; deci 20 real 20 thin 0 fals 0 find 13
- K4 (sonnet-5-6, v 2): fail; deci 16 real 14 thin 1 fals 1 find 24
- K5 (sonnet-5-6, v 2): fail; deci 16 real 16 thin 0 fals 0 find 15
- K6 (sonnet-5-6, v 2): fail; deci 15 real 14 thin 1 fals 0 find 33
- K8 (sonnet-5-6, v 3): fail; deci 8 real 8 thin 0 fals 0 find 16
- K17 (sonnet-5-6, v 3): fail; deci 4 real 3 thin 1 fals 0 find 6
- K18 (sonnet-5-6, v 3): fail; deci 4 real 4 thin 0 fals 0 find 6
- K19 (sonnet-5-6, v 3): fail; deci 4 real 3 thin 0 fals 1 find 8
- K20 (sonnet-5-6, v 3): fail; deci 4 real 4 thin 0 fals 0 find 5
- K21 (sonnet-5-6, v 3): fail; deci 4 real 3 thin 1 fals 0 find 7
- K22 (sonnet-5-6, v 3): fail; deci 4 real 3 thin 0 fals 1 find 7
- K23 (sonnet-5-6, v 3): fail; deci 4 real 3 thin 0 fals 1 find 7
- K24 (sonnet-5-6, v 3): fail; deci 3 real 3 thin 0 fals 0 find 7
- K25 (sonnet-5-6, v 3): fail; deci 4 real 3 thin 0 fals 1 find 5
- K26 (sonnet-5-6, v 3): fail; deci 4 real 3 thin 0 fals 1 find 9
- K27 (sonnet-5-6, v 3): fail; deci 4 real 3 thin 0 fals 1 find 7
- K28 (sonnet-5-6, v 3): fail; deci 4 real 4 thin 0 fals 0 find 10
- K29 (sonnet-5-6, v 3): fail; deci 4 real 4 thin 0 fals 0 find 8
- K30 (sonnet-5-6, v 3): fail; deci 5 real 4 thin 0 fals 1 find 6
- K31 (sonnet-5-6, v 3): fail; deci 4 real 1 thin 0 fals 3 find 9
- K32 (sonnet-5-6, v 3): fail; deci 3 real 2 thin 1 fals 0 find 7
- K33 (sonnet-5-6, v 3): fail; deci 2 real 2 thin 0 fals 0 find 1
- K34 (sonnet-5-6, v 4): fail; deci 2 real 1 thin 0 fals 1 find 3
- K35 (sonnet-5-6, v 7): fail; deci 1 real 0 thin 0 fals 1 find 4
- P1 (sonnet-5-5, v 1): fail; deci 4 real 4 thin 0 fals 0 find 7
- prose reader V1 (claude-sonnet-5-6, record version 4): parts 1 stands, 2 stands, 3 DOES NOT STAND, 4 DOES NOT STAND
- prose reader V2 (claude-sonnet-5-6, record version 4): parts 1 stands, 2 stands, 3 DOES NOT STAND, 4 DOES NOT STAND
- prose reader V3 (claude-sonnet-5-6, record version 4): parts 1 stands, 2 stands
- prose reader V4 (claude-sonnet-5-6, record version 4): parts 1 stands, 2 stands
- counted: passages graded 143; without an entry: ['003', '054']; the grade this record keeps for each (it does not take in the later answers below) {"thin": 9, "real": 122, "false": 12}, not real [('001', 'thin'), ('005', 'thin'), ('007', 'thin'), ('010', 'thin'), ('012', 'thin'), ('058', 'thin'), ('074', 'thin'), ('077', 'false'), ('083', 'false'), ('095', 'thin'), ('112', 'false'), ('114', 'false'), ('126', 'false'), ('130', 'false'), ('131', 'false'), ('132', 'false'), ('146', 'false'), ('148', 'false'), ('149', 'false'), ('151', 'false'), ('154', 'thin')]
- counted, marks per passage with earlier marks: 001: earlier P1 real, now K1 thin/K4 real; 002: earlier P1 real, now K1 real/K4 real; 004: earlier P1 real, now K1 real/K4 real; 005: earlier P1 real, now K1 real/K4 thin
- counted, findings: {"a reader": 325, "from a ruling or our own step": 13}; answers {"followed": 305, "not followed": 33}; not_followed 33, each with why_not: True
- counted, later answers, asked for after the entry was corrected: 16 readers; 21 answers on 20 passages; reader, passage, first mark > later mark: K1 001 thin>real, 007 thin>real, 010 thin>real; K4 005 thin>real, 132 false>thin; K6 074 thin>real; K17 058 thin>real; K19 077 false>real; K21 095 thin>real; K22 112 false>real; K23 114 false>real; K25 126 false>real; K26 130 false>real; K27 131 false>real; K30 146 false>real; K31 148 false>real, 149 false>real, 151 false>real; K32 154 thin>real; K34 114 false>real; K35 083 false>real
- readers_note: The readers in force share the work: each was given its own parts of the record, and each names the version it read. Some parts were read twice; where two readers in force graded a passage, the lowest grade counts here and every mark stays under marks. All of them were shown every given file whole (measured, under each reader). The prose readers grade nothing; they stand under prose_readers.
- limit: All the readers are Claude Sonnet models (claude-sonnet-5-5 or claude-sonnet-5-6), so their agreement is not that of independent model families.
- limit: The readers up to K34 graded four versions of the record, and their later answers were given on a fifth. K35 graded one passage, M8-Acts-083, on version 7, and its later answer was given on the record in force. No reader graded every passage on one version.
- limit: The readers put 24 marks on 21 statements in the closed rows, in 17 passages, calling them false. The rows were not changed (ruling R253, point 2, and ruling R288 for M8-Acts-083); each passage has an item on the end-review list with the reader's words, and the statements are listed in the file named under row_statements_called_false.
- limit: The record was corrected four times after it was read. The first two times: the first round follows the record readers up to K33, the second follows K34 and the prose readers. The texts of the second round were read afterwards only by an outside wording check (E1, claude-sonnet-5-6), which grades nothing. It called six places hard to read, and its own words were put in there; no reader has read those six replacements since. The third time (ruling R275) nine sentences changed, all about 7:1/7:2 and 7:8/7:9: six in the entries of M8-Acts-027 and M8-Acts-028 and three in the end-review lists. One outside check (E2, claude-sonnet-5-6) read them beside the records they speak of and found no fault; it grades nothing. The fourth time (ruling R288) only the entry of M8-Acts-083 changed, in K35's own words where K35 gave them. K35 then graded its reason real; no other reader has read the entry as it now stands.
- 2:42-47, how its findings were answered: [{"id": "K1-10", "answer": "followed", "how": "in its words"}, {"id": "K1-13", "answer": "followed", "how": "in its words"}, {"id": "K1-15", "answer": "followed", "how": "in its words"}]

## E15. The two wording checks
From: sp_durable/Acts/review/record_check/edit_v1/E1/edit_check_E1.json (sha256 a5d6624a90ff319c…)
From: sp_durable/Acts/review/record_check/edit_v2/E2/edit_check_E2.json (sha256 188f1d1217ba38a4…)
- E1: {"attempt_id": "acts_edit_E1_a1", "reviewer_model": "claude-sonnet-5-6", "texts_read": 61}
  - fault: {"n": 7, "decision_id": "M8-Acts-014", "kind": "points_wrong", "text": "Of the other two, the Fable reader asks that whoever holds the tagging confirm the parse disagreement at 3:15", "why": "After 'Of the other two' the first of  … (cut here by the script; 498 characters in the file)
  - fault: {"n": 14, "decision_id": "M8-Acts-037", "kind": "repeat", "text": "belongs with this passage, taken together with the three-verse row 8:1-3", "why": "This passage is itself the three-verse row 8:1-3, so the sentence asks whether 8 … (cut here by the script; 453 characters in the file)
  - fault: {"n": 25, "decision_id": "M8-Acts-071", "kind": "broken", "text": "The Sonnet reader's own division had no break there, so neither blind reader drew it", "why": "A word is missing. 'So neither' does not follow from the Sonnet read … (cut here by the script; 469 characters in the file)
  - fault: {"n": 41, "decision_id": "M8-Acts-119", "kind": "points_wrong", "text": "while the crowd follows shouting; it begins at 21:31", "why": "After the new semicolon 'it' follows 'the crowd follows', at the end of a list after a colon,  … (cut here by the script; 407 characters in the file)
  - fault: {"n": 44, "decision_id": "M8-Acts-121", "kind": "points_wrong", "text": "with letters in hand; it begins at 21:40", "why": "The new semicolon puts 'it' at the end of a list after a colon about what Paul does and tells, far from 'T … (cut here by the script; 384 characters in the file)
  - fault: {"n": 48, "decision_id": "M8-Acts-130", "kind": "points_wrong", "text": "Reading the rows, each kept the writer’s edges", "why": "'Each' means the two readers, but a sentence about the soldiers and the tribune now stands between i … (cut here by the script; 365 characters in the file)
- E2: {"attempt_id": "acts_edit_E2_a1", "reviewer_model": "claude-sonnet-5-6", "texts_read": 9, "checked": ["1: A, B, C, D, E, F, G", "2: B, C, D, E, F, G", "3: B, C, D, E, F, G", "4: B, C, D, E, F", "5: B, C, D", "6: B, C, D, E, F", "7: C, E (quotation matches the M8-Acts-028 note word for word)", "8: C, F (quotation matches the M8-Acts-028 note word for word)", "9: A, E, F, G"], "faults": []}
- decision_trail/record_answers.v2.json (cb9f7b1aa56c612e…), parts that name the wording checks: [{"book": "Acts", "disputes_read_sha256": "86eb0397d3a8…", "disputes_corrected_sha256": "26bc55159f2a…", "answered_by": "claude-opus-5-6, the orchestrating session", "note": "Second round of corrections, on version 86eb0397d3a8 of the record: the 3 findings of record reader K34 and t … (cut here by the script; 326886 characters in the file)

## E16. The checks before the close
From: sp_durable/Acts/close/trail_check.v1.out (sha256 b5cacdb1140549df…)
From: sp_durable/Acts/close/suite_report.v1.out (sha256 5a819ee4e3fac801…)
From: sp_durable/Acts/close/closer_dry_run.v3.out (sha256 b4f72c5ad8710f2a…)
- trail check: UNMET T10: the find test must reach one of the three hardest decisions (M8-Acts-028, M8-Acts-027, M8-Acts-069) in three steps or fewer, and say why it was decided so
ACCEPTED T10: Acts/decision_trail/readers/K5/E15.json: kept with plain line ends (a2009805363d); a named report has its digest with Windows line ends (de748c2ea498), and the pair is filed
ACCEPTED T10: Acts/decision_trail/readers/K5/E20.json: kept with plain line ends (430b4b49ad5a); a named report has its digest with Windows line ends (37112151e769), and the pair is filed
ACCEPTED T10: Acts/decision_trail/readers/K5/E24.json: kept with plain line ends (acc60ee4a2db); a named report has its digest with Windows line ends (7f9db8d … (cut here by the script; 8173 characters in the file)
- suite: {  "report": "<home>\\AppData\\Local\\Temp\\claude\\s\\390119292798\\scratchpad\\acts_p0\\trail1\\r212\\v17\\close\\last\\suite\\rows_v3_copy.jsonl.validator_report.json",  "hard_status": "GREEN",  "nfd_hard_e01": false,  "triage_flags": 196,  "dead_members": [],  "worklists": { "refs_mirror": 0, "refs_mirror_listed": 0, "refs_mirror_reconciled": true  },  "per_check": { "citation_sweep": "GREEN", "greek_no … (cut here by the script; 677 characters in the file)
- dry run, end: ection, difference, moved boundary and low-confidence row
MET    G8 disputes: every entry states who held what, who ruled, why, and the outcome
MET    G8 disputes: no thin ruling (12 words or more, names a verse, not copied from another entry)
22/22 gates MET

- files in the book folder or in close/ that look like a closing receipt: []

## E17. Every worker run
From: sp_durable/Acts/decision_trail/worker_runs.v4.jsonl (sha256 ae27dadaecf73aae…)
counted: 104 runs; without instructions or launch message: 0
p0_device_inventory_a1#e1 opus-5-5; p0_toolport_t2_a1#e1 opus-5-5; strategy_a1#e1 opus-5-5; p0_toolport_t1_a1#e1 opus-5-5; p0_toolport_t3_a1#e1 opus-5-5; strategy_check_c1_a1#e1 opus-5-5; strategy_check_c2_a1#e1 opus-5-5; p0_toolport_t3f_a1#e1 opus-5-5; strategy_a2_a1#e1 opus-5-5; strategy_a2_a1#e2 opus-5-5; p0_toolkit_t4_a1#e1 opus-5-5; p0_toolkit_t4f_a1#e1 opus-5-5; p0_toolkit_t4f2_a1#e1 opus-5-5; toolkit_review_k1_a1#e1 opus-5-5; toolkit_review_k2_a1#e1 opus-5-5; toolkit_review_k1c_a1#e1 opus-5-5; toolkit_confirm_kc_a1#e1 opus-5-5; writer_tooling_w0_a1#e1 opus-5-5; writer_tooling_w0_a1#e2 opus-5-5; lexical_install_lx1_a1#e1 opus-5-5; lexical_install_lx2_a1#e1 opus-5-5; lexical_codes_lx3_a1#e1 opus-5-5; writer_W01_a1#e1 opus-5-5; writer_W02_a1#e1 opus-5-5; writer_W03_a1#e1 opus-5-5; writer_W04_a1#e1 opus-5-5; writer_W05_a1#e1 opus-5-5; writer_W06_a1#e1 opus-5-5; writer_W01_a1#e2 opus-5-5; writer_W04_a1#e2 opus-5-5; writer_W07_a1#e1 opus-5-5; writer_W08_a1#e1 opus-5-5; writer_W09_a1#e1 opus-5-5; writer_W10_a1#e1 opus-5-5; writer_W11_a1#e1 opus-5-5; writer_W12_a1#e1 opus-5-5; writer_R1_a1#e1 opus-5-5; fix_FX1_a1#e1 opus-5-5; fix_FX2_a1#e1 opus-5-5; fix_FX3_a1#e1 opus-5-5; fix_FX3_a1#e2 opus-5-5; story_SW1_a1#e1 opus-5-5; story_SW2_a1#e1 opus-5-5; story_SW3_a1#e1 opus-5-5; story_SW4_a1#e1 opus-5-5; story_SW5_a1#e1 opus-5-5; story_SW4_a1#e2 opus-5-5; story_SW1_a1#e2 opus-5-5; reader_S1_a1#e1 sonnet-5-5; reader_S2_a1#e1 sonnet-5-5; reader_S3_a1#e1 sonnet-5-5; reader_F1_a1#e1 fable-5-2; reader_F2_a1#e1 fable-5-2; reader_F3_a1#e1 fable-5-2; ruling_a1#e1 fable-5-2; confirm_CR1_a1#e1 sonnet-5-5; confirm_CR2_a1#e1 sonnet-5-5; confirm_CR3_a1#e1 sonnet-5-5; confirm_CR4_a1#e1 sonnet-5-5; confirm_CR1_a1#e2 sonnet-5-5; confirm_CR3_a1#e2 sonnet-5-5; confirm_CD1_a1#e1 sonnet-5-5; confirm_CD2_a1#e1 sonnet-5-5; confirm_CD3_a1#e1 sonnet-5-5; confirm_CD4_a1#e2 sonnet-5-5; confirm_CD5_a1#e1 sonnet-5-5; confirm_CD6_a1#e1 sonnet-5-5; record_K1_a1#e2 sonnet-5-5+sonnet-5-6; record_K2_a1#e1 sonnet-5-5; record_K3_a1#e1 sonnet-5-5; record_P1_a1#e1 sonnet-5-5; record_K4_a1#e5 sonnet-5-6; record_K5_a1#e5 sonnet-5-6; record_K6_a1#e5 sonnet-5-6; record_K8_a1#e6 sonnet-5-6; record_K17_a1#e7 sonnet-5-6; record_K18_a1#e7 sonnet-5-6; record_K19_a1#e7 sonnet-5-6; record_K20_a1#e7 sonnet-5-6; record_K21_a1#e7 sonnet-5-6; record_K22_a1#e7 sonnet-5-6; record_K23_a1#e7 sonnet-5-6; record_K24_a1#e7 sonnet-5-6; record_K25_a1#e7 sonnet-5-6; record_K26_a1#e7 sonnet-5-6; record_K27_a1#e7 sonnet-5-6; record_K28_a1#e7 sonnet-5-6; record_K29_a1#e7 sonnet-5-6; record_K30_a1#e7 sonnet-5-6; record_K31_a1#e7 sonnet-5-6; record_K32_a1#e7 sonnet-5-6; record_K33_a1#e8 sonnet-5-6; prose_V1_a1#e1 sonnet-5-6; prose_V2_a1#e1 sonnet-5-6; record_K34_a1#e9 sonnet-5-6; prose_V3_a1#e1 sonnet-5-6; prose_V4_a1#e1 sonnet-5-6; edit_E1_a1#e1 sonnet-5-6; find_FT1_a1#e1 sonnet-5-6; edit_E2_a1#e1 sonnet-5-6; find_FT2_a1#e1 sonnet-5-6; notes_N1_a1#e1 sonnet-5-6; confirm_CR5_a1#e1 sonnet-5-6; record_K35_a1#e1 sonnet-5-6

## E18. The first reader of these notes
From: sp_durable/Acts/review/record_check/notes_v1/N1/notes_check_N1.json (sha256 2f8adad0269185cb…)
From: sp_durable/Acts/review/record_check/notes_v1/N1/notes_check_N1.what_was_done.json (sha256 be65d8c722a8dc89…)
From: sp_durable/Acts/close/NOTES.draft.v1.md (sha256 97a72920a7752e18…)
- reader: {"attempt_id": "acts_notes_N1_a1", "reviewer_model": "claude-sonnet-5-6", "last_line_read": ["- 121 still_open: \"How far 24:10 and 26:1 govern 21:40, sinc", "- 26:31: boundary rests on it: NO: 26:31 lies inside 26:24-3"]}
- faults 8; followed 8, not followed 0; reader's model measured claude-sonnet-5-6
- keys and sizes of the answer: {"packet_sha256": 2, "last_line_read": 2, "checked": 13, "faults": 8, "not_covered": 22}

## E19. The list of files to publish (a trial run of the script; the real one is made after you)
From: <home>/AppData/Local/Temp/claude/7d39b8f3c29da5d9/26cf239a-a933-471d-b666-1c084000cf2e/scratchpad/actsfin/list/try1.json (sha256 03a43a1257a53712…)
- count 2321, bytes 50565089
- left_out_of_the_book_folder: {"a reading packet: together they hold nearly the whole of both Greek texts; made again by the listed scripts": 348, "a trial copy, or instructions that were never sent": 40, "a writer's working file that no record names": 1036, "an earlier copy kept when a file was replaced": 211, "built from the lexicon files; never committed": 90, "holds lexicon entries; never committed": 38, "marked not for commit": 10, "the orchestrator's scratch is never committed": 536, "the state files of the running work, not of the result": 4}
- left_out_other: []
- named_but_not_a_file_of_this_book: {"Acts_2026-12-22T0656Z_confirm_flags.md": ["disputes record"], "Acts_2026-12-22T0918Z_confirm_cost_and_five_rulings.md": ["disputes record"], "Acts_2026-12-22T1016Z_CD5_landed_two_faults_and_my_triage_errors.md": ["disputes record"], "Acts_2026-12-22T1023Z_CD6_landed_051_flag_T7_has_23_words.md": ["disputes record"], "Acts_lean_close.json": ["rows"], "CARRY_LIST.v1.json": ["notes"], "NOTES.md": ["disputes record", "word list"], "_test_tools_rom.py": ["notes", "worker list"], "gen_toolkit_rom.py": ["notes", "worker list"], "morphgnt_credit_draft.md": ["w … (cut here by the script; 631 characters in the file)
- files_with_the_local_account_name: 615
- cited_and_left_out: greek_substrate/byzantine_rp_PRIMARY/ACT.csv [source texts and lexicons are neve]; greek_substrate/tools/greek_lib.py [source texts and lexicons are neve]; lexical_substrate/B_sblgnt_morphgnt_nt/65-Ac-morphgnt.txt [source texts and lexicons are neve]; Acts/decision_trail/story_packets/SHARE_1_facts.md [a reading packet: together they ho]; Acts/decision_trail/story_packets/SHARE_2_facts.md [a reading packet: together they ho]; Acts/decision_trail/story_packets/SHARE_3_facts.md [a reading packet: together they ho]; Acts/decision_trail/story_packets/SHARE_4_facts.md [a reading packet: together they ho]; Acts/decision_trail/story_packets/SHARE_5_facts.md [a reading packet: together they ho]; Acts/fix_pass/packs/pack_FX3.jsonl [a reading packet: together they ho]; Acts/lexical/lexical_layer.py [built from the lexicon files; neve]; Acts/writer/repair_pack.v2.jsonl [a reading packet: together they ho]; Rom/tools/gen_toolkit_rom.py [shared by several books, or anothe]; campaign/decision_index/GLOSSARY.v1.md [shared by several books, or anothe]; campaign/decision_index/STANDARD_DRAFT.v1.md [shared by several books, or anothe]; campaign/decision_index/check_minimum_trail.py [shared by several books, or anothe]; campaign/decision_index/show_decision.py [shared by several books, or anothe]
- counted on the list: whole texts of Acts: ["sp_durable/Acts/Acts_rp.txt", "sp_durable/Acts/Acts_sbl.txt", "sp_durable/Acts/Acts_web.usfm", "sp_durable/Acts/Acts_web_clean.txt"]; names with "transcript": 0; with "mirror": 9; with ".pre_": ["sp_durable/Acts/decision_trail/story_packets/BRIEF_SW4.md.pre_d32590c2bf45", "sp_durable/Acts/decision_trail/story_packets/launch_message_SW4.txt.pre_d1190caef512"]; "packet" or "pack": 124
- scan of all listed files (scan4.out, last line): LEXICON: files with pieces of entries: 0
- counted: verses in Acts_rp.txt 1005, in Acts_sbl.txt 1002

## E20. The trial in a copy of main
From: <home>/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_p0/trail1/r212/v17/carry/ct3.out (sha256 11ef79911786af10…)
From: <home>/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_p0/trail1/r212/v17/carry/ps4.out (sha256 bb0881d71e6d98e2…)
From: <home>/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_p0/trail1/r212/v17/carry/run_checks.py (sha256 6f278a74d44b823b…)
The copy was main plus the listed files (an earlier trial run of the list, same files and digests), plus campaign/decision_index for the last checks. "rc" 0 means the script passed; "last" is the end of what it printed.
- T + "_test_tools_acts.py": {"rc": 0}
- T + "_test_marks_tools_acts.py": {"rc": 0, "last": "failed\": 0, \"vectors\": 1751, \"ported\": 1672, \"failures\": []}"}
- T + "_test_ngram7_mask.py": {"rc": 0, "last": "CHECKS 5 FAILED 0"}
- T + "_toolkit_selfcheck.py": {"rc": 1}
- T + "run_validator_suite.py": {"rc": 0}
- T + "check_marks.py": {"rc": 1}
- T + "check_register.py": {"rc": 1}
- T + "check_universals.py": {"rc": 1}
- T + "check_tiling.py": {"rc": 0}
- T + "check_web_quotes.py": {"rc": 0}
- "Acts/_validate_strategy_acts.py": {"rc": 0}
- P + "check_all_quotes_acts.py": {"rc": 0, "last": "every quotation found"}
- P + "check_mark_claims_acts.py": {"rc": 0, "last": "⸂ἔστω ὑμῖν⸃» (sbl:Acts.28.28), «⸀τοῦτο» (sbl:Acts.28.28) and"}
- P + "test_sweep_web_norm.py": {"rc": 0}
- P + "pmarks_selftest_acts.py": {"rc": 0}
- P + "integrity_acts.py": {"rc": 1, "err": "FileNotFoundError: [Errno 2] No such file or directory: 'Acts\\\\freeze\\\\CYCLE_STATE.md'"}
- P + "check_all_quotes_acts.py": {"rc": 0, "last": "selftest PASS []"}
- P + "check_mark_claims_acts.py": {"rc": 0, "last": "selftest PASS []"}
- P + "test_adapter_acts.py": {"rc": 0}
- C + "run_closer_acts.py": {"rc": 0, "last": "22/22 gates MET"}
- C + "notes_figures_acts.v2.py": {"rc": 0, "last": "88, point 1).\", \"rows_file\": \"Acts/fix_pass/applied/rows_aft", "same bytes as filed": true}
- "Acts/decision_trail/gen_disputes_md.py": {"rc": 0, "last": "1, 'RF-01': 1, 'RS-02': 1, 'RF-03': 1, 'RS-05': 1, 'K23': 1}", "same bytes as filed": false}
- C + "build_notes_acts.v2.py": {"rc": 0, "last": ", 'AGAIN_P': '20', 'TF': '21', 'TF2': '21', 'NOWREAL': '19'}", "same bytes as filed": true}
- C + "adv_disputes_md_acts.py": {"rc": 0, "last": "bad: 0 of 25"}
- D + "check_minimum_trail.py": {"rc": 1, "last": "c1c28873ceac\", \"process\": \"lean\", \"older_copies_skipped\": 2}"}
- D + "test_minimum_trail.py": {"rc": 1, "last": "{'entry true': 4, 'story incomplete': 1, 'story true': 3} []", "err": "KeyError: 'web'"}
- D + "gen_decision_index.py": {"rc": 0, "last": "24.27\", \"Acts.13.32-Acts.13.37\"], \"older_copies_skipped\": 2}", "same bytes as filed": false}
- C + "mk_sidecar_acts.py": {"rc": 0, "last": "written 22 in 18 22/22 gates MET 10", "same bytes as filed": true}
- marks.log begins: {  "rows_checked": 154,  "rows_citing_marks": 154,  "flag_count": 9,  "flags": [   {
- register.log begins: {  "rows_checked": 154,  "flag_count": 1,  "by_class": {   "mark_as_agent": 1  },  "
- universals.log begins: {  "claims_seen": 262,  "flag_count": 186,  "tier_vocabulary_dampened": 0,  "e16_exclu
- mark_claims.log begins: {"claims": 994, "agree": 960, "to_read": 34} - M8-Acts-009 WEB 2:23 said present: SBLGNT 
- trail_check.log, what is not met in the copy: UNMET T9: fix_pass/applied/rows_after_fix_lanes.v3.jsonl cites lexical_layer.py, which is not saved in the project | UNMET T9: decision_trail/worker_runs.v4.jsonl cites Rom/tools/gen_toolkit_rom.py, which is not saved in the project | UNMET T9: decision_trail/worker_runs.v4.jsonl cites _test_tools_rom.py, which is not saved in the project | UNMET T9: decision_trail/worker_runs.v4.jsonl cites gen_toolkit_rom.py, which is not saved in the project | UNMET T9: decision_trail/worker_runs.v4.jsonl cites greek_lib.py, which is not saved in the project | UNMET T9: decision_trail/worker_runs.v4.jsonl cites lexical_layer.py, which is not saved in the project | UNMET T9: decision_trail/worker_runs.v4.jsonl cites spec_t1.py, which is not saved in the project | UNMET T10: the find test must reach one of the three hardest decisions (M8-Acts-028, M8-Acts-027, M8-Acts-069) in three steps or fewer, and say why it was decided so
- counted, unplaced records: filed 33, copy 24; only in the filed one: {"routed_items.two_row.v1.jsonl": 1, "routed_items.two_row_c.v1.jsonl": 4, "routed_items.two_row_d.v1.jsonl": 2, "routed_items.writer_rows.v1.jsonl": 2}
- counted, index lines whose uncertain_records differ (passage, filed, copy): [["Acts.5.27-Acts.5.32", 1, 0], ["Acts.9.32-Acts.9.35", 2, 0], ["Acts.12.18-Acts.12.24", 1, 0], ["Acts.21.1-Acts.21.6", 1, 0], ["Acts.24.10-Acts.24.21", 1, 0], ["Acts.27.9-Acts.27.12", 1, 0], ["Acts.28.17-Acts.28.22", 1, 0], ["Acts.28.30-Acts.28.31", 1, 0]]
- index built in the working folder with files of the scratch folder saved_2026-12-21 hidden: ows_sha256": "7072d9c1cd0585e84dc7e0c790e8e9edb1a14397b472f59117f3c1c28873ceac", "sha256": "ca384d95eb7d…", "hardest": ["Acts.7.1-Acts.7.8", "Acts.6.8-Acts.6.15", "Acts.13.26-Acts.13.31", "Acts.24.22-Acts.24.27", "Acts.13.32-Acts.13.37"], "older_copies_skipped": 227} hidden 195 
- made-up test files: counted in the working folder under Acts/orchestrator_scratch/saved_2026-12-21: 195 json or jsonl files in all, by name {"rows.jsonl.validator_report.json": 94, "rows.jsonl": 64, "MANIFEST.v1.json": 4, "W05_rows.jsonl": 3, "W05_rows.jsonl.validator_report.json": 3, "selftest_result.json": 2, "suite.jsonl": 2}; the run above hid all of them, so this packet does not show which of them the program took for versions of the book
- the page, its running numbers in the headings left aside: passage headings filed 141, copy 141, same set True, same lines in any order True; the fewest headings that must move to turn one order into the other: ["## Acts 5:27-32", "## Acts 21:1-6", "## Acts 28:17-22"]
- integrity.log: thlib.py", line 1013, in open return io.open(self, mode, buffering, encoding, errors, newline) ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ FileNotFoundError: [Errno 2] No such file or directory: 'Acts\\freeze\\CYCLE_STATE.md' 
- confirm.log: n open return io.open(self, mode, buffering, encoding, errors, newline) ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ FileNotFoundError: [Errno 2] No such file or directory: 'Acts\\fix_pass\\confirm\\v5_neighbours\\view_CR5.md' 
- toolkit_selfcheck.log: { "checks": 196, "passed": 156, "failed": [ "E-65 predecessor source John/verse_inventory.json is readable", "E-65 predecessor source John/web_greek_verse_check.json is readable", "E-65 predecessor source John/web_greek_offset_map.json is readable", "E-65 predecessor source John/pmarks_John.json is readable", "E-65 predecessor source John/john_device_inventory.json is readable", "E-65 predecessor source John/john_sta
- the same selfcheck in the working folder (self_live.out): { "checks": 160, "passed": 160, "failed": [], "scope": "full", "toolkit": "C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable\\sp_durable\\Acts\\tools\
- scripts on the list, and how many name a fixed place on one computer (ps4.out): scripts 689 with a fixed place 194
- counted on the list: .py files 669

## E21. What main held on the day of the trial
From: C:/tmp/logos-scripture-graph/m8-lean-close/acts_clean_test1/base_tree.json (sha256 0515cc0e10b50b2d…)
- main at b0780615806558e2aa1ff9ae1a0716362b8f8f64: 20043 paths; under campaign/decision_index: 0; under M8_fable/sp_durable/Acts: 0
- other divisions of Acts on main (files named Acts/chunks.jsonl): ["M1_cursor/audit/restarts/2026-07-04T175030Z/book_chunks/Acts/chunks.jsonl", "M1_cursor/book_chunks/Acts/chunks.jsonl", "M2_claude_sonnet5/book_chunks/Acts/chunks.jsonl", "M3_claude_frontier/book_chunks/Acts/chunks.jsonl", "M4_codex_gpt55/book_chunks/Acts/chunks.jsonl", "M5_gemini_thinking/audit/restarts/2026-07-04T184859Z/book_chunks/Acts/chunks.jsonl", "M5_gemini_thinking/book_chunks/Acts/chunks.jsonl", "M6_fable5/book_chunks/Acts/chunks.jsonl"]
- whole Greek texts on main under M8_fable/greek_substrate: ["greek_substrate/README.md", "greek_substrate/STAGING_RECEIPT.v1.json", "greek_substrate/_build_receipt.py", "greek_substrate/_stage_and_verify.py", "greek_substrate/byzantine_rp_PRIMARY", "greek_substrate/derived", "greek_substrate/fixture", "greek_substrate/sblgnt_SECONDARY", "greek_substrate/tools"]

## E22. The dictionary
From: sp_durable/Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl (sha256 7072d9c1cd0585e8…)
From: sp_durable/Acts/disputes.json (sha256 44c33ec223a4f41e…)
From: C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/lexical_substrate/RESOURCE_INDEX.md (sha256 d1c93a8a06b18601…)
From: C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/lexical_substrate/STAGING_RECEIPT.v1.json (sha256 4f7d3f8508dfdf40…)
From: <home>/AppData/Roaming/Claude/side-session-notes/local_f077ec81-ff5c-48f2-8473-8241f49e34e1/T976/SOURCE_TEXT_ATTRIBUTION.proposed.md (sha256 b41d813bb527bf68…)
- counted: rows that name Abbott 65 of 154; entries of disputes.json 8 of 141
- counted, other dictionary names: rows {}; entries {"Strong": 1}; "lexicon" in rows 3
- receipt for the file: {
   "set": "C_greek_lexicons",
   "repo": "translatable-exegetical-tools/Abbott-Smith",
   "commit": "8c00cb244761aa23659421a8cbbbf7a3b27b7d59",
   "path": "abbott-smith.tei.xml",
   "stored_as": "C_greek_lexicons/abbott-smith.tei.xml",
   "size": 5698817,
   "git_blob_sha1": "e10dcfa534dbc71168ca6ac273e991348bab2bb2",
   "sha256_raw": "99821bee4116…",
   "blob_and_size_match": true,
   "bom": false,
   "nul_bytes": 0,
   "cr_bytes": 58990,
   "utf8": true,
   "do … (cut here by the script; 589 characters in the file)
- resource index, lines on it: | Greek dictionaries (Abbott-Smith, STEPBible) | `C_greek_lexicons/` | word meaning |
- the file itself, its head: <?xml version="1.0" encoding="UTF-8"?> <?xml-stylesheet type="text/xsl" href="./releases/abbott-smith.xsl"?> <TEI xmlns="http://www.crosswire.org/2013/TEIOSIS/namespace" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.crosswire.org/2013/TEIOSIS/namespace http://www.crosswire.org/OSIS/teiP5osis.2.5.0.xsd"> <teiHeader> <fileDesc> <titleStmt> <title>A MANUAL GREEK LEXICON OF THE NEW  … (cut here by the script; 37108 characters in the file)
- the file itself: "licen[cs]e", "public domain" or "copyright" in its head: 0
- the credit file proposed for main: ## Abbott-Smith, Manual Greek Lexicon of the New Testament — public domain (as recorded by its transcription project)

- **Title:** A Manual Greek Lexicon of the New Testament (1922)
- **Author:** G. Abbott-Smith
- **License:** public domain, as recorded for this campaign from the README of
  the project that transcribed it. The file itself carries no licence
  statement.
- **Source:** https://github.com/translatable-exegetical-tools/Abbott-Smith,
  file `abbott-smith.tei.xml`
- **Pinned commit:** `8c00cb244761aa23659421a8cbbbf7a3b27b7d59`
- **Source file sha256:** `99821bee4116…`
- **What is used here:** short reports of what an entry says about a word, in
  the reasons for passage boundaries. In Matthew 72 passages name it. The
  lexicon file is not in this repository.

## STEPBible lexicons of Tyndale House, Cambridge — CC BY 4.0 (short reports only)

- **Titles:** Translators Brief lexicon of Extended Strongs fo … (cut here by the script; 3183 characters in the file)

## E24. The list for the end review
From: sp_durable/Acts/fable_end_review/routed_items.r178.v1.jsonl (sha256 f4a1ae4ceb4f65ef…)
- counted: 204 lines in 15 files; status {"None": 196, "open": 5, "settled_in_the_fix_pass": 3}; settled: ["Acts-READERS-NEITHER_DREW-05", "Acts-READERS-BOTH_DREW_WE_LACK-01", "Acts-READERS-BOTH_DREW_WE_LACK-01"]
- counted: entries of disputes.json with end_review_items 113 of 141; would_change_it that begins UNAVAILABLE 34
- passages without an entry: 003 1:12-1:14; 013 3:1-3:10; 035 7:51-7:53; 054 10:34-10:43; 055 10:44-10:48; 060 11:27-11:30; 081 15:22-15:29; 086 16:11-16:15; 092 17:16-17:21; 097 18:12-18:17; 108 20:7-20:12; 124 22:22-22:29; 150 28:7-28:10
- confirm.v1: {"id": "Acts-CONFIRM-I069", "kind": "wording", "decision_ids": ["M8-Acts-068"], "verse": "13:20", "field": "device_notes", "what": "Wording item, left as it is by the coordinating session's ruling of 2026-12-22T07:08Z on questions_for_orchestrator/Acts_2026-12-22T0656Z_confirm_flags.md (item 4, option a): in M8-Acts-068 device_notes, at 13:20, a verse tag stands with no quotation before it, just before the quotation of that verse. Cause: the fix round's tag pass (fix_pass/too … (cut here by the script; 1691 characters in the file)
- confirm.v1: {"id": "Acts-CONFIRM-I053", "kind": "wording", "decision_ids": ["M8-Acts-052"], "verse": "10:23", "field": "observed_substrate_signals", "what": "Quote is byte-exact, but OLD named the hit 'the morning departure' and the quoted words are the lodging clause that precedes it; the transition (Τῇ δὲ ἐπαύριον ... ἐξῆλθεν) is the next sentence, so the new quote may not be the hit's words and the true gloss was lost.", "reader_words": {"sentence": "NARRATIVE_TRANSITION hit at 10:23, … (cut here by the script; 1372 characters in the file)
- confirm_cr5.v1: {"id": "Acts-ROWS-083", "kind": "wording", "decision_ids": ["M8-Acts-083"], "verse": "15:41; 15:40", "field": "boundary_rationale; strongest_rejected_alternative", "status": "open", "what": "Two points of wording in the passage's own reasons, not a question about its edges. FIRST, at 15:41. In its reason for the end the writer says: “The end gives Paul his road as 15:39 gave Barnabas his, «Διήρχετο δὲ τὴν Συρίαν» (rp:Acts.15.41), and he does there what 15:36 had proposed, “st … (cut here by the script; 7564 characters in the file)
- later_answers.v1: {"ruling": "route_to_fable", "status": "open", "id": "Acts-THIN-K4-132", "from": "record reader K4 (acts_record_K4_a1#e5), asked once more with the standard's question, in its later answer", "decision": "The passage stands as it is. Asked once more, with the entry as it then stood, record reader K4 still grades the reason thin. Under OW-40 and the standard it goes to the end review: the fix-up rounds are used up, and the rows are closed.", "order": "Record reader K4, asked again, graded the reason of this passage thin. Its words are under later_answer. Say whether the break stands, and give the reason that is missing.", "later_answer": "I grade ruling.reason as it now stands. I find nothing false in it: it names the governor's nod at 24:10, the cry about the resurrection at 24:21, and the denial begun at 24:12 that 24:18 finishes by taking up the words \"found me\". But it names no rival by verse, gives no rival's best argument and says nothing of the doubt, although the confidence is medium. The record holds an end at 24:23, where the adjournment and custody order close the hearing  … (cut here by the script; 1745 characters in the file)
- ruling_and_readers.v1: {"id": "Acts-RULING-21:40", "book": "Acts", "kind": "ruling_path", "decision_ids": ["M8-Acts-120", "M8-Acts-121"], "verse": "21:39/21:40", "what": "21:40 (cut at 21:39/21:40, medium_low; rows 120 and 121 stand). As it happened: the judge's own first division didn't cut there and marked the place unsure; it moved only after setting 24:10 and 26:1 beside 21:40. (Coordinating session's wording, 2026-12-22; each fact checked against the judge's record.)", "judge_record": {"first_division_cuts_the_seam": false, "first_division_unsure_entry": "21:39/21:40", "decided_by": "Three things together. (1) Syntax of 21:40: the grant is a three-word genitive absolute subordinate to the main verbs «κατέσεισεν» and «προσεφώνει», so the text itself places the grant inside the frame sentence, as its background, rather than as the last turn of the dialogue; the tribune is given no reply in direct speech. (2 … (cut here by the script; 3352 characters in the file)
