# Luke: lean process notes

Process LEAN_BOOK_PROCESS.v1 (OW-49). 149 passages over 1,150 verses of the English WEB (17:36 is an empty number there), rows sha256 `f4906b74522280d18b3728d20012ed04338c73ad425ef25eea8120fb391c9b6d`. Confidence: high 34, medium 87, medium-low 28, low 0. This is Luke's first division, chunking version 1; a later version may divide otherwise.

**The confirm pass, and what it does and does not show.** Fresh Sonnet readers checked the corrected text in four steps. They had read our method pages and the book plan before they judged, or got a text cut out for one task, so we never call their judgements independent of the plan.

1. After the first fix round, three sittings read 94 passages whole, with both Greek editions and the English text, and went through the 90 changes. All passed.
2. After the second and last round, two sittings read 89 passages against SBLGNT's signs, the only thing that round had changed. 88 passed. One sentence, in M8-Luke-018, was false.
3. That sentence was corrected, and one reader read the whole passage and passed it. Its packet left out the English text, by our fault, so it judged the Greek; the passage's three English quotations were then checked by script and stand word for word.
4. A reader of the decision record found a false sentence in M8-Luke-072. It was corrected, and one reader read the whole passage: it passed the passage, with 26 of the 28 statements it checked true, none false and 2 it could not settle from its papers, and both edges hold. Of those two, the count of a word at 11:37 was then made by script and holds, and the licence names hold; a point on how the rows word the attribution of the English text goes to the end review (`fable_end_review/open_questions.v1.md`). Its packet again left out the English text, because we had not fixed the builder after step 3; the reader said so and judged the Greek, and the English quotations of the passage and its two neighbours, 18 in all, were checked by script and stand word for word. The builder now stops when a verse has no English text, and a test shows it.

**What the first two steps missed.** One of the three first sittings passed M8-Luke-096 with a remark that described a false sentence about a sign at 16:23. The orchestrator found it in the remark, and that is why the second round went through every sentence of the kind.

**M8-Luke-018.** The false sentence was there from the start, a confirm sitting passed it, and our own table hid it, because the table tied the main Greek edition's names to the words that SBLGNT signs.

**M8-Luke-072.** The passage's reasons said that Jesus keeps to the Pharisees through the woes at 11:42, 11:43 and 11:44. At 11:44 that is false: RP names scribes there too, and SBLGNT names no one. The passage's own notes said so. The sentence was there from the start. Both blind readers had looked at 11:44 and named no wrong claim, a sitting of step 2, which was asked about the signs, passed the passage, and the orchestrator did not see the conflict either. K2, a reader of the decision record, called the reason false. We then corrected our entry and left the sentence itself for the end review. Asked once more, K2 called the reason thin, because it still carried a sentence that the entry disowned. K2 was right both times: a reason that rests on a false sentence is no sound reason, and a correction beside it does not mend it. The sentence was then corrected in both places where it stood. The boundary and the medium confidence did not change, and the scribes at 11:44 are now named as a point for the longer passage.

**The check of the decision record.** Fresh Sonnet readers graded the reasons for every hard decision, and for four other passages taken by a fixed rule, before they opened the records behind them (measured from their own files), and then checked each entry and story. Five of them, K1 to K5, called 110 of 117 reasons real, 6 thin and 1 false; all seven of those were K2's. Asked once more with the reasons in full, K2 called the six real. The first papers had left out each passage's own notes, which was our fault and not the readers'. They made 130 findings on entries and stories; 122 were followed, 3 of them in part, and 8 were not, each with its reason and its source on file (`decision_trail/record_answers.v1.json` and `v2`). K6 then read K2's 30 passages again in the final version, and two that had come onto the list late: it graded all 32 reasons real and made 18 findings on entries and stories, 3 of them false statements. All 18 were true, and all were followed, 4 in part under the coordinating session's rule that a boundary neither blind reader drew first keeps a full entry and an open question for the end review (`decision_trail/record_answers.v3.json`). One of its findings proved false a claim we had made after a keyword search: that nothing in a passage's row or its two reviews says what would move its edges (M8-Luke-064, the second such claim after 061). The orchestrator then read, by eye, every text field of the rows and reviews of all 15 entries that made the claim. Two more were wrong in the same way, where the writer had put the matter as a question (M8-Luke-060 and M8-Luke-128), and were corrected; for the other 12 none was found on a full reading. Newcomers given only the index, its lookup script and later its glossary then looked for the place we were least sure of; the closing check asks them to reach one of the three hardest in three lookups or fewer and say why it was decided so. Five ran, each a fresh Sonnet run, and each count is its own (`decision_trail/find_tests/FT1/` to `FT5/`). FT1 ran before the record was finished and took 12 lookups. FT2 found M8-Luke-100 at 17:20-21 on its first lookup but took 8 to read why: two were lost to output the console cut off, and three passages tied at the top. FT3 was told to write the tool's output to a file and read it there, and took 7: the hardest order still left three passages tied on every key. The shared lookup tool was then given a total order, and FT4 reached 100, first on that order, in 4: after its page it opened the pages of 122 and 142 to compare. Nothing in Luke's record was wrong in any of these; each fix was to the shared tool. FT4 was on its way to Lowell when the index changed (below), and the coordinating session withdrew it, because a find test must test the index the book closes with. FT5 ran on that index, with a brief that defines a step as one run of the lookup script, and reached M8-Luke-122 at 21:20-28, first there, in 3 lookups by its own record, with why, the two rivals, who decided and what is open. K2's first report and its later answer stay on file unchanged.

**The blind readers' own questions.** A later campaign rule (R178) asks that every question a blind reader sent to the end review stand on the end-review list in the reader's own words. 67 had stood only in the record (29 from the Fable reader, 38 from the Sonnet reader). They were carried word for word, each with the reader's file and its sha256 and the passages it concerns, and the closing check finds all 67. One of them asks whether 21:20-28 should split at 21:25, and the index now counts that as a disputed boundary, which moved 21:20-28 to the top of the hardest order.

**Lessons for other books.** Write every file an installer will read from Python, never through a shell redirect: here a redirect wrote Windows line ends and the installer, which refuses them, stopped. Have a finder write long tool output to a file and read it there, because the console cuts it off. Run the find test last, on the index the book closes with: any later change to the end-review list can move the hardest order.

| Step | Who | Result |
|---|---|---|
| 1 Texts, plan, word layer | claude-opus-5-5 | Byzantine text (RP) first, SBLGNT second, English WEB; the plan was checked and confirmed before anyone divided the book |
| 2 Writers | claude-opus-5-5, 11 parts | 148 passages |
| 3 Checks | scripts | every verse once and in order; the validator suite; the claims about the word layer |
| 4 Two blind readers of the whole book | claude-sonnet-5-5 (three sittings and a joining run) and claude-fable-5-2 (three sittings) | each divided the text before it was shown any row or the plan (measured: `decision_trail/readers/first_marks_order.v1.json`). Then Sonnet kept every boundary and asked for one wording correction, in 10:17-20, and Fable asked for one new boundary, at 21:34 |
| 5 A judge on two places in Luke 21 | claude-fable-5-2, a run of its own, with the owner's approval | boundaries at 21:20 (medium-low) and at 21:34 (medium). It is the judge, not the confirm pass |
| 6 Fix pass, first round | claude-opus-5-5, and the last items by the orchestrator | 90 items; 148 passages became 149 |
| 7 Confirm pass on it | claude-sonnet-5-5, three sittings | see above |
| 8 Fix pass, second and last round (OW-40 allows two) | the orchestrator, claude-opus-5-5 | 66 items: every sentence that says which words carry a sign in SBLGNT |
| 9 Confirm pass on it | claude-sonnet-5-5, two sittings | see above |
| 10 Two late corrections of a false statement, each with the coordinating session's leave | the orchestrator, claude-opus-5-5 | M8-Luke-018 and M8-Luke-072, one item each, each then read whole by one fresh Sonnet reader |
| 11 Check of the decision record | claude-sonnet-5-5, fresh readers K1 to K6 | see above |

## What a reader of this division should know

- **How weak "no change" is as evidence.** Zero changes is weaker evidence than it sounds. Before it saw our divisions, the Sonnet reader marked 124 of our 147 boundaries, called 16 a toss-up and left out 7. It listed 30 of our boundaries as unsure, 14 of them among those it had marked. It accepted ours after reading our reasons, some of them narrowly.
- **20 boundaries that neither reader drew at first.** Both kept them after reading our reasons, which may have swayed both. Each has a full entry in `disputes.json` and is an open question for the end review (NR-01 to NR-20).
- **8 boundaries that a reader drew at first and we lack.** Both readers drew 21:12, 21:25, 23:6, 23:33 and 24:1; one drew 1:80, 2:39 and 9:49. All were kept as they are after reading, and all are open questions for the end review (BR-01 to BR-08).
- **The judge and one reader are the same model.** The Fable reader asked for the boundary at 21:34 and a run of the same model ruled for it. That is one voice twice. The judge's instructions had also named both places before it divided the text itself, so its own first cut at 21:34 is not independent evidence. The Sonnet reader was unsure at 21:34 and would have kept the passage whole.
- **The numbers do not follow the text at one place.** 21:34-36 is M8-Luke-149 and stands between M8-Luke-123 and M8-Luke-124. No other number changed (`decision_trail/crosswalk.first_to_final.v1.json`). `chunk_index_in_book` gives the order of the text.
- **Bracketed and marked verses.** By the rows' own account no boundary depends on words that SBLGNT puts in square brackets (22:19-20, 24:40, 24:51-52), or on the long stretches it puts inside a pair of signs (22:43-44, the prayer of 23:34, and 24:12). The reasons for the break after 24:12 do quote that verse, and the row's note says why the break does not hang on it. How to grade a passage that holds words SBLGNT brackets, signs or does not print was a question for the owner, Lowell. On 2026-12-21 Lowell chose this answer, in the words of the choice: “judge passages holding words that our second Greek edition brackets, doubts or omits by the evidence for their breaks, with a note, as you decided for Mark 16:9-20.” So no grade is lowered for such words. The notes of 18 passages speak of the owner's question, some of them as still open, because they were written before the answer (`fable_end_review/OWNER_ANSWERS.v1.json`).
- **Disputed readings.** Where a note touches a reading that Christians dispute, it says that it is disputed and takes no side. It names no church, teacher or tradition.
- **Some first marks were not independent.** The blind readers divided the text before they saw the plan or any row of ours, but they had been shown some places. Their text came in packets that began at breaks of ours, marked "(context)" at each edge, and their instructions used real verses as examples. So 11 of our 147 breaks had been shown to the Sonnet reader (10 packet edges, and 8:22 in an example) and 13 to the Fable reader (12 and 8:22). Each drew every break it had been shown. The Sonnet reader's short sitting on the joins had been shown four more (8:26, 9:10, 18:15 and 19:1); its sittings on the packets had not been shown those four, and drew all of them. Of the others the Sonnet reader drew 113 of 136 (83%) and the Fable reader 109 of 134 (81%). Both drew 119 of the 147 breaks with those places counted, and 106 of 134 without them. None of the 20 breaks that neither drew had been shown. The examples also named 7:31, 8:10, 8:14 and 8:18, which are not breaks of ours: both readers were unsure at 7:31, inside M8-Luke-042, so that shared doubt is not independent, and neither marked the other three. The packet list also told each reader how many passages a packet held. Each entry that is touched says so under `first_marks_limit`, and the counts are in `decision_trail/readers/shown_before.v1.json`.
- **One more limit applies to every reader and to our writers.** SBLGNT, one of the two Greek texts they read, prints a capital letter at the start of 242 verses, and 145 of our 149 passages begin at one of these. We take most of these capitals to be that edition's own paragraph openings, since it starts 532 of the 747 verses that follow a full stop with a small letter. So nobody worked without that hint. The readers did not simply follow it: of the 97 capitals where we have no break, the Sonnet reader drew 6 and the Fable reader 3. (25 of the 97 are only a name, 5, or follow a raised dot, 20, mostly where speech, a song or a quotation begins.) But they drew almost nothing where there was no capital: two places each (23:33 and 24:1), and none of our 4 breaks there (9:43, 21:10, 23:8 and 23:55). So we cannot tell how far it guided them. The WEB, too, repeats its opening quotation mark where it starts a new paragraph inside a speech; 8 of our passages begin at such a mark. Acts' readers get the Greek in small letters, and the comparison goes to the end review.
- **The confirm readers were asked with the plan in mind.** Their text files carry no "(context)" marks (0 in 15). But they had read the book plan first, and 69 of the 105 breaks they were asked about had been shown to them already: 68 stand in the plan as an edge or a cut, and 4:42 was the edge of a text they were given. There they answered yes 61 times and close 8 times. At the 36 breaks nothing had shown them, they answered yes 17 times, close 19 times and never no. At the 106 other places on their lists that the plan does not name, they answered yes twice, close 46 times and no 58 times.

## Lapses and limits on record

- The Fable reader's sittings 1 and 2 did not read their instructions again after their context had been shortened, as the instructions order. They said so. A check of their files found no thinner work afterwards (`decision_trail/readers/RF/lane_lapse_check.v1.json`).
- One Sonnet sitting judged M8-Luke-049 on a partial view. The joining run read it whole, and its verdict is the one that counts; the first stays beside it, marked partial.
- The fix pass made its first edits before reading its instructions again after such a shortening. It then read them whole and checked every item. The orchestrator ran all checks again.
- Our first draft called 21:19 a promise. In both Greek editions it is a command. The judge found it, it was corrected, in this passage and the next, and a script looked for the same slip in every other passage and found none.
- Some notes speak in the first person, and 16 early passages share stock openings in notes that carry no reason. Both were left as they are.
- Eight corrections to our tools from their confirm reader, and points in the plan that the work showed to be unclear, are with the end review.

## Where the rest is

Hard decisions with a short story each: `disputes.json`. Open questions for the end review: `fable_end_review/routed_items.v1.jsonl` (141 items), and 1 that names no single passage in `fable_end_review/open_questions.v1.md`. Every model run with its instructions: the newest `decision_trail/worker_runs.v*.jsonl`. Words that the two parsed Greek texts read differently: the newest `decision_trail/greek_disagreements.v*.json`.

## Which scripts run from the repository

Tested on 2026-12-23 in a copy of main plus the files listed in `CARRY_LIST.v1.json`, with Python set to UTF-8 (`PYTHONUTF8=1`).

- These pass: `luke_lib.py`, both tool tests (`_test_tools_luke.py`, `_test_marks_tools_luke.py`), `citation_sweep.py` (12 warnings about footnotes), `check_marks.py`, `check_web_quotes.py` and `run_validator_suite.py`. The WEB, RP and SBLGNT text files of Luke are here so that they can run.
- Two scripts list wording for a person to look at, and stop with an error code whenever the list isn't empty. `check_register.py` lists 3 places, `check_universals.py` 517 of 636 claims.
- Four scripts don't run from the repository alone. `_stage_phase0_luke.py`, which made the text files, names a folder on one computer. `tools/_test_ngram7_mask_luke.py` names one too, and it needs an earlier copy of the search tool, as `tools/_test_ngram7_tags_luke.py` does. `tools/_toolkit_selfcheck.py` needs files of other books. In the working folder, where those files are, the last three pass.
- In all, 27 of the 206 scripts here name a folder on one computer. Besides the two above they are `tools/gen_toolkit_luke.py`, five in `review/` that built or checked the readers' instructions, and 19 small one-off scripts kept as a record of the work.
- 45 files were written with Windows line endings and are published with plain ones. `CARRY_LIST.v1.json` gives both digests for each. `luke_review_attempt_receipts.jsonl` quotes the digests of six of them, all named `lane_sent_and_model.v1.json`, as they stand in the working folder, so those six digests don't match the published files. Only the line endings differ.
- Not in this folder: the word files built from the lexicons, and the reading packets, which hold nearly the whole of both Greek texts. `CARRY_LIST.v1.json` names what was left out and why.

## Credit

The grammatical parsing quoted for words of the SBL edition comes from MorphGNT: SBLGNT Edition, version 6.12 (J. K. Tauber, ed., 2017; https://github.com/morphgnt/sblgnt), licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). The codes are quoted unchanged.

## Every changed row, for the review at the end of the campaign

"The orchestrator's own sweep" means that no reader asked: the orchestrator found the fault or the same kind of fault elsewhere. Those changes need the closest look. The item numbers are those of `review/r1/FIX_LIST.v6.json`.

| Row | Verses | What changed | Asked by | Items |
|---|---|---|---|---|
| 001 | 1:1-1:4 | device_notes | the orchestrator's own sweep | 1, 2 |
| 002 | 1:5-1:23 | device_notes | the orchestrator's own sweep | 3, 4 |
| 003 | 1:24-1:25 | device_notes | the orchestrator's own sweep | 5 |
| 004 | 1:26-1:38 | strong_or_hebrew_tags_used, device_notes | the orchestrator's own sweep | 6, 7, 8 |
| 005 | 1:39-1:45 | strongest_rejected_alternative, device_notes | the orchestrator's own sweep | 9, 10, 11 |
| 006 | 1:46-1:56 | device_notes | the orchestrator's own sweep | 12, 13, 14, 15, 91 |
| 007 | 1:57-1:66 | device_notes | the orchestrator's own sweep | 16, 17 |
| 008 | 1:67-1:80 | device_notes | the orchestrator's own sweep | 18, 19, 92 |
| 009 | 2:1-2:7 | strongest_rejected_alternative, strong_or_hebrew_tags_used, device_notes | the orchestrator's own sweep; the readers or the judge | 20, 21, 93 |
| 010 | 2:8-2:20 | device_notes | the orchestrator's own sweep | 94 |
| 012 | 2:22-2:40 | device_notes | the orchestrator's own sweep | 95 |
| 013 | 2:41-2:52 | wj_or_red_letter_considered, device_notes | the orchestrator's own sweep | 22, 96 |
| 014 | 3:1-3:6 | device_notes | the orchestrator's own sweep | 97 |
| 015 | 3:7-3:14 | device_notes | the orchestrator's own sweep | 98 |
| 016 | 3:15-3:20 | device_notes | the orchestrator's own sweep | 99 |
| 017 | 3:21-3:22 | device_notes | the orchestrator's own sweep | 100 |
| 018 | 3:23-3:38 | device_notes | the last confirm reader; the orchestrator's own sweep | 101, 157 |
| 019 | 4:1-4:13 | wj_or_red_letter_considered, device_notes | the orchestrator's own sweep | 23, 102 |
| 020 | 4:14-4:15 | observed_substrate_signals | the orchestrator's own sweep | 24 |
| 021 | 4:16-4:30 | wj_or_red_letter_considered | the orchestrator's own sweep | 25 |
| 022 | 4:31-4:37 | wj_or_red_letter_considered | the orchestrator's own sweep | 26 |
| 024 | 4:40-4:41 | boundary_rationale, wj_or_red_letter_considered, observed_substrate_signals, device_notes | the orchestrator's own sweep | 27, 28, 29, 103 |
| 025 | 4:42-4:44 | boundary_rationale, wj_or_red_letter_considered, device_notes | the orchestrator's own sweep | 30, 31, 104 |
| 026 | 5:1-5:11 | wj_or_red_letter_considered | the orchestrator's own sweep | 32 |
| 027 | 5:12-5:16 | wj_or_red_letter_considered | the orchestrator's own sweep | 33 |
| 028 | 5:17-5:26 | boundary_rationale, wj_or_red_letter_considered | the orchestrator's own sweep | 34, 35 |
| 029 | 5:27-5:32 | boundary_rationale, wj_or_red_letter_considered | the orchestrator's own sweep | 36, 37 |
| 030 | 5:33-5:39 | wj_or_red_letter_considered, device_notes | the orchestrator's own sweep | 38, 105 |
| 031 | 6:1-6:5 | boundary_rationale, wj_or_red_letter_considered, device_notes | the orchestrator's own sweep | 39, 40, 106 |
| 032 | 6:6-6:11 | boundary_rationale, wj_or_red_letter_considered | the orchestrator's own sweep | 41, 42 |
| 033 | 6:12-6:16 | boundary_rationale | the orchestrator's own sweep | 43 |
| 034 | 6:17-6:19 | boundary_rationale, device_notes | the orchestrator's own sweep | 44, 107 |
| 035 | 6:20-6:26 | wj_or_red_letter_considered | the orchestrator's own sweep | 45 |
| 036 | 6:27-6:38 | wj_or_red_letter_considered, observed_substrate_signals, device_notes | the orchestrator's own sweep | 46, 47, 108 |
| 037 | 6:39-6:45 | boundary_rationale, wj_or_red_letter_considered, device_notes | the orchestrator's own sweep | 48, 49, 109 |
| 038 | 6:46-6:49 | boundary_rationale, wj_or_red_letter_considered, device_notes | the orchestrator's own sweep; the readers or the judge | 50, 51, 52, 110 |
| 039 | 7:1-7:10 | device_notes | the orchestrator's own sweep | 111 |
| 040 | 7:11-7:17 | boundary_rationale, device_notes | the orchestrator's own sweep | 89, 112 |
| 042 | 7:24-7:35 | wj_or_red_letter_considered | the orchestrator's own sweep | 53 |
| 044 | 8:1-8:3 | strongest_rejected_alternative, observed_substrate_signals | the orchestrator's own sweep | 54, 90 |
| 045 | 8:4-8:18 | wj_or_red_letter_considered | the orchestrator's own sweep | 55 |
| 046 | 8:19-8:21 | device_notes | the orchestrator's own sweep | 56, 113 |
| 048 | 8:26-8:39 | observed_substrate_signals, device_notes | the orchestrator's own sweep | 57, 58 |
| 049 | 8:40-8:56 | device_notes | the orchestrator's own sweep | 114 |
| 050 | 9:1-9:6 | device_notes | the orchestrator's own sweep; the readers or the judge | 59, 115 |
| 054 | 9:23-9:27 | boundary_evidence_refs, device_notes | the orchestrator's own sweep | 60, 116 |
| 058 | 9:46-9:50 | device_notes | the orchestrator's own sweep | 117 |
| 062 | 10:17-10:20 | boundary_rationale, device_notes | the orchestrator's own sweep; the readers or the judge | 61, 118 |
| 066 | 11:1-11:4 | device_notes | the orchestrator's own sweep | 119 |
| 068 | 11:14-11:26 | device_notes | the orchestrator's own sweep | 120 |
| 071 | 11:33-11:36 | device_notes | the orchestrator's own sweep | 121 |
| 072 | 11:37-11:44 | boundary_rationale, observed_substrate_signals, device_notes | a reader of the decision record (K2); the orchestrator's own sweep | 122, 158 |
| 073 | 11:45-11:54 | device_notes | the orchestrator's own sweep | 123 |
| 074 | 12:1-12:12 | device_notes | the orchestrator's own sweep | 124 |
| 076 | 12:22-12:34 | device_notes | the orchestrator's own sweep | 125 |
| 077 | 12:35-12:40 | boundary_rationale, strongest_rejected_alternative, device_notes | the orchestrator's own sweep | 62, 63, 64, 126 |
| 078 | 12:41-12:48 | device_notes | the orchestrator's own sweep | 127 |
| 079 | 12:49-12:53 | device_notes | the orchestrator's own sweep | 128 |
| 080 | 12:54-12:59 | device_notes | the orchestrator's own sweep | 129 |
| 082 | 13:6-13:9 | device_notes | the orchestrator's own sweep | 130 |
| 083 | 13:10-13:17 | device_notes | the orchestrator's own sweep | 131 |
| 092 | 15:1-15:10 | device_notes | the orchestrator's own sweep | 132 |
| 095 | 16:14-16:18 | device_notes | the orchestrator's own sweep | 65, 133 |
| 096 | 16:19-16:31 | device_notes | the orchestrator's own sweep | 66, 134 |
| 097 | 17:1-17:4 | observed_substrate_signals, device_notes | the orchestrator's own sweep | 67, 135 |
| 099 | 17:11-17:19 | device_notes | the orchestrator's own sweep | 136 |
| 101 | 17:22-17:37 | device_notes | the orchestrator's own sweep | 137 |
| 102 | 18:1-18:8 | device_notes | the orchestrator's own sweep | 138 |
| 103 | 18:9-18:14 | device_notes | the orchestrator's own sweep | 68 |
| 104 | 18:15-18:17 | device_notes | the orchestrator's own sweep | 69, 139 |
| 105 | 18:18-18:30 | boundary_rationale, boundary_evidence_refs, device_notes | the orchestrator's own sweep | 84, 85, 140 |
| 106 | 18:31-18:34 | boundary_rationale, boundary_evidence_refs, observed_substrate_signals, device_notes | the orchestrator's own sweep; the readers or the judge | 70, 71, 72 |
| 107 | 18:35-18:43 | device_notes | the orchestrator's own sweep | 141 |
| 108 | 19:1-19:10 | device_notes | the orchestrator's own sweep | 142 |
| 111 | 19:41-19:44 | device_notes | the orchestrator's own sweep | 143 |
| 115 | 20:20-20:26 | device_notes | the orchestrator's own sweep | 144 |
| 116 | 20:27-20:40 | device_notes | the orchestrator's own sweep | 86 |
| 117 | 20:41-20:44 | device_notes | the orchestrator's own sweep | 87 |
| 119 | 21:1-21:4 | device_notes | the orchestrator's own sweep | 145 |
| 120 | 21:5-21:9 | observed_substrate_signals | the orchestrator's own sweep | 88 |
| 121 | 21:10-21:19 | boundary_rationale, boundary_evidence_refs, strongest_rejected_alternative, strong_or_hebrew_tags_used, observed_substrate_signals, device_notes | the orchestrator's own sweep | 74, 146 |
| 122 | 21:20-21:28 | boundary_rationale, boundary_evidence_refs, strong_or_hebrew_tags_used, observed_substrate_signals, device_notes | the orchestrator's own sweep | 75, 147 |
| 123 | 21:29-21:33 | **new boundary at 21:34**; boundary_rationale, boundary_evidence_refs, strongest_rejected_alternative, literature_type_guess, strong_or_hebrew_tags_used, observed_substrate_signals, device_notes | the readers or the judge | 76 |
| 149 | 21:34-21:36 | **new boundary at 21:34**; boundary_rationale, boundary_evidence_refs, strongest_rejected_alternative, literature_type_guess, strong_or_hebrew_tags_used, frontier_flag_considered, unit_type, observed_substrate_signals, device_notes | the readers or the judge | 76 |
| 126 | 22:7-22:13 | device_notes | the orchestrator's own sweep | 148 |
| 129 | 22:31-22:34 | observed_substrate_signals, device_notes | the orchestrator's own sweep | 77, 149 |
| 132 | 22:47-22:53 | boundary_rationale, device_notes | the orchestrator's own sweep; the readers or the judge | 78, 150 |
| 133 | 22:54-22:62 | device_notes | the orchestrator's own sweep | 151 |
| 134 | 22:63-22:65 | device_notes | the orchestrator's own sweep | 152 |
| 138 | 23:13-23:25 | strongest_rejected_alternative | the readers or the judge | 79 |
| 139 | 23:26-23:31 | device_notes | the orchestrator's own sweep | 153 |
| 140 | 23:32-23:43 | device_notes | the readers or the judge | 80 |
| 142 | 23:50-23:54 | device_notes | the orchestrator's own sweep | 154 |
| 144 | 24:13-24:27 | strongest_rejected_alternative | the readers or the judge | 81 |
| 145 | 24:28-24:35 | device_notes | the orchestrator's own sweep | 155 |
| 148 | 24:50-24:53 | boundary_rationale, device_notes | the orchestrator's own sweep; the readers or the judge | 82, 83, 156 |
