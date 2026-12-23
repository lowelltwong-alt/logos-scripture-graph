# Hebrews record check: lane K2 (execution 1)

LANE-MODEL: claude-sonnet-5-5

Hebrews was divided into 63 reading units. For every hard decision a record was kept: who argued what, what was decided and why, and a short plain
story of it for a reader who was not there. You check that record. You did not write the units, review them or write the stories. The owner's
words for what is wanted: "make sure those reason are real and easy to find. not thin check the box answers". A person who trusts a false story is worse off
than one with no story, so look for what is wrong and say it plainly. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_K2`. It already exists. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_K2\record_check_K2.json` and working files to
  `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_K2\work\`. Write nowhere else. Never run git, never write a receipt.
- Every path you may read is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no
  search of folders. The records name other files of this campaign: do not open those. State in your final message that you ran none.
- Never open a session or agent transcript, an `.output` file or a compaction summary, even your own. If your context is
  compacted, re-read this whole brief first, then your own files under OUT, and go on from the last saved entry.
- Run Python with `python -B` and with `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` set. Of the inputs you may run only
  `SP\Heb\p0_scripts\rc_view2.py`, and `SP\Heb\lexical\lexical_layer.py` with its `verse` and `lemma` commands. Everything else is READ ONLY.
- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_K2

## Who is who in the records

RF is the first blind full reader, a Fable model. RS is the second blind full reader, a Sonnet model. Each read the whole letter without sight of the other.
C1 and C2 are the two confirm readers, Sonnet models: C1 read every changed row after the first fix round, C2 the rows changed after that. The writer is the
Opus model that divided the letter; W1 to W8 are its lanes. ORCH is the session that ran the work, also Opus, and it wrote the stories. `requests` lists every change of wording and who
asked for it. No one has ruled on a boundary above the two readers: what is sent on goes to a Fable review at the end of the whole campaign.

## What you check: 49 decisions, in this order

1. `M8-Heb-002` (`Heb.1.5-Heb.1.14`)
2. `M8-Heb-004` (`Heb.2.5-Heb.2.9`)
3. `M8-Heb-005` (`Heb.2.10-Heb.2.13`)
4. `M8-Heb-006` (`Heb.2.14-Heb.2.18`)
5. `M8-Heb-007` (`Heb.3.1-Heb.3.6`)
6. `M8-Heb-008` (`Heb.3.7-Heb.3.11`)
7. `M8-Heb-009` (`Heb.3.12-Heb.3.19`)
8. `M8-Heb-010` (`Heb.4.1-Heb.4.5`)
9. `M8-Heb-011` (`Heb.4.6-Heb.4.11`)
10. `M8-Heb-012` (`Heb.4.12-Heb.4.13`)
11. `M8-Heb-013` (`Heb.4.14-Heb.4.16`)
12. `M8-Heb-014` (`Heb.5.1-Heb.5.4`)
13. `M8-Heb-015` (`Heb.5.5-Heb.5.10`)
14. `M8-Heb-016` (`Heb.5.11-Heb.5.14`)
15. `M8-Heb-017` (`Heb.6.1-Heb.6.3`)
16. `M8-Heb-018` (`Heb.6.4-Heb.6.8`)
17. `M8-Heb-019` (`Heb.6.9-Heb.6.12`)
18. `M8-Heb-020` (`Heb.6.13-Heb.6.20`)
19. `M8-Heb-021` (`Heb.7.1-Heb.7.3`)
20. `M8-Heb-023` (`Heb.7.11-Heb.7.14`)
21. `M8-Heb-024` (`Heb.7.15-Heb.7.19`)
22. `M8-Heb-025` (`Heb.7.20-Heb.7.22`)
23. `M8-Heb-026` (`Heb.7.23-Heb.7.25`)
24. `M8-Heb-028` (`Heb.8.1-Heb.8.6`)
25. `M8-Heb-029` (`Heb.8.7-Heb.8.13`)
26. `M8-Heb-030` (`Heb.9.1-Heb.9.5`)
27. `M8-Heb-033` (`Heb.9.15-Heb.9.22`)
28. `M8-Heb-034` (`Heb.9.23-Heb.9.28`)
29. `M8-Heb-035` (`Heb.10.1-Heb.10.4`)
30. `M8-Heb-037` (`Heb.10.11-Heb.10.14`)
31. `M8-Heb-038` (`Heb.10.15-Heb.10.18`)
32. `M8-Heb-039` (`Heb.10.19-Heb.10.25`)
33. `M8-Heb-041` (`Heb.10.32-Heb.10.39`)
34. `M8-Heb-042` (`Heb.11.1-Heb.11.3`)
35. `M8-Heb-044` (`Heb.11.8-Heb.11.12`)
36. `M8-Heb-045` (`Heb.11.13-Heb.11.16`)
37. `M8-Heb-046` (`Heb.11.17-Heb.11.19`)
38. `M8-Heb-047` (`Heb.11.20-Heb.11.22`)
39. `M8-Heb-051` (`Heb.11.39-Heb.11.40`)
40. `M8-Heb-052` (`Heb.12.1-Heb.12.3`)
41. `M8-Heb-053` (`Heb.12.4-Heb.12.11`)
42. `M8-Heb-054` (`Heb.12.12-Heb.12.13`)
43. `M8-Heb-055` (`Heb.12.14-Heb.12.17`)
44. `M8-Heb-059` (`Heb.13.7-Heb.13.9`)
45. `M8-Heb-060` (`Heb.13.10-Heb.13.17`)
46. `M8-Heb-061` (`Heb.13.18-Heb.13.19`)
47. `M8-Heb-062` (`Heb.13.20-Heb.13.21`)
48. `M8-Heb-040` (`Heb.10.26-Heb.10.31`), random tenth
49. `M8-Heb-043` (`Heb.11.4-Heb.11.7`), random tenth

The last 2 are a random tenth of the units that were not hard decisions, drawn by a fixed rule. They have no story: give them part A only.

`python -B SP\Heb\p0_scripts\rc_view2.py` prints the record straight from the files. For each decision, in this order, so that you form your own
view before the story gives you one:

**A. Are the reasons real?**
1. `rc_view2.py text ID`: read the verses in RP, the primary witness, and in SBLGNT and the WEB. What happens at each seam?
2. `rc_view2.py reasons ID`: the row's own reasons. Grade them against the text:
   - **real**: they could only be about this passage. They name the words or the event at the actual seam, name the rival boundary by verse, give the rival's
     best argument and say what defeats it. If the confidence is not high, they say what the doubt is.
   - **thin**: nothing false, but one of those is missing or the reason could be pasted onto another passage. "No shared word" alone is thin.
   - **false**: a statement the reason rests on is not true of the text.
   Copy the words at the seam that you judged by, exactly as they stand in the text, into `seam_words`.

**B. Is the entry true to the records?** (hard decisions only)
3. `rc_view2.py reviewers ID`: what each reader, request and confirm reader wrote.
4. `rc_view2.py entry ID`: the filed entry. Is each position given as its owner gave it? Is anything that bears on the decision left out: an objection, a rival, a question
   sent on, a change? Is the ruling's reason a reason, and did the named people decide it? Is the escalation true?

   `still_open` says in one line what is open and what would settle it, or "Nothing": does it name everything the records leave open, and nothing that is settled? A fault in it is an entry fault.

**C. Is the story true to the records?** (hard decisions only)
5. `rc_view2.py story ID`: take it one statement at a time. Who said it, where, and did they say that? "Called it close" and "very close" are different words in the records: check which.
   Is the other side's case given at its real strength? Does it say what truly decided it? Is everything still open named, and nothing open that is settled?
6. A story about where to divide the text should say what was at stake, who argued what, the other side's best case, what decided it and what is still open. A story about wording only
   should say what was wrong and that the boundary was kept. If something a later reader would need is missing, the verdict is `incomplete`.

**Absence needs a search.** When an entry or a story says or implies that only one reader said a thing, that nobody asked, that no question was sent on, or that there was no objection, run
`rc_view2.py search` over all the records, on the verse in both its forms (as 13:17 and as 13.17) and on the words, before you accept it. Do the same before you write such a claim yourself.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small.

**D. Is a hard decision missing?** (once, after the last decision)
7. A decision is hard, by the owner's rule, if its confidence is low, if anyone objected to it, if a reader disagreed (read it differently at first, or called it very close), if its boundary
   moved, or if a question about it was sent on. Check all 63 units against that by a script of your own over RF, RS, C1, C2 and `requests`, not by trusting the list above. A unit that
   meets the rule and is not among the 47 listed goes into `decisions_missing`. A reader's list of Greek words that the two editions parse differently is not a question sent on.
   A correction of wording that no reader asked for (asked by ORCH) is not an objection.

**E. The words the two editions read differently** (once)
8. `rc_view2.py words` prints 28 words, each with an answer on whether the boundary rests on it, the reason, and who said so. For each, look at the verses and at the row's reasons and its rival. Is YES or NO
   right? Is the reason true of this passage? Is `rests_said_by` true to RF and RS in every field, and is anything either said about that word left out? The verdict is `true` only if all of that holds.

**F. The readable file** (once)
9. `rc_view2.py front` prints the parts of `DISPUTES_Heb.md` that are not made from a single entry: the opening, section 1 on 13:10-13:17, and the last sections. Check its counts by script and its statements against the records.
   What is wrong goes into `front_faults`.

Known already, so not to be reported again: the label points listed in `label_corrections.v1.json` (a true statement with the wrong kind of label, left for the end review).

If you find a statement in a row itself that is false of the text, put it in `row_statements_false`. If the text itself shows a boundary to be wrong, and not only open to another
reading, put it in `boundary_wrong` with the verse that shows it. Neither is yours to settle: both go to the coordinating session first.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| path | sha256 |
|---|---|
| `SP\Heb\disputes.json` | `794fff8fadda23c9492fd19cca72e74212f40ba9a8a84fc2a6bedb36e42a34ee` |
| `SP\Heb\review\Heb_rows.v3.jsonl` | `0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8` |
| `SP\Heb\decision_trail\record_check_sample.v1.json` | `49cd7cd792ea9aab12009988c1d726c21d16458bdfc4edd80f3f757095356e34` |
| `SP\Heb\p0_scripts\rc_view2.py` | `31389712c6944a447ca642108b22b3fd38dcd524ad4e4b1b6f0e5215bdad6fd3` |
| `SP\Heb\decision_trail\readers\RF\review_RF.json` | `dd9c8a855cf1d6282be14c100c3af663e57b584c31b1b5b3e95d3584e90081ba` |
| `SP\Heb\decision_trail\readers\RS\review_RS.json` | `72fc4e395cc8fe70c9c878ea7cfaa448316a92e1d4a9a6a44e588d877a66c90a` |
| `SP\Heb\decision_trail\readers\C1\confirm_C1.json` | `ad5e6704d10f73227e4cc899df049b58b222e290dda380eec959df0835f660fd` |
| `SP\Heb\decision_trail\readers\C2\confirm_C2.json` | `5e3f1c06a1de15029b61b212e36edf8ff9939dcbb2330496032c633f5097ea30` |
| `SP\Heb\decision_trail\request_origin.v2.json` | `ed43bf03a6be3879c52d78eba4b6d3ea694469ae910a39aa8d6391f6adb9bf37` |
| `SP\Heb\decision_trail\greek_disagreements.v5.json` | `d33512eec0fb658574fc8f8c616a53d645f8a6e99485a1576aaba80d138e6c98` |
| `SP\Heb\DISPUTES_Heb.md` | `5d81e1a175190ebe7cddffb8a6fc19dd048eea720348aa7134ee46b5cf862198` |
| `SP\Heb\fable_end_review\label_corrections.v1.json` | `6cd3b21be72a815f66b9976ceae6a0751c1553deb269999f793a66b69a76e2c6` |
| `SP\Heb\review\Heb_rows.v1.jsonl` | `d4022e5dbe1fb24764883a5b63ba37a2356222e17dd96d76e5cec20a24380cea` |
| `SP\Heb\review\Heb_rows.v2.jsonl` | `dcbf773589e6491b24de0b1814c64390c6484ba32c1277512eab19c2f1e496ba` |
| `SP\Heb\Heb_rp.txt` | `cb6f72f12f679352b26e883006f85c81b3716862abe7c79862642273e294e5de` |
| `SP\Heb\Heb_sbl.txt` | `ba30390e17c5cc6fabe15988fefcc51448dbaa5db1e4550ef666e4270edb9549` |
| `SP\Heb\Heb_web_clean.txt` | `17ab516dd5c533526ad698d0b4a188762bf53d027f13018dcb882ecceae29192` |
| `SP\Heb\pmarks_Heb.json` | `b1d6463b015c6891f4120e5faf591dd436259ff7ba72392816386fbea659cdd5` |
| `SP\Heb\book_strategy_Heb.md` | `55e387f234b94b2e02aff8f2c9caf777b728fc8b19858959e03bc7b8135f09f3` |
| `SP\Heb\strategy_plan_Heb.json` | `a22a988aaa3cfbc3dd263003c12b862f86ee87a46bfc4a58009d05a95ae48197` |
| `SP\Heb\lexical\lexical_layer.py` | `ccbc3d5c8934bd92cc00d505f6653fc297009c2556464c30ff6260e225f0ca29` |
| `SP\Heb\lexical\MANIFEST.v1.json` | `45bd80b1f98d5b7ef93cba766a742e15130d4e55c81d89b53dba71a0990c370f` |
| `SP\Heb\lexical\heb_words.v1.jsonl` | `e19d7438a9133691b6f9c2955431900b968814b20315f4db05bf286e1d06dc36` |
| `SP\Heb\lexical\heb_lemmas.v1.jsonl` | `584806916ba810e834bdf0d722d7310acdeef0751d32c2f1b1a4e30c35bc741d` |

What each is for:
- `SP\Heb\disputes.json`: the record you check: 47 entries, each with its story
- `SP\Heb\review\Heb_rows.v3.jsonl`: the rows as they now stand, one JSON object per line; their reasons are what part A grades
- `SP\Heb\decision_trail\record_check_sample.v1.json`: how the random tenth was drawn
- `SP\Heb\p0_scripts\rc_view2.py`: RUN in place; prints the record of one decision, or searches all of it
- `SP\Heb\decision_trail\readers\RF\review_RF.json`: RF's whole record
- `SP\Heb\decision_trail\readers\RS\review_RS.json`: RS's whole record
- `SP\Heb\decision_trail\readers\C1\confirm_C1.json`: C1's whole record
- `SP\Heb\decision_trail\readers\C2\confirm_C2.json`: C2's whole record
- `SP\Heb\decision_trail\request_origin.v2.json`: every change of wording, before and after, and who asked
- `SP\Heb\decision_trail\greek_disagreements.v5.json`: the words the two editions read or parse differently, with the answer on each
- `SP\Heb\DISPUTES_Heb.md`: the same record in plain English; `front` prints the parts to check
- `SP\Heb\fable_end_review\label_corrections.v1.json`: label points already known
- `SP\Heb\review\Heb_rows.v1.jsonl`: the rows as the readers saw them
- `SP\Heb\review\Heb_rows.v2.jsonl`: the rows as C1 saw them
- `SP\Heb\Heb_rp.txt`: the primary witness: verse, tab, text
- `SP\Heb\Heb_sbl.txt`: the secondary witness
- `SP\Heb\Heb_web_clean.txt`: the English (WEB)
- `SP\Heb\pmarks_Heb.json`: paragraph marks, sign sites and difference verses
- `SP\Heb\book_strategy_Heb.md`: the strategy the rows were written under; its rules bind the writer, and a decision may rest on one
- `SP\Heb\strategy_plan_Heb.json`: the plan: parents and parts
- `SP\Heb\lexical\lexical_layer.py`: RUN in place, `verse` and `lemma` only; never `build` or `--selftest`
- `SP\Heb\lexical\MANIFEST.v1.json`: used by the layer; do not print
- `SP\Heb\lexical\heb_words.v1.jsonl`: used by the layer; do not print
- `SP\Heb\lexical\heb_lemmas.v1.jsonl`: used by the layer; do not print

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_K2\record_check_K2.json`

UTF-8, LF line ends, one JSON object:

```
{"schema": "m8_record_check.v2", "book": "Heb", "lane": "K2", "reviewer_model": "claude-sonnet-5-5",
 "disputes_sha256": "794fff8fadda23c9492fd19cca72e74212f40ba9a8a84fc2a6bedb36e42a34ee",
 "rows_sha256": "0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8",
 "verdict": "pass|fail",
 "decisions": [{"decision_id": "...", "seam_words": ["<exact words from RP, SBLGNT or the WEB>"], "grade": "real|thin|false", "grade_why": "<what makes it so, with the verse>",
    "entry": "true|false|incomplete", "entry_faults": [], "story": "true|false|incomplete", "story_faults": [], "statements_checked": 0, "note": "..."}],
 "words": [{"n": 1, "verse": "Heb.C.V", "word": "<RP word as printed>", "verdict": "true|false", "why": "<what shows it>"}],
 "front_faults": [{"text": "<exact words>", "why": "<what the record says>", "fix": "..."}],
 "decisions_missing": [{"decision_id": "...", "why": "<which part of the rule it meets>", "record": "<RF|RS|C1|C2|requests, and the words>"}],
 "row_statements_false": [{"decision_id": "...", "field": "...", "text": "<exact words>", "why": "...", "verse": "C:V"}],
 "boundary_wrong": [{"decision_id": "...", "verse": "C:V", "why": "...", "proposed": ["Heb.C.V-Heb.C.V"]}],
 "note": "<what you did not check, and anything a later reader should know>"}
```

- A fault is `{"kind": "false|missing", "text": "<exact words of the entry or story; for missing, the sentence it belongs beside, or empty>", "record": "<RF|RS|C1|C2|requests|rows|text, and the place>",
  "why": "<what the record says, quoted>", "fix": "<the words you would put there>"}`. The verdict is `true` only if its list of faults is empty.
- `words` has all 28 words in the order printed. For a `false`, `why` says which part is wrong, the record that shows it, and the words you would put there.
- `statements_checked` counts the separate statements of the entry and story that you checked against a record. For the 2 units without a story, `entry` and `story` are null and `statements_checked` is 0.
- One entry in `decisions` per decision, 49 in all, in the order above. Save after every five, so that a stop loses little.
- `verdict` is `pass` only if no grade is false, every entry, story and word is true, and `front_faults`, `decisions_missing`, `row_statements_false` and `boundary_wrong` are empty. Thin grades are reported and do not fail the check.
  Otherwise it is `fail`. A fail is a useful answer: do not soften it.
- In your notes write a verse as chapter, colon, verse; write a span as `Heb.C.V-Heb.C.V`.
- Before you finish, check by script that the ids are the listed ones in order, and that every text you quote stands in the place you name.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "K2", "deliverable_sha256": "...", "verdict": "pass|fail", "grades": {"real": 0, "thin": 0, "false": 0}, "stories_false": ["..."], "stories_incomplete": ["..."],
"entries_false": ["..."], "entries_incomplete": ["..."], "words_false": ["..."], "front_faults": 0, "decisions_missing": ["..."], "row_statements_false": ["..."], "boundary_wrong": ["..."], "not_checked": ["..."], "e19_selfreport": "..."}`.
Say plainly what you did not check.
