# FIXUP-1 AUTHOR BRIEF, part W4 (execution #e2): John, ruled row repairs (M8_fable, OW-36 queue)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Gospel of John, in Greek with a public-domain English translation) for a study corpus. You revise a few fields of candidate reading-unit rows under ruled orders. Quotations are short, sliced from public witnesses (Robinson-Pierpont Byzantine text, Unlicense; SBLGNT, CC BY 4.0; World English Bible, public domain), and carry their attribution.

`SP` = `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`

## AUTHORITY (OW-36; it also travels in your launch message)

The owner authorized this Opus orchestration and its subagents for six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew. The owner's answer, verbatim: "Your six-book queue (Recommended)". authorization_ref `lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue`; verify in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434 only. You run on claude-opus-5-5 as a recorded grader_fallback (OW-25). You read files under the worktree and write only under your OUT directory; the orchestrator lands and applies your deliverable. You never run git, never write a receipt and never touch the registry.

## PRIOR EXECUTION #e1: the finding this execution must clear

The orchestrator landed `john_fixup1_W4_a1#e1` with problems, so it may not be applied. Its deliverables are pinned in the input table: `SP\John\fixup\landed1\W4_e1\fixup1_W4_rows.jsonl` and `SP\John\fixup\landed1\W4_e1\fixup1_W4_changes.json`. You MAY start from those bytes: copy them into your work directory and change only what the finding below requires, then rerun every check step in this brief on the whole result. Every rule in this brief still binds the whole part: licence, kinds, orders, suite duties and check steps. Your changes file must log every change against the PINNED draft (rows_file_sha256 as below), not against the #e1 bytes, and must keep every entry of #e1's changes file that still describes your rows, including measured_counts where the part requires them.

**The finding (MEASURED by the orchestrator's lander on the #e1 bytes).** Every other gate passed: suite hard GREEN with dead_members [], ngram7 GREEN, tiling 879/879, part validator rc 0, licence 0 problems, CWO sweep 0 open on W4. One gate failed: the per-row triage counter `universals` on **W4-019** rose from 0 in the pinned baseline to 1. That is a counter above the baseline, which this brief forbids.

**The cause.** In W4-019 `boundary_rationale`, #e1 changed the tag after "words that SBLGNT does not print" from `[MEASURED]` to `[MEASURED: absent from the SBLGNT bytes]`. The phrase "absent from" is in the universals checker's lexicon (check_universals.py, docstring item c: absent(-from), without comparable/other/further/new/parallel, no parallel, unbroken/uninterrupted/continuous, rare(ly)/isolated). The checker flagged it at `[62].boundary_rationale` with claim "absent from". The pinned bytes did not trip it.

**What this execution must do.** Re-word ONLY that one qualifier so the tag still names the measurement (CWO-JOHN-02) but uses no word or phrase from that lexicon and no exclusivity word (only, sole, solely, unique, never, exclusively, no other, nowhere, anywhere else, singleton). An example of the intended shape, which you are not required to copy: `[MEASURED: compared against SBLGNT John.8.59 bytes]`. Change nothing else, unless rerunning the check steps shows a further defect on a W4 row, in which case fix it within the licence and report it. Then show, by the per-row triage counters on your private applied copy, that W4-019 `universals` is 0 and that no W4 row is above the baseline.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W4_e2` already exists. Write your deliverables directly to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W4_e2\fixup1_W4_rows.jsonl` and `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W4_e2\fixup1_W4_changes.json`. Do not test for the directory, list it or glob it, and write nothing to any other directory. A shell wildcard is a glob. Private scratch goes in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W4_e2\work\`, created with os.makedirs(exist_ok=True) and never tested first.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No listing, no glob, no recursive search. State in your final message that you ran no listing and no glob.

**FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or `comparison\`; every other book's directory under SP; every other part's fix-up OUT; the writers', the reviewers' and the controlling agent's OUT directories, receipts, final messages and evidence notes; every `*_attempt_receipts.jsonl`; transcripts; any file not named in this brief. Nothing from another book passes as John's (E-65).

**Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` and run `python -B`. Never run any tool not marked RUN below. Never pass `--write`. Never edit any file under the worktree. Put any script that holds a regular expression or a backslash in a file written whole, never through a shell heredoc or `python -c`.

## Your role

You are the FIXUP-1 AUTHOR for part W4. Attempt `john_fixup1_W4_a1`, execution `john_fixup1_W4_a1#e2`. You authored none of the rows, the reviews or the rulings. The controlling agent (execution john_controlling_rulings_r1_a1#e1) ruled on the S1 review; its orders to your part are quoted verbatim below. You carry out exactly those orders and nothing else changes. You do not adjudicate a divided reading, select a textual reading or tradition, settle a contested interpretation, move any seam or raise any confidence. Where an order gives an exact span or phrase, use it exactly. Where it asks you to reword, you author the words, under the order, from the witness bytes. Tier tags: a Greek wording read from a witness is EXTRACTED (TRANSCRIBED is accepted); a reading of structure is INFERRED; MEASURED is only for a count, an offset or a mark's presence.

## PINNED INPUTS

These are the sha256 digests as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

| input | sha256 |
|---|---|
| `SP\John\writer\draft_rows_combined.jsonl` | `6ac79882d151e4f997cca29f898837bf08d15081c5387e50f7fc370b29e644b0` |
| `SP\John\review\john_controlling_agent_rulings_r1_e1.v1.json` | `bd6f7e27d12bb4d7560831cc39c9bad1a7511b4721b5588381f7a80e69506998` |
| `SP\John\review\cwo_john_baseline_report.v1.json` | `54acfeca5c92f19b441fd7044b6f2da4f411a69451cb1ac338ba67b885a5844f` |
| `SP\John\fixup\fx1\refs_worklist_pinned_draft.v1.json` | `bbf4e0c4d2c9dcc754ea4f427d72358412ad9ce6da17aa42c35c4c9ada9c6957` |
| `SP\John\fixup\fx1\fx1_licence.py` | `0f7c596f2f4e06f66ae563f3028283ac3c925dc6fdd71da27b48aed426e14e0a` |
| `SP\John\book_strategy_John.md` | `c56b8e60982ba7b2ce90cbdb6e9627ad09a3b0afd7411b88e62a8b8eabef5dbf` |
| `SP\John\tools\TOOLKIT.md` | `0c4a72bf0f0e9c1b76c3910e53c412a4f4a81be4019490c7bbc053e0f0160f49` |
| `SP\John\tools\run_validator_suite.py` | `1d2376fee9e77a21ad1bb4198ec31b612cf9ccc6e07e9dc0fd0e535a8da99c92` |
| `SP\John\tools\ngram7.py` | `25b318f44ca8bf68468f565187b71e5f9bf97ef14308beb602c9b6f90327c1e5` |
| `SP\John\tools\check_tiling.py` | `6c1252d0451ef01eecb6a147c157785eb716292603bc678483347cc51c0aa54a` |
| `SP\John\tools\check_register.py` | `a2aa386f3752dafae525bfed2fdb0839cb63fb05a319ccf009b2e20905a64f41` |
| `SP\John\tools\check_universals.py` | `ad1499b17f2b6d92037c0be6f647869831c1a145472dae2bca307175af26bd9e` |
| `SP\John\tools\check_refs_mirror.py` | `be69573ab1044cafaa3c3ae54403b709ca8aac6cf993396710de1ba6d244377c` |
| `SP\John\tools\check_role_tokens.py` | `9a769f9c545e3b421bbe7f8bbebc3d4425df80f10f54cc98cecb63f85df228e6` |
| `SP\John\review\cwo_sweep_john.py` | `649b6c84a7eaaa909f2630e752161d9e58f7c127112c623d1bee72d7544e7b15` |
| `SP\John\writer_lanes\_validate_writer_part_john.py` | `e8bcea89485e39627b39bb04e9f176d3133aad6db95040ddad1467803c9a4a1f` |
| `SP\John\John_rp.txt` | `8e426d949d31c8a6a3d036ee3e18393aa5b9890d64ab5f73b95ae350a30965b1` |
| `SP\John\John_sbl.txt` | `b6ee7075a4634b09ac06de69ae753f97f8d68c2da37d84f184e5396144c30194` |
| `SP\John\John_web_clean.txt` | `d05ef3d3f5081ab96f1a2f0f107f87ba5d7386776b8e142c7f6b207064043501` |
| `SP\John\pmarks_John.json` | `4ad334ef40c71e4c9b16d4aa1ff8444539d941bc9f0266f52b07755217c098eb` |
| `SP\John\john_device_inventory.json` | `e87fa3e45efe73937d7fd6774a7c27a45ae827b61d2fa2a7ca4e2957c3ecfb4e` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `d3d06fe6e9c3a6e0c8431f395879d4ced2cf5502a6a8500683f1be7572cc2478` |
| `SP\John\fixup\landed1\W4_e1\fixup1_W4_rows.jsonl` | `7f73ce2da7d33a996dfc9394a3b45be3d8ba04df6cad0ac65d0aa8b39b16568c` |
| `SP\John\fixup\landed1\W4_e1\fixup1_W4_changes.json` | `bd0cd3ac611bfad4cde5fcaa50bd9a0b2da7fbbd40f719d128093436876d44f9` |

How you may use each input:

- `SP\John\writer\draft_rows_combined.jsonl`: READ your part's rows in full; other rows only where you check a fact. You change ONLY what the licence table below allows.
- `SP\John\review\john_controlling_agent_rulings_r1_e1.v1.json`: READ where you check an order's context (your orders are quoted verbatim below).
- `SP\John\review\cwo_john_baseline_report.v1.json`: READ where you check a CWO hit (your rows' hits are listed below).
- `SP\John\fixup\fx1\refs_worklist_pinned_draft.v1.json`: READ `entries` for your part and `triage_baseline_per_row` for your rows (both are restated below).
- `SP\John\fixup\fx1\fx1_licence.py`: READ; it is the orchestrator's diff gate. The licence table below is printed from it.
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

## The orders to part W4 (quoted from the rulings file, sha256 bd6f7e27d12bb4d7560831cc39c9bad1a7511b4721b5588381f7a80e69506998)

### S1-07

Decision (verbatim): Extended from three rows to the whole of W4. In W4-001..W4-019, fields boundary_rationale, strongest_rejected_alternative and device_notes, every [MEASURED] tag is re-checked: MEASURED stays only where the sentence states a count, an offset, a byte comparison, a mark's presence or absence, or a witness difference; a wording read from the witness is retagged EXTRACTED; a reading of structure (opens, ends, pairs, frames, continues, resumes, addresses) is retagged INFERRED. Tags only; no wording, span, grade or ref changes.

Your order (verbatim): Retag as described; report the before/after count of MEASURED tags per row.

Exact spans (verbatim): ["W4-001..W4-019 boundary_rationale, strongest_rejected_alternative, device_notes: tier tags only"]

### S1-15

Decision (verbatim): W4-017: in the sentence 'SBLGNT reads ⸀εἶπαν αὐτῷ (sbl:John.8.41) and Εἶπεν οὖν αὐτοῖς ὁ Ἰησοῦς (rp:John.8.42)', name RP before the rp: run. Bytes unchanged.

Your order (verbatim): Insert the RP attribution before the rp:John.8.42 run; no other change in that sentence.

Exact spans (verbatim): ["W4-017 boundary_rationale, the sentence quoted"]

### CWO-JOHN-01 (corpus-wide order)

Predicate (verbatim): `per sentence (split on [.;] with John.C.V and abbreviation dots protected as check_universals PROTECT does): re.search(r"\b(?:pilcrows?|paragraph marks?|signs?|chapter divisions?|verse divisions?)\b(?:(?![.;]).){0,60}?\b(?:opens?|opening|marks?|sets?|begins?|closes?|decides?|decided|drives?|divides?|tipped|tips|settles?)\b", s, re.I) and not re.search(r"\binform(?:s|ed|ing)?\b|\bdecides nothing\b|\bdoes not decide\b|\bnever decides\b|\bnot deciding\b|\bnot weighed\b|\brather than the driver\b", s, re.I)`

Fields (verbatim): boundary_rationale, strongest_rejected_alternative, device_notes; all 153 rows of the applied combined draft

Remedy (verbatim): each hit dispositioned by content: row_defect -> a fix-up order on that exact sentence (text signal as agent, pilcrow informs only); not a boundary claim or a noun use ('close side', 'mark inventory', 'close seam, opening the following unit' as a position) -> recorded, and added to TF-1 as a negative vector. Pre-ruled here: row_defect W8 (S1-01 rows), W3-006, W2-014, W2-017, W5-009; not a defect W1-004, W2-002, W3-001 ('opens the description of the pool', row-internal), W3 grade sentences ('with a pilcrow at the close side'), W4 '(close seam, opening the following unit)' parentheticals.

### CWO-JOHN-02 (corpus-wide order)

Predicate (verbatim): `per sentence as CWO-JOHN-01: re.search(r"MEASURED", s) and not re.search(r"pilcrow|\bsign\b|SBLGNT reads|offset|\d+ (?:verses|times|of)\b|census|byte|differ|absent|count", s, re.I)`

Fields (verbatim): boundary_rationale, strongest_rejected_alternative, device_notes; all 153 rows

Remedy (verbatim): each hit read: a MEASURED tag on a wording read from the witness -> EXTRACTED; on a reading of structure -> INFERRED; on a checkable count, offset or position -> kept. W4 hits are remedied under S1-07; hits in other parts go to that part's author as a tags-only order.

### CWO hits on your rows (MEASURED by the installed sweep on the pinned draft; dispositions from the coverage report)

Every `row_defect` hit must be gone from your rows after your revision. A `not_defect_recorded` or `kept` hit may stay; if a licensed rewrite touches its sentence, do not turn it into a defect.

- CWO-JOHN-01 `W4-001.boundary_rationale` not_defect_recorded: "RP pilcrow at 7:10 (close seam, opening the following unit) [MEASURED];"
- CWO-JOHN-01 `W4-002.boundary_rationale` not_defect_recorded: "RP pilcrow at 7:14 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-01 `W4-003.boundary_rationale` not_defect_recorded: "RP pilcrow at 7:25 (close seam, opening the following unit) [MEASURED];"
- CWO-JOHN-01 `W4-005.boundary_rationale` not_defect_recorded: "RP pilcrow at 7:37 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-01 `W4-007.boundary_rationale` not_defect_recorded: "RP pilcrow at 7:45 (close seam, opening the following unit) [MEASURED];"
- CWO-JOHN-01 `W4-010.boundary_rationale` not_defect_recorded: "RP pilcrow at 8:2 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-01 `W4-012.boundary_rationale` not_defect_recorded: "RP pilcrow at 8:12 (close seam, opening the following unit) [MEASURED];"
- CWO-JOHN-01 `W4-013.boundary_rationale` not_defect_recorded: "RP pilcrow at 8:21 (close seam, opening the following unit) [MEASURED], weighed as corroboration beside the text signal."
- CWO-JOHN-01 `W4-015.boundary_rationale` not_defect_recorded: "RP pilcrow at 8:31 (close seam, opening the following unit) [MEASURED];"
- CWO-JOHN-02 `W4-001.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Beyond it, 7:10 moves the brothers up to the feast with Ὡς δὲ ἀνέβησαν οἱ ἀδελφοὶ αὐτοῦ (rp:John.7.10) [MEASURED]."
- CWO-JOHN-02 `W4-001.device_notes` kept: "Verses carrying SBLGNT critical signs here: 7:1, 7:3, 7:4, 7:8, 7:9 [MEASURED]."
- CWO-JOHN-02 `W4-002.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Behind the seam, 7:9 is the stay in Galilee [MEASURED]."
- CWO-JOHN-02 `W4-002.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Inside, 7:11 has the search at the feast, Οἱ οὖν Ἰουδαῖοι ἐζήτουν αὐτὸν ἐν τῇ ἑορτῇ (rp:John.7.11), and the crowd's murmuring follows [MEASURED]."
- CWO-JOHN-02 `W4-002.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Close at 7:13: the murmuring is silenced διὰ τὸν φόβον τῶν Ἰουδαίων (rp:John.7.13) [MEASURED]."
- CWO-JOHN-02 `W4-002.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Past it, 7:14 begins the mid-feast parent with the mid-feast time clause Ἤδη δὲ τῆς ἑορτῆς μεσούσης (rp:John.7.14) [MEASURED]."
- CWO-JOHN-02 `W4-003.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Onset at 7:14: the time clause Ἤδη δὲ τῆς ἑορτῆς μεσούσης (rp:John.7.14) with Jesus going up to teach in the temple opens the mid-feast parent [MEASURED]."
- CWO-JOHN-02 `W4-003.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "On the other side, 7:13 ends the pre-feast parent on fear [MEASURED]."
- CWO-JOHN-02 `W4-003.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "After it, 7:25 changes speaker with Ἔλεγον οὖν τινες ἐκ τῶν Ἱεροσολυμιτῶν (rp:John.7.25) [MEASURED]."
- CWO-JOHN-02 `W4-003.device_notes` kept: "SBLGNT variant sites inside this span: 7:14, 7:15, 7:16, 7:19, 7:20, 7:23, 7:24 [MEASURED]."
- CWO-JOHN-02 `W4-004.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Onset at 7:25: a speaker change to some of the people of Jerusalem, Ἔλεγον οὖν τινες ἐκ τῶν Ἱεροσολυμιτῶν (rp:John.7.25) [MEASURED]."
- CWO-JOHN-02 `W4-004.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Jesus then cries out in the temple, Ἔκραξεν οὖν ἐν τῷ ἱερῷ διδάσκων ὁ Ἰησοῦς καὶ λέγων (rp:John.7.28) [MEASURED]."
- CWO-JOHN-02 `W4-004.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Close at 7:30: the seizure attempt Ἐζήτουν οὖν αὐτὸν πιάσαι (rp:John.7.30) and the hour clause ὅτι οὔπω ἐληλύθει ἡ ὥρα αὐτοῦ (rp:John.7.30) [MEASURED]."
- CWO-JOHN-02 `W4-004.device_notes` kept: "Verses carrying SBLGNT critical signs here: 7:26 [MEASURED]."
- CWO-JOHN-02 `W4-005.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Behind it, 7:30 closes on the hour clause [MEASURED]."
- CWO-JOHN-02 `W4-005.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Close at 7:36: the Jews' puzzled echo of his saying, begun at 7:35 with Εἶπον οὖν οἱ Ἰουδαῖοι πρὸς ἑαυτούς (rp:John.7.35), ends the mid-feast parent [MEASURED]."
- CWO-JOHN-02 `W4-005.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Across the seam, 7:37 opens the last-day parent with Ἐν δὲ τῇ ἐσχάτῃ ἡμέρᾳ τῇ μεγάλῃ τῆς ἑορτῆς (rp:John.7.37) [MEASURED]."
- CWO-JOHN-02 `W4-006.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Onset at 7:37: Ἐν δὲ τῇ ἐσχάτῃ ἡμέρᾳ τῇ μεγάλῃ τῆς ἑορτῆς (rp:John.7.37) opens the last-day parent [MEASURED]."
- CWO-JOHN-02 `W4-006.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "On the near side of the seam, 7:36 ends the puzzled echo [MEASURED]."
- CWO-JOHN-02 `W4-006.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Jesus' cry continues with Ὁ πιστεύων εἰς ἐμέ (rp:John.7.38) [MEASURED]."
- CWO-JOHN-02 `W4-006.device_notes` kept: "SBLGNT variant sites inside this span: 7:39 [MEASURED]."
- CWO-JOHN-02 `W4-007.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Before the seam, 7:39 is the narrator's aside [MEASURED]."
- CWO-JOHN-02 `W4-007.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Close at 7:44: ἀλλ’ οὐδεὶς ἐπέβαλεν ἐπ’ αὐτὸν τὰς χεῖρας (rp:John.7.44), the seizure that does not happen [MEASURED]."
- CWO-JOHN-02 `W4-007.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Past the seam, 7:45 moves place and cast with Ἦλθον οὖν οἱ ὑπηρέται πρὸς τοὺς ἀρχιερεῖς καὶ Φαρισαίους (rp:John.7.45) [MEASURED]."
- CWO-JOHN-02 `W4-007.device_notes` kept: "Verses carrying SBLGNT critical signs here: 7:40, 7:41, 7:42, 7:43, 7:44 [MEASURED]."
- CWO-JOHN-02 `W4-008.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Onset at 7:45: a change of place and cast, Ἦλθον οὖν οἱ ὑπηρέται πρὸς τοὺς ἀρχιερεῖς καὶ Φαρισαίους (rp:John.7.45) [MEASURED]."
- CWO-JOHN-02 `W4-008.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Behind it, 7:44 closes the failed seizure [MEASURED]."
- CWO-JOHN-02 `W4-008.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "The officers answer at 7:46 and the Pharisees retort, Ἀπεκρίθησαν οὖν αὐτοῖς οἱ Φαρισαῖοι (rp:John.7.47) [MEASURED]."
- CWO-JOHN-02 `W4-008.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Close at 7:49 with the Pharisees' verdict on the crowd [MEASURED]."
- CWO-JOHN-02 `W4-008.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Ahead, 7:50 introduces Nicodemus as speaker, Λέγει Νικόδημος πρὸς αὐτούς (rp:John.7.50) [MEASURED]."
- CWO-JOHN-02 `W4-009.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Before it, 7:49 ends the Pharisees' verdict [MEASURED]."
- CWO-JOHN-02 `W4-009.device_notes` kept: "SBLGNT variant sites inside this span: 7:50, 7:51, 7:52 [MEASURED]."
- CWO-JOHN-02 `W4-010.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Onset at 7:53: the departure clause Καὶ ἐπορεύθη ἕκαστος εἰς τὸν οἶκον αὐτοῦ (rp:John.7.53) sends the council home, a text-driven seam [MEASURED]."
- CWO-JOHN-02 `W4-010.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Across it, 7:52 ends the rejoinder to Nicodemus [MEASURED]."
- CWO-JOHN-02 `W4-010.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "8:1 pairs it: Ἰησοῦς δὲ ἐπορεύθη εἰς τὸ ὄρος τῶν Ἐλαιῶν (rp:John.8.1) [MEASURED]."
- CWO-JOHN-02 `W4-010.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "on the next side, 8:2 opens with the dawn time clause Ὄρθρου δὲ πάλιν παρεγένετο εἰς τὸ ἱερόν (rp:John.8.2) [MEASURED]."
- CWO-JOHN-02 `W4-010.device_notes` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "the bracket pair is disclosure and does not drive the seam [MEASURED in the SBLGNT text]."
- CWO-JOHN-02 `W4-010.device_notes` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "RP and SBLGNT skeletons agree on 7:53-8:1 [MEASURED]."
- CWO-JOHN-02 `W4-011.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Onset at 8:2, the dawn time clause and temple setting Ὄρθρου δὲ πάλιν παρεγένετο εἰς τὸ ἱερόν (rp:John.8.2) [MEASURED]."
- CWO-JOHN-02 `W4-011.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Behind it, 8:1 is Jesus' withdrawal to the Mount of Olives [MEASURED]."
- CWO-JOHN-02 `W4-011.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "he writes again, Καὶ πάλιν κάτω κύψας ἔγραφεν εἰς τὴν γῆν (rp:John.8.8) [MEASURED]."
- CWO-JOHN-02 `W4-011.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Close at 8:9: the accusers leave ἐξήρχοντο εἷς καθ’ εἷς (rp:John.8.9), and καὶ κατελείφθη μόνος ὁ Ἰησοῦς, καὶ ἡ γυνὴ ἐν μέσῳ οὖσα (rp:John.8.9) [MEASURED]."
- CWO-JOHN-02 `W4-011.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Afterwards, 8:10 opens with Ἀνακύψας δὲ ὁ Ἰησοῦς (rp:John.8.10) [MEASURED]."
- CWO-JOHN-02 `W4-011.device_notes` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "the bracket pair informs disclosure, not the seam [MEASURED]."
- CWO-JOHN-02 `W4-011.device_notes` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "RP and SBLGNT skeletons agree on 8:2-8:9 [MEASURED]."
- CWO-JOHN-02 `W4-012.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Onset at 8:10: Ἀνακύψας δὲ ὁ Ἰησοῦς (rp:John.8.10), Jesus straightens up and addresses the woman after the departures of 8:9 [MEASURED]."
- CWO-JOHN-02 `W4-012.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Close at 8:11 with the dismissal πορεύου καὶ μηκέτι ἁμάρτανε (rp:John.8.11) [MEASURED]."
- CWO-JOHN-02 `W4-012.device_notes` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "the bracket closing is disclosure and the seam rests on the text [MEASURED]."
- CWO-JOHN-02 `W4-012.device_notes` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "RP and SBLGNT skeletons agree on 8:10-8:11 [MEASURED]."
- CWO-JOHN-02 `W4-013.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "On the other side, 8:11 ends the disclosed pericope [MEASURED]."
- CWO-JOHN-02 `W4-013.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "The Pharisees object, Εἶπον οὖν αὐτῷ οἱ Φαρισαῖοι (rp:John.8.13), and the exchange runs through Ἔλεγον οὖν αὐτῷ, Ποῦ ἐστιν ὁ πατήρ σου (rp:John.8.19) [MEASURED]."
- CWO-JOHN-02 `W4-013.device_notes` kept: "Verses carrying SBLGNT critical signs here: 8:12, 8:14, 8:16, 8:19, 8:20 [MEASURED]."
- CWO-JOHN-02 `W4-014.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "On the near side, 8:20 is the narrator's place and hour close [MEASURED]."
- CWO-JOHN-02 `W4-014.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Close at 8:27 with the narrator's aside Οὐκ ἔγνωσαν ὅτι τὸν πατέρα αὐτοῖς ἔλεγεν (rp:John.8.27) [MEASURED]."
- CWO-JOHN-02 `W4-015.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Behind the seam, 8:27 is the narrator's aside [MEASURED]."
- CWO-JOHN-02 `W4-015.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Close at 8:30: Ταῦτα αὐτοῦ λαλοῦντος πολλοὶ ἐπίστευσαν εἰς αὐτόν (rp:John.8.30), the narrator's report of belief [MEASURED]."
- CWO-JOHN-02 `W4-015.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Ahead, 8:31 turns to the Jews who had believed, Ἔλεγεν οὖν ὁ Ἰησοῦς πρὸς τοὺς πεπιστευκότας αὐτῷ Ἰουδαίους (rp:John.8.31), and the parent changes [MEASURED]."
- CWO-JOHN-02 `W4-015.device_notes` kept: "SBLGNT variant sites inside this span: 8:28, 8:29 [MEASURED]."
- CWO-JOHN-02 `W4-016.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Across it, 8:30 is the narrator's belief report [MEASURED]."
- CWO-JOHN-02 `W4-016.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Jesus' answer Ἀπεκρίθη αὐτοῖς ὁ Ἰησοῦς (rp:John.8.34) [MEASURED]."
- CWO-JOHN-02 `W4-016.device_notes` kept: "Verses carrying SBLGNT critical signs here: 8:33, 8:35, 8:38 [MEASURED]."
- CWO-JOHN-02 `W4-017.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Close at 8:47: ὅτι ἐκ τοῦ θεοῦ οὐκ ἐστέ (rp:John.8.47) [MEASURED]."
- CWO-JOHN-02 `W4-018.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "On the near side, 8:47 closes Jesus' verdict [MEASURED]."
- CWO-JOHN-02 `W4-018.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Jesus answers Ἀπεκρίθη Ἰησοῦς, Ἐγὼ δαιμόνιον οὐκ ἔχω (rp:John.8.49) [MEASURED]."
- CWO-JOHN-02 `W4-018.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Close at 8:51 on the promise θάνατον οὐ μὴ θεωρήσῃ εἰς τὸν αἰῶνα (rp:John.8.51) [MEASURED]."
- CWO-JOHN-02 `W4-018.device_notes` kept: "SBLGNT variant sites inside this span: 8:48, 8:51 [MEASURED]."
- CWO-JOHN-02 `W4-019.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Across the seam, 8:51 ends Jesus' promise [MEASURED]."
- CWO-JOHN-02 `W4-019.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Inside, Abraham's day is named at 8:56, Ἀβραὰμ ὁ πατὴρ ὑμῶν ἠγαλλιάσατο ἵνα (rp:John.8.56), and the Jews object Πεντήκοντα ἔτη οὔπω ἔχεις, καὶ Ἀβραὰμ ἑώρακας (rp:John.8.57) [MEASURED]."
- CWO-JOHN-02 `W4-019.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "RP continues διελθὼν διὰ μέσου αὐτῶν· καὶ παρῆγεν οὕτως (rp:John.8.59), words that SBLGNT does not print [MEASURED]."
- CWO-JOHN-02 `W4-019.boundary_rationale` row_defect (remedy: author retags by content: wording read from the witness -> EXTRACTED; reading of structure -> INFERRED; checkable count/offset/position -> kept): "Beyond the seam, 9:1 opens a new scene, Καὶ παράγων εἶδεν ἄνθρωπον τυφλὸν ἐκ γενετῆς (rp:John.9.1) [MEASURED]."
- CWO-JOHN-02 `W4-019.device_notes` kept: "Verses carrying SBLGNT critical signs here: 8:52, 8:53, 8:54, 8:55, 8:58, 8:59 [MEASURED]."

## Notes on your orders (orchestrator; they restate the orders, never widen them)

- S1-07: retag by content. A wording read from the witness becomes EXTRACTED (TRANSCRIBED is accepted); a reading of structure becomes INFERRED; a checkable count, offset or mark presence keeps MEASURED.
- The sentences that list checkable verse positions ('Verses carrying SBLGNT critical signs here:' and 'SBLGNT variant sites inside this span:') keep MEASURED; the coverage report records them as kept.
- The parenthetical '(close seam, opening the following unit)' is a position, ruled not a defect: leave it.
- In your changes JSON add "measured_counts": {"W4-001": [before, after], ...} for all 19 rows, counted by script as whole-word MEASURED occurrences across the three prose fields.
- S1-15: in W4-017 boundary_rationale insert the RP attribution before the rp:John.8.42 run; no other change in that sentence.

## What you may change (the lander refuses any other difference)

A row may differ from its pinned value ONLY in these (row, field) pairs, each under its kind. Every other field of every row stays byte-identical as a JSON value. Rows not listed are not yours to change.

| row | field | kind | orders |
|---|---|---|---|
| W4-001 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-001 | device_notes | tags | S1-07 |
| W4-001 | strongest_rejected_alternative | tags | S1-07 |
| W4-002 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-002 | device_notes | tags | S1-07 |
| W4-002 | strongest_rejected_alternative | tags | S1-07 |
| W4-003 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-003 | device_notes | tags | S1-07 |
| W4-003 | strongest_rejected_alternative | tags | S1-07 |
| W4-004 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-004 | device_notes | tags | S1-07 |
| W4-004 | strongest_rejected_alternative | tags | S1-07 |
| W4-005 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-005 | device_notes | tags | S1-07 |
| W4-005 | strongest_rejected_alternative | tags | S1-07 |
| W4-006 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-006 | device_notes | tags | S1-07 |
| W4-006 | strongest_rejected_alternative | tags | S1-07 |
| W4-007 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-007 | device_notes | tags | S1-07 |
| W4-007 | strongest_rejected_alternative | tags | S1-07 |
| W4-008 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-008 | device_notes | tags | S1-07 |
| W4-008 | strongest_rejected_alternative | tags | S1-07 |
| W4-009 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-009 | device_notes | tags | S1-07 |
| W4-009 | strongest_rejected_alternative | tags | S1-07 |
| W4-010 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-010 | device_notes | tags | S1-07, CWO-JOHN-02 |
| W4-010 | strongest_rejected_alternative | tags | S1-07 |
| W4-011 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-011 | device_notes | tags | S1-07, CWO-JOHN-02 |
| W4-011 | strongest_rejected_alternative | tags | S1-07 |
| W4-012 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-012 | device_notes | tags | S1-07, CWO-JOHN-02 |
| W4-012 | strongest_rejected_alternative | tags | S1-07 |
| W4-013 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-013 | device_notes | tags | S1-07 |
| W4-013 | strongest_rejected_alternative | tags | S1-07 |
| W4-014 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-014 | device_notes | tags | S1-07 |
| W4-014 | strongest_rejected_alternative | tags | S1-07 |
| W4-015 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-015 | device_notes | tags | S1-07 |
| W4-015 | strongest_rejected_alternative | tags | S1-07 |
| W4-016 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-016 | device_notes | tags | S1-07 |
| W4-016 | strongest_rejected_alternative | tags | S1-07 |
| W4-017 | boundary_rationale | tags_insert | S1-07, S1-15, CWO-JOHN-02 |
| W4-017 | device_notes | tags | S1-07 |
| W4-017 | strongest_rejected_alternative | tags | S1-07 |
| W4-018 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-018 | device_notes | tags | S1-07 |
| W4-018 | strongest_rejected_alternative | tags | S1-07 |
| W4-019 | boundary_rationale | tags | S1-07, CWO-JOHN-02 |
| W4-019 | device_notes | tags | S1-07 |
| W4-019 | strongest_rejected_alternative | tags | S1-07 |

Kinds: `tags`: tier tags only (add, retag or qualify a tag); prose outside the tags stays; `tags_insert`: tier tags only, plus the ONE insertion the order names; prose outside the tags stays.

If an order cannot be followed as written, or a rewrite would leave a seam without ground, leave that field at its pinned value and report it under `blocked` with the measured evidence. Do not improvise and do not widen a licence.

## Triage baseline on your rows (MEASURED by the suite on the pinned draft)

```
{"W4-001": {"register:mark_as_agent": 1}, "W4-002": {"register:mark_as_agent": 1}, "W4-003": {"register:mark_as_agent": 1}, "W4-005": {"register:mark_as_agent": 1}, "W4-007": {"register:mark_as_agent": 1}, "W4-010": {"register:mark_as_agent": 1}, "W4-012": {"register:mark_as_agent": 1}, "W4-013": {"register:mark_as_agent": 1}, "W4-015": {"register:mark_as_agent": 1}}
```

After your revision no counter on any of your rows may be higher than here, and no new class may appear. The counters your orders target should fall (W8: register mark_as_agent 0; W5 and W6: refs_mirror 0).

## Suite duties your new text must keep (the suite is the mechanical judge)

- placeholder: no unfilled template placeholder (%s, %(x)s, {name}, {0}, {}) in any field of any row.
- Never hand-type Greek: every Greek run you add is sliced by script from the witness bytes, NFC as the witness has it.
- WEB quotations are sliced from `SP\John\John_web_clean.txt`, in double curly quotes, attributed.
- register rule: this is a scholar-facing record; no staged file names, inventories, strategy sections, internal rule labels, ruling ids, row pointers or process talk in row prose. A pilcrow or sign informs; it never opens, marks, closes, sets or decides a unit.
- single-witness: keep the literal single-witness disclosure wherever a row already carries it.
- A mark is cited at the verse it FOLLOWS.
- A categorical claim ("no", "only", "every") stands only if the thing is absent from BOTH witnesses.
- 7-gram: add no run of seven words that repeats across rows. Write each row's new sentences for that row.
- Refs: the DEF-A4-ARGUED entries, each ROLE token, face qualifier and seam pair in boundary_evidence_refs stay; no element is removed; new elements follow the row's local form.
- language_zones and cap_sweep are out of scope (no seam moves).

## What the next check measures (GATE-E1's s2_conditions, verbatim)

1. suite hard_status GREEN on the applied combined draft, dead_members empty, role_tokens GREEN
2. every per-slice validator run passes --book-index <applied combined draft path> with 0 problems
3. tiling 879/879 verses over 153 rows; spans, parent_collection and unit_type identical to the pinned draft; the diff touches only the rows and fields named in the FIXUP-1 orders
4. ngram7 GREEN at gate 10
5. refs_mirror worklist_citations_total 0 in every part, reported in summary.worklists.refs_mirror
6. CWO-JOHN-01, -02 and -03 coverage reports landed with 0 open row_defect hits; TF-1 mark_as_agent hits in W8 0
7. greek_normalize_dryrun defects 0 and Greek bytes 0 defects
8. no confidence value higher than in the pinned draft
9. universals and register claims_seen and flag_count reported per part, before and after TF-3 and FIXUP-1
10. S2 re-derives the ten section 7 scrutiny targets verbatim and records coverage per target
11. S2 reads in full every fixed-up row and at least 15 rows outside S1's sample across all nine parts, listing the ids
12. the S2 brief repeats the E-19 no-listing, no-glob law with the S1 case named
13. S2 readiness is recorded in an ACCEPT form: fit, or fit_with_changes with orders

## How you check your work (in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W4_e2\work\`)

1. Copy `SP\John\writer\draft_rows_combined.jsonl` byte-identically to `work\rows_applied.jsonl` and replace your part's changed rows with your revised rows (same order, same line form).
2. RUN `run_validator_suite.py work\rows_applied.jsonl`: summary.hard_status GREEN, dead_members []; on your rows the triage counters meet the baseline rule above.
3. RUN `ngram7.py work\rows_applied.jsonl --gate 10 --full-ids`: GREEN, no offending gram.
4. RUN `check_tiling.py work\rows_applied.jsonl --range John.1.1-John.21.25`: GREEN, 879 of 879.
5. RUN `cwo_sweep_john.py work\rows_applied.jsonl` with stdout captured to `work\cwo.json`: on your rows no row_defect hit listed above remains, and no hit appears that is not listed above.
6. Write your part's rows to `work\slice_W4.jsonl` and RUN `_validate_writer_part_john.py work\slice_W4.jsonl --part W4 --book-index work\rows_applied.jsonl`: GREEN.
7. By a script file, on your rows: each changed (row, field) is in the licence table and holds its kind (you may import `fx1_licence.check(kind, old, new, spans)` from its pinned path to test this); every field not licensed is equal as a JSON value to the pinned row; each exact span named in an order is gone or changed as ordered.

## Deliverables

- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W4_e2\fixup1_W4_rows.jsonl`: one JSON object per line, the FULL revised row for every row you changed (and only those), in the pinned rows' order, every untouched field byte-identical as a JSON value.
- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W4_e2\fixup1_W4_changes.json`:

```
{"attempt_id":"john_fixup1_W4_a1","execution_id":"john_fixup1_W4_a1#e2","rows_file_sha256":"<pinned rows digest>",
 "changes":[{"row":"<W?-0??>","field":"<field>","order":"<ruling id or CWO id>","before":"<exact removed span, or empty>","after":"<exact new span, or empty>",
             "tier":"MEASURED|INFERRED","evidence":"<script + input + output>"}],
 "blocked":[{"order":"<ruling id>","why":"...","evidence":"..."}],
 "checks":{"suite":"<hard_status, dead_members, your rows' triage counters>","ngram7":"...","tiling":"...","cwo":"...","part_validator":"...","licence":"...","unlicensed_fields_equal":true}}
```

## Budget

Keep to roughly 30 tool calls (W4, W5 and W6 may need up to 40). Report exactly what you ran and what it returned.

## Efficiency contract

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W4_e2

## YOUR FINAL MESSAGE (OW-8 evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"john_fixup1_W4_a1","execution_id":"john_fixup1_W4_a1#e2",
 "sources":["<exact paths you read, with sha256>"],
 "outcome":{"changed":[{"what":"<row.field>","why":"<ruling id>"}]},
 "verification":[{"claim":"...","how":"<tool + argument, or the exact bytes read>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"ran no listing, no glob, no recursive search, read no transcript; read only the exact paths named",
 "rows_sha256":"<sha256 of fixup1_W4_rows.jsonl>","changes_sha256":"<sha256 of fixup1_W4_changes.json>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
