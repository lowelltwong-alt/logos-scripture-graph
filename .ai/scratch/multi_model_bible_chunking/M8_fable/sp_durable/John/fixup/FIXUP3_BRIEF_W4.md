# FIXUP-3 AUTHOR BRIEF, part W4 (execution #e1): John, ruled row repairs (M8_fable, OW-36 queue)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Gospel of John, in Greek with a public-domain English translation) for a study corpus. You revise a few fields of candidate reading-unit rows under ruled orders. Quotations are short, sliced from public witnesses (Robinson-Pierpont Byzantine text, Unlicense; SBLGNT, CC BY 4.0; World English Bible, public domain), and carry their attribution.

`SP` = `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`

## AUTHORITY (OW-36; it also travels in your launch message)

The owner authorized this Opus orchestration and its subagents for six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew. The owner's answer, verbatim: "Your six-book queue (Recommended)". authorization_ref `lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue`; verify in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434 only. You run on claude-opus-5-5 as a recorded grader_fallback (OW-25). You read files under the worktree and write only under your OUT directory; the orchestrator lands and applies your deliverable. You never run git, never write a receipt and never touch the registry.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W4` already exists. Write your deliverables directly to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W4\fixup3_W4_rows.jsonl` and `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W4\fixup3_W4_changes.json`. Do not test for the directory, list it or glob it, and write nothing to any other directory. A shell wildcard is a glob. Private scratch goes in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W4\work\`, created with os.makedirs(exist_ok=True) and never tested first.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No listing, no glob, no recursive search. State in your final message that you ran no listing and no glob.

**FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or `comparison\`; every other book's directory under SP; every other part's fix-up OUT; the writers', the reviewers' and the controlling agent's OUT directories, receipts, final messages and evidence notes; every `*_attempt_receipts.jsonl`; transcripts; any file not named in this brief. Nothing from another book passes as John's (E-65).

**Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` and run `python -B`. Never run any tool not marked RUN below. Never pass `--write`. Never edit any file under the worktree. Put any script that holds a regular expression or a backslash in a file written whole, never through a shell heredoc or `python -c`.

## Your role

You are the FIXUP-3 AUTHOR for part W4. Attempt `john_fixup3_W4_a1`, execution `john_fixup3_W4_a1#e1`. You authored none of the rows, the reviews or the rulings. The controlling agent (execution john_controlling_rulings_r3_a1#e1) ruled on the S3 review; its orders to your part are quoted verbatim below. You carry out exactly those orders and nothing else changes. You do not adjudicate a divided reading, select a textual reading or tradition, settle a contested interpretation, move any seam or raise any confidence. Where an order gives an exact span or phrase, use it exactly. Where it asks you to reword, you author the words, under the order, from the witness bytes. Tier tags: a Greek wording read from a witness is EXTRACTED (TRANSCRIBED is accepted); a reading of structure is INFERRED; MEASURED is only for a count, an offset or a mark's presence.

## PINNED INPUTS

These are the sha256 digests as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

| input | sha256 |
|---|---|
| `SP\John\fixup\draft_rows_fixup2_applied.jsonl` | `9a4dcd728f3dfdeedd78ec6db45608e89e89a19b0e048ea8ade4f534cdae23a4` |
| `SP\John\review\john_controlling_agent_rulings_r3_e1.v1.json` | `2fe08a21fb0002e6b34f359f287bf248df8113827e19f6219a74e9b2275c6fe2` |
| `SP\John\review\cwo_john_tf7_sweep_report.v2.json` | `a02e1bca97e02e547932a06253b1d8b3541b55169fedf249a0d7d913ae7013d3` |
| `SP\John\fixup\fx3\triage_baseline_fixup2_applied.v1.json` | `57aeb20f5fbb600cf213e13852f3fb41a9252bd241926e8bc3c1609bc81e5ddf` |
| `SP\John\fixup\fx3\fx3_licence.py` | `e5b86fb51e1fb595af6bec1d142775675d75b95612ca8860daf828d93c6d7899` |
| `SP\John\book_strategy_John.md` | `c56b8e60982ba7b2ce90cbdb6e9627ad09a3b0afd7411b88e62a8b8eabef5dbf` |
| `SP\John\tools\TOOLKIT.md` | `0c4a72bf0f0e9c1b76c3910e53c412a4f4a81be4019490c7bbc053e0f0160f49` |
| `SP\John\tools\run_validator_suite.py` | `1d2376fee9e77a21ad1bb4198ec31b612cf9ccc6e07e9dc0fd0e535a8da99c92` |
| `SP\John\tools\ngram7.py` | `25b318f44ca8bf68468f565187b71e5f9bf97ef14308beb602c9b6f90327c1e5` |
| `SP\John\tools\check_tiling.py` | `6c1252d0451ef01eecb6a147c157785eb716292603bc678483347cc51c0aa54a` |
| `SP\John\tools\check_register.py` | `00710ceef45c22cbb0e8d84ce02ffef34fbae70643bbdab868ddac2d57c4dd88` |
| `SP\John\tools\check_universals.py` | `ad1499b17f2b6d92037c0be6f647869831c1a145472dae2bca307175af26bd9e` |
| `SP\John\tools\check_refs_mirror.py` | `be69573ab1044cafaa3c3ae54403b709ca8aac6cf993396710de1ba6d244377c` |
| `SP\John\tools\check_role_tokens.py` | `9a769f9c545e3b421bbe7f8bbebc3d4425df80f10f54cc98cecb63f85df228e6` |
| `SP\John\review\cwo_sweep_john.py` | `9dc65f189010b508a3986e11ccc7015dc21e93d62a83ab50f7642151c823780e` |
| `SP\John\writer_lanes\_validate_writer_part_john.py` | `e8bcea89485e39627b39bb04e9f176d3133aad6db95040ddad1467803c9a4a1f` |
| `SP\John\John_rp.txt` | `8e426d949d31c8a6a3d036ee3e18393aa5b9890d64ab5f73b95ae350a30965b1` |
| `SP\John\John_sbl.txt` | `b6ee7075a4634b09ac06de69ae753f97f8d68c2da37d84f184e5396144c30194` |
| `SP\John\John_web_clean.txt` | `d05ef3d3f5081ab96f1a2f0f107f87ba5d7386776b8e142c7f6b207064043501` |
| `SP\John\pmarks_John.json` | `4ad334ef40c71e4c9b16d4aa1ff8444539d941bc9f0266f52b07755217c098eb` |
| `SP\John\john_device_inventory.json` | `e87fa3e45efe73937d7fd6774a7c27a45ae827b61d2fa2a7ca4e2957c3ecfb4e` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `99ac9a5bb7e01c1a9fbd03a4c0c8cd684e8055fa50a0cd0b56e6d633cc0d2f65` |

How you may use each input:

- `SP\John\fixup\draft_rows_fixup2_applied.jsonl`: READ your part's rows in full; other rows only where you check a fact. You change ONLY what the licence table below allows.
- `SP\John\review\john_controlling_agent_rulings_r3_e1.v1.json`: READ where you check an order's context (your orders are quoted verbatim below).
- `SP\John\review\cwo_john_tf7_sweep_report.v2.json`: READ where you check a CWO-JOHN-07 or -08 hit (the TF-7 coverage report v2; your rows' hits and spans are listed below).
- `SP\John\fixup\fx3\triage_baseline_fixup2_applied.v1.json`: READ `triage_baseline_per_row` and `sweep.hits` for your rows (restated below).
- `SP\John\fixup\fx3\fx3_licence.py`: READ; it is the orchestrator's diff gate. The licence table and spans below are printed from it.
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

## The orders to part W4 (quoted from the rulings file, sha256 2fe08a21fb0002e6b34f359f287bf248df8113827e19f6219a74e9b2275c6fe2)

### S3-01

Decision (verbatim): S3's finding is ratified. Five tags sit on interpretive judgements, not on extracted text, and each is retagged INFERRED. This is a tag-only change in the five exact spans below.

Your order (verbatim): FIXUP-3: in each named span, replace the tier word EXTRACTED with INFERRED and keep the bracket style. Change no other byte.

Exact spans (verbatim): ["W4-001 boundary_rationale: the tag closing 'does not open a unit of its own [EXTRACTED]'", "W4-014 boundary_rationale: the tag closing 'rather than opening a fresh scene [EXTRACTED]'", "W4-016 boundary_rationale: the tag closing 'rests on the change of addressee without a formula [EXTRACTED]'", "W4-019 boundary_rationale: the tag closing 'within the same dispute [EXTRACTED]'"]

### S3-02

Decision (verbatim): Adopted as corpus-wide order CWO-JOHN-07, the SBLGNT splice: an interpretive clause chained onto an RP-versus-SBLGNT disclosure, so that one tier tag covers both. I ran the predicate dry: 15 hits in 11 rows. By hand I class 13 hits as defects, forming 12 defect instances in 10 rows (the two W4-017 hits are one composite sentence over 8:41-42), and 2 hits as not_defect. W7-015 DN is not hit and is not_defect. FIXUP-3 cures the defect instances in W4 under the remedy in CWO-JOHN-07.

Your order (verbatim): FIXUP-3, under the CWO-JOHN-07 remedy. In each span, end the sentence directly after the (sbl:John.c.v) citation and tag that disclosure (MEASURED only where it states a witness difference, per S1-07; otherwise EXTRACTED). Then restate the interpretive clause as its own sentence, restore its subject, and tag it INFERRED. Where a tag reads '[MEASURED: X_PAIRS lists v]', also apply the CWO-JOHN-08 remedy. Move, add or remove no Greek run. Change no citation. Change no byte outside the span.

Exact spans (verbatim): ["W4-001 boundary_rationale: the 7:1 sentence ending '[MEASURED: TRANSITION_PAIRS lists 7:1]'", "W4-001 boundary_rationale: the 6:71 sentence ending ', which ends the bread-discourse aftermath [MEASURED]'", "W4-001 boundary_rationale: the 7:9 sentence ending 'folds the brothers' exchange shut [MEASURED]'", "W4-002: the sentence containing 'takes the brothers'", "W4-003: the sentence containing 'and his answer at 7:21 sustain one exchange'", "W4-005: the SBLGNT splice sentence at 7:31", "W4-007: the sentence containing 'begins the crowd's divided reaction'", "W4-012: the sentence containing 'and the treasury parent begins'", "W4-013: the 8:20 sentence ending '[MEASURED: PLACE_CLOSING_PAIRS lists 8:20]'", "W4-014: the sentence containing ', a new address that opens the going-away parent'", "W4-015: the sentence containing ', introduces the lifted-up saying'", "W4-017: the composite 8:41-42 sentence ending 'keep the exchange running [MEASURED]'"]

### S3-03

Decision (verbatim): Option (A) is adopted as CWO-JOHN-08, with arms e, f, g and h. It covers tool and plan vocabulary in reader prose: upper-case snake keys, upper-case class words, plan rule ids and the plan's guidance-list name. It covers the four prose fields only, and observed_substrate_signals and boundary_evidence_refs stay exempt exactly as r2 set for arm d. FIXUP-3 replaces each hit with plain English. My dry run counts 21 arm-e hits in 17 rows, 28 arm-f hits, 4 arm-g hits and 2 arm-h hits. The coverage report must re-measure these through the installed tool.

Your order (verbatim): Same remedy. A '[MEASURED: X_PAIRS lists v]' tag becomes the tier of the text claim: EXTRACTED for formula wording read from the witness, INFERRED for a structural function, never MEASURED for a function.

Exact spans (verbatim): ["every CWO-JOHN-08 hit in W4-001 and W4-013 (four prose fields), as listed by the TF-7 coverage report"]

### CWO-JOHN-07 (corpus-wide order)

Predicate (verbatim): `In the four prose fields: \(rp:John\.\d+\.\d+\);\s*SBLGNT reads\b[^()]{1,200}?\(sbl:John\.\d+\.\d+\)(?!\s*(?:TAG\s*)?(?:[.;:]|$)), where TAG = [\[\(](?:MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\b[^\]\)]*[\]\)]. In words: an SBLGNT disclosure spliced with ';' onto an RP citation, where the sentence continues past the sbl citation instead of ending (after at most one tier tag) in '.', ';', ':' or the end of the field.`

Fields (verbatim): ['boundary_rationale', 'strongest_rejected_alternative', 'device_notes', 'literature_type_guess']

Remedy (verbatim): End the sentence at the sbl citation and tag the disclosure (MEASURED only for a witness difference, per S1-07). Restate the continuation as its own sentence with its subject, tagged INFERRED for a structural or functional claim. Do not move, add or remove any Greek run or citation. Bytes of witness quotations stay unchanged.

### CWO-JOHN-08 (corpus-wide order)

Predicate (verbatim): `Case-sensitive arms in the four prose fields. Arm e: \b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b (upper-case snake keys). Arm f: \b[A-Z]{4,}\b, excluding exactly MEASURED, EXTRACTED, TRANSCRIBED, REPORTED, INFERRED, ASSUMED, UNAVAILABLE and SBLGNT (upper-case class words). Arm g: \bC\d{1,2}\b (plan rule ids). Arm h, ignore case: \bno-onset list\b (plan guidance list). What it adds to CWO-JOHN-05: upper-case tool and plan vocabulary, which arm d's lower-case snake predicate cannot see. Nothing in -05 is narrowed. observed_substrate_signals and boundary_evidence_refs are not swept, as with arm d.`

Fields (verbatim): ['boundary_rationale', 'strongest_rejected_alternative', 'device_notes', 'literature_type_guess']

Remedy (verbatim): Replace with plain English ('a transition formula', 'a festival notice', 'a fulfilment formula', 'a speech-closing formula', 'an I-am saying with a predicate'). State a rule's content instead of its id, and the row's own reason instead of a list name. A '[MEASURED: X_PAIRS lists v]' tag becomes the tier of the text claim (EXTRACTED for wording read from the witness, INFERRED for a function). Vary the wording so that ngram7 stays at or below 9 rows per 7-gram.

### CWO hits on your rows (MEASURED by the installed TF-7 sweep on the pinned rows; dispositions classified by hand in the post-FIXUP-2 report and the TF-7 coverage report v2, frozen in the baseline)

Every `row_defect` hit must be gone from your rows after your revision, and no new hit may appear. A `not_defect`, `kept`, `kept_context_moved` or `not_defect_recorded` hit may stay; if a licensed rewrite touches its sentence, do not turn it into a defect.

- CWO-JOHN-01 `W4-001.boundary_rationale` not_defect_recorded, match `None`: "RP pilcrow at 7:10 (close seam, opening the following unit) [MEASURED];"
- CWO-JOHN-01 `W4-002.boundary_rationale` not_defect_recorded, match `None`: "RP pilcrow at 7:14 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-01 `W4-003.boundary_rationale` not_defect_recorded, match `None`: "RP pilcrow at 7:25 (close seam, opening the following unit) [MEASURED];"
- CWO-JOHN-01 `W4-005.boundary_rationale` not_defect_recorded, match `None`: "RP pilcrow at 7:37 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-01 `W4-007.boundary_rationale` not_defect_recorded, match `None`: "RP pilcrow at 7:45 (close seam, opening the following unit) [MEASURED];"
- CWO-JOHN-01 `W4-010.boundary_rationale` not_defect_recorded, match `None`: "RP pilcrow at 8:2 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-01 `W4-012.boundary_rationale` not_defect_recorded, match `None`: "RP pilcrow at 8:12 (close seam, opening the following unit) [MEASURED];"
- CWO-JOHN-01 `W4-013.boundary_rationale` not_defect_recorded, match `None`: "RP pilcrow at 8:21 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-01 `W4-015.boundary_rationale` not_defect_recorded, match `None`: "RP pilcrow at 8:31 (close seam, opening the following unit) [MEASURED];"
- CWO-JOHN-02 `W4-001.device_notes` kept, match `None`: "Verses carrying SBLGNT critical signs here: 7:1, 7:3, 7:4, 7:8, 7:9 [MEASURED]."
- CWO-JOHN-02 `W4-003.device_notes` kept, match `None`: "SBLGNT variant sites inside this span: 7:14, 7:15, 7:16, 7:19, 7:20, 7:23, 7:24 [MEASURED]."
- CWO-JOHN-02 `W4-004.device_notes` kept, match `None`: "Verses carrying SBLGNT critical signs here: 7:26 [MEASURED]."
- CWO-JOHN-02 `W4-006.device_notes` kept, match `None`: "SBLGNT variant sites inside this span: 7:39 [MEASURED]."
- CWO-JOHN-02 `W4-007.device_notes` kept, match `None`: "Verses carrying SBLGNT critical signs here: 7:40, 7:41, 7:42, 7:43, 7:44 [MEASURED]."
- CWO-JOHN-02 `W4-009.device_notes` kept, match `None`: "SBLGNT variant sites inside this span: 7:50, 7:51, 7:52 [MEASURED]."
- CWO-JOHN-02 `W4-013.device_notes` kept, match `None`: "Verses carrying SBLGNT critical signs here: 8:12, 8:14, 8:16, 8:19, 8:20 [MEASURED]."
- CWO-JOHN-02 `W4-015.device_notes` kept, match `None`: "SBLGNT variant sites inside this span: 8:28, 8:29 [MEASURED]."
- CWO-JOHN-02 `W4-016.device_notes` kept, match `None`: "Verses carrying SBLGNT critical signs here: 8:33, 8:35, 8:38 [MEASURED]."
- CWO-JOHN-02 `W4-018.device_notes` kept, match `None`: "SBLGNT variant sites inside this span: 8:48, 8:51 [MEASURED]."
- CWO-JOHN-02 `W4-019.device_notes` kept, match `None`: "Verses carrying SBLGNT critical signs here: 8:52, 8:53, 8:54, 8:55, 8:58, 8:59 [MEASURED]."
- CWO-JOHN-04 `W4-001.boundary_rationale` not_defect, match `following unit`: "ὲ ἀνέβησαν οἱ ἀδελφοὶ αὐτοῦ (rp:John.7.10) [EXTRACTED]. RP pilcrow at 7:10 (close seam, opening the following unit) [MEASURED]; edition paragraphing informs this seam and does not decide it."
- CWO-JOHN-04 `W4-002.boundary_rationale` not_defect, match `following unit`: "[MEASURED], supporting evidence rather than the driver. RP pilcrow at 7:14 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-04 `W4-003.boundary_rationale` not_defect, match `following unit`: "this row's onset seam) [MEASURED]: it informs the call. RP pilcrow at 7:25 (close seam, opening the following unit) [MEASURED]; edition paragraphing informs this seam and does not decide it."
- CWO-JOHN-04 `W4-005.boundary_rationale` not_defect, match `following unit`: "ῃ ἡμέρᾳ τῇ μεγάλῃ τῆς ἑορτῆς (rp:John.7.37) [INFERRED]. RP pilcrow at 7:37 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-04 `W4-007.boundary_rationale` not_defect, match `following unit`: "οὺς ἀρχιερεῖς καὶ Φαρισαίους (rp:John.7.45) [INFERRED]. RP pilcrow at 7:45 (close seam, opening the following unit) [MEASURED]; edition paragraphing informs this seam and does not decide it."
- CWO-JOHN-04 `W4-010.boundary_rationale` not_defect, match `following unit`: "use at 7:53, not from the edition apparatus [EXTRACTED]. RP pilcrow at 8:2 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-04 `W4-012.boundary_rationale` not_defect, match `following unit`: "l:John.8.12) and the treasury parent begins [MEASURED]. RP pilcrow at 8:12 (close seam, opening the following unit) [MEASURED]; edition paragraphing informs this seam and does not decide it."
- CWO-JOHN-04 `W4-013.boundary_rationale` not_defect, match `following unit`: "[MEASURED], supporting evidence rather than the driver. RP pilcrow at 8:21 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-04 `W4-015.boundary_rationale` not_defect, match `following unit`: "ίους (rp:John.8.31), and the parent changes [INFERRED]. RP pilcrow at 8:31 (close seam, opening the following unit) [MEASURED]; edition paragraphing informs this seam and does not decide it."
- CWO-JOHN-07 `W4-001.boundary_rationale` row_defect, match `(rp:John.7.1); SBLGNT reads Καὶ ⸂μετὰ ταῦτα περιεπάτει ὁ Ἰησοῦς⸃ ἐν τῇ Γαλιλαίᾳ (sbl:John.7.1)`: "t at 7:1: the narrator's time-and-movement clause Καὶ περιεπάτει ὁ Ἰησοῦς μετὰ ταῦτα ἐν τῇ Γαλιλαίᾳ (rp:John.7.1); SBLGNT reads Καὶ ⸂μετὰ ταῦτα περιεπάτει ὁ Ἰησοῦς⸃ ἐν τῇ Γαλιλαίᾳ (sbl:John.7.1) carries the TRANSITION formula [MEASURED: TRANSITION_PAIRS lists 7:1]. On the far side, 6:71 is the"
- CWO-JOHN-07 `W4-001.boundary_rationale` row_defect, match `(rp:John.6.71); SBLGNT reads ⸀εἷς ἐκ τῶν δώδεκα (sbl:John.6.71)`: "ITION_PAIRS lists 7:1]. On the far side, 6:71 is the narrator's note on Judas, εἷς ὢν ἐκ τῶν δώδεκα (rp:John.6.71); SBLGNT reads ⸀εἷς ἐκ τῶν δώδεκα (sbl:John.6.71), which ends the bread-discourse aftermath [MEASURED]. The feast notice at 7:2, Ἦν δὲ ἐγγὺς ἡ ἑορτὴ "
- CWO-JOHN-07 `W4-001.boundary_rationale` row_defect, match `(rp:John.7.9); SBLGNT reads ταῦτα ⸀δὲ εἰπὼν ⸀αὐτὸς ἔμεινεν ἐν τῇ Γαλιλαίᾳ (sbl:John.7.9)`: "not open a unit of its own [EXTRACTED]. Close at 7:9: Ταῦτα δὲ εἰπὼν αὐτοῖς, ἔμεινεν ἐν τῇ Γαλιλαίᾳ (rp:John.7.9); SBLGNT reads ταῦτα ⸀δὲ εἰπὼν ⸀αὐτὸς ἔμεινεν ἐν τῇ Γαλιλαίᾳ (sbl:John.7.9), a speech-closing participle plus the stay in Galilee, folds the brothers' exchange shut [MEASURED]"
- CWO-JOHN-07 `W4-002.boundary_rationale` row_defect, match `(rp:John.7.10); SBLGNT reads Ὡς δὲ ἀνέβησαν οἱ ἀδελφοὶ αὐτοῦ ⸂εἰς τὴν ἑορτήν (sbl:John.7.10)`: "Onset at 7:10, an independent text signal: the movement clause Ὡς δὲ ἀνέβησαν οἱ ἀδελφοὶ αὐτοῦ (rp:John.7.10); SBLGNT reads Ὡς δὲ ἀνέβησαν οἱ ἀδελφοὶ αὐτοῦ ⸂εἰς τὴν ἑορτήν (sbl:John.7.10) takes the brothers, and then Jesus in secret, up to the feast after 7:9 had kept him in Galilee [ME"
- CWO-JOHN-07 `W4-003.boundary_rationale` row_defect, match `(rp:John.7.20); SBLGNT reads ἀπεκρίθη ὁ ⸀ὄχλος (sbl:John.7.20)`: "η οὖν αὐτοῖς ὁ Ἰησοῦς καὶ εἶπεν (rp:John.7.16), the crowd's interjection Ἀπεκρίθη ὁ ὄχλος καὶ εἶπεν (rp:John.7.20); SBLGNT reads ἀπεκρίθη ὁ ⸀ὄχλος (sbl:John.7.20) and his answer at 7:21 sustain one exchange about his teaching and the Sabbath healing [MEASURED]. "
- CWO-JOHN-07 `W4-005.boundary_rationale` row_defect, match `(rp:John.7.31); SBLGNT reads ⸂ἐκ τοῦ ὄχλου δὲ πολλοὶ⸃ ἐπίστευσαν εἰς αὐτόν (sbl:John.7.31)`: "Onset at 7:31: Πολλοὶ δὲ ἐκ τοῦ ὄχλου ἐπίστευσαν εἰς αὐτόν (rp:John.7.31); SBLGNT reads ⸂ἐκ τοῦ ὄχλου δὲ πολλοὶ⸃ ἐπίστευσαν εἰς αὐτόν (sbl:John.7.31), the narrator's report that many believed [MEASURED]. Behind it, 7:30 closes on the hour clause [IN"
- CWO-JOHN-07 `W4-007.boundary_rationale` row_defect, match `(rp:John.7.40); SBLGNT reads ⸂Ἐκ τοῦ ὄχλου οὖν⸃ (sbl:John.7.40)`: "Onset at 7:40: Πολλοὶ οὖν ἐκ τοῦ ὄχλου (rp:John.7.40); SBLGNT reads ⸂Ἐκ τοῦ ὄχλου οὖν⸃ (sbl:John.7.40) begins the crowd's divided reaction [MEASURED]. Before the seam, 7:39 is the narrator's aside [INFE"
- CWO-JOHN-07 `W4-012.boundary_rationale` row_defect, match `(rp:John.8.12); SBLGNT reads Πάλιν οὖν αὐτοῖς ⸂ἐλάλησεν ὁ Ἰησοῦς⸃ λέγων (sbl:John.8.12)`: "]. Across the seam, 8:12 resumes Jesus' public speech with Πάλιν οὖν αὐτοῖς ὁ Ἰησοῦς ἐλάλησεν λέγων (rp:John.8.12); SBLGNT reads Πάλιν οὖν αὐτοῖς ⸂ἐλάλησεν ὁ Ἰησοῦς⸃ λέγων (sbl:John.8.12) and the treasury parent begins [MEASURED]. RP pilcrow at 8:12 (close seam, opening the following un"
- CWO-JOHN-07 `W4-013.boundary_rationale` not_defect, match `(rp:John.8.12); SBLGNT reads Πάλιν οὖν αὐτοῖς ⸂ἐλάλησεν ὁ Ἰησοῦς⸃ λέγων (sbl:John.8.12)`: "Onset at 8:12: Πάλιν οὖν αὐτοῖς ὁ Ἰησοῦς ἐλάλησεν λέγων (rp:John.8.12); SBLGNT reads Πάλιν οὖν αὐτοῖς ⸂ἐλάλησεν ὁ Ἰησοῦς⸃ λέγων (sbl:John.8.12) [MEASURED], with the self-predication Ἐγώ εἰμι τὸ φῶς τοῦ κόσμου (rp:John.8.12), the EGO_EIMI_PREDI"
- CWO-JOHN-07 `W4-013.boundary_rationale` row_defect, match `(rp:John.8.20); SBLGNT reads ταῦτα τὰ ῥήματα ⸀ἐλάλησεν ἐν τῷ γαζοφυλακίῳ (sbl:John.8.20)`: "RRED]. Close at 8:20: the narrator's place note Ταῦτα τὰ ῥήματα ἐλάλησεν ὁ Ἰησοῦς ἐν τῷ γαζοφυλακίῳ (rp:John.8.20); SBLGNT reads ταῦτα τὰ ῥήματα ⸀ἐλάλησεν ἐν τῷ γαζοφυλακίῳ (sbl:John.8.20) with the hour clause ὅτι οὔπω ἐληλύθει ἡ ὥρα αὐτοῦ (rp:John.8.20) [MEASURED: PLACE_CLOSING_PAIRS li"
- CWO-JOHN-07 `W4-014.boundary_rationale` row_defect, match `(rp:John.8.21); SBLGNT reads Εἶπεν οὖν πάλιν ⸀αὐτοῖς (sbl:John.8.21)`: "Onset at 8:21: Εἶπεν οὖν πάλιν αὐτοῖς ὁ Ἰησοῦς (rp:John.8.21); SBLGNT reads Εἶπεν οὖν πάλιν ⸀αὐτοῖς (sbl:John.8.21), a new address that opens the going-away parent [MEASURED]. On the near side, 8:20 is the narrator'"
- CWO-JOHN-07 `W4-015.boundary_rationale` row_defect, match `(rp:John.8.28); SBLGNT reads εἶπεν ⸀οὖν ὁ Ἰησοῦς (sbl:John.8.28)`: "Onset at 8:28: a narrator clause, Εἶπεν οὖν αὐτοῖς ὁ Ἰησοῦς (rp:John.8.28); SBLGNT reads εἶπεν ⸀οὖν ὁ Ἰησοῦς (sbl:John.8.28), introduces the lifted-up saying Ὅταν ὑψώσητε τὸν υἱὸν τοῦ ἀνθρώπου (rp:John.8.28) [MEASURED]; grad"
- CWO-JOHN-07 `W4-017.boundary_rationale` row_defect, match `(rp:John.8.41); SBLGNT reads ⸀εἶπαν αὐτῷ (sbl:John.8.41)`: "39) [MEASURED]. Behind it, 8:38 closes Jesus' paternity contrast [INFERRED]. Inside, Εἶπον οὖν αὐτῷ (rp:John.8.41); SBLGNT reads ⸀εἶπαν αὐτῷ (sbl:John.8.41) and RP reads Εἶπεν οὖν αὐτοῖς ὁ Ἰησοῦς (rp:John.8.42); SBLGNT reads ⸀εἶπεν αὐτοῖς ὁ Ἰησοῦς (sbl:Joh"
- CWO-JOHN-07 `W4-017.boundary_rationale` row_defect, match `(rp:John.8.42); SBLGNT reads ⸀εἶπεν αὐτοῖς ὁ Ἰησοῦς (sbl:John.8.42)`: "ὐτῷ (rp:John.8.41); SBLGNT reads ⸀εἶπαν αὐτῷ (sbl:John.8.41) and RP reads Εἶπεν οὖν αὐτοῖς ὁ Ἰησοῦς (rp:John.8.42); SBLGNT reads ⸀εἶπεν αὐτοῖς ὁ Ἰησοῦς (sbl:John.8.42) keep the exchange running [MEASURED]. Close at 8:47: ὅτι ἐκ τοῦ θεοῦ οὐκ ἐστέ (rp:John.8.47) [EXTRA"
- CWO-JOHN-08e `W4-001.boundary_rationale` row_defect, match `TRANSITION_PAIRS`: " ταῦτα περιεπάτει ὁ Ἰησοῦς⸃ ἐν τῇ Γαλιλαίᾳ (sbl:John.7.1) carries the TRANSITION formula [MEASURED: TRANSITION_PAIRS lists 7:1]. On the far side, 6:71 is the narrator's note on Judas, εἷς ὢν ἐκ τῶν δώδεκα (rp:John.6."
- CWO-JOHN-08e `W4-013.boundary_rationale` row_defect, match `EGO_EIMI_PREDICATE`: "sbl:John.8.12) [MEASURED], with the self-predication Ἐγώ εἰμι τὸ φῶς τοῦ κόσμου (rp:John.8.12), the EGO_EIMI_PREDICATE device [MEASURED: EGO_EIMI_PREDICATE_PAIRS lists 8:12]. On the other side, 8:11 ends the disclosed "
- CWO-JOHN-08e `W4-013.boundary_rationale` row_defect, match `EGO_EIMI_PREDICATE_PAIRS`: "elf-predication Ἐγώ εἰμι τὸ φῶς τοῦ κόσμου (rp:John.8.12), the EGO_EIMI_PREDICATE device [MEASURED: EGO_EIMI_PREDICATE_PAIRS lists 8:12]. On the other side, 8:11 ends the disclosed pericope [INFERRED]. The Pharisees object, "
- CWO-JOHN-08e `W4-013.boundary_rationale` row_defect, match `PLACE_CLOSING_PAIRS`: "υλακίῳ (sbl:John.8.20) with the hour clause ὅτι οὔπω ἐληλύθει ἡ ὥρα αὐτοῦ (rp:John.8.20) [MEASURED: PLACE_CLOSING_PAIRS lists 8:20]. Next, 8:21 opens with Εἶπεν οὖν πάλιν αὐτοῖς ὁ Ἰησοῦς (rp:John.8.21); SBLGNT reads Εἶπ"
- CWO-JOHN-08e `W4-013.device_notes` row_defect, match `PLACE_CLOSING`: "The place note at 8:20 is the PLACE_CLOSING device and serves as the row's close. Verses carrying SBLGNT critical signs here: 8:12, 8:14, 8:16,"
- CWO-JOHN-08f `W4-001.boundary_rationale` row_defect, match `TRANSITION`: "n.7.1); SBLGNT reads Καὶ ⸂μετὰ ταῦτα περιεπάτει ὁ Ἰησοῦς⸃ ἐν τῇ Γαλιλαίᾳ (sbl:John.7.1) carries the TRANSITION formula [MEASURED: TRANSITION_PAIRS lists 7:1]. On the far side, 6:71 is the narrator's note on Jud"
- CWO-JOHN-08f `W4-001.boundary_rationale` row_defect, match `FESTIVAL`: "MEASURED]. The feast notice at 7:2, Ἦν δὲ ἐγγὺς ἡ ἑορτὴ τῶν Ἰουδαίων ἡ Σκηνοπηγία (rp:John.7.2), is FESTIVAL texture inside the row and not an onset; it is a calendar mention that the feast was near, which da"
- CWO-JOHN-08f `W4-001.device_notes` row_defect, match `TRANSITION`: "The 7:1 onset rests on the narrator's clause, with the TRANSITION device as corroboration; the witness comparison records an RP/SBLGNT word-order difference on that "

## Notes on your orders (orchestrator; they restate the orders, never widen them)

- S3-02 / CWO-JOHN-07: inside the span, end the sentence directly after the (sbl:John.c.v) citation and tag that disclosure (MEASURED only where it states a witness difference, per S1-07; otherwise EXTRACTED). Then restate the interpretive clause as its own sentence, restore its subject, and tag it INFERRED. A '[MEASURED: X_PAIRS lists v]' tag in the span also takes the CWO-JOHN-08 remedy. No Greek run or citation moves, appears or disappears.
- S3-03 / CWO-JOHN-08: replace each hit with plain English ('a transition formula', 'a festival notice', 'a fulfilment formula', 'a speech-closing formula', 'an I-am saying with a predicate'). State a rule's content instead of its id and the row's own reason instead of a list name. A '[MEASURED: X_PAIRS lists v]' tag becomes the tier of the text claim (EXTRACTED for wording read from the witness, INFERRED for a function). Tag only the changed claim and raise no tier.
- S3-01 (kind retag): in each quoted phrase change only the tier word EXTRACTED to INFERRED and keep the bracket style. Every other byte of the field stays.
- Span reading (orchestrator, INFERRED; S4 checks it): a CWO-JOHN-07 instance or a CWO-JOHN-08 hit licenses the whole sentence that holds it, as S2-02 did for FIXUP-2, because S3-02 names its spans as sentences and the CWO-JOHN-08 remedy re-tiers the claim the hit sits in. A hand-quoted span of S3-01, S3-04 or S3-09 licenses exactly the quoted words. Overlapping spans in one field are merged. The spans below are printed from the lander's own table.
- Greek bytes: every Greek run in a changed field stays byte-identical and in the same order, and none is added or removed. The lander compares the Greek runs of every changed field, in order, with the pinned value.
- Field digests (TF-8): field_digest(v) is the sha256 of json.dumps(v, ensure_ascii=False) encoded UTF-8, where v is the field's JSON value as parsed from the row. For each changed (row, field), changes.json carries exactly one entry with field_sha256_before (of the pinned value) and field_sha256_after (of your value). The lander recomputes both from the bytes and refuses a mismatch, and it writes its own digest table for every field of every row you deliver, so a byte changed outside the licence is caught. fx3_licence.field_digest computes it.
- 7-gram: the CWO-JOHN-08 replacement phrases ('a transition formula', 'a festival notice') will recur across W2, W4, W6, W7 and W8. Write each replacement sentence for its own row and vary the wording, so no run of seven words recurs in 10 or more rows. ngram7 at --gate 10 (HARD) on the whole book is the judge, and a collision found at apply relaunches the part.
- No confidence, grade, span, unit_type, parent_collection, frontier routing or boundary_evidence_refs change. Any verse your new prose cites must already be in that row's boundary_evidence_refs (refs_mirror stays 0).

## What you may change (the lander refuses any other difference)

A row may differ from its pinned value ONLY in these (row, field) pairs, each under its kind. Every other field of every row stays byte-identical as a JSON value. Rows not listed are not yours to change.

| row | field | kind | orders | spans: orders per span |
|---|---|---|---|---|
| W4-001 | boundary_rationale | spans | S3-02; S3-03 author_fixup:W4; S3-01 | S3-02, S3-03 author_fixup:W4 / S3-02 / S3-03 author_fixup:W4, S3-01 / S3-02 |
| W4-001 | device_notes | spans | S3-03 author_fixup:W4 | S3-03 author_fixup:W4 |
| W4-002 | boundary_rationale | spans | S3-02 | S3-02 |
| W4-003 | boundary_rationale | spans | S3-02 | S3-02 |
| W4-005 | boundary_rationale | spans | S3-02 | S3-02 |
| W4-007 | boundary_rationale | spans | S3-02 | S3-02 |
| W4-012 | boundary_rationale | spans | S3-02 | S3-02 |
| W4-013 | boundary_rationale | spans | S3-03 author_fixup:W4; S3-02 | S3-03 author_fixup:W4 / S3-02, S3-03 author_fixup:W4 |
| W4-013 | device_notes | spans | S3-03 author_fixup:W4 | S3-03 author_fixup:W4 |
| W4-014 | boundary_rationale | spans | S3-02; S3-01 | S3-02 / S3-01 |
| W4-015 | boundary_rationale | spans | S3-02 | S3-02 |
| W4-016 | boundary_rationale | retag | S3-01 | S3-01 |
| W4-017 | boundary_rationale | spans | S3-02 | S3-02 |
| W4-019 | boundary_rationale | retag | S3-01 | S3-01 |

Kinds: `retag`: only the tier word EXTRACTED inside the quoted phrase becomes INFERRED; every other byte stays; `spans`: rewrite only inside the quoted span(s); every byte outside them stays.

### The licensed spans, verbatim (JSON strings; a CWO span is the whole sentence that holds a hit, a quoted S3-01, S3-04 or S3-09 span is exactly the quoted words)

- W4-001.boundary_rationale span: "Onset at 7:1: the narrator's time-and-movement clause Καὶ περιεπάτει ὁ Ἰησοῦς μετὰ ταῦτα ἐν τῇ Γαλιλαίᾳ (rp:John.7.1); SBLGNT reads Καὶ ⸂μετὰ ταῦτα περιεπάτει ὁ Ἰησοῦς⸃ ἐν τῇ Γαλιλαίᾳ (sbl:John.7.1) carries the TRANSITION formula [MEASURED: TRANSITION_PAIRS lists 7:1]."
- W4-001.boundary_rationale span: "On the far side, 6:71 is the narrator's note on Judas, εἷς ὢν ἐκ τῶν δώδεκα (rp:John.6.71); SBLGNT reads ⸀εἷς ἐκ τῶν δώδεκα (sbl:John.6.71), which ends the bread-discourse aftermath [MEASURED]."
- W4-001.boundary_rationale span: "The feast notice at 7:2, Ἦν δὲ ἐγγὺς ἡ ἑορτὴ τῶν Ἰουδαίων ἡ Σκηνοπηγία (rp:John.7.2), is FESTIVAL texture inside the row and not an onset; it is a calendar mention that the feast was near, which dates the brothers' exchange at 7:3 and does not open a unit of its own [EXTRACTED]."
- W4-001.boundary_rationale span: "Close at 7:9: Ταῦτα δὲ εἰπὼν αὐτοῖς, ἔμεινεν ἐν τῇ Γαλιλαίᾳ (rp:John.7.9); SBLGNT reads ταῦτα ⸀δὲ εἰπὼν ⸀αὐτὸς ἔμεινεν ἐν τῇ Γαλιλαίᾳ (sbl:John.7.9), a speech-closing participle plus the stay in Galilee, folds the brothers' exchange shut [MEASURED]."
- W4-001.device_notes span: "The 7:1 onset rests on the narrator's clause, with the TRANSITION device as corroboration; the witness comparison records an RP/SBLGNT word-order difference on that clause, disclosed above."
- W4-002.boundary_rationale span: "Onset at 7:10, an independent text signal: the movement clause Ὡς δὲ ἀνέβησαν οἱ ἀδελφοὶ αὐτοῦ (rp:John.7.10); SBLGNT reads Ὡς δὲ ἀνέβησαν οἱ ἀδελφοὶ αὐτοῦ ⸂εἰς τὴν ἑορτήν (sbl:John.7.10) takes the brothers, and then Jesus in secret, up to the feast after 7:9 had kept him in Galilee [MEASURED]."
- W4-003.boundary_rationale span: "The Jews' wonder at 7:15, Jesus' reply Ἀπεκρίθη οὖν αὐτοῖς ὁ Ἰησοῦς καὶ εἶπεν (rp:John.7.16), the crowd's interjection Ἀπεκρίθη ὁ ὄχλος καὶ εἶπεν (rp:John.7.20); SBLGNT reads ἀπεκρίθη ὁ ⸀ὄχλος (sbl:John.7.20) and his answer at 7:21 sustain one exchange about his teaching and the Sabbath healing [MEASURED]."
- W4-005.boundary_rationale span: "Onset at 7:31: Πολλοὶ δὲ ἐκ τοῦ ὄχλου ἐπίστευσαν εἰς αὐτόν (rp:John.7.31); SBLGNT reads ⸂ἐκ τοῦ ὄχλου δὲ πολλοὶ⸃ ἐπίστευσαν εἰς αὐτόν (sbl:John.7.31), the narrator's report that many believed [MEASURED]."
- W4-007.boundary_rationale span: "Onset at 7:40: Πολλοὶ οὖν ἐκ τοῦ ὄχλου (rp:John.7.40); SBLGNT reads ⸂Ἐκ τοῦ ὄχλου οὖν⸃ (sbl:John.7.40) begins the crowd's divided reaction [MEASURED]."
- W4-012.boundary_rationale span: "Across the seam, 8:12 resumes Jesus' public speech with Πάλιν οὖν αὐτοῖς ὁ Ἰησοῦς ἐλάλησεν λέγων (rp:John.8.12); SBLGNT reads Πάλιν οὖν αὐτοῖς ⸂ἐλάλησεν ὁ Ἰησοῦς⸃ λέγων (sbl:John.8.12) and the treasury parent begins [MEASURED]."
- W4-013.boundary_rationale span: "Onset at 8:12: Πάλιν οὖν αὐτοῖς ὁ Ἰησοῦς ἐλάλησεν λέγων (rp:John.8.12); SBLGNT reads Πάλιν οὖν αὐτοῖς ⸂ἐλάλησεν ὁ Ἰησοῦς⸃ λέγων (sbl:John.8.12) [MEASURED], with the self-predication Ἐγώ εἰμι τὸ φῶς τοῦ κόσμου (rp:John.8.12), the EGO_EIMI_PREDICATE device [MEASURED: EGO_EIMI_PREDICATE_PAIRS lists 8:12]."
- W4-013.boundary_rationale span: "Close at 8:20: the narrator's place note Ταῦτα τὰ ῥήματα ἐλάλησεν ὁ Ἰησοῦς ἐν τῷ γαζοφυλακίῳ (rp:John.8.20); SBLGNT reads ταῦτα τὰ ῥήματα ⸀ἐλάλησεν ἐν τῷ γαζοφυλακίῳ (sbl:John.8.20) with the hour clause ὅτι οὔπω ἐληλύθει ἡ ὥρα αὐτοῦ (rp:John.8.20) [MEASURED: PLACE_CLOSING_PAIRS lists 8:20]."
- W4-013.device_notes span: "The place note at 8:20 is the PLACE_CLOSING device and serves as the row's close."
- W4-014.boundary_rationale span: "Onset at 8:21: Εἶπεν οὖν πάλιν αὐτοῖς ὁ Ἰησοῦς (rp:John.8.21); SBLGNT reads Εἶπεν οὖν πάλιν ⸀αὐτοῖς (sbl:John.8.21), a new address that opens the going-away parent [MEASURED]."
- W4-014.boundary_rationale span: "rather than opening a fresh scene [EXTRACTED]"
- W4-015.boundary_rationale span: "Onset at 8:28: a narrator clause, Εἶπεν οὖν αὐτοῖς ὁ Ἰησοῦς (rp:John.8.28); SBLGNT reads εἶπεν ⸀οὖν ὁ Ἰησοῦς (sbl:John.8.28), introduces the lifted-up saying Ὅταν ὑψώσητε τὸν υἱὸν τοῦ ἀνθρώπου (rp:John.8.28) [MEASURED]; grade C, since the speaker does not change [INFERRED]."
- W4-016.boundary_rationale S3-01 phrase: "rests on the change of addressee without a formula [EXTRACTED]"
- W4-017.boundary_rationale span: "Inside, Εἶπον οὖν αὐτῷ (rp:John.8.41); SBLGNT reads ⸀εἶπαν αὐτῷ (sbl:John.8.41) and RP reads Εἶπεν οὖν αὐτοῖς ὁ Ἰησοῦς (rp:John.8.42); SBLGNT reads ⸀εἶπεν αὐτοῖς ὁ Ἰησοῦς (sbl:John.8.42) keep the exchange running [MEASURED]."
- W4-019.boundary_rationale S3-01 phrase: "within the same dispute [EXTRACTED]"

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
- Refs: no boundary_evidence_refs element is added or removed; the DEF-A4-ARGUED entries, each ROLE token, face qualifier and seam pair stay.
- language_zones and cap_sweep are out of scope (no seam moves).

## What the next check measures (GATE-E3's s2_conditions, verbatim)

1. Meaning here: the conditions for S4, the next fresh check.
2. Every FIXUP-3 change lies inside an exact span ordered in this ruling, and every byte outside those spans is unchanged, proven by the TF-8 field digests.
3. S4 reads in full every row that FIXUP-3 changed.
4. CWO-JOHN-01 through CWO-JOHN-08 give 0 true hits through the installed tool, and cor_ gives 0. Every remaining hit is classed by hand as not_defect with its reason.
5. HARD members unchanged and passing: suite hard_status GREEN, role_tokens GREEN, tiling 879/879 over 153 rows, ngram7 GREEN at gate 10, Greek bytes and run order unchanged against John_rp.txt and John_sbl.txt.
6. The manifest records validator runs for all nine parts W1-W9.
7. The TF-7 selftest passes on the installed tool.
8. The digests of the applied rows and source rows match the manifest.
9. No confidence is raised, no span or unit_type is changed, and frontier routing is kept.
10. The skeleton witness checks in W6-007, W6-009, W6-013, W6-021 and W7-016 are done against the witness bytes.
11. S4 records readiness in ACCEPT form: fit, or fit_with_changes.

## How you check your work (in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W4\work\`)

1. Copy `SP\John\fixup\draft_rows_fixup2_applied.jsonl` byte-identically to `work\rows_applied.jsonl` and replace your part's changed rows with your revised rows (same order, same line form).
2. RUN `run_validator_suite.py work\rows_applied.jsonl`: summary.hard_status GREEN, dead_members []; on your rows the triage counters meet the baseline rule above.
3. RUN `ngram7.py work\rows_applied.jsonl --gate 10 --full-ids`: GREEN, no offending gram.
4. RUN `check_tiling.py work\rows_applied.jsonl --range John.1.1-John.21.25`: GREEN, 879 of 879.
5. RUN `cwo_sweep_john.py work\rows_applied.jsonl` with stdout captured to `work\cwo.json`: on your rows no row_defect hit listed above remains, no CWO-JOHN-05cor hit remains in any field, and no hit appears that is not listed above.
6. Write your part's rows to `work\slice_W4.jsonl` and RUN `_validate_writer_part_john.py work\slice_W4.jsonl --part W4 --book-index work\rows_applied.jsonl`: GREEN.
7. By a script file, on your rows: each changed (row, field) is in the licence table and holds its kind (you may import `fx3_licence` from its pinned path and call `check(kind, old, new, SPANS.get((row, field)), licence()[(row, field)])` to test this); every field not licensed is equal as a JSON value to the pinned row; each listed row_defect hit is gone; every Greek run in a changed field is unchanged and in the same order; each changes.json entry's field_sha256_before and field_sha256_after equal `fx3_licence.field_digest` of the pinned and your value.

## Deliverables

- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W4\fixup3_W4_rows.jsonl`: one JSON object per line, the FULL revised row for every row you changed (and only those), in the pinned rows' order, every untouched field byte-identical as a JSON value.
- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W4\fixup3_W4_changes.json`:

```
{"attempt_id":"john_fixup3_W4_a1","execution_id":"john_fixup3_W4_a1#e1","rows_file_sha256":"<pinned rows digest>","input_rows_sha256":"<the same digest>",
 "changes":[{"row":"<W?-0??>","field":"<field>","orders":["<ruling id or CWO id>"],"edits":[{"before":"<exact removed span>","after":"<exact new text>"}],
             "field_sha256_before":"<field_digest of the pinned value>","field_sha256_after":"<field_digest of your value>","tiers":["<each tier you wrote>"],"evidence":"<script + input + output>"}],
 "blocked":[{"row":"<W?-0??>","field":"<field>","order":"<ruling id>","why":"...","evidence":"..."}],
 "checks":{"suite":"<hard_status, dead_members, your rows' triage counters>","ngram7":"...","tiling":"...","cwo":"...","part_validator":"...","licence":"...","unlicensed_fields_equal":true}}
```

## Budget

Keep to roughly 30 tool calls (W2, W4 and W6 may need up to 40). Report exactly what you ran and what it returned.

## Efficiency contract

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W4

## YOUR FINAL MESSAGE (OW-8 evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"john_fixup3_W4_a1","execution_id":"john_fixup3_W4_a1#e1",
 "sources":["<exact paths you read, with sha256>"],
 "outcome":{"changed":[{"what":"<row.field>","why":"<ruling id>"}]},
 "verification":[{"claim":"...","how":"<tool + argument, or the exact bytes read>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"ran no listing, no glob, no recursive search, read no transcript; read only the exact paths named",
 "rows_sha256":"<sha256 of fixup3_W4_rows.jsonl>","changes_sha256":"<sha256 of fixup3_W4_changes.json>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
