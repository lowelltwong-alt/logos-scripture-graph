# FIXUP-2 AUTHOR BRIEF, part W2 (execution #e2): John, ruled row repairs (M8_fable, OW-36 queue)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Gospel of John, in Greek with a public-domain English translation) for a study corpus. You revise a few fields of candidate reading-unit rows under ruled orders. Quotations are short, sliced from public witnesses (Robinson-Pierpont Byzantine text, Unlicense; SBLGNT, CC BY 4.0; World English Bible, public domain), and carry their attribution.

`SP` = `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`

## AUTHORITY (OW-36; it also travels in your launch message)

The owner authorized this Opus orchestration and its subagents for six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew. The owner's answer, verbatim: "Your six-book queue (Recommended)". authorization_ref `lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue`; verify in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434 only. You run on claude-opus-5-5 as a recorded grader_fallback (OW-25). You read files under the worktree and write only under your OUT directory; the orchestrator lands and applies your deliverable. You never run git, never write a receipt and never touch the registry.

## PRIOR EXECUTION #e1: the finding this execution must clear

The orchestrator landed `john_fixup2_W2_a1#e1` with problems, so it may not be applied. Its deliverables are pinned in the input table: `SP\John\fixup\landed2\W2_e1\fixup2_W2_rows.jsonl` and `SP\John\fixup\landed2\W2_e1\fixup2_W2_changes.json`. You MAY start from those bytes: copy them into your work directory and change only what the finding below requires, then rerun every check step in this brief on the whole result. Every rule in this brief still binds the whole part: licence, kinds, orders, suite duties and check steps. Your changes file must log every change against the PINNED draft (rows_file_sha256 as below), not against the #e1 bytes, and must keep every entry of #e1's changes file that still describes your rows, including ctl05_tagged_sentences for W2.

Execution #e1 landed LANDED_WITH_PROBLEMS (receipts line 45). The orchestrator's landing check (land_fixup2.py land, suite run on the merged book copy) measured ONE problem: a new universals flag on W2-014 boundary_rationale, claim "each", raised by the #e1 wording inside the licensed arm-d span: "(EXTRACTED: each saying uses the co...". Book triage_flags is 53 against the frozen baseline's 52, and the brief's rule is that no triage counter on your rows may rise. The #e1 final message said W2 triage was within the baseline; the measurement contradicts that, so check the universals flags on every W2 row yourself, by row, against the baseline per-row counters, before you finish.
Everything else in #e1 passed: the licence/diff gate, suite hard GREEN, role_tokens GREEN, ngram7 GREEN, tiling 879/879, the CWO sweep (0 open hits on W2), and the part validator rc 0.
Start from the #e1 deliverables (pinned below as landed2/W2_e1). Change only what is needed to clear the W2-014 flag, inside the same licensed span, keeping its arm-d remedy (plain English, no snake_case key) and its tier tag. Keep the other 14 changed pairs as #e1 delivered them unless a measured check requires otherwise; the deliverables still cover all 15 licensed pairs against the pinned FIXUP-1 rows.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W2_e2` already exists. Write your deliverables directly to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W2_e2\fixup2_W2_rows.jsonl` and `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W2_e2\fixup2_W2_changes.json`. Do not test for the directory, list it or glob it, and write nothing to any other directory. A shell wildcard is a glob. Private scratch goes in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W2_e2\work\`, created with os.makedirs(exist_ok=True) and never tested first.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No listing, no glob, no recursive search. State in your final message that you ran no listing and no glob.

**FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or `comparison\`; every other book's directory under SP; every other part's fix-up OUT; the writers', the reviewers' and the controlling agent's OUT directories, receipts, final messages and evidence notes; every `*_attempt_receipts.jsonl`; transcripts; any file not named in this brief. Nothing from another book passes as John's (E-65).

**Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` and run `python -B`. Never run any tool not marked RUN below. Never pass `--write`. Never edit any file under the worktree. Put any script that holds a regular expression or a backslash in a file written whole, never through a shell heredoc or `python -c`.

## Your role

You are the FIXUP-2 AUTHOR for part W2. Attempt `john_fixup2_W2_a1`, execution `john_fixup2_W2_a1#e2`. You authored none of the rows, the reviews or the rulings. The controlling agent (execution john_controlling_rulings_r2_a1#e1) ruled on the S2 review; its orders to your part are quoted verbatim below. You carry out exactly those orders and nothing else changes. You do not adjudicate a divided reading, select a textual reading or tradition, settle a contested interpretation, move any seam or raise any confidence. Where an order gives an exact span or phrase, use it exactly. Where it asks you to reword, you author the words, under the order, from the witness bytes. Tier tags: a Greek wording read from a witness is EXTRACTED (TRANSCRIBED is accepted); a reading of structure is INFERRED; MEASURED is only for a count, an offset or a mark's presence.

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
| `SP\John\fixup\landed2\W2_e1\fixup2_W2_rows.jsonl` | `357c242084df1da12a5261f5cb2adbcde1d45d5dcdf0c39be1207b1b53c8954e` |
| `SP\John\fixup\landed2\W2_e1\fixup2_W2_changes.json` | `0db7b28e351b9283a4a5c1ec16fe0f7d80616910b985dce3fe66abac488be7df` |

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
- `SP\John\writer_lanes\_validate_writer_part_john.py`: RUN on a slice of your private copy holding only your part's rows, with `--part W2 --book-index <your private copy>` (it writes nothing).
- `SP\campaign\grader_models.v1.json`: READ where you check your model role (grader_fallback).
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 only (OW-36, the owner's grant).

## The orders to part W2 (quoted from the rulings file, sha256 ef4c081f8c4220fcd21c38ca2f0b3356814cd30852389fcacecae04a790ad0ee)

### S2-03

Decision (verbatim): Issued as a separate order, CWO-JOHN-05, with four arms: (a) the book plan and book guidance as a source label, (b) the review pipeline (end review, Fable, frontier question, pending ruling), (c) the generator as an agent, and (d) inventory or strategy keys written as snake_case tokens in prose. 'This row' and 'this unit' are not put in any defect predicate, so S2's W4 example 'at this row's onset seam measured' is classified not_defect. The b arm goes through a check before any fix-up, because the convention may be prescribed (see orders).

Your order (verbatim): Arm d. No confidence, grade, span, unit_type or Greek byte changes.

Exact spans (verbatim): ["W2-001 boundary_rationale: 'te_hemera_te_trite', 'day_sequence'", "W2-003 boundary_rationale: 'eggys_festival'", "W2-004 boundary_rationale: 'semeion_any'", "W2-005 boundary_rationale: 'pascha_any', 'heorte_any'", "W2-006 boundary_rationale: 'amen_amen_lego_soi'", "W2-009 boundary_rationale: 'meta_tauta'", "W2-010 boundary_rationale: 'eimi_ego_inverted'", "W2-012 device_notes: 'hora_any'", "W2-014 boundary_rationale: 'erchetai_hora', 'ego_eimi_absolute'", "W2-018 boundary_rationale: 'heorte_any'", "W2-019 boundary_rationale: 'hora_any', 'deuteron_semeion', 'sign_count'"]

### CTL-05

Decision (verbatim): S2 reported untagged claims that predate FIXUP-1 in W2-004, W2-005, W2-006 and W2-009. They are tagged in FIXUP-2. Every untagged claim sentence in the boundary_rationale and strongest_rejected_alternative of those four rows gets a tier tag, with no word changes. This is a tagging defect under strategy §8 rule 8, not a convention question.

Your order (verbatim): Add a tier tag to each claim sentence that has none, using the tier the claim's own evidence supports. Never MEASURED for a judgement. Tags only. The change record lists each tagged sentence verbatim. No confidence, grade, span, unit_type or Greek byte changes.

Exact spans (verbatim): ["W2-004 boundary_rationale, strongest_rejected_alternative", "W2-005 boundary_rationale, strongest_rejected_alternative", "W2-006 boundary_rationale, strongest_rejected_alternative", "W2-009 boundary_rationale, strongest_rejected_alternative"]

### CWO-JOHN-05 (corpus-wide order)

Predicate (verbatim): `arm a: \bbook (?:plan|guidance)\b|\bthe (?:book |strategy )?plan (?:records|places|keeps|lists|directs)\b | arm b: \bend review\b|\bFable\b|\bfrontier question\b|\bpending ruling\b | arm c: \bgenerator\b (a-c re.IGNORECASE) | arm d: \b[a-z]+(?:_[a-z0-9]+)+\b (case-sensitive), excluding exactly the unit_type values closing_statement, dialogue, disclosed_pericope, discourse, narrative_scene, narrator_comment, prayer, prologue, transition_bridge | cor predicate: \bcor_[a-z0-9_]+\b (case-sensitive)`

Fields (verbatim): arms a-c and the cor predicate: boundary_rationale, strongest_rejected_alternative, device_notes, literature_type_guess, and every element of boundary_evidence_refs and observed_substrate_signals (the CWO-JOHN-03 field set, unchanged); arm d: boundary_rationale, strongest_rejected_alternative, device_notes, literature_type_guess (the four prose fields only) (keys are the purpose of observed_substrate_signals and of refs labels, so arm d does not run there)

Remedy (verbatim): Arm a: delete the plan as a source label and state the textual reason, with the tier attached to the text claim. A fact that came only from the plan keeps REPORTED or EXTRACTED without naming the plan, and never becomes MEASURED. Arm b: only if the orchestrator's writer-brief check releases it. Keep every open question verbatim and its disclosure in words a reader can follow (open, disclosed, not decided here), without naming the review pipeline. frontier_flag_considered stays as it is, except W9-005 under CTL-04. Arm c: drop the tool as agent and keep the tier on the claim. Arm d: replace each key token with a plain English description of the feature it names. Greek already in the row may be referred to, but no new Greek bytes are added and the tier is unchanged. cor predicate: CTL-03. Self-reference ('this row', 'this unit') is outside every arm: it locates the row's own span and a reader can check it. 'sliced/spliced by script' and the adjective 'brief' are outside every arm. No fixed replacement sentence is prescribed: wording varies across rows so that ngram7 stays at or below 9 rows per 7-gram (HARD gate 10).

### CWO hits on your rows (MEASURED by the installed sweep on the pinned rows; dispositions classified by hand in the coverage report)

Every `row_defect` hit must be gone from your rows after your revision, and no new hit may appear. A `not_defect` hit may stay; if a licensed rewrite touches its sentence, do not turn it into a defect.

- CWO-JOHN-05d `W2-001.boundary_rationale` row_defect, match `te_hemera_te_trite`: "resh day and a fresh place, Cana, after the call dialogue that ends at 1:51 (EXTRACTED: formula key te_hemera_te_trite, day_sequence family). Close at 2:11: the sign-count summary rp:John.2.11 Ταύτην ἐποίησεν τὴν ἀρχὴν"
- CWO-JOHN-05d `W2-001.boundary_rationale` row_defect, match `day_sequence`: " place, Cana, after the call dialogue that ends at 1:51 (EXTRACTED: formula key te_hemera_te_trite, day_sequence family). Close at 2:11: the sign-count summary rp:John.2.11 Ταύτην ἐποίησεν τὴν ἀρχὴν τῶν σημείων t"
- CWO-JOHN-05d `W2-003.boundary_rationale` row_defect, match `eggys_festival`: "Onset at 2:13: the festival notice rp:John.2.13 Καὶ ἐγγὺς ἦν τὸ Πάσχα τῶν Ἰουδαίων (EXTRACTED: eggys_festival, festival family; RP pilcrow at 2:13) joined to the ascent rp:John.2.13 καὶ ἀνέβη εἰς Ἱεροσόλυμα gi"
- CWO-JOHN-05d `W2-004.boundary_rationale` row_defect, match `semeion_any`: "change of speaker and turns the visit into a challenge-and-answer exchange about a sign (EXTRACTED: semeion_any at 2:18). Close at 2:22: the post-resurrection remembrance rp:John.2.22 Ὅτε οὖν ἠγέρθη ἐκ νεκρῶν is"
- CWO-JOHN-05d `W2-005.boundary_rationale` row_defect, match `pascha_any`: "(words EXTRACTED; summary mode INFERRED). An RP pilcrow at 2:23 agrees. The festival words at 2:23 (pascha_any, heorte_any) restate the setting rather than open a new festival. Close at 2:25: 3:1 introduces a n"
- CWO-JOHN-05d `W2-005.boundary_rationale` row_defect, match `heorte_any`: "CTED; summary mode INFERRED). An RP pilcrow at 2:23 agrees. The festival words at 2:23 (pascha_any, heorte_any) restate the setting rather than open a new festival. Close at 2:25: 3:1 introduces a new character"
- CWO-JOHN-05d `W2-006.boundary_rationale` row_defect, match `amen_amen_lego_soi`: "). The exchange holds two double amen sayings, at 3:3 and 3:5, both inside the dialogue (EXTRACTED: amen_amen_lego_soi). Close at 3:8: the wind aphorism ends with rp:John.3.8 οὕτως ἐστὶν πᾶς ὁ γεγεννημένος ἐκ τοῦ πνεύμ"
- CWO-JOHN-05d `W2-009.boundary_rationale` row_defect, match `meta_tauta`: "ῦς with the move rp:John.3.22 εἰς τὴν Ἰουδαίαν γῆν gives a new place and a new activity (EXTRACTED: meta_tauta, transition family; RP pilcrow at 3:22). 3:23 sets John baptizing alongside, and 3:24 is a narrator"
- CWO-JOHN-05d `W2-010.boundary_rationale` row_defect, match `eimi_ego_inverted`: " rp:John.3.30 Ἐκεῖνον δεῖ αὐξάνειν, ἐμὲ δὲ ἐλαττοῦσθαι (EXTRACTED). The inverted predicate at 3:28 (eimi_ego_inverted, control family) is texture. Close at 3:30; beyond it the voice shifts person and an RP pilcrow at "
- CWO-JOHN-05d `W2-012.device_notes` row_defect, match `hora_any`: "The hour note at 4:6 (hora_any) is a scene-setting device, not a sign of an hour saying. The WEB footnote at 4:6 is not used. Red-"
- CWO-JOHN-05d `W2-014.boundary_rationale` row_defect, match `erchetai_hora`: "ήτης εἶ σύ leads into the place-of-worship question, with hour sayings at 4:21 and 4:23 (EXTRACTED: erchetai_hora, hour family). Close at 4:26: the self-declaration rp:John.4.26 Ἐγώ εἰμι, ὁ λαλῶν σοι answers her m"
- CWO-JOHN-05d `W2-014.boundary_rationale` row_defect, match `ego_eimi_absolute`: "eclaration rp:John.4.26 Ἐγώ εἰμι, ὁ λαλῶν σοι answers her messianic expectation at 4:25 (EXTRACTED: ego_eimi_absolute; its absolute reading rests on edition punctuation). At 4:27 the disciples arrive, a change of part"
- CWO-JOHN-05d `W2-018.boundary_rationale` row_defect, match `heorte_any`: ", and 4:45 reports the welcome in Galilee, rp:John.4.45 Ὅτε οὖν ἦλθεν εἰς τὴν Γαλιλαίαν (EXTRACTED; heorte_any at 4:45 recalls the festival). Close at 4:45: 4:46 names Cana again with a backward reference to th"
- CWO-JOHN-05d `W2-019.boundary_rationale` row_defect, match `hora_any`: "βασιλικός introduces the royal official (EXTRACTED; RP pilcrow at 4:46). The hour exchange at 4:52 (hora_any) confirms the healing inside the scene. Close at 4:54: the sign-count statement rp:John.4.54 Τοῦτο "
- CWO-JOHN-05d `W2-019.boundary_rationale` row_defect, match `deuteron_semeion`: "tement rp:John.4.54 Τοῦτο πάλιν δεύτερον σημεῖον ἐποίησεν ὁ Ἰησοῦς rounds off the scene (EXTRACTED: deuteron_semeion, sign_count family); 5:1 opens with a TRANSITION formula and a festival."
- CWO-JOHN-05d `W2-019.boundary_rationale` row_defect, match `sign_count`: "4 Τοῦτο πάλιν δεύτερον σημεῖον ἐποίησεν ὁ Ἰησοῦς rounds off the scene (EXTRACTED: deuteron_semeion, sign_count family); 5:1 opens with a TRANSITION formula and a festival."

## Notes on your orders (orchestrator; they restate the orders, never widen them)

- Arm d (snake_case keys in prose): replace each key token with a plain English description of what it names. Greek already in the row may be referred to, but add no Greek bytes; the tier is unchanged.
- CTL-05: in the boundary_rationale and strongest_rejected_alternative of W2-004, W2-005, W2-006 and W2-009, add a tier tag to every claim sentence that has none, with the tier its own evidence supports, never MEASURED for a judgement. Tags only. In changes.json list every sentence you tagged, verbatim as it stands after tagging, under "ctl05_tagged_sentences": [{"row", "field", "sentence"}].
- Greek bytes: every Greek run in a changed field stays byte-identical, and none is added or removed. The lander compares the Greek runs of every changed field with the pinned value.
- 7-gram: the arm-b disclosure recurs in 18 rows across seven parts and the arm-d descriptions recur across W2, W5 and W6. Write each replacement for its own row and vary the wording, so no run of seven words recurs in 10 or more rows. ngram7 at --gate 10 (HARD) on the whole book is the judge, and a collision found at apply relaunches the part.
- No confidence, grade, span, unit_type, parent_collection or boundary_evidence_refs change except as licensed below. Any verse your new prose cites must already be in that row's boundary_evidence_refs (refs_mirror stays 0).

## What you may change (the lander refuses any other difference)

A row may differ from its pinned value ONLY in these (row, field) pairs, each under its kind. Every other field of every row stays byte-identical as a JSON value. Rows not listed are not yours to change.

| row | field | kind | orders |
|---|---|---|---|
| W2-001 | boundary_rationale | spans | S2-03/CWO-JOHN-05 arm d |
| W2-003 | boundary_rationale | spans | S2-03/CWO-JOHN-05 arm d |
| W2-004 | boundary_rationale | spans_tags | S2-03/CWO-JOHN-05 arm d, CTL-05 |
| W2-004 | strongest_rejected_alternative | tags | CTL-05 |
| W2-005 | boundary_rationale | spans_tags | S2-03/CWO-JOHN-05 arm d, CTL-05 |
| W2-005 | strongest_rejected_alternative | tags | CTL-05 |
| W2-006 | boundary_rationale | spans_tags | S2-03/CWO-JOHN-05 arm d, CTL-05 |
| W2-006 | strongest_rejected_alternative | tags | CTL-05 |
| W2-009 | boundary_rationale | spans_tags | S2-03/CWO-JOHN-05 arm d, CTL-05 |
| W2-009 | strongest_rejected_alternative | tags | CTL-05 |
| W2-010 | boundary_rationale | spans | S2-03/CWO-JOHN-05 arm d |
| W2-012 | device_notes | spans | S2-03/CWO-JOHN-05 arm d |
| W2-014 | boundary_rationale | spans | S2-03/CWO-JOHN-05 arm d |
| W2-018 | boundary_rationale | spans | S2-03/CWO-JOHN-05 arm d |
| W2-019 | boundary_rationale | spans | S2-03/CWO-JOHN-05 arm d |

Kinds: `spans`: rewrite only inside the quoted span(s), each the whole sentence that holds a hit; every byte outside them stays; `spans_tags`: as spans, and tier tags may also be added outside the spans (CTL-05); no other prose outside the spans changes; `tags`: tier tags only: add a tag to each untagged claim sentence; prose outside the tags stays.

### The licensed spans and elements, verbatim (JSON strings; a span is the whole sentence that holds a hit)

- W2-001.boundary_rationale span: "Onset at 2:1: the day-sequence clause rp:John.2.1 Καὶ τῇ ἡμέρᾳ τῇ τρίτῃ sets a fresh day and a fresh place, Cana, after the call dialogue that ends at 1:51 (EXTRACTED: formula key te_hemera_te_trite, day_sequence family)."
- W2-003.boundary_rationale span: "Onset at 2:13: the festival notice rp:John.2.13 Καὶ ἐγγὺς ἦν τὸ Πάσχα τῶν Ἰουδαίων (EXTRACTED: eggys_festival, festival family; RP pilcrow at 2:13) joined to the ascent rp:John.2.13 καὶ ἀνέβη εἰς Ἱεροσόλυμα gives a new time and a new place."
- W2-004.boundary_rationale span: "Onset at 2:18: rp:John.2.18 Ἀπεκρίθησαν οὖν οἱ Ἰουδαῖοι brings a change of speaker and turns the visit into a challenge-and-answer exchange about a sign (EXTRACTED: semeion_any at 2:18)."
- W2-005.boundary_rationale span: "The festival words at 2:23 (pascha_any, heorte_any) restate the setting rather than open a new festival."
- W2-006.boundary_rationale span: "The exchange holds two double amen sayings, at 3:3 and 3:5, both inside the dialogue (EXTRACTED: amen_amen_lego_soi)."
- W2-009.boundary_rationale span: "Onset at 3:22: the TRANSITION formula rp:John.3.22 Μετὰ ταῦτα ἦλθεν ὁ Ἰησοῦς with the move rp:John.3.22 εἰς τὴν Ἰουδαίαν γῆν gives a new place and a new activity (EXTRACTED: meta_tauta, transition family; RP pilcrow at 3:22)."
- W2-010.boundary_rationale span: "The inverted predicate at 3:28 (eimi_ego_inverted, control family) is texture."
- W2-012.device_notes span: "The hour note at 4:6 (hora_any) is a scene-setting device, not a sign of an hour saying."
- W2-014.boundary_rationale span: "Onset at 4:16: the command rp:John.4.16 Ὕπαγε, φώνησον τὸν ἄνδρα σοῦ moves the talk to the husband of the woman; the recognition rp:John.4.19 Κύριε, θεωρῶ ὅτι προφήτης εἶ σύ leads into the place-of-worship question, with hour sayings at 4:21 and 4:23 (EXTRACTED: erchetai_hora, hour family)."
- W2-014.boundary_rationale span: "Close at 4:26: the self-declaration rp:John.4.26 Ἐγώ εἰμι, ὁ λαλῶν σοι answers her messianic expectation at 4:25 (EXTRACTED: ego_eimi_absolute; its absolute reading rests on edition punctuation)."
- W2-018.boundary_rationale span: "4:44 is a narrator aside citing a saying about a prophet, and 4:45 reports the welcome in Galilee, rp:John.4.45 Ὅτε οὖν ἦλθεν εἰς τὴν Γαλιλαίαν (EXTRACTED; heorte_any at 4:45 recalls the festival)."
- W2-019.boundary_rationale span: "The hour exchange at 4:52 (hora_any) confirms the healing inside the scene."
- W2-019.boundary_rationale span: "Close at 4:54: the sign-count statement rp:John.4.54 Τοῦτο πάλιν δεύτερον σημεῖον ἐποίησεν ὁ Ἰησοῦς rounds off the scene (EXTRACTED: deuteron_semeion, sign_count family); 5:1 opens with a TRANSITION formula and a festival."

If an order cannot be followed as written, or a rewrite would leave a seam without ground, leave that field at its pinned value and report it under `blocked` (with its row and field) and the measured evidence. Do not improvise and do not widen a licence.

## Triage baseline on your rows (MEASURED by the suite on the pinned rows)

```
{"W2-002": {"register:mark_as_agent": 1}}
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

## How you check your work (in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W2_e2\work\`)

1. Copy `SP\John\fixup\draft_rows_fixup1_applied.jsonl` byte-identically to `work\rows_applied.jsonl` and replace your part's changed rows with your revised rows (same order, same line form).
2. RUN `run_validator_suite.py work\rows_applied.jsonl`: summary.hard_status GREEN, dead_members []; on your rows the triage counters meet the baseline rule above.
3. RUN `ngram7.py work\rows_applied.jsonl --gate 10 --full-ids`: GREEN, no offending gram.
4. RUN `check_tiling.py work\rows_applied.jsonl --range John.1.1-John.21.25`: GREEN, 879 of 879.
5. RUN `cwo_sweep_john.py work\rows_applied.jsonl` with stdout captured to `work\cwo.json`: on your rows no row_defect hit listed above remains, no CWO-JOHN-05cor hit remains in any field, and no hit appears that is not listed above.
6. Write your part's rows to `work\slice_W2.jsonl` and RUN `_validate_writer_part_john.py work\slice_W2.jsonl --part W2 --book-index work\rows_applied.jsonl`: GREEN.
7. By a script file, on your rows: each changed (row, field) is in the licence table and holds its kind (you may import `fx2_licence` from its pinned path and call `check(kind, old, new, SPANS.get((row, field)), licence()[(row, field)])` to test this); every field not licensed is equal as a JSON value to the pinned row; each listed row_defect hit is gone; every Greek run in a changed field is unchanged.

## Deliverables

- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W2_e2\fixup2_W2_rows.jsonl`: one JSON object per line, the FULL revised row for every row you changed (and only those), in the pinned rows' order, every untouched field byte-identical as a JSON value.
- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W2_e2\fixup2_W2_changes.json`:

```
{"attempt_id":"john_fixup2_W2_a1","execution_id":"john_fixup2_W2_a1#e2","rows_file_sha256":"<pinned rows digest>","input_rows_sha256":"<the same digest>",
 "changes":[{"row":"<W?-0??>","field":"<field>","order":"<ruling id or CWO id>","before":"<exact removed span, or empty>","after":"<exact new span, or empty>",
             "tier":"MEASURED|INFERRED","evidence":"<script + input + output>"}],
 "blocked":[{"row":"<W?-0??>","field":"<field>","order":"<ruling id>","why":"...","evidence":"..."}],
 "ctl05_tagged_sentences":[{"row":"<W2-0??>","field":"<field>","sentence":"<the tagged sentence, verbatim after tagging>"}],
 "checks":{"suite":"<hard_status, dead_members, your rows' triage counters>","ngram7":"...","tiling":"...","cwo":"...","part_validator":"...","licence":"...","unlicensed_fields_equal":true}}
```

## Budget

Keep to roughly 30 tool calls (W2, W4 and W6 may need up to 40). Report exactly what you ran and what it returned.

## Efficiency contract

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx2\W2_e2

## YOUR FINAL MESSAGE (OW-8 evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"john_fixup2_W2_a1","execution_id":"john_fixup2_W2_a1#e2",
 "sources":["<exact paths you read, with sha256>"],
 "outcome":{"changed":[{"what":"<row.field>","why":"<ruling id>"}]},
 "verification":[{"claim":"...","how":"<tool + argument, or the exact bytes read>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"ran no listing, no glob, no recursive search, read no transcript; read only the exact paths named",
 "rows_sha256":"<sha256 of fixup2_W2_rows.jsonl>","changes_sha256":"<sha256 of fixup2_W2_changes.json>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
