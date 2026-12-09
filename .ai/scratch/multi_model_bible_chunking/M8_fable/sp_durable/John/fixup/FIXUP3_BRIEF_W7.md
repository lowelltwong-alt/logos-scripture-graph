# FIXUP-3 AUTHOR BRIEF, part W7 (execution #e1): John, ruled row repairs (M8_fable, OW-36 queue)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Gospel of John, in Greek with a public-domain English translation) for a study corpus. You revise a few fields of candidate reading-unit rows under ruled orders. Quotations are short, sliced from public witnesses (Robinson-Pierpont Byzantine text, Unlicense; SBLGNT, CC BY 4.0; World English Bible, public domain), and carry their attribution.

`SP` = `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`

## AUTHORITY (OW-36; it also travels in your launch message)

The owner authorized this Opus orchestration and its subagents for six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew. The owner's answer, verbatim: "Your six-book queue (Recommended)". authorization_ref `lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue`; verify in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434 only. You run on claude-opus-5-5 as a recorded grader_fallback (OW-25). You read files under the worktree and write only under your OUT directory; the orchestrator lands and applies your deliverable. You never run git, never write a receipt and never touch the registry.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W7` already exists. Write your deliverables directly to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W7\fixup3_W7_rows.jsonl` and `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W7\fixup3_W7_changes.json`. Do not test for the directory, list it or glob it, and write nothing to any other directory. A shell wildcard is a glob. Private scratch goes in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W7\work\`, created with os.makedirs(exist_ok=True) and never tested first.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No listing, no glob, no recursive search. State in your final message that you ran no listing and no glob.

**FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or `comparison\`; every other book's directory under SP; every other part's fix-up OUT; the writers', the reviewers' and the controlling agent's OUT directories, receipts, final messages and evidence notes; every `*_attempt_receipts.jsonl`; transcripts; any file not named in this brief. Nothing from another book passes as John's (E-65).

**Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` and run `python -B`. Never run any tool not marked RUN below. Never pass `--write`. Never edit any file under the worktree. Put any script that holds a regular expression or a backslash in a file written whole, never through a shell heredoc or `python -c`.

## Your role

You are the FIXUP-3 AUTHOR for part W7. Attempt `john_fixup3_W7_a1`, execution `john_fixup3_W7_a1#e1`. You authored none of the rows, the reviews or the rulings. The controlling agent (execution john_controlling_rulings_r3_a1#e1) ruled on the S3 review; its orders to your part are quoted verbatim below. You carry out exactly those orders and nothing else changes. You do not adjudicate a divided reading, select a textual reading or tradition, settle a contested interpretation, move any seam or raise any confidence. Where an order gives an exact span or phrase, use it exactly. Where it asks you to reword, you author the words, under the order, from the witness bytes. Tier tags: a Greek wording read from a witness is EXTRACTED (TRANSCRIBED is accepted); a reading of structure is INFERRED; MEASURED is only for a count, an offset or a mark's presence.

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
- `SP\John\writer_lanes\_validate_writer_part_john.py`: RUN on a slice of your private copy holding only your part's rows, with `--part W7 --book-index <your private copy>` (it writes nothing).
- `SP\campaign\grader_models.v1.json`: READ where you check your model role (grader_fallback).
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 only (OW-36, the owner's grant).

## The orders to part W7 (quoted from the rulings file, sha256 2fe08a21fb0002e6b34f359f287bf248df8113827e19f6219a74e9b2275c6fe2)

### S3-03

Decision (verbatim): Option (A) is adopted as CWO-JOHN-08, with arms e, f, g and h. It covers tool and plan vocabulary in reader prose: upper-case snake keys, upper-case class words, plan rule ids and the plan's guidance-list name. It covers the four prose fields only, and observed_substrate_signals and boundary_evidence_refs stay exempt exactly as r2 set for arm d. FIXUP-3 replaces each hit with plain English. My dry run counts 21 arm-e hits in 17 rows, 28 arm-f hits, 4 arm-g hits and 2 arm-h hits. The coverage report must re-measure these through the installed tool.

Your order (verbatim): Same remedy.

Exact spans (verbatim): ["every CWO-JOHN-08 hit in W7-001, W7-002, W7-011, W7-012, W7-013, W7-015, W7-016, W7-017, W7-022, W7-023 (four prose fields), as listed by the TF-7 coverage report"]

### S3-09

Decision (verbatim): Adopted as a single-row order with no new predicate. In W7-005 DN, 'names the Judean hearers of the earlier temple disputes in their own scene' is reworded to the verse referent only, for example: 'refers back to what Jesus had told the Judeans'. 'Judeans' remains allowed under strategy §8 rule 7.

Your order (verbatim): FIXUP-3: replace only the quoted words with a verse-referent phrase. Keep the Greek run, the citation and the (INFERRED) tag.

Exact spans (verbatim): ["W7-005 device_notes: 'names the Judean hearers of the earlier temple disputes in their own scene'"]

### CWO-JOHN-08 (corpus-wide order)

Predicate (verbatim): `Case-sensitive arms in the four prose fields. Arm e: \b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b (upper-case snake keys). Arm f: \b[A-Z]{4,}\b, excluding exactly MEASURED, EXTRACTED, TRANSCRIBED, REPORTED, INFERRED, ASSUMED, UNAVAILABLE and SBLGNT (upper-case class words). Arm g: \bC\d{1,2}\b (plan rule ids). Arm h, ignore case: \bno-onset list\b (plan guidance list). What it adds to CWO-JOHN-05: upper-case tool and plan vocabulary, which arm d's lower-case snake predicate cannot see. Nothing in -05 is narrowed. observed_substrate_signals and boundary_evidence_refs are not swept, as with arm d.`

Fields (verbatim): ['boundary_rationale', 'strongest_rejected_alternative', 'device_notes', 'literature_type_guess']

Remedy (verbatim): Replace with plain English ('a transition formula', 'a festival notice', 'a fulfilment formula', 'a speech-closing formula', 'an I-am saying with a predicate'). State a rule's content instead of its id, and the row's own reason instead of a list name. A '[MEASURED: X_PAIRS lists v]' tag becomes the tier of the text claim (EXTRACTED for wording read from the witness, INFERRED for a function). Vary the wording so that ngram7 stays at or below 9 rows per 7-gram.

### CWO hits on your rows (MEASURED by the installed TF-7 sweep on the pinned rows; dispositions classified by hand in the post-FIXUP-2 report and the TF-7 coverage report v2, frozen in the baseline)

Every `row_defect` hit must be gone from your rows after your revision, and no new hit may appear. A `not_defect`, `kept`, `kept_context_moved` or `not_defect_recorded` hit may stay; if a licensed rewrite touches its sentence, do not turn it into a defect.

- CWO-JOHN-02 `W7-016.device_notes` kept, match `None`: "The procession clause ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται (rp:John.15.26) stands in SBLGNT with the same words (MEASURED);"
- CWO-JOHN-08e `W7-011.boundary_rationale` row_defect, match `SPEECH_CLOSING`: "e far side, 14:25 opens with the closing formula Ταῦτα λελάληκα ὑμῖν (rp:John.14.25) (EXTRACTED for SPEECH_CLOSING at 14:25). RP pilcrow at 14:25 (EXTRACTED)."
- CWO-JOHN-08e `W7-012.boundary_rationale` row_defect, match `SPEECH_CLOSING`: "t: Ταῦτα λελάληκα ὑμῖν παρ’ ὑμῖν μένων (rp:John.14.25) looks back over the discourse (EXTRACTED for SPEECH_CLOSING at 14:25), and 14:26 continues it at once with Ὁ δὲ παράκλητος (rp:John.14.26), so 14:25-14:26 cann"
- CWO-JOHN-08e `W7-013.boundary_rationale` row_defect, match `SPEECH_CLOSING`: "oy purpose ἵνα ἡ χαρὰ ἡ ἐμὴ ἐν ὑμῖν μείνῃ (rp:John.15.11) looks back over the figure (EXTRACTED for SPEECH_CLOSING at 15:11; INFERRED for the close). On the far side, 15:12 opens with Αὕτη ἐστὶν ἡ ἐντολὴ ἡ ἐμή (rp:"
- CWO-JOHN-08e `W7-016.boundary_rationale` row_defect, match `SPEECH_CLOSING`: "to the warning of 16:1-16:4. 16:1 looks back with Ταῦτα λελάληκα ὑμῖν (rp:John.16.1) (EXTRACTED for SPEECH_CLOSING at 16:1), and the warning Ἀποσυναγώγους ποιήσουσιν ὑμᾶς (rp:John.16.2) follows (INFERRED). Close: 1"
- CWO-JOHN-08e `W7-016.boundary_rationale` row_defect, match `SPEECH_CLOSING`: "(INFERRED). Close: 16:4 repeats the formula, Ἀλλὰ ταῦτα λελάληκα ὑμῖν (rp:John.16.4) (EXTRACTED for SPEECH_CLOSING at 16:4), so the two formulas frame 16:2-16:4 (INFERRED). On the far side, 16:5 opens with Νῦν δὲ ὑ"
- CWO-JOHN-08e `W7-017.device_notes` row_defect, match `SPEECH_CLOSING`: "16:6 carries the closing formula ταῦτα λελάληκα ὑμῖν (rp:John.16.6) (EXTRACTED for SPEECH_CLOSING at 16:6), but it explains the grief of the hearers and does not close the speech, so it is texture "
- CWO-JOHN-08e `W7-022.boundary_rationale` row_defect, match `SPEECH_CLOSING`: "ὑμῖν (rp:John.16.33) and ends with θαρσεῖτε, ἐγὼ νενίκηκα τὸν κόσμον (rp:John.16.33) (EXTRACTED for SPEECH_CLOSING at 16:33; INFERRED for the close). On the far side, 17:1 has a narrator clause, Ταῦτα ἐλάλησεν ὁ Ἰη"
- CWO-JOHN-08e `W7-023.boundary_rationale` row_defect, match `SPEECH_CLOSING`: "narrator clause Ταῦτα ἐλάλησεν ὁ Ἰησοῦς (rp:John.17.1) looks back over the discourse (EXTRACTED for SPEECH_CLOSING at 17:1), the gesture καὶ ἐπῆρεν τοὺς ὀφθαλμοὺς αὐτοῦ εἰς τὸν οὐρανόν (rp:John.17.1) follows, and t"
- CWO-JOHN-08f `W7-001.boundary_rationale` row_defect, match `FESTIVAL`: " ὥρα (rp:John.13.1) states that the hour has come, so 13:1 heads a new narrative (EXTRACTED for the FESTIVAL device at 13:1; INFERRED for the reading). On the near side, 12:50 ends the public speech with the "
- CWO-JOHN-08f `W7-002.device_notes` row_defect, match `TRANSITION`: "13:7 carries the TRANSITION device in γνώσῃ δὲ μετὰ ταῦτα (rp:John.13.7), but here it is texture inside the answer to Peter, a "
- CWO-JOHN-08f `W7-015.boundary_rationale` row_defect, match `FULFILMENT`: "ῇ ὁ λόγος (rp:John.15.25) introduces the citation Ἐμίσησάν με δωρεάν (rp:John.15.25) (EXTRACTED for FULFILMENT at 15:25; INFERRED for the close). On the far side, 15:26 opens with a temporal clause and a new su"

## Notes on your orders (orchestrator; they restate the orders, never widen them)

- S3-03 / CWO-JOHN-08: replace each hit with plain English ('a transition formula', 'a festival notice', 'a fulfilment formula', 'a speech-closing formula', 'an I-am saying with a predicate'). State a rule's content instead of its id and the row's own reason instead of a list name. A '[MEASURED: X_PAIRS lists v]' tag becomes the tier of the text claim (EXTRACTED for wording read from the witness, INFERRED for a function). Tag only the changed claim and raise no tier.
- S3-09: replace only the quoted words with a verse-referent phrase. Keep the Greek run, the citation and the (INFERRED) tag.
- Span reading (orchestrator, INFERRED; S4 checks it): a CWO-JOHN-07 instance or a CWO-JOHN-08 hit licenses the whole sentence that holds it, as S2-02 did for FIXUP-2, because S3-02 names its spans as sentences and the CWO-JOHN-08 remedy re-tiers the claim the hit sits in. A hand-quoted span of S3-01, S3-04 or S3-09 licenses exactly the quoted words. Overlapping spans in one field are merged. The spans below are printed from the lander's own table.
- Greek bytes: every Greek run in a changed field stays byte-identical and in the same order, and none is added or removed. The lander compares the Greek runs of every changed field, in order, with the pinned value.
- Field digests (TF-8): field_digest(v) is the sha256 of json.dumps(v, ensure_ascii=False) encoded UTF-8, where v is the field's JSON value as parsed from the row. For each changed (row, field), changes.json carries exactly one entry with field_sha256_before (of the pinned value) and field_sha256_after (of your value). The lander recomputes both from the bytes and refuses a mismatch, and it writes its own digest table for every field of every row you deliver, so a byte changed outside the licence is caught. fx3_licence.field_digest computes it.
- 7-gram: the CWO-JOHN-08 replacement phrases ('a transition formula', 'a festival notice') will recur across W2, W4, W6, W7 and W8. Write each replacement sentence for its own row and vary the wording, so no run of seven words recurs in 10 or more rows. ngram7 at --gate 10 (HARD) on the whole book is the judge, and a collision found at apply relaunches the part.
- No confidence, grade, span, unit_type, parent_collection, frontier routing or boundary_evidence_refs change. Any verse your new prose cites must already be in that row's boundary_evidence_refs (refs_mirror stays 0).

## What you may change (the lander refuses any other difference)

A row may differ from its pinned value ONLY in these (row, field) pairs, each under its kind. Every other field of every row stays byte-identical as a JSON value. Rows not listed are not yours to change.

| row | field | kind | orders | spans: orders per span |
|---|---|---|---|---|
| W7-001 | boundary_rationale | spans | S3-03 author_fixup:W7 | S3-03 author_fixup:W7 |
| W7-002 | device_notes | spans | S3-03 author_fixup:W7 | S3-03 author_fixup:W7 |
| W7-005 | device_notes | spans | S3-09 | S3-09 |
| W7-011 | boundary_rationale | spans | S3-03 author_fixup:W7 | S3-03 author_fixup:W7 |
| W7-012 | boundary_rationale | spans | S3-03 author_fixup:W7 | S3-03 author_fixup:W7 |
| W7-013 | boundary_rationale | spans | S3-03 author_fixup:W7 | S3-03 author_fixup:W7 |
| W7-015 | boundary_rationale | spans | S3-03 author_fixup:W7 | S3-03 author_fixup:W7 |
| W7-016 | boundary_rationale | spans | S3-03 author_fixup:W7 | S3-03 author_fixup:W7 / S3-03 author_fixup:W7 |
| W7-017 | device_notes | spans | S3-03 author_fixup:W7 | S3-03 author_fixup:W7 |
| W7-022 | boundary_rationale | spans | S3-03 author_fixup:W7 | S3-03 author_fixup:W7 |
| W7-023 | boundary_rationale | spans | S3-03 author_fixup:W7 | S3-03 author_fixup:W7 |

Kinds: `spans`: rewrite only inside the quoted span(s); every byte outside them stays.

### The licensed spans, verbatim (JSON strings; a CWO span is the whole sentence that holds a hit, a quoted S3-01, S3-04 or S3-09 span is exactly the quoted words)

- W7-001.boundary_rationale span: "Onset: the festival clause Πρὸ δὲ τῆς ἑορτῆς τοῦ Πάσχα (rp:John.13.1) sets a new time frame, and the hour clause ὅτι ἐλήλυθεν αὐτοῦ ἡ ὥρα (rp:John.13.1) states that the hour has come, so 13:1 heads a new narrative (EXTRACTED for the FESTIVAL device at 13:1; INFERRED for the reading)."
- W7-002.device_notes span: "13:7 carries the TRANSITION device in γνώσῃ δὲ μετὰ ταῦτα (rp:John.13.7), but here it is texture inside the answer to Peter, a promise of later understanding, and not a narrator transition, so it stays inside the dialogue (EXTRACTED for the site; INFERRED for the role)."
- W7-005.device_notes span: "names the Judean hearers of the earlier temple disputes in their own scene"
- W7-011.boundary_rationale span: "On the far side, 14:25 opens with the closing formula Ταῦτα λελάληκα ὑμῖν (rp:John.14.25) (EXTRACTED for SPEECH_CLOSING at 14:25)."
- W7-012.boundary_rationale span: "Onset: Ταῦτα λελάληκα ὑμῖν παρ’ ὑμῖν μένων (rp:John.14.25) looks back over the discourse (EXTRACTED for SPEECH_CLOSING at 14:25), and 14:26 continues it at once with Ὁ δὲ παράκλητος (rp:John.14.26), so 14:25-14:26 cannot part (INFERRED)."
- W7-013.boundary_rationale span: "Close: Ταῦτα λελάληκα ὑμῖν (rp:John.15.11) with the joy purpose ἵνα ἡ χαρὰ ἡ ἐμὴ ἐν ὑμῖν μείνῃ (rp:John.15.11) looks back over the figure (EXTRACTED for SPEECH_CLOSING at 15:11; INFERRED for the close)."
- W7-015.boundary_rationale span: "Close: the fulfilment formula Ἀλλ’ ἵνα πληρωθῇ ὁ λόγος (rp:John.15.25) introduces the citation Ἐμίσησάν με δωρεάν (rp:John.15.25) (EXTRACTED for FULFILMENT at 15:25; INFERRED for the close)."
- W7-016.boundary_rationale span: "16:1 looks back with Ταῦτα λελάληκα ὑμῖν (rp:John.16.1) (EXTRACTED for SPEECH_CLOSING at 16:1), and the warning Ἀποσυναγώγους ποιήσουσιν ὑμᾶς (rp:John.16.2) follows (INFERRED)."
- W7-016.boundary_rationale span: "Close: 16:4 repeats the formula, Ἀλλὰ ταῦτα λελάληκα ὑμῖν (rp:John.16.4) (EXTRACTED for SPEECH_CLOSING at 16:4), so the two formulas frame 16:2-16:4 (INFERRED)."
- W7-017.device_notes span: "16:6 carries the closing formula ταῦτα λελάληκα ὑμῖν (rp:John.16.6) (EXTRACTED for SPEECH_CLOSING at 16:6), but it explains the grief of the hearers and does not close the speech, so it is texture here (INFERRED)."
- W7-022.boundary_rationale span: "Close: 16:33 looks back with Ταῦτα λελάληκα ὑμῖν (rp:John.16.33) and ends with θαρσεῖτε, ἐγὼ νενίκηκα τὸν κόσμον (rp:John.16.33) (EXTRACTED for SPEECH_CLOSING at 16:33; INFERRED for the close)."
- W7-023.boundary_rationale span: "Onset: the narrator clause Ταῦτα ἐλάλησεν ὁ Ἰησοῦς (rp:John.17.1) looks back over the discourse (EXTRACTED for SPEECH_CLOSING at 17:1), the gesture καὶ ἐπῆρεν τοὺς ὀφθαλμοὺς αὐτοῦ εἰς τὸν οὐρανόν (rp:John.17.1) follows, and the address καὶ εἶπεν, Πάτερ (rp:John.17.1) opens a prayer (INFERRED)."

If an order cannot be followed as written, or a rewrite would leave a seam without ground, leave that field at its pinned value and report it under `blocked` (with its row and field) and the measured evidence. Do not improvise and do not widen a licence.

## Triage baseline on your rows (MEASURED by the suite on the pinned rows)

```
{}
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

## How you check your work (in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W7\work\`)

1. Copy `SP\John\fixup\draft_rows_fixup2_applied.jsonl` byte-identically to `work\rows_applied.jsonl` and replace your part's changed rows with your revised rows (same order, same line form).
2. RUN `run_validator_suite.py work\rows_applied.jsonl`: summary.hard_status GREEN, dead_members []; on your rows the triage counters meet the baseline rule above.
3. RUN `ngram7.py work\rows_applied.jsonl --gate 10 --full-ids`: GREEN, no offending gram.
4. RUN `check_tiling.py work\rows_applied.jsonl --range John.1.1-John.21.25`: GREEN, 879 of 879.
5. RUN `cwo_sweep_john.py work\rows_applied.jsonl` with stdout captured to `work\cwo.json`: on your rows no row_defect hit listed above remains, no CWO-JOHN-05cor hit remains in any field, and no hit appears that is not listed above.
6. Write your part's rows to `work\slice_W7.jsonl` and RUN `_validate_writer_part_john.py work\slice_W7.jsonl --part W7 --book-index work\rows_applied.jsonl`: GREEN.
7. By a script file, on your rows: each changed (row, field) is in the licence table and holds its kind (you may import `fx3_licence` from its pinned path and call `check(kind, old, new, SPANS.get((row, field)), licence()[(row, field)])` to test this); every field not licensed is equal as a JSON value to the pinned row; each listed row_defect hit is gone; every Greek run in a changed field is unchanged and in the same order; each changes.json entry's field_sha256_before and field_sha256_after equal `fx3_licence.field_digest` of the pinned and your value.

## Deliverables

- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W7\fixup3_W7_rows.jsonl`: one JSON object per line, the FULL revised row for every row you changed (and only those), in the pinned rows' order, every untouched field byte-identical as a JSON value.
- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W7\fixup3_W7_changes.json`:

```
{"attempt_id":"john_fixup3_W7_a1","execution_id":"john_fixup3_W7_a1#e1","rows_file_sha256":"<pinned rows digest>","input_rows_sha256":"<the same digest>",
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
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx3\W7

## YOUR FINAL MESSAGE (OW-8 evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"john_fixup3_W7_a1","execution_id":"john_fixup3_W7_a1#e1",
 "sources":["<exact paths you read, with sha256>"],
 "outcome":{"changed":[{"what":"<row.field>","why":"<ruling id>"}]},
 "verification":[{"claim":"...","how":"<tool + argument, or the exact bytes read>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"ran no listing, no glob, no recursive search, read no transcript; read only the exact paths named",
 "rows_sha256":"<sha256 of fixup3_W7_rows.jsonl>","changes_sha256":"<sha256 of fixup3_W7_changes.json>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
