# FIXUP-2 AUTHOR BRIEF, part W4 (execution #e1): John, ruled row repairs (M8_fable, OW-36 queue)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Gospel of John, in Greek with a public-domain English translation) for a study corpus. You revise a few fields of candidate reading-unit rows under ruled orders. Quotations are short, sliced from public witnesses (Robinson-Pierpont Byzantine text, Unlicense; SBLGNT, CC BY 4.0; World English Bible, public domain), and carry their attribution.

`SP` = `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`

## AUTHORITY (OW-36; it also travels in your launch message)

The owner authorized this Opus orchestration and its subagents for six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew. The owner's answer, verbatim: "Your six-book queue (Recommended)". authorization_ref `lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue`; verify in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434 only. You run on claude-opus-5-5 as a recorded grader_fallback (OW-25). You read files under the worktree and write only under your OUT directory; the orchestrator lands and applies your deliverable. You never run git, never write a receipt and never touch the registry.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W4` already exists. Write your deliverables directly to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W4\fixup2_W4_rows.jsonl` and `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W4\fixup2_W4_changes.json`. Do not test for the directory, list it or glob it, and write nothing to any other directory. A shell wildcard is a glob. Private scratch goes in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W4\work\`, created with os.makedirs(exist_ok=True) and never tested first.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No listing, no glob, no recursive search. State in your final message that you ran no listing and no glob.

**FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or `comparison\`; every other book's directory under SP; every other part's fix-up OUT; the writers', the reviewers' and the controlling agent's OUT directories, receipts, final messages and evidence notes; every `*_attempt_receipts.jsonl`; transcripts; any file not named in this brief. Nothing from another book passes as John's (E-65).

**Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` and run `python -B`. Never run any tool not marked RUN below. Never pass `--write`. Never edit any file under the worktree. Put any script that holds a regular expression or a backslash in a file written whole, never through a shell heredoc or `python -c`.

## Your role

You are the FIXUP-2 AUTHOR for part W4. Attempt `john_fixup2_W4_a1`, execution `john_fixup2_W4_a1#e1`. You authored none of the rows, the reviews or the rulings. The controlling agent (execution john_controlling_rulings_r2_a1#e1) ruled on the S2 review; its orders to your part are quoted verbatim below. You carry out exactly those orders and nothing else changes. You do not adjudicate a divided reading, select a textual reading or tradition, settle a contested interpretation, move any seam or raise any confidence. Where an order gives an exact span or phrase, use it exactly. Where it asks you to reword, you author the words, under the order, from the witness bytes. Tier tags: a Greek wording read from a witness is EXTRACTED (TRANSCRIBED is accepted); a reading of structure is INFERRED; MEASURED is only for a count, an offset or a mark's presence.

## PINNED INPUTS

These are the sha256 digests as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

| input | sha256 |
|---|---|
| `SP\John\fixup\draft_rows_fixup1_applied.jsonl` | `5fd13617982e7c496313a684004479efde9e8879564f7132ef14a88242ca3cc7` |
| `SP\John\review\john_controlling_agent_rulings_r2_e1.v1.json` | `ef4c081f8c4220fcd21c38ca2f0b3356814cd30852389fcacecae04a790ad0ee` |
| `SP\John\review\cwo_john_tf5_sweep_report.v1.json` | `d33c65196624014b83e25f4f2c61d07ea68fbd6586c50addf58e08e8e8cef469` |
| `SP\John\fixup\fx2\triage_baseline_fixup1_applied.v1.json` | `f5a3787f6e5f15a50950a79b984fce04bccac3c3446e0a815c0c40654a6822c9` |
| `SP\John\fixup\fx2\fx2_licence.py` | `6aa51808a51028badbd2e81faa12767db100351f8166e2361b967607d3ca6e80` |
| `SP\John\book_strategy_John.md` | `c56b8e60982ba7b2ce90cbdb6e9627ad09a3b0afd7411b88e62a8b8eabef5dbf` |
| `SP\John\tools\TOOLKIT.md` | `0c4a72bf0f0e9c1b76c3910e53c412a4f4a81be4019490c7bbc053e0f0160f49` |
| `SP\John\tools\run_validator_suite.py` | `1d2376fee9e77a21ad1bb4198ec31b612cf9ccc6e07e9dc0fd0e535a8da99c92` |
| `SP\John\tools\ngram7.py` | `25b318f44ca8bf68468f565187b71e5f9bf97ef14308beb602c9b6f90327c1e5` |
| `SP\John\tools\check_tiling.py` | `6c1252d0451ef01eecb6a147c157785eb716292603bc678483347cc51c0aa54a` |
| `SP\John\tools\check_register.py` | `00710ceef45c22cbb0e8d84ce02ffef34fbae70643bbdab868ddac2d57c4dd88` |
| `SP\John\tools\check_universals.py` | `ad1499b17f2b6d92037c0be6f647869831c1a145472dae2bca307175af26bd9e` |
| `SP\John\tools\check_refs_mirror.py` | `be69573ab1044cafaa3c3ae54403b709ca8aac6cf993396710de1ba6d244377c` |
| `SP\John\tools\check_role_tokens.py` | `9a769f9c545e3b421bbe7f8bbebc3d4425df80f10f54cc98cecb63f85df228e6` |
| `SP\John\review\cwo_sweep_john.py` | `5754bf2e528b5d27841b53f23c73270b56a9b539e20afcab5bff5a5a94d9e98d` |
| `SP\John\writer_lanes\_validate_writer_part_john.py` | `e8bcea89485e39627b39bb04e9f176d3133aad6db95040ddad1467803c9a4a1f` |
| `SP\John\John_rp.txt` | `8e426d949d31c8a6a3d036ee3e18393aa5b9890d64ab5f73b95ae350a30965b1` |
| `SP\John\John_sbl.txt` | `b6ee7075a4634b09ac06de69ae753f97f8d68c2da37d84f184e5396144c30194` |
| `SP\John\John_web_clean.txt` | `d05ef3d3f5081ab96f1a2f0f107f87ba5d7386776b8e142c7f6b207064043501` |
| `SP\John\pmarks_John.json` | `4ad334ef40c71e4c9b16d4aa1ff8444539d941bc9f0266f52b07755217c098eb` |
| `SP\John\john_device_inventory.json` | `e87fa3e45efe73937d7fd6774a7c27a45ae827b61d2fa2a7ca4e2957c3ecfb4e` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `0e22ec102cf35f9f38a3f7125f510c0d3056ae3e22c60b3a29d98aae4ba918d8` |

How you may use each input:

- `SP\John\fixup\draft_rows_fixup1_applied.jsonl`: READ your part's rows in full; other rows only where you check a fact. You change ONLY what the licence table below allows.
- `SP\John\review\john_controlling_agent_rulings_r2_e1.v1.json`: READ where you check an order's context (your orders are quoted verbatim below).
- `SP\John\review\cwo_john_tf5_sweep_report.v1.json`: READ where you check a CWO hit (your rows' hits are listed below).
- `SP\John\fixup\fx2\triage_baseline_fixup1_applied.v1.json`: READ `triage_baseline_per_row` for your rows (restated below).
- `SP\John\fixup\fx2\fx2_licence.py`: READ; it is the orchestrator's diff gate. The licence table and spans below are printed from it.
- `SP\John\book_strategy_John.md`: READ sections 5, 7 and 8 in full; the rest where you check a fact. BINDING.
- `SP\John\tools\TOOLKIT.md`: READ where you check a suite member's contract. Where it and a tool's code differ, the code is the contract.
- `SP\John\John_rp.txt`, `SP\John\John_sbl.txt`, `SP\John\John_web_clean.txt`: READ by line; each RP and SBL line is `John.C.V<TAB>text`. Slice every new Greek run or WEB quotation from these bytes by script. RP first; SBL only to disclose.
- `SP\John\pmarks_John.json`: READ where an order turns on a pilcrow's verse. A mark is cited at the verse it follows.
- `SP\John\john_device_inventory.json`: READ where you check a device class or key.
- `SP\John\tools\run_validator_suite.py`: RUN on a PRIVATE COPY of the rows in your OUT\work only (it writes its report beside its input). Run no member directly except ngram7.py below.
- `SP\John\tools\check_register.py`, `SP\John\tools\check_universals.py`, `SP\John\tools\check_refs_mirror.py`, `SP\John\tools\check_role_tokens.py`: READ ONLY - NEVER RUN (the suite runs them).
- `SP\John\tools\ngram7.py`: RUN on your private copy with `--gate 10 --full-ids` (it writes nothing).
- `SP\John\tools\check_tiling.py`: RUN on your private copy with `--range John.1.1-John.21.25` (it writes nothing).
- `SP\John\review\cwo_sweep_john.py`: RUN on your private copy; it prints JSON to stdout and writes nothing, so capture stdout into a file in your OUT\work.
- `SP\John\writer_lanes\_validate_writer_part_john.py`: RUN on a slice of your private copy holding only your part's rows, with `--part W4 --book-index <your private copy>` (it writes nothing).
- `SP\campaign\grader_models.v1.json`: READ where you check your model role (grader_fallback).
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 only (OW-36, the owner's grant).

## The orders to part W4 (quoted from the rulings file, sha256 ef4c081f8c4220fcd21c38ca2f0b3356814cd30852389fcacecae04a790ad0ee)

### S2-03

Decision (verbatim): Issued as a separate order, CWO-JOHN-05, with four arms: (a) the book plan and book guidance as a source label, (b) the review pipeline (end review, Fable, frontier question, pending ruling), (c) the generator as an agent, and (d) inventory or strategy keys written as snake_case tokens in prose. 'This row' and 'this unit' are not put in any defect predicate, so S2's W4 example 'at this row's onset seam measured' is classified not_defect. The b arm goes through a check before any fix-up, because the convention may be prescribed (see orders).

Your order (verbatim): Arms a and d (and b if released). No confidence, grade, span, unit_type or Greek byte changes.

Exact spans (verbatim): ["W4-001 boundary_rationale: 'the book guidance lists 7:2 as cal_no_onset'", "W4-006 strongest_rejected_alternative: 'The book guidance leaves the 7:39 call open'", "W4-010 boundary_rationale: '[EXTRACTED: book guidance]'", "W4-014 boundary_rationale: 'as the book guidance directs'", "W4-016 boundary_rationale: 'a B seam in the book guidance (address shift)'", "W4-019 boundary_rationale: 'as the book guidance directs'", "b arm if released: W4-006, W4-010, W4-012, W4-015 per the coverage report"]

### CWO-JOHN-04 (corpus-wide order)

Predicate (verbatim): `\b(?:next|previous|preceding|following|prior|earlier|later|adjacent|neighbou?ring)\s+(?:rows?|units?|blocks?|chunks?|entr(?:y|ies)|records?)\b  (re.IGNORECASE; it widens the positional arm of CWO-JOHN-03, which stands unchanged)`

Fields (verbatim): boundary_rationale, strongest_rejected_alternative, device_notes, literature_type_guess, and every element of boundary_evidence_refs and observed_substrate_signals (the CWO-JOHN-03 field set, unchanged)

Remedy (verbatim): A hit that hands this unit's reason to another unit is a defect. The clause is replaced by this unit's own textual reason, tagged. A hit that only locates a seam or feature is not_defect. The predicate adds the unit nouns (unit, block, chunk, entry, record) and the adjectives prior, earlier, later, adjacent and neighbouring to CWO-JOHN-03's 'row' arm. Its false positives are the locating uses, classified by hand as not_defect in the coverage report and never filtered by the tool.

### CWO-JOHN-05 (corpus-wide order)

Predicate (verbatim): `arm a: \bbook (?:plan|guidance)\b|\bthe (?:book |strategy )?plan (?:records|places|keeps|lists|directs)\b | arm b: \bend review\b|\bFable\b|\bfrontier question\b|\bpending ruling\b | arm c: \bgenerator\b (a-c re.IGNORECASE) | arm d: \b[a-z]+(?:_[a-z0-9]+)+\b (case-sensitive), excluding exactly the unit_type values closing_statement, dialogue, disclosed_pericope, discourse, narrative_scene, narrator_comment, prayer, prologue, transition_bridge | cor predicate: \bcor_[a-z0-9_]+\b (case-sensitive)`

Fields (verbatim): arms a-c and the cor predicate: boundary_rationale, strongest_rejected_alternative, device_notes, literature_type_guess, and every element of boundary_evidence_refs and observed_substrate_signals (the CWO-JOHN-03 field set, unchanged); arm d: boundary_rationale, strongest_rejected_alternative, device_notes, literature_type_guess (the four prose fields only) (keys are the purpose of observed_substrate_signals and of refs labels, so arm d does not run there)

Remedy (verbatim): Arm a: delete the plan as a source label and state the textual reason, with the tier attached to the text claim. A fact that came only from the plan keeps REPORTED or EXTRACTED without naming the plan, and never becomes MEASURED. Arm b: only if the orchestrator's writer-brief check releases it. Keep every open question verbatim and its disclosure in words a reader can follow (open, disclosed, not decided here), without naming the review pipeline. frontier_flag_considered stays as it is, except W9-005 under CTL-04. Arm c: drop the tool as agent and keep the tier on the claim. Arm d: replace each key token with a plain English description of the feature it names. Greek already in the row may be referred to, but no new Greek bytes are added and the tier is unchanged. cor predicate: CTL-03. Self-reference ('this row', 'this unit') is outside every arm: it locates the row's own span and a reader can check it. 'sliced/spliced by script' and the adjective 'brief' are outside every arm. No fixed replacement sentence is prescribed: wording varies across rows so that ngram7 stays at or below 9 rows per 7-gram (HARD gate 10).

### CWO hits on your rows (MEASURED by the installed sweep on the pinned rows; dispositions classified by hand in the coverage report)

Every `row_defect` hit must be gone from your rows after your revision, and no new hit may appear. A `not_defect` hit may stay; if a licensed rewrite touches its sentence, do not turn it into a defect.

- CWO-JOHN-04 `W4-001.boundary_rationale` not_defect, match `following unit`: "ὲ ἀνέβησαν οἱ ἀδελφοὶ αὐτοῦ (rp:John.7.10) [EXTRACTED]. RP pilcrow at 7:10 (close seam, opening the following unit) [MEASURED]; edition paragraphing informs this seam and does not decide it."
- CWO-JOHN-04 `W4-002.boundary_rationale` not_defect, match `following unit`: "[MEASURED], supporting evidence rather than the driver. RP pilcrow at 7:14 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-04 `W4-003.boundary_rationale` not_defect, match `following unit`: "this row's onset seam) [MEASURED]: it informs the call. RP pilcrow at 7:25 (close seam, opening the following unit) [MEASURED]; edition paragraphing informs this seam and does not decide it."
- CWO-JOHN-04 `W4-005.boundary_rationale` not_defect, match `following unit`: "ῃ ἡμέρᾳ τῇ μεγάλῃ τῆς ἑορτῆς (rp:John.7.37) [INFERRED]. RP pilcrow at 7:37 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-04 `W4-007.boundary_rationale` not_defect, match `following unit`: "οὺς ἀρχιερεῖς καὶ Φαρισαίους (rp:John.7.45) [INFERRED]. RP pilcrow at 7:45 (close seam, opening the following unit) [MEASURED]; edition paragraphing informs this seam and does not decide it."
- CWO-JOHN-04 `W4-010.boundary_rationale` not_defect, match `following unit`: "t from the edition apparatus [EXTRACTED: book guidance]. RP pilcrow at 8:2 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-04 `W4-012.boundary_rationale` not_defect, match `following unit`: "l:John.8.12) and the treasury parent begins [MEASURED]. RP pilcrow at 8:12 (close seam, opening the following unit) [MEASURED]; edition paragraphing informs this seam and does not decide it."
- CWO-JOHN-04 `W4-013.boundary_rationale` not_defect, match `following unit`: "[MEASURED], supporting evidence rather than the driver. RP pilcrow at 8:21 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-04 `W4-015.boundary_rationale` not_defect, match `following unit`: "ίους (rp:John.8.31), and the parent changes [INFERRED]. RP pilcrow at 8:31 (close seam, opening the following unit) [MEASURED]; edition paragraphing informs this seam and does not decide it."
- CWO-JOHN-05a `W4-001.boundary_rationale` row_defect, match `book guidance`: "ὴ τῶν Ἰουδαίων ἡ Σκηνοπηγία (rp:John.7.2), is FESTIVAL texture inside the row and not an onset; the book guidance lists 7:2 as cal_no_onset [EXTRACTED]. Close at 7:9: Ταῦτα δὲ εἰπὼν αὐτοῖς, ἔμεινεν ἐν τῇ Γαλιλαίᾳ "
- CWO-JOHN-05a `W4-006.strongest_rejected_alternative` row_defect, match `book guidance`: "llows, and splitting it would leave a two-verse discourse row and a one-verse aside [INFERRED]. The book guidance leaves the 7:39 call open; this rival is recorded for Fable's end review."
- CWO-JOHN-05a `W4-010.boundary_rationale` row_defect, match `book guidance`: "8:11 is contested, and this seam is drawn from the text, not from the edition apparatus [EXTRACTED: book guidance]. RP pilcrow at 8:2 (close seam, opening the following unit) [MEASURED], weighed as corroboration b"
- CWO-JOHN-05a `W4-014.boundary_rationale` row_defect, match `book guidance`: "; their question at 8:25, Ἔλεγον οὖν αὐτῷ, Σὺ τίς εἶ (rp:John.8.25), is row-internal texture as the book guidance directs [EXTRACTED]. Close at 8:27 with the narrator's aside Οὐκ ἔγνωσαν ὅτι τὸν πατέρα αὐτοῖς ἔλεγ"
- CWO-JOHN-05a `W4-016.boundary_rationale` row_defect, match `book guidance`: "ss shift Ἔλεγεν οὖν ὁ Ἰησοῦς πρὸς τοὺς πεπιστευκότας αὐτῷ Ἰουδαίους (rp:John.8.31), a B seam in the book guidance (address shift) [EXTRACTED]. Across it, 8:30 is the narrator's belief report [INFERRED]. Inside: th"
- CWO-JOHN-05a `W4-019.boundary_rationale` row_defect, match `book guidance`: " ἔτη οὔπω ἔχεις, καὶ Ἀβραὰμ ἑώρακας (rp:John.8.57) [EXTRACTED]. 8:58 is row-internal texture as the book guidance directs [EXTRACTED]: πρὶν Ἀβραὰμ γενέσθαι, ἐγώ εἰμι (rp:John.8.58); SBLGNT reads πρὶν Ἀβραὰμ γενέσθ"
- CWO-JOHN-05b `W4-006.strongest_rejected_alternative` row_defect, match `Fable`: "one-verse aside [INFERRED]. The book guidance leaves the 7:39 call open; this rival is recorded for Fable's end review."
- CWO-JOHN-05b `W4-006.strongest_rejected_alternative` row_defect, match `end review`: "e aside [INFERRED]. The book guidance leaves the 7:39 call open; this rival is recorded for Fable's end review."
- CWO-JOHN-05b `W4-006.device_notes` row_defect, match `Frontier question`: "Frontier question for Fable: whether the 7:39 aside should stand as its own narrator_comment row. SBLGNT variant site"
- CWO-JOHN-05b `W4-006.device_notes` row_defect, match `Fable`: "Frontier question for Fable: whether the 7:39 aside should stand as its own narrator_comment row. SBLGNT variant sites inside t"
- CWO-JOHN-05b `W4-010.device_notes` row_defect, match `Frontier question`: "; this row splices the running text, and the PA.csv wording itself was not read here [UNAVAILABLE]. Frontier question for Fable: whether 7:53-8:1 should stand apart or join the accusation scene. RP and SBLGNT skeleton"
- CWO-JOHN-05b `W4-010.device_notes` row_defect, match `Fable`: " running text, and the PA.csv wording itself was not read here [UNAVAILABLE]. Frontier question for Fable: whether 7:53-8:1 should stand apart or join the accusation scene. RP and SBLGNT skeletons agree on"
- CWO-JOHN-05b `W4-012.device_notes` row_defect, match `Frontier question`: "; this row splices the running text, and the PA.csv wording itself was not read here [UNAVAILABLE]. Frontier question for Fable: whether 8:10-8:11 stands apart or joins 8:2-8:9. RP and SBLGNT skeletons agree on 8:10-8"
- CWO-JOHN-05b `W4-012.device_notes` row_defect, match `Fable`: " running text, and the PA.csv wording itself was not read here [UNAVAILABLE]. Frontier question for Fable: whether 8:10-8:11 stands apart or joins 8:2-8:9. RP and SBLGNT skeletons agree on 8:10-8:11 [MEASU"
- CWO-JOHN-05b `W4-015.strongest_rejected_alternative` row_defect, match `Fable`: "opens a further address after the narrator's aside [INFERRED]; the seam is grade C and recorded for Fable's end review."
- CWO-JOHN-05b `W4-015.strongest_rejected_alternative` row_defect, match `end review`: "further address after the narrator's aside [INFERRED]; the seam is grade C and recorded for Fable's end review."
- CWO-JOHN-05b `W4-015.device_notes` row_defect, match `Frontier question`: "Frontier question for Fable: whether the going-away parent should be one row; the absolute self-predication at 8:28 s"
- CWO-JOHN-05b `W4-015.device_notes` row_defect, match `Fable`: "Frontier question for Fable: whether the going-away parent should be one row; the absolute self-predication at 8:28 sits inside"
- CWO-JOHN-05d `W4-001.boundary_rationale` row_defect, match `cal_no_onset`: " (rp:John.7.2), is FESTIVAL texture inside the row and not an onset; the book guidance lists 7:2 as cal_no_onset [EXTRACTED]. Close at 7:9: Ταῦτα δὲ εἰπὼν αὐτοῖς, ἔμεινεν ἐν τῇ Γαλιλαίᾳ (rp:John.7.9); SBLGNT read"

Arm b release (the coverage report's writer_brief_check, verbatim): RELEASED: every b-arm hit is row_defect and the b-arm remedy applies to W1, W3, W4, W5, W6, W7 and W9 (W7's order is live). Remedy: keep each open question verbatim, disclosed in reader words (open, disclosed, not decided here), without naming the review pipeline. frontier_flag_considered unchanged except W9-005 (CTL-04).

## Notes on your orders (orchestrator; they restate the orders, never widen them)

- Arm a (book plan as a source label): delete the plan as a label and state the textual reason, with the tier on the text claim. A fact that only the plan holds keeps REPORTED or EXTRACTED without naming the plan, and never becomes MEASURED.
- Arm d (snake_case keys in prose): replace each key token with a plain English description of what it names. Greek already in the row may be referred to, but add no Greek bytes; the tier is unchanged.
- Arm b (review pipeline), RELEASED by the coverage report: keep every open question verbatim, and say in words a reader can follow that it is open, disclosed and not decided here, without naming the review pipeline (no 'Fable', 'end review', 'frontier question', 'pending ruling'). frontier_flag_considered stays as it is (W9-005 apart, under CTL-04). The question itself stays on the end-review list the orchestrator keeps.
- Greek bytes: every Greek run in a changed field stays byte-identical, and none is added or removed. The lander compares the Greek runs of every changed field with the pinned value.
- 7-gram: the arm-b disclosure recurs in 18 rows across seven parts and the arm-d descriptions recur across W2, W5 and W6. Write each replacement for its own row and vary the wording, so no run of seven words recurs in 10 or more rows. ngram7 at --gate 10 (HARD) on the whole book is the judge, and a collision found at apply relaunches the part.
- No confidence, grade, span, unit_type, parent_collection or boundary_evidence_refs change except as licensed below. Any verse your new prose cites must already be in that row's boundary_evidence_refs (refs_mirror stays 0).

## What you may change (the lander refuses any other difference)

A row may differ from its pinned value ONLY in these (row, field) pairs, each under its kind. Every other field of every row stays byte-identical as a JSON value. Rows not listed are not yours to change.

| row | field | kind | orders |
|---|---|---|---|
| W4-001 | boundary_rationale | spans | S2-03/CWO-JOHN-05 arm a, S2-03/CWO-JOHN-05 arm d |
| W4-006 | device_notes | spans | S2-03/CWO-JOHN-05 arm b |
| W4-006 | strongest_rejected_alternative | spans | S2-03/CWO-JOHN-05 arm a, S2-03/CWO-JOHN-05 arm b |
| W4-010 | boundary_rationale | spans | S2-03/CWO-JOHN-05 arm a |
| W4-010 | device_notes | spans | S2-03/CWO-JOHN-05 arm b |
| W4-012 | device_notes | spans | S2-03/CWO-JOHN-05 arm b |
| W4-014 | boundary_rationale | spans | S2-03/CWO-JOHN-05 arm a |
| W4-015 | device_notes | spans | S2-03/CWO-JOHN-05 arm b |
| W4-015 | strongest_rejected_alternative | spans | S2-03/CWO-JOHN-05 arm b |
| W4-016 | boundary_rationale | spans | S2-03/CWO-JOHN-05 arm a |
| W4-019 | boundary_rationale | spans | S2-03/CWO-JOHN-05 arm a |

Kinds: `spans`: rewrite only inside the quoted span(s), each the whole sentence that holds a hit; every byte outside them stays.

### The licensed spans and elements, verbatim (JSON strings; a span is the whole sentence that holds a hit)

- W4-001.boundary_rationale span: "The feast notice at 7:2, Ἦν δὲ ἐγγὺς ἡ ἑορτὴ τῶν Ἰουδαίων ἡ Σκηνοπηγία (rp:John.7.2), is FESTIVAL texture inside the row and not an onset; the book guidance lists 7:2 as cal_no_onset [EXTRACTED]."
- W4-006.device_notes span: "Frontier question for Fable: whether the 7:39 aside should stand as its own narrator_comment row."
- W4-006.strongest_rejected_alternative span: "The book guidance leaves the 7:39 call open; this rival is recorded for Fable's end review."
- W4-010.boundary_rationale span: "The status of 7:53-8:11 is contested, and this seam is drawn from the text, not from the edition apparatus [EXTRACTED: book guidance]."
- W4-010.device_notes span: "Frontier question for Fable: whether 7:53-8:1 should stand apart or join the accusation scene."
- W4-012.device_notes span: "Frontier question for Fable: whether 8:10-8:11 stands apart or joins 8:2-8:9."
- W4-014.boundary_rationale span: "Inside, the Jews ask Ἔλεγον οὖν οἱ Ἰουδαῖοι (rp:John.8.22); their question at 8:25, Ἔλεγον οὖν αὐτῷ, Σὺ τίς εἶ (rp:John.8.25), is row-internal texture as the book guidance directs [EXTRACTED]."
- W4-015.device_notes span: "Frontier question for Fable: whether the going-away parent should be one row; the absolute self-predication at 8:28 sits inside."
- W4-015.strongest_rejected_alternative span: "Rejected narrowly: 8:28 opens a further address after the narrator's aside [INFERRED]; the seam is grade C and recorded for Fable's end review."
- W4-016.boundary_rationale span: "Onset at 8:31: the address shift Ἔλεγεν οὖν ὁ Ἰησοῦς πρὸς τοὺς πεπιστευκότας αὐτῷ Ἰουδαίους (rp:John.8.31), a B seam in the book guidance (address shift) [EXTRACTED]."
- W4-019.boundary_rationale span: "8:58 is row-internal texture as the book guidance directs [EXTRACTED]: πρὶν Ἀβραὰμ γενέσθαι, ἐγώ εἰμι (rp:John.8.58); SBLGNT reads πρὶν Ἀβραὰμ γενέσθαι ἐγὼ εἰμί (sbl:John.8.58)."

If an order cannot be followed as written, or a rewrite would leave a seam without ground, leave that field at its pinned value and report it under `blocked` (with its row and field) and the measured evidence. Do not improvise and do not widen a licence.

## Triage baseline on your rows (MEASURED by the suite on the pinned rows)

```
{"W4-001": {"register:mark_as_agent": 1}, "W4-002": {"register:mark_as_agent": 1}, "W4-003": {"register:mark_as_agent": 1}, "W4-005": {"register:mark_as_agent": 1}, "W4-007": {"register:mark_as_agent": 1}, "W4-010": {"register:mark_as_agent": 1}, "W4-012": {"register:mark_as_agent": 1}, "W4-013": {"register:mark_as_agent": 1}, "W4-015": {"register:mark_as_agent": 1}}
```

After your revision no counter on any of your rows may be higher than here, and no new class may appear.

## Suite duties your new text must keep (the suite is the mechanical judge)

- placeholder: no unfilled template placeholder (%s, %(x)s, {name}, {0}, {}) in any field of any row.
- Never hand-type Greek: every Greek run you add is sliced by script from the witness bytes, NFC as the witness has it.
- WEB quotations are sliced from `SP\John\John_web_clean.txt`, in double curly quotes, attributed.
- register rule: this is a scholar-facing record; no staged file names, inventories, strategy sections, internal rule labels, ruling ids, row pointers or process talk in row prose. A pilcrow or sign informs; it never opens, marks, closes, sets or decides a unit.
- single-witness: keep the literal single-witness disclosure wherever a row already carries it.
- A mark is cited at the verse it FOLLOWS.
- A categorical claim ("no", "only", "every") stands only if the thing is absent from BOTH witnesses.
- 7-gram: add no run of seven words that repeats across rows. Write each row's new sentences for that row.
- Refs: no boundary_evidence_refs element is added or removed; the DEF-A4-ARGUED entries, each ROLE token, face qualifier and seam pair stay (W9's licensed elements keep their citation and token).
- language_zones and cap_sweep are out of scope (no seam moves).

## What the next check measures (GATE-E2's s2_conditions, verbatim)

1. (a) Every FIXUP-2 change lies inside its order's exact spans or named fields.
2. (b) S3 reads in full the 51 S2-01 rows and every row FIXUP-2 changes.
3. (c) The CWO-JOHN-04, -05 and -06 sweeps, re-run on the FIXUP-2 applied rows, find 0 true hits; the cor_ predicate finds 0 hits in any field.
4. (d) Suite hard_status GREEN, role_tokens GREEN, tiling complete, ngram7 GREEN at gate 10 (max 9 rows per 7-gram), Greek bytes unchanged.
5. (e) The apply manifest records a validator run for all nine parts.
6. (f) The TF-4 vector and the TF-5 selftest pass, as recorded.
7. (g) S3 reads in full every row unchanged by FIXUP-1 and FIXUP-2 that lies outside S1's and S2's samples, across the parts. If fewer than 15 such rows exist, it reads all of them and records the shortfall as MEASURED. (Amended from the queue's 'at least 15': S2 REPORTED 25 eligible untouched rows outside S1's sample and read 15 of them, so at most 10 remain.)
8. (h) Digests match the FIXUP-2 manifest.
9. (i) No confidence raised, no span or unit_type changed; frontier routing kept (no question dropped from a row or from the fable_end_review list).
10. (j) Readiness is recorded in ACCEPT form: fit, or fit_with_changes with each change named.

## How you check your work (in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W4\work\`)

1. Copy `SP\John\fixup\draft_rows_fixup1_applied.jsonl` byte-identically to `work\rows_applied.jsonl` and replace your part's changed rows with your revised rows (same order, same line form).
2. RUN `run_validator_suite.py work\rows_applied.jsonl`: summary.hard_status GREEN, dead_members []; on your rows the triage counters meet the baseline rule above.
3. RUN `ngram7.py work\rows_applied.jsonl --gate 10 --full-ids`: GREEN, no offending gram.
4. RUN `check_tiling.py work\rows_applied.jsonl --range John.1.1-John.21.25`: GREEN, 879 of 879.
5. RUN `cwo_sweep_john.py work\rows_applied.jsonl` with stdout captured to `work\cwo.json`: on your rows no row_defect hit listed above remains, no CWO-JOHN-05cor hit remains in any field, and no hit appears that is not listed above.
6. Write your part's rows to `work\slice_W4.jsonl` and RUN `_validate_writer_part_john.py work\slice_W4.jsonl --part W4 --book-index work\rows_applied.jsonl`: GREEN.
7. By a script file, on your rows: each changed (row, field) is in the licence table and holds its kind (you may import `fx2_licence` from its pinned path and call `check(kind, old, new, SPANS.get((row, field)), licence()[(row, field)])` to test this); every field not licensed is equal as a JSON value to the pinned row; each listed row_defect hit is gone; every Greek run in a changed field is unchanged.

## Deliverables

- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W4\fixup2_W4_rows.jsonl`: one JSON object per line, the FULL revised row for every row you changed (and only those), in the pinned rows' order, every untouched field byte-identical as a JSON value.
- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W4\fixup2_W4_changes.json`:

```
{"attempt_id":"john_fixup2_W4_a1","execution_id":"john_fixup2_W4_a1#e1","rows_file_sha256":"<pinned rows digest>","input_rows_sha256":"<the same digest>",
 "changes":[{"row":"<W?-0??>","field":"<field>","order":"<ruling id or CWO id>","before":"<exact removed span, or empty>","after":"<exact new span, or empty>",
             "tier":"MEASURED|INFERRED","evidence":"<script + input + output>"}],
 "blocked":[{"row":"<W?-0??>","field":"<field>","order":"<ruling id>","why":"...","evidence":"..."}],
 "checks":{"suite":"<hard_status, dead_members, your rows' triage counters>","ngram7":"...","tiling":"...","cwo":"...","part_validator":"...","licence":"...","unlicensed_fields_equal":true}}
```

## Budget

Keep to roughly 30 tool calls (W2, W4 and W6 may need up to 40). Report exactly what you ran and what it returned.

## Efficiency contract

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W4

## YOUR FINAL MESSAGE (OW-8 evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"john_fixup2_W4_a1","execution_id":"john_fixup2_W4_a1#e1",
 "sources":["<exact paths you read, with sha256>"],
 "outcome":{"changed":[{"what":"<row.field>","why":"<ruling id>"}]},
 "verification":[{"claim":"...","how":"<tool + argument, or the exact bytes read>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"ran no listing, no glob, no recursive search, read no transcript; read only the exact paths named",
 "rows_sha256":"<sha256 of fixup2_W4_rows.jsonl>","changes_sha256":"<sha256 of fixup2_W4_changes.json>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
