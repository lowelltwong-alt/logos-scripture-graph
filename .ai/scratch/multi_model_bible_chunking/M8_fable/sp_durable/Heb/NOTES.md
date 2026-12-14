# Hebrews: lean process notes

Process LEAN_BOOK_PROCESS.v1 (OW-49). 63 chunks over 303 WEB verses, rows sha256 `0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8`. Not closed when this was written.

**What "confirmed" means here, and what it does not.** Both confirm readers' own verdicts were **fail**. The first found label faults, which were mended in the second fix round. The second found every change right, every row on its list true and no edge wrong, and failed the book only for label points in rows outside its list. The joined record (`review/confirm.json`) says "pass" for one thing only: every changed row and its neighbours were found true in their final form. It does not say that Hebrews was confirmed with no faults. What is left is in `fable_end_review/label_corrections.v1.json`, 13 items with the exact correction proposed for each; none was applied, because OW-40 allows two fix rounds and both are used. Rulings R8 and R9 are the coordinating session's, not Lowell's.

| Step | Who | Result |
|---|---|---|
| 1 Text check, strategy, word layer | claude-opus-5-5 lanes | Byzantine text (RP) first, SBLGNT second, English WEB; `book_strategy_Heb.md`, `strategy_plan_Heb.json`, `lexical/`; the checks and reviews are in `phase0_records/` |
| 2 Writers | claude-opus-5-5, 8 parts (OW-25) | 6 + 6 + 10 + 7 + 9 + 3 + 13 + 9 = 63 rows |
| 3 Checks | scripts | tiling exact; repeated wording, the validator suite, the per-part checks and the layer claims all pass on the final rows |
| 4 Two blind full readers | Fable (claude-fable-5-2) and Sonnet (claude-sonnet-5-5) | Fable kept 53 and changed 10; Sonnet kept 61 and changed 2; **neither asked to move a boundary** |
| 5 Fix round 1 | orchestrator (claude-opus-5-5) | 32 changes of wording or label: Fable 19, Sonnet 2, the orchestrator's own sweep 11 |
| 5 Confirm read 1 | Sonnet (claude-sonnet-5-5) | **fail**: 31 of 32 changes right, 40 of 45 rows true, no edge wrong. The faults were labels |
| 5 Fix round 2, the last OW-40 allows | orchestrator | 10 changes in 5 rows: Sonnet, as confirm reader 7, the orchestrator's own sweep 3 |
| 5 Confirm read 2 | Sonnet | **fail**: 10 of 10 changes right, 13 of 13 rows true, no edge wrong. It failed only on label points in rows outside its list (see the known limits); joined with read 1 by script under rulings R8 and R9 (`review/confirm.json`) |
| 5 Check of the decision record, K1 | Sonnet (claude-sonnet-5-5) | **fail**, on the record of the decisions only: of 49 reasons graded, 49 real, 0 thin, 0 false; 9 stories and 15 entries incomplete, 1 false; 0 hard decisions missing; 0 false statements in the rows; 0 boundaries called wrong. What it found was corrected from the records; no row changed (`decision_trail/readers/K1/`) |
| 5 Check of the decision record, K2 | Sonnet (claude-sonnet-5-5) | **fail**, on the record of the decisions only: of 49 reasons graded, 49 real, 0 thin, 0 false; 5 stories and 8 entries incomplete, 5 false; 0 hard decisions missing; 0 false statements in the rows; 0 boundaries called wrong. What it found was corrected from the records, except one finding on 9:15-9:22, which the plan itself contradicts (`decision_trail/findings_not_followed.v1.json`); no row changed (`decision_trail/readers/K2/`) |
| 5 Can a newcomer find the hardest decision? F1 | Sonnet (claude-sonnet-5-5) | **failed**: it named another passage (2:10-2:13, in 4 steps). The index ranked the right one sixth and its viewer crashed on every passage (`decision_trail/readers/F1/`) |
| 5 Can a newcomer find the hardest decision? F2 | Sonnet (claude-sonnet-5-5) | **passed**: it named 13:10-13:17 with its reason in 3 steps (`decision_trail/readers/F2/`) |
| 6 Close | `checks/lean_close_book.py` | written after these notes: the result is in its receipt, `receipts/Heb_lean_close.json` |

Files kept apart: `phase0_records/K1/k1_validator_out.txt`, `phase0_records/T3/evidence/broken_drop_manifest.json`, `phase0_records/T3/evidence/broken_manifest.json`, `phase0_records/T3/evidence/test_manifest.json` hold Windows line endings, which main converts, so their digests would no longer match. Their originals are byte for byte in `phase0_records/crlf_originals.zip`, and the loose copies are not on main. `tools/from_Rom/` holds exact copies of the two Romans scripts that Hebrews' workers ported, so this trail does not depend on Romans.

Many of these files hold the local Windows account name in folder paths. Lowell approved publishing them unchanged on 2026-12-14, as relayed by the coordinating session (`owner_inputs/account_name_in_paths.relayed.v1.json`).

Confidence: high 3, medium 33, medium_low 26, low 1. The hard decisions, each with a short story, are in `DISPUTES_Heb.md` and `disputes.json`; every worker run, with its instructions and launch message, is in `decision_trail/worker_runs.v2.jsonl`.

## Every changed row, for Fable's review at the end of the campaign

"The orchestrator's own sweep" means no reader asked: the orchestrator found the same kind of fault elsewhere and changed it. Those changes need the closest look. Every text before and after is in `decision_trail/request_origin.v3.json`.

| Row | Verses | What changed | Asked by |
|---|---|---|---|
| 002 | 1:5-1:14 | device_notes (round 1); boundary_rationale (round 1) | Fable; the orchestrator's own sweep |
| 004 | 2:5-2:9 | strongest_rejected_alternative (round 1); device_notes (round 1); device_notes (round 2); boundary_rationale (round 2) | Fable; the orchestrator's own sweep; Sonnet, as confirm reader |
| 005 | 2:10-2:13 | device_notes (round 1) | Fable |
| 007 | 3:1-3:6 | device_notes (round 1) | Fable |
| 008 | 3:7-3:11 | device_notes (round 1) | Fable |
| 010 | 4:1-4:5 | device_notes (round 1) | Fable |
| 015 | 5:5-5:10 | device_notes (round 1); boundary_rationale (round 2); boundary_evidence_refs (round 2); strongest_rejected_alternative (round 2); lxx_vs_mt (round 2) | the orchestrator's own sweep; Sonnet, as confirm reader |
| 017 | 6:1-6:3 | device_notes (round 1) | the orchestrator's own sweep |
| 018 | 6:4-6:8 | device_notes (round 1) | the orchestrator's own sweep |
| 020 | 6:13-6:20 | lxx_vs_mt (round 1) | Fable |
| 021 | 7:1-7:3 | device_notes (round 1) | Fable |
| 023 | 7:11-7:14 | device_notes (round 1) | the orchestrator's own sweep |
| 024 | 7:15-7:19 | lxx_vs_mt (round 1); device_notes (round 2) | Fable; Sonnet, as confirm reader |
| 025 | 7:20-7:22 | lxx_vs_mt (round 1); device_notes (round 2) | Fable; Sonnet, as confirm reader |
| 028 | 8:1-8:6 | device_notes (round 1); lxx_vs_mt (round 1) | Fable |
| 029 | 8:7-8:13 | device_notes (round 1); lxx_vs_mt (round 1) | Fable |
| 030 | 9:1-9:5 | confidence (round 1) | Sonnet |
| 037 | 10:11-10:14 | observed_substrate_signals (round 1); device_notes (round 1); boundary_evidence_refs (round 2) | Fable; Sonnet, as confirm reader |
| 038 | 10:15-10:18 | lxx_vs_mt (round 1); device_notes (round 1) | Fable; Sonnet |
| 042 | 11:1-11:3 | device_notes (round 1) | Fable |
| 052 | 12:1-12:3 | confidence_reason (round 1) | the orchestrator's own sweep |
| 053 | 12:4-12:11 | lxx_vs_mt (round 1) | the orchestrator's own sweep |
| 055 | 12:14-12:17 | device_notes (round 1) | Fable |
| 058 | 13:1-13:6 | device_notes (round 1) | the orchestrator's own sweep |

Changes no reader asked for, 14 in all:

- 002, device_notes, round 1: "The Psalm 2 text of 1:5 is quoted again at 5:5 (REPORTED)." became "The book strategy says that the Psalm 2 text of 1:5 is quoted again at 5:5 (REPORTED).". Why: REPORTED with no source named.
- 002, boundary_rationale, round 1: "Interior: seven introductions chain the quoted texts," became "Interior: by the count of the book strategy, seven introductions chain the quoted texts,". Why: REPORTED with no source named.
- 004, device_notes, round 1: "The quoted text is identified as Psalm 8 (REPORTED)." became "The book strategy names the quoted text as Psalm 8 (REPORTED).". Why: REPORTED with no source named.
- 004, device_notes, round 1: "a longer form is reported elsewhere and stands in neither of them (REPORTED)." became "a longer form is known elsewhere (ASSUMED) and stands in neither of them (MEASURED).". Why: REPORTED with no source named.
- 015, device_notes, round 1: "The text from Ps 2:7 at 5:5 is a re-quotation of 1:5, an eight-word run in RP (MEASURED)." became "The book strategy names the two quoted texts as Psalm 2:7 and Psalm 110:4 (REPORTED). The text at 5:5 is a re-quotation of 1:5, an eight-word run in RP (MEASURED).". Why: an Old Testament source named with a stronger label than any file here supports.
- 017, device_notes, round 1: "What the washings or baptisms of 6:2 are is a divided reading in Christian debates on baptism (REPORTED), and it is left open" became "The book strategy lists 6:2 among the readings divided in baptismal debates (REPORTED); what its washings or baptisms are is left open". Why: REPORTED with no source named.
- 018, device_notes, round 1: "How 6:4-6:6 bears on apostasy and perseverance is a divided reading (REPORTED)." became "The book strategy lists 6:4-6:6 among the passages read differently on apostasy and perseverance (REPORTED).". Why: REPORTED with no source named.
- 023, device_notes, round 1: "7:11 uses the order phrase of Ps 110:4, quoted at 5:6, and no formula introduces it here," became "7:11 uses the order phrase quoted at 5:6, which the book strategy names as Psalm 110:4 (REPORTED), and no formula introduces it here,". Why: an Old Testament source named with a stronger label than any file here supports.
- 052, confidence_reason, round 1: "The opening parent seam is graded C (REPORTED)," became "The book strategy grades the opening parent seam C (REPORTED),". Why: REPORTED with no source named.
- 053, lxx_vs_mt, round 1: "12:5-12:6 quote Prov 3:11-12 (ASSUMED)." became "book_strategy_Heb.md names the text quoted at 12:5-12:6 as Proverbs 3 (REPORTED), and its verses are taken to be Prov 3:11-12 (ASSUMED).". Why: made by the orchestrator, following the strategy's wording; Fable's note on the row says: "REPORTED was open to the row for the chapter - the lower tier is no fault".
- 058, device_notes, round 1: "A theory that chapter 13 was added later exists as scholarship about the letter (REPORTED)." became "The book strategy mentions a theory that chapter 13 was added later (REPORTED).". Why: REPORTED with no source named.
- 015, boundary_rationale, round 2: "The text from Ps 2:7 runs to the end of 5:5, where 5:6 introduces another, and the text from Ps 110:4 runs to the end of 5:6," became "The text quoted at 5:5 runs to the end of that verse, where 5:6 introduces another, and the text quoted at 5:6 runs to the end of it,". Why: an Old Testament source named with a stronger label than any file here supports.
- 015, strongest_rejected_alternative, round 2: "the quotation of Ps 110:4 has ended," became "the quotation of 5:6 has ended,". Why: an Old Testament source named with a stronger label than any file here supports.
- 015, lxx_vs_mt, round 2: "LXX-vs-MT: 5:5 quotes Ps 2:7 and 5:6 quotes Ps 110:4; no Septuagint" became "LXX-vs-MT: book_strategy_Heb.md gives Psalm 2:7 for 5:5 and Psalm 110:4 for 5:6 (REPORTED); no Septuagint". Why: the source names carried no label of their own.

## Questions still open

- 13:10-13:17: should 13:17 stand alone, go with 13:18-13:19, or stay where it is, or should 13:7-13:17 be one passage? Both readers kept the row and both sent the question to Fable's review at the end of the campaign.
- 11:40/12:1 against 12:3/12:4: the strategy calls the two cuts of similar strength and sends the choice to Fable. No ruling has been made. Four passages rest on it: 11:39-11:40, 12:1-12:3, 12:4-12:11 and 12:12-12:13.
- Where Fable first read one longer passage and the book has two, and it kept the cut. It sent on six: 2:13/2:14, 5:4/5:5, 5:14/6:1, 7:22/7:23, 10:14/10:15 and 11:19/11:20. Its opening note names two more: 4:5/4:6 and 7:14/7:15.
- 4:11: does it close the argument about rest, 4:6-4:11, or open the verses on the word of God, 4:11-4:13? Fable calls it very close.
- 7:11-7:19: is it one passage, and do 7:18-7:19 belong with 7:15-7:17?
- 8:6: does it close 8:1-8:6 or open the passage on the covenant?
- 9:22/9:23 against 9:28/10:1: which is the greater break? This moves no passage's edge.
- 10:35: does it open a passage of its own inside 10:32-10:39?
- 11:2/11:3: does the first "By faith" belong to the opening or to the list? If it belongs to the list, the start of 11:4-11:7 moves too; that passage has no entry of its own here.
- Sonnet says a reader may prefer 2:10-2:18 and 5:1-5:10 as single passages, and that our list of passage types has no name for a passage that is only a quotation (3:7-3:11).
- The writers used the labels MEASURED and EXTRACTED unevenly for the same kind of statement. Fable noted it, called none of them false and asked for no change. It was left alone, because one convention would mean touching most rows after both readers had judged them.
- What Hebrews quotes from the Old Testament was never compared with an Old Testament text, Greek or Hebrew, because none is in the files. The rows say so.
- 11:11: in the Byzantine text Sarah is the subject, in SBLGNT her name stands in another case. Our case against a separate passage on Sarah, 11:11-11:12, uses that difference first and the return to one man at 11:12 second. Would the passage stand on the Byzantine text alone? The plan had noted that whether Sarah or Abraham is the subject turns on the case of the name. No reviewer asked this question; the orchestrating session did, while recording the words the editions read differently.

## Known limits

- No Old Testament text, Greek or Hebrew, is in the files. No quotation was compared with its source, and the rows say so.
- Fable judged the first 20 rows before its context was condensed and the rest after, by its own final report (`decision_trail/readers/RF/FINAL_REPORT.md`).
- Sonnet, as blind reader, records one check of a statement about the lexicon (its note on M8-Heb-001) and none of the others; Fable's notes name a lexicon in 29 rows and the first confirm reader's in 40. The orchestrator read all 71 beside their entries and found them true (`decision_trail/lexicon_check.v1.json`).
- The first fix round mended only part of what Fable's book-level note asked for: it missed the psalm number in rows 024, 025 and 037. The first confirm read caught it. `p0_scripts/check_ot_names.py` now reads every field of every row for that fault and finds none.
- The confirm reader was Sonnet by ruling R2 of the coordinating session. Lowell was told and has not answered.
- LABEL POINTS LEFT FOR THE END REVIEW (`fable_end_review/label_corrections.v1.json`), found by the second confirm read after the last fix round OW-40 allows. Every statement is true; only the label or the named source is at issue. Rows 044 and 045 (boundary_rationale; 044 also in boundary_evidence_refs) label 'plural subject' and 'singular subject' MEASURED, and row 042 the plural and singular of 11:3, where a form copied from the parsed text is REPORTED. Rows 030 and 039 name Jeremiah, and row 042 Habakkuk, without citing the strategy, which names them. Two smaller ones from the orchestrator's search: the type line of row 021 names Genesis, and one note of row 038 names Jeremiah under INFERRED though the row cites the strategy elsewhere.
- 28 words in 24 verses are read differently by the two editions' parsed texts (`decision_trail/greek_disagreements.v6.json`). No boundary rests on one.
- In the index (`decision_trail/index/`), "NOT RECORDED" means only that no separate step of that kind was found. It does not mean that nothing was written down. First versions are in `review/Heb_rows.v1.jsonl`, changes in `decision_trail/request_origin.v3.json`, and questions sent on or still open in `disputes.json`. The second newcomer read those words as a gap in the record.
- The Phase 0 files that the record cites travel with the book; the orchestrating session's other working files do not. The parsed source texts and lexicons from outside the project stay out of the commit.
