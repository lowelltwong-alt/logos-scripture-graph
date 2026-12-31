# Acts: notes for whoever reads this book's chunks later

Process LEAN_BOOK_PROCESS.v1 (OW-49). 154 chunks over 1,004 WEB verses, rows sha256 `7072d9c1cd0585e84dc7e0c790e8e9edb1a14397b472f59117f3c1c28873ceac`. Not closed when this was written.

**One check is NOT MET.** A new reader, given only the index and the lookup script, must find one of the three hardest decisions, and why it was made so, in three lookups or fewer. Two readers tried, one after the other. Both found the right passage (7:1-8) and explained it, and both used four lookups. What failed is the number of lookups, not the finding. Both attempts are kept whole in `decision_trail/find_tests/`. The limit was not changed and no third reader was sent.
Lowell, the owner of the project, authorized Acts to close with this one check recorded as NOT MET. The full words, and what the permission depends on, are in `fable_end_review/routed_items.find_test.v1.jsonl`. It covers this check and this book only; every other requirement still had to be met. No exception was built into any script. The closing script doesn't ask about this check, so its own receipt is silent about it: read `close/receipt_sidecar.v1.json` with it. The end review looks at the check again (`Acts-FIND-TEST`, campaign candidate 168).

**What "confirmed" means here, and what it does not.** Two readers, each working alone, read all 154 rows. After that, 128 rows were changed. The closing script asks that each changed row, and the row on either side of it, was checked in its final form: 150 rows. No one reader checked them all. A script joined it from three kinds of reading, and its record, `close/confirm.final.v2.json`, says for each row which kind it had:
- **129 rows**, the 128 changed ones and one unchanged neighbour, 5:27-32: four fresh readers checked them against the change list. They judged the wording and were not asked about the boundaries.
- **2 unchanged neighbours, 7:51-53 and 15:36-41**: a fifth fresh reader checked every statement and both edges of each.
- **19 unchanged neighbours**: no confirm reader tested them. They rest on the two full readers, who had read these same rows and kept each one, and on a further reader who read three fields of each.
The joined verdict is "pass", and it covers that one thing. It does not mean that no fault was found. 22 statements that a reader called false still stand in 18 rows, two of them in 15:36-41, where the fifth confirm reader had called nothing false. Two points of wording were left for the end review (13:20, and one in 10:17-23). All 27 readers who checked the reasons gave the write-up the verdict "fail"; its faults were then corrected or answered (see below).
Every reader and judge is a Claude model, and nobody outside the project has read this division. A row says why the text was divided there. It doesn't say what the passage teaches.

| Step | Who (model as measured) | Result |
|---|---|---|
| 1 Text check, strategy, word layer | claude-opus-5-5 lanes | Byzantine text (RP) first, SBLGNT second, English WEB; `book_strategy_Acts.md`, `strategy_plan_Acts.json`; the checks and reviews are in `phase0_records/` |
| 2 Writers | claude-opus-5-5, 12 parts, and one repair run for statements about signs, places and counts | 154 rows; two parts needed a second sitting |
| 3 Two full readers, each working alone | Fable (claude-fable-5-2) and Sonnet (claude-sonnet-5-5), three parts each | Both asked for the speech of Stephen to open at 7:1 instead of 7:2, and both called one word number at 20:37 wrong. Fable alone asked for a correction of fact in 20:28-35 and wanted 21:37-39 joined to 21:40-22:5 |
| 4 Judge | Fable (claude-fable-5-2) | One contested seam, 21:39/21:40: the break stays, at medium_low |
| 5 Fix pass | claude-opus-5-5, three lanes, and scripts | 128 rows changed; one break moved, from 7:1/7:2 to 6:15/7:1 |
| 6 Confirm pass | Sonnet (claude-sonnet-5-5), four fresh readers, two of them with a second sitting; later a fifth (claude-sonnet-5-6) for two unchanged neighbours | The four checked 129 rows and flagged 5 sentences. Four came from a fault of a script: three were set right and confirmed in the second sittings, and one (13:20) went to the end review. The last, a question of wording, also went to the end review. The fifth reader found 89 statements true and none false, was unsure of 2, and found all four edges right |
| 7 Record of the hard decisions | Written by claude-opus-5-5 (four entries later by claude-opus-5-6); checked by readers of claude-sonnet-5-5 and claude-sonnet-5-6 | 141 passages written up. **Every reader who graded the write-up gave it the verdict fail**; see below |
| 8 A newcomer finds a hard decision | claude-sonnet-5-6, twice | **NOT MET**: four lookups each time, limit three (`decision_trail/find_tests/`) |
| 9 Checks before the close | scripts | Validator suite on a copy of the rows: GREEN. Trail check: one item not met, the find test, and no other. Closing script, dry run: 22 of 22 gates met |
| 10 Close | not run | [at the close: the closer's result and its receipt] |

Confidence: high 19, medium 82, medium_low 53, low 0. The rows are in `fix_pass/applied/rows_after_fix_lanes.v3.jsonl`. The hard decisions, each with a short story, are in `disputes.json`; `DISPUTES_Acts.md` is the same on one page, hardest first. Every worker run, with its measured model, instructions and launch message, is in `decision_trail/worker_runs.v4.jsonl` (104 runs). What is left for the review at the end of the campaign is in `fable_end_review/` (204 lines; 3 of them were settled by the fix pass and say so). 13 passages have no entry among the hard decisions: 1:12-14, 3:1-10, 7:51-53, 10:34-43, 10:44-48, 11:27-30, 15:22-29, 16:11-15, 17:16-21, 18:12-17, 20:7-12, 22:22-29, 28:7-10.

## How to look something up

The index `decision_trail/index/decision_index_Acts.v1.jsonl` is read with `campaign/decision_index/show_decision.py`. Without a passage it lists the hardest decisions; with `--unit M8-Acts-028` it shows one passage: what was decided, why, the rival, and what is still open. Two of its labels can mislead:
- In the longer view (`--trail`), every question sent to the end review is headed "left open", also one that the fix pass has settled. The answer stands on the next line.
- The page of one passage may show questions that also concern its neighbour.

## What the readers' first marks are worth

Each full reader divided a stretch of text before opening any row of ours or the book plan. Their Greek was in small letters only. The table compares those first marks with our breaks.

| | Breaks | Sonnet drew | Fable drew | Both drew | Neither drew |
|---|---|---|---|---|---|
| Rows as the readers got them | 153 | 104 | 98 | 89 | 40 |
| Rows now, after the one move | 153 | 105 | 99 | 90 | 39 |

Sonnet met 10:17 in two of its text files. It made a break there in one and marked the place unsure in the other. It is counted as drawn; without it Sonnet's figure is one lower.

**39 of our breaks were drawn first by no reader.** After reading our reasons both readers kept 38 of them, and the reasons may have swayed them; Fable asked for the break at 21:40 to go (see below). At 17 of them both had marked the place unsure, at 15 one had, and at 7 neither had: 8:18, 11:4, 11:11, 13:32, 22:6, 23:16, 23:31. All 39 begin at: 1:6, 2:29, 3:17, 5:33, 7:23, 7:30, 8:9, 8:18, 8:36, 11:4, 11:11, 12:6, 12:12, 12:18, 12:25, 13:26, 13:32, 13:38, 15:13, 16:25, 18:5, 19:11, 19:28, 19:35, 20:22, 20:28, 20:36, 21:15, 21:31, 21:40, 22:6, 22:17, 23:6, 23:16, 23:31, 25:6, 26:9, 26:19, 27:33. Each is an open question for the end review.

**Four breaks that both readers drew are not ours**: 9:31, 12:20, 13:1 and 24:24. Eight more were drawn by Sonnet alone: 4:36, 5:40, 12:24, 14:27, 15:3, 15:5, 21:10, 23:11. All stand as open questions too.

What could have shown them our breaks:
- **The edges of their text files** (`decision_trail/readers/places_for_the_parent.v1.json`). Each file began 3 to 5 verses after one of our breaks and ended 2 to 4 verses after another. Both readers drew 61% of the 23 breaks near an edge and 58% of the others, so this shows no strong effect. Because a reader could have guessed them from the pattern, the record does not count these 23 as independent agreement, though the table above includes them. No reader made a break at a file's first verse.
- **Nothing pointed them to a break at 7:1.** A script looked through everything each reader had been given before it divided the text (`decision_trail/readers/seven_one_not_shown.v1.json`).
- **SBLGNT's capitals were taken out of their text.** SBLGNT prints a capital letter where it begins a sentence group of its own (inferred), and our writers saw those capitals. Of our 135 breaks at such a capital both readers drew 86 (64%). Of our 18 without one they drew 3 (17%). Of the 71 capitals where we have no break they drew 5 (7%). These counts are from the rows before the move at 7:1.

How close each reader called the boundaries of each of the 154 passages, Sonnet first: clear / clear 8, clear / close 7, close / clear 7, close / close 81, close / very close 26, very close / close 9, very close / very close 16.

## The break that moved: 7:1

The rows first put 7:1, the high priest's question, at the end of the passage before (6:8-7:1) and opened Stephen's speech at 7:2, where the speaker changes. Both readers had drawn the break at 7:1 before they saw that. Both then asked for the change, because Stephen's reply names no speaker and leans on the question. Both said that the other end, 7:8/7:9, holds. The passages are now 6:8-15 and 7:1-8, both at medium_low as before. Still open for the end review: 7:1 or 7:2, and the breaks at 7:8/7:9 and 7:34/7:35.

## The break that was judged: 21:39/21:40

Fable wanted 21:37-39 and 21:40-22:5 as one passage; Sonnet kept them apart. A fresh Fable judge divided the text itself first and did not cut there, but marked the place unsure. It then set 24:10 and 26:1, where Acts opens a speech in a like form (though with no request before it, as 21:39 has), beside 21:40, and ruled that the break stays, at medium_low. It also leaned on a like repeated word across 22:5/22:6, a break it called undisputed, though neither reader had drawn it on their own. **The judge is the same model as the reader who asked for the join.** It ruled against that reader, but its own first division leaned the same way. The place is on the end-review list with that fact.

## Verses that the texts print differently

- 8:37 and 15:34: none of our three texts prints them. No row names them. The passages 8:36-40 and 15:30-35 run across the gaps.
- 24:7: RP has it only in a separate file (our working copy of RP adds it), SBLGNT has no such verse, and WEB keeps an empty marker. The row for 24:1-9 quotes it to disclose it, never as a reason. The word layer has no grammar data for its 13 words (`decision_trail/acts_24_7_word_data.v1.md`).
- 19:41: SBLGNT prints these words at the end of its 19:40.
- 28:29: SBLGNT doesn't print it. RP and WEB do, and **28:23-29 ends there**: the visitors leaving at 28:29 is one of the reasons for that end. In SBLGNT the same break would stand after 28:28.
- RP and SBLGNT parse 23 shared words differently (`decision_trail/acts_greek_parse_disagreements.v2.json`). Each was checked: no boundary rests on one of them.

## Twenty-two statements in the rows that a reader called false

They stand in 18 rows. **The rows were not changed**, so that the rows that were read are the rows that are published. Each one is set right in the entry of its passage in `disputes.json` and is a question for the end review. None of the readers asked for a different break because of them. Readers can differ: of the two in 15:36-41, the fifth confirm reader was unsure of the first and called the sentence with the second true. The full list is `fix_pass/row_statements_called_false.v4.json`.

| Passage | The row says | The reader says |
|---|---|---|
| 14:8-18 (075) | A new cast and place give the onset | The cast is new, but the place is not: Lystra is named at 14:6 and the preaching of 14:7 is there; 14:8 only narrows the setting. The onset rests mainly on the new cast. |
| 14:21-28 (077) | What is done on the way is care for people already won | At 14:25 they speak the word in Perga, where no preaching had been recorded. |
| 15:36-41 (083) | he does there what 15:36 had proposed | 15:36 proposes the cities where they had proclaimed the word; Syria and Cilicia at 15:41 are not those cities (Cilicia is not in the earlier journey). |
| 15:36-41 (083) | 15:41 goes on from 15:40 with the same unnamed subject | 15:40 names its subject, Paul. |
| 20:22-27 (111) | bonds that wait in city after city (20:23) | At 20:23 'in every city' goes with the Holy Spirit's testifying, not with where the bonds wait. |
| 20:28-35 (112) | The hearers, the care of the weak and the appeal to Paul's own example are the same before and after 20:32 | The care of the weak is named only at 20:35. |
| 21:1-6 (114) | Greeting the brothers and staying with them is what 21:7 tells of Ptolemais and what 21:8 goes on to tell of Caesarea | 21:8 has no greeting and no brothers; it tells only of entering Philip's house and staying with him. |
| 23:6-11 (126) | At 23:6 the audience shifts from one man to two parties | At 23:5 Paul is answering the bystanders, addressed in the plural. |
| 23:31-35 (130) | Confidence is high because time, place and cast move at both edges | At 23:35/24:1 the place does not move: Paul and the governor stay at Caesarea and the accusers come to them. |
| 24:1-9 (131) | Tertullus is called before he speaks | At 24:2 the one called is in the genitive, apart from Tertullus, who is the subject who begins to accuse; the called man is the accused. |
| 24:1-9 (131) | the summons of Tertullus at 24:2 | 24:2 does not report a summons of Tertullus. |
| 24:10-21 (132) | Paul denies the temple charge twice in the same words | The two verses share the words for found me; the rest of each sentence differs, so the denial is not made in the same words. |
| 25:6-12 (135) | Paul appeals from in front of it at 25:10 | The appeal to Caesar is spoken at 25:11; 25:10 only says that he stands before the judgment seat. |
| 25:23-27 (137) | What tells against it is the verb at the end of 26:1 | In RP ἀπελογεῖτο is followed by ἐκτείνας τὴν χεῖρα; only SBLGNT ends the verse on it. The argument from the verb itself stands. |
| 26:9-18 (139) | The ten verses run on one verb, persecute, G1377 | The verb stands in only three of the ten verses, 26:11, 26:14 and 26:15, in both editions; it is absent from the commission at 26:16-18, so the ten verses do not run on it. |
| 27:27-32 (146) | Without 27:27-29 the reader would not know why the boat was within reach | No boat is mentioned in 27:27-29; it is secured at 27:16 and next named at 27:30. |
| 27:27-32 (146) | It is settled when the soldiers cut the boat loose | 'It' is the suspicion of land that the six verses are said to follow; cutting the boat does not settle it, for the land is still not recognised at 27:39. |
| 27:39-44 (148) | anchors dropped and foresail raised at 27:40 | The anchors are cast off and left in the sea, not dropped. |
| 27:39-44 (148) | some float in on pieces of the hull | The text says planks and things from the ship. |
| 28:1-6 (149) | the people called natives at 28:2 need a country before they can be natives of it | The Greek calls them barbarians, non-Greek speakers; natives is the WEB's word. |
| 28:11-16 (151) | the subject of 28:16 is still the travelling party, its verb is the arrival | The party and the arrival verb belong to the when-clause; the main verbs have the centurion and Paul's permission. |
| 28:30-31 (154) | one day with invited hearers becomes two years with whoever comes | 28:23 says the visitors appointed the day and came in greater number; it does not say they were invited. |

## The write-up of the hard decisions, and what its readers found

- Before the graders, six runs of claude-sonnet-5-5 (CD1 to CD6) compared the write-up with its sources (`decision_trail/confirm/`). They asked whether the record bears each statement out, not whether the reason is good. The first four read 514 written fields and flagged 81. Most of those flags came from a mistake of ours: the first papers left out the two readers' own evidence. We checked every flag and corrected the real mistakes. The fifth run then read 103 flagged or listed fields again and flagged 4; two of these were real mistakes (8:1-3 and 14:19-20) and were corrected. The sixth read the last 4 changed fields and flagged 1 (10:9-16), which is on the end-review list.
- 26 readers graded the reasons of 143 passages (one more, P1, tried the method on four passages first; those grades are kept apart): the 141 with an entry, and two without (1:12-14 and 10:34-43). 122 were real, 9 thin and 12 false at first. Together with P1 and four readers of the prose they made 325 findings; 33 were not followed, each with its reason (`decision_trail/trail_reader_test.v1.json`, which also lists thirteen changes that came from rulings or from us).
- After the corrections, 16 of the same readers looked again at 20 of the 21 thin or false ones. 19 are now called real. One, 24:10-21, is still thin and is on the end-review list. The last of the 21, 2:42-47, was settled by following its reader's own words.
- The readers saw several versions of the record, and none graded all of it on one version.
- A separate wording check by another Claude reader (claude-sonnet-5-6), which grades nothing, called six sentences hard to read (in 014, 037, 071, 119, 121 and 130). They were replaced in its own words, and nobody has read those six since.
- After the first of the two newcomers' tests, nine more sentences were corrected, all about 7:1 or 7:2 and 7:8/7:9: they still called the break at 7:1 open as if it had not moved. One separate check by another Claude reader (claude-sonnet-5-6), which grades nothing, found no fault.
- Four of these readers (K4, K5, K6, K8), and two of the four who read only the prose (V1, V2), were cut short in some parts by the length of their own reading. Those parts don't count and were read again by others.
- Two readers (K25 and K29) broke a rule of their brief. Their work stands by a ruling, each with a receipt.
- 34 entries say UNAVAILABLE under what would change the decision.

## Known limits

- **These notes were read by one other reader, in their first draft only** (claude-sonnet-5-6; 8 faults, all corrected). The lines changed since then, among them the two paragraphs at the top about the unmet check and about "confirmed", were written by claude-opus-5-6; most of their figures were put in or checked by script, and nobody else has read them. The same holds for the opening paragraphs of `DISPUTES_Acts.md`.
- **The third fix lane ran twice.** The first run was refused, because it had not read its instructions whole. The second counts. The two differ in 13 items: 6 that the first run fixed and the second left (rows 023, 024, 031, 063, 085, 107), and 7 that they fixed in different words. The confirm readers judged the six against their verses.
- **A script damaged four sentences.** It rewrote 112 sentences about SBLGNT's critical signs (`fix_pass/confirm/v2/sign_sentences.jsonl`), and in four rows (008, 068, 113, 120) it doubled or lost words. The confirm readers found all four, and a search over all 154 rows found only one more, a harmless repeat in row 043. Three were set right; the one in 068 (13:20) is on the end-review list.
- [at the close: which files are left out of the public folder and why; the word files built from the lexicons and the reading packets stay out]
- [at the close: which scripts run from the repository, tested in a copy of main]
- Many files hold the local Windows account name in folder paths.

## Source and licence of the grammatical parsing

The grammatical parsing quoted for words of the SBL edition comes from MorphGNT: SBLGNT Edition, version 6.12 (J. K. Tauber, ed., 2017; https://github.com/morphgnt/sblgnt), licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). The codes are quoted unchanged.
