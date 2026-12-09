# FIXUP-1 AUTHOR BRIEF, part W5 (execution #e1): John, ruled row repairs (M8_fable, OW-36 queue)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Gospel of John, in Greek with a public-domain English translation) for a study corpus. You revise a few fields of candidate reading-unit rows under ruled orders. Quotations are short, sliced from public witnesses (Robinson-Pierpont Byzantine text, Unlicense; SBLGNT, CC BY 4.0; World English Bible, public domain), and carry their attribution.

`SP` = `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`

## AUTHORITY (OW-36; it also travels in your launch message)

The owner authorized this Opus orchestration and its subagents for six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew. The owner's answer, verbatim: "Your six-book queue (Recommended)". authorization_ref `lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue`; verify in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434 only. You run on claude-opus-5-5 as a recorded grader_fallback (OW-25). You read files under the worktree and write only under your OUT directory; the orchestrator lands and applies your deliverable. You never run git, never write a receipt and never touch the registry.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W5` already exists. Write your deliverables directly to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W5\fixup1_W5_rows.jsonl` and `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W5\fixup1_W5_changes.json`. Do not test for the directory, list it or glob it, and write nothing to any other directory. A shell wildcard is a glob. Private scratch goes in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W5\work\`, created with os.makedirs(exist_ok=True) and never tested first.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No listing, no glob, no recursive search. State in your final message that you ran no listing and no glob.

**FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or `comparison\`; every other book's directory under SP; every other part's fix-up OUT; the writers', the reviewers' and the controlling agent's OUT directories, receipts, final messages and evidence notes; every `*_attempt_receipts.jsonl`; transcripts; any file not named in this brief. Nothing from another book passes as John's (E-65).

**Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` and run `python -B`. Never run any tool not marked RUN below. Never pass `--write`. Never edit any file under the worktree. Put any script that holds a regular expression or a backslash in a file written whole, never through a shell heredoc or `python -c`.

## Your role

You are the FIXUP-1 AUTHOR for part W5. Attempt `john_fixup1_W5_a1`, execution `john_fixup1_W5_a1#e1`. You authored none of the rows, the reviews or the rulings. The controlling agent (execution john_controlling_rulings_r1_a1#e1) ruled on the S1 review; its orders to your part are quoted verbatim below. You carry out exactly those orders and nothing else changes. You do not adjudicate a divided reading, select a textual reading or tradition, settle a contested interpretation, move any seam or raise any confidence. Where an order gives an exact span or phrase, use it exactly. Where it asks you to reword, you author the words, under the order, from the witness bytes. Tier tags: a Greek wording read from a witness is EXTRACTED (TRANSCRIBED is accepted); a reading of structure is INFERRED; MEASURED is only for a count, an offset or a mark's presence.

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
- `SP\John\writer_lanes\_validate_writer_part_john.py`: RUN on a slice of your private copy holding only your part's rows, with `--part W5 --book-index <your private copy>` (it writes nothing).
- `SP\campaign\grader_models.v1.json`: READ where you check your model role (grader_fallback).
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 only (OW-36, the owner's grant).

## The orders to part W5 (quoted from the rulings file, sha256 bd6f7e27d12bb4d7560831cc39c9bad1a7511b4721b5588381f7a80e69506998)

### S1-05

Decision (verbatim): W5 mirrors every one of its 45 worklist citations by adding boundary_evidence_refs entries only, in the existing entry form (witness-prefixed token, one ROLE_VOCABULARY token in brackets, a short label). Afterwards W5's worklist is 0. Change from the queue: each added entry carries exactly one token from the member's ROLE_VOCABULARY, because role_tokens is a HARD member (FLAGS or ERROR makes hard_status RED), and labels avoid universal vocabulary (only, every, first, last, none) so the mirror adds no universals flags.

Your order (verbatim): Add refs entries for the 45 worklist citations the orchestrator hands over (row, citation, class); change no prose for this order.

Exact spans (verbatim): ["W5-001..W5-012 boundary_evidence_refs (additions only)"]

### S1-08

Decision (verbatim): W5 fix-up, rows W5-001, 002, 003, 007, 009, 010, 012: remove the workflow referents (section-sign strategy citations, 'device inventory'/'inventory', 'paragraph-mark census', the file stem 'pmarks', 'the next row') and state the text reason instead; tag W5-012's 'Boundary rival: none stronger on either edge.' [INFERRED]. Added from the bytes: in W5-009 the rewritten far-side sentence makes the Dedication festival and season clauses the agent of the 10:22 seam (the present text says the RP pilcrow 'opens the next row'), and in W5-001 the grade is given its text reason, not the absence of an RP pilcrow at 9:1 (present text: 'No RP pilcrow stands at 9:1 ..., so the parent seam is grade B per strategy §5 and §7').

Your order (verbatim): Rewrite only the named sentences; keep every tier tag; change no span, grade or ref (S1-05 ref additions apart).

Exact spans (verbatim): ["W5-001, W5-009, W5-010, W5-012 boundary_rationale", "W5-002 boundary_rationale and device_notes", "W5-003 device_notes", "W5-007 strongest_rejected_alternative", "W5-012 strongest_rejected_alternative ('Boundary rival: none stronger on either edge.')"]

### CWO-JOHN-01 (corpus-wide order)

Predicate (verbatim): `per sentence (split on [.;] with John.C.V and abbreviation dots protected as check_universals PROTECT does): re.search(r"\b(?:pilcrows?|paragraph marks?|signs?|chapter divisions?|verse divisions?)\b(?:(?![.;]).){0,60}?\b(?:opens?|opening|marks?|sets?|begins?|closes?|decides?|decided|drives?|divides?|tipped|tips|settles?)\b", s, re.I) and not re.search(r"\binform(?:s|ed|ing)?\b|\bdecides nothing\b|\bdoes not decide\b|\bnever decides\b|\bnot deciding\b|\bnot weighed\b|\brather than the driver\b", s, re.I)`

Fields (verbatim): boundary_rationale, strongest_rejected_alternative, device_notes; all 153 rows of the applied combined draft

Remedy (verbatim): each hit dispositioned by content: row_defect -> a fix-up order on that exact sentence (text signal as agent, pilcrow informs only); not a boundary claim or a noun use ('close side', 'mark inventory', 'close seam, opening the following unit' as a position) -> recorded, and added to TF-1 as a negative vector. Pre-ruled here: row_defect W8 (S1-01 rows), W3-006, W2-014, W2-017, W5-009; not a defect W1-004, W2-002, W3-001 ('opens the description of the pool', row-internal), W3 grade sentences ('with a pilcrow at the close side'), W4 '(close seam, opening the following unit)' parentheticals.

### CWO-JOHN-03 (corpus-wide order)

Predicate (verbatim): `re.search(r"\binventor(?:y|ies)\b|\bstaged (?:mark|device)\b|\bpmarks\w*\b|§\s*\d|\bstrategy\b|\b(?:next|previous|preceding|following) row\b|\bcensus\b|\bas [A-Z]\d{1,2} (?:asks|requires|says)\b", leaf, re.I)`

Fields (verbatim): boundary_rationale, strongest_rejected_alternative, device_notes, literature_type_guess, every element of boundary_evidence_refs and observed_substrate_signals; all 153 rows

Remedy (verbatim): row_defect -> the part's author drops the referent and states the text reason. Pre-fixup measured hits: W5-001, 002, 003, 007, 009, 010, 012 (S1-08) and W6-001, 002 (CTL-02); W9-006 'no morphology layer is staged [UNAVAILABLE' is an evidence-availability disclosure the strategy itself uses and is kept (not matched by this predicate).

### CWO hits on your rows (MEASURED by the installed sweep on the pinned draft; dispositions from the coverage report)

Every `row_defect` hit must be gone from your rows after your revision. A `not_defect_recorded` or `kept` hit may stay; if a licensed rewrite touches its sentence, do not turn it into a defect.

- CWO-JOHN-01 `W5-001.boundary_rationale` not_defect_recorded: "No RP pilcrow stands at 9:1 [EXTRACTED, paragraph-mark census], so the parent seam is grade B per strategy §5 and §7 [EXTRACTED]."
- CWO-JOHN-01 `W5-009.boundary_rationale` row_defect: "Far side: 10:22 opens with the Dedication festival clause and a season clause, the parent seam [EXTRACTED, strategy §5], where an RP pilcrow stands at 10:22 [EXTRACTED] and opens the next row."
- CWO-JOHN-03 `W5-001.boundary_rationale` row_defect: "Onset, back side: RP 8:59 closes the temple dispute with a departure, rp:John.8.59 καὶ ἐξῆλθεν ἐκ τοῦ ἱεροῦ, and a clause absent from SBLGNT, rp:John.8.59 καὶ παρῆγεν οὕτως [TRANSCRIBED, script-sliced]. Front side: RP 9:1 opens with a participle of motion and a new character, rp:John.9.1 Καὶ παράγων εἶδεν ἄνθρωπον τυφλὸν ἐκ γενετῆς [TRANSCRIBED]; the setting is on the way, not the temple [INFERRED]. No RP pilcrow stands at 9:1 [EXTRACTED, paragraph-mark census], so the parent seam is grade B per strategy §5 and §7 [EXTRACTED]. Close: RP 9:6 opens with the speech-closing formula rp:John.9.6 Ταῦτα εἰπών (tauta_eipon, sentence_start) [EXTRACTED, device inventory], turning the disciples' question and Jesus' answer into the healing action; 9:7 ends with the sight restored, rp:John.9.7 καὶ ἦλθεν βλέπων [TRANSCRIBED]. Far side: 9:8 brings a new set of speakers, the neighbours, with rp:John.9.8 Οἱ οὖν γείτονες [TRANSCRIBED; speaker change INFERRED]."
- CWO-JOHN-03 `W5-002.boundary_rationale` row_defect: "Onset: 9:7 closes the healing with the man returning able to see [INFERRED from RP 9:7]; 9:8 opens a new exchange whose speakers are the neighbours and earlier onlookers, rp:John.9.8 Οἱ οὖν γείτονες καὶ οἱ θεωροῦντες [TRANSCRIBED], a speaker change carried by the narrator clause with its particle [INFERRED]. 9:9 carries rp:John.9.9 Ἐγώ εἰμι in the man's mouth, the absolute ego eimi of the device inventory at an internal position [EXTRACTED]; it is self-identification inside the exchange, texture, not a seam [INFERRED]. Close: 9:12 ends the exchange on the man's not knowing where Jesus is [INFERRED]; far side, 9:13 moves him to a new audience, rp:John.9.13 Ἄγουσιν αὐτὸν πρὸς τοὺς Φαρισαίους [TRANSCRIBED], and an RP pilcrow stands at 9:13 [EXTRACTED] (it informs, it does not decide)."
- CWO-JOHN-03 `W5-002.device_notes` row_defect: "SBLGNT reads sbl:John.9.8 ⸀προσαίτης at 9:8 where RP reads rp:John.9.8 τυφλὸς [TRANSCRIBED]; SBLGNT also differs at 9:9-9:12 [MEASURED, pmarks rp_sbl_differences]; no seam rests on these. The absolute ego eimi class rests on edition punctuation, an open device question in the inventory [EXTRACTED]. Greek: Robinson-Pierpont Byzantine Textform (Unlicense); SBLGNT (CC BY 4.0)."
- CWO-JOHN-03 `W5-003.device_notes` row_defect: "SBLGNT differs from RP at 9:14, 9:16 and 9:17 [MEASURED, pmarks rp_sbl_differences]; no boundary rests on these. The Ioudaioi of 9:18 are named with the narrative's own group label; no reception claim is made [INFERRED]. Greek: Robinson-Pierpont Byzantine Textform (Unlicense); SBLGNT (CC BY 4.0)."
- CWO-JOHN-03 `W5-007.strongest_rejected_alternative` row_defect: "Seam at 9:41/10:1, opening a row at the double amen. Rejected: 9:41 and 10:1 have the same speaker and audience and no narrator clause between them, and 10:6 and 10:19-10:21 refer back to the healing and its hearers; this is grade C and is offered for review [INFERRED; strategy §7 EXTRACTED]."
- CWO-JOHN-03 `W5-009.boundary_rationale` row_defect: "Onset: the speech ends at 10:18; RP 10:19 opens with a narrator clause, rp:John.10.19 Σχίσμα οὖν πάλιν ἐγένετο ἐν τοῖς Ἰουδαίοις [TRANSCRIBED], reporting a split among the hearers; RP pilcrow at 10:19 [EXTRACTED]. Two groups speak in 10:20-10:21 [INFERRED]. Close: RP 10:21 ends rp:John.10.21 μὴ δαιμόνιον δύναται τυφλῶν ὀφθαλμοὺς ἀνοίγειν [TRANSCRIBED], pointing back to the healing that opens the parent [INFERRED]. Far side: 10:22 opens with the Dedication festival clause and a season clause, the parent seam [EXTRACTED, strategy §5], where an RP pilcrow stands at 10:22 [EXTRACTED] and opens the next row."
- CWO-JOHN-03 `W5-010.boundary_rationale` row_defect: "Onset, both sides: 10:21 closes the division with a back-reference; RP 10:22 reads rp:John.10.22 Ἐγένετο δὲ τὰ Ἐγκαίνια ἐν Ἱεροσολύμοις, καὶ χειμὼν ἦν [TRANSCRIBED], the Dedication festival clause (ta_enkainia, FESTIVAL family) [EXTRACTED] with a season clause, and an RP pilcrow at 10:22 [EXTRACTED]; this is the grade A parent seam of strategy §5 [EXTRACTED]. 10:23 sets the place in the temple [INFERRED]. Close: RP 10:30 ends Jesus' answer with rp:John.10.30 Ἐγὼ καὶ ὁ πατὴρ ἕν ἐσμεν [TRANSCRIBED]. Far side: RP 10:31 opens with a narrator clause of action, rp:John.10.31 Ἐβάστασαν οὖν πάλιν λίθους οἱ Ἰουδαῖοι [TRANSCRIBED], turning the exchange to a stoning attempt [INFERRED]."
- CWO-JOHN-03 `W5-012.boundary_rationale` row_defect: "Onset: 10:39 closes with the escape; RP 10:40 opens rp:John.10.40 Καὶ ἀπῆλθεν πάλιν πέραν τοῦ Ἰορδάνου [TRANSCRIBED], a narrator clause of motion to a new place, ending rp:John.10.40 καὶ ἔμεινεν ἐκεῖ [TRANSCRIBED]; RP pilcrow at 10:40 [EXTRACTED]. The singular sign word at 10:41 (semeion_any, internal) is texture in the crowd's remark [EXTRACTED]. Close: RP 10:42 reads rp:John.10.42 Καὶ ἐπίστευσαν πολλοὶ ἐκεῖ εἰς αὐτόν [TRANSCRIBED], a summary of response. Far side: RP 11:1 opens rp:John.11.1 Ἦν δέ τις ἀσθενῶν Λάζαρος [TRANSCRIBED], a new character and the next parent [EXTRACTED, strategy §5; read-only context]."

## Notes on your orders (orchestrator; they restate the orders, never widen them)

- S1-05: one new boundary_evidence_refs element for each worklist entry below (row, citation, class), each carrying exactly one ROLE_VOCABULARY token (DEF-A4-ARGUED; see check_refs_mirror.py ROLE_VOCABULARY) in the row's local form. No prose changes for this order.
- S1-08: rewrite only the named sentences; drop the staged-file or strategy referent and state the text reason; keep every tier tag; change no span, grade or ref (S1-05 additions apart).

## The refs_mirror worklist for your part (45 entries, MEASURED on the pinned draft)

Each entry is a citation in your rows' prose that boundary_evidence_refs does not mirror. Add one refs element per entry (the same citation may need one element, not one per mention; the member reads the citation, the field and the class).

| row | field | raw | citation | class |
|---|---|---|---|---|
| W5-001 | strongest_rejected_alternative | 9:5 | John.9.5 | IN_SPAN |
| W5-001 | observed_substrate_signals | 9:4 | John.9.4 | IN_SPAN |
| W5-002 | boundary_rationale | 9:7 | John.9.7 | AT_SEAM |
| W5-002 | observed_substrate_signals | 9:10 | John.9.10 | IN_SPAN |
| W5-002 | observed_substrate_signals | 9:11 | John.9.11 | IN_SPAN |
| W5-003 | boundary_rationale | 9:12 | John.9.12 | AT_SEAM |
| W5-004 | boundary_rationale | 9:17 | John.9.17 | AT_SEAM |
| W5-004 | observed_substrate_signals | 9:19 | John.9.19 | IN_SPAN |
| W5-004 | observed_substrate_signals | 9:20 | John.9.20 | IN_SPAN |
| W5-004 | observed_substrate_signals | 9:21 | John.9.21 | IN_SPAN |
| W5-005 | boundary_rationale | 9:22-9:23 | John.9.22-John.9.23 | AT_SEAM |
| W5-005 | strongest_rejected_alternative | 9:29 | John.9.29 | IN_SPAN |
| W5-005 | strongest_rejected_alternative | 9:30 | John.9.30 | IN_SPAN |
| W5-005 | observed_substrate_signals | 9:25 | John.9.25 | IN_SPAN |
| W5-005 | observed_substrate_signals | 9:26 | John.9.26 | IN_SPAN |
| W5-005 | observed_substrate_signals | 9:28 | John.9.28 | IN_SPAN |
| W5-005 | device_notes | 9:25-9:26 | John.9.25-John.9.26 | IN_SPAN |
| W5-005 | device_notes | 9:28-9:32 | John.9.28-John.9.32 | IN_SPAN |
| W5-006 | boundary_rationale | 9:34 | John.9.34 | AT_SEAM |
| W5-006 | strongest_rejected_alternative | 9:37 | John.9.37 | IN_SPAN |
| W5-007 | boundary_rationale | 9:38 | John.9.38 | AT_SEAM |
| W5-007 | observed_substrate_signals | 10:3 | John.10.3 | IN_SPAN |
| W5-007 | observed_substrate_signals | 10:4 | John.10.4 | IN_SPAN |
| W5-007 | observed_substrate_signals | 10:5 | John.10.5 | IN_SPAN |
| W5-007 | device_notes | 10:3-10:5 | John.10.3-John.10.5 | IN_SPAN |
| W5-008 | boundary_rationale | 10:6 | John.10.6 | AT_SEAM |
| W5-008 | boundary_rationale | 10:18 | John.10.18 | IN_SPAN |
| W5-008 | strongest_rejected_alternative | 10:10 | John.10.10 | IN_SPAN |
| W5-008 | device_notes | 10:8 | John.10.8 | IN_SPAN |
| W5-008 | device_notes | 10:16 | John.10.16 | IN_SPAN |
| W5-008 | device_notes | 10:17 | John.10.17 | IN_SPAN |
| W5-009 | boundary_rationale | 10:18 | John.10.18 | AT_SEAM |
| W5-009 | strongest_rejected_alternative | 10:7-10:18 | John.10.7-John.10.18 | AT_SEAM |
| W5-010 | boundary_rationale | 10:21 | John.10.21 | AT_SEAM |
| W5-010 | boundary_rationale | 10:23 | John.10.23 | IN_SPAN |
| W5-010 | observed_substrate_signals | 10:26 | John.10.26 | IN_SPAN |
| W5-010 | observed_substrate_signals | 10:27 | John.10.27 | IN_SPAN |
| W5-010 | observed_substrate_signals | 10:28 | John.10.28 | IN_SPAN |
| W5-010 | observed_substrate_signals | 10:29 | John.10.29 | IN_SPAN |
| W5-010 | device_notes | 10:26-10:29 | John.10.26-John.10.29 | IN_SPAN |
| W5-011 | boundary_rationale | 10:30 | John.10.30 | AT_SEAM |
| W5-011 | strongest_rejected_alternative | 10:38 | John.10.38 | IN_SPAN |
| W5-011 | observed_substrate_signals | 10:32 | John.10.32 | IN_SPAN |
| W5-011 | observed_substrate_signals | 10:33 | John.10.33 | IN_SPAN |
| W5-012 | boundary_rationale | 10:39 | John.10.39 | AT_SEAM |

## What you may change (the lander refuses any other difference)

A row may differ from its pinned value ONLY in these (row, field) pairs, each under its kind. Every other field of every row stays byte-identical as a JSON value. Rows not listed are not yours to change.

| row | field | kind | orders |
|---|---|---|---|
| W5-001 | boundary_evidence_refs | refs_add | S1-05 |
| W5-001 | boundary_rationale | free | S1-08, CWO-JOHN-03 |
| W5-002 | boundary_evidence_refs | refs_add | S1-05 |
| W5-002 | boundary_rationale | free | S1-08, CWO-JOHN-03 |
| W5-002 | device_notes | free | S1-08, CWO-JOHN-03 |
| W5-003 | boundary_evidence_refs | refs_add | S1-05 |
| W5-003 | device_notes | free | S1-08, CWO-JOHN-03 |
| W5-004 | boundary_evidence_refs | refs_add | S1-05 |
| W5-005 | boundary_evidence_refs | refs_add | S1-05 |
| W5-006 | boundary_evidence_refs | refs_add | S1-05 |
| W5-007 | boundary_evidence_refs | refs_add | S1-05 |
| W5-007 | strongest_rejected_alternative | free | S1-08, CWO-JOHN-03 |
| W5-008 | boundary_evidence_refs | refs_add | S1-05 |
| W5-009 | boundary_evidence_refs | refs_add | S1-05 |
| W5-009 | boundary_rationale | free | S1-08, CWO-JOHN-01, CWO-JOHN-03 |
| W5-010 | boundary_evidence_refs | refs_add | S1-05 |
| W5-010 | boundary_rationale | free | S1-08, CWO-JOHN-03 |
| W5-011 | boundary_evidence_refs | refs_add | S1-05 |
| W5-012 | boundary_evidence_refs | refs_add | S1-05 |
| W5-012 | boundary_rationale | free | S1-08, CWO-JOHN-03 |
| W5-012 | strongest_rejected_alternative | spans | S1-08 |

Kinds: `free`: reword as the order says; `refs_add`: additions only: every pinned element stays, in order, byte-identical; `spans`: rewrite only the quoted span(s); every other byte of the field stays.

If an order cannot be followed as written, or a rewrite would leave a seam without ground, leave that field at its pinned value and report it under `blocked` with the measured evidence. Do not improvise and do not widen a licence.

## Triage baseline on your rows (MEASURED by the suite on the pinned draft)

```
{"W5-001": {"register:strategy_citation": 2, "register:artifact_referent": 1, "register:mark_as_agent": 1, "universals": 3, "refs_mirror": 2}, "W5-002": {"register:artifact_referent": 2, "register:staged_file_stem": 1, "refs_mirror": 3}, "W5-003": {"register:staged_file_stem": 1, "universals": 1, "refs_mirror": 1}, "W5-004": {"universals": 1, "refs_mirror": 4}, "W5-005": {"universals": 1, "refs_mirror": 8}, "W5-006": {"refs_mirror": 2}, "W5-007": {"register:strategy_citation": 1, "universals": 2, "refs_mirror": 5}, "W5-008": {"refs_mirror": 6}, "W5-009": {"register:positional_row_reference": 1, "register:strategy_citation": 1, "register:author_wave_register_s1_05": 1, "register:mark_as_agent": 1, "universals": 1, "refs_mirror": 2}, "W5-010": {"register:strategy_citation": 1, "universals": 1, "refs_mirror": 7}, "W5-011": {"refs_mirror": 4}, "W5-012": {"register:strategy_citation": 1, "universals": 1, "refs_mirror": 1}}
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

## How you check your work (in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W5\work\`)

1. Copy `SP\John\writer\draft_rows_combined.jsonl` byte-identically to `work\rows_applied.jsonl` and replace your part's changed rows with your revised rows (same order, same line form).
2. RUN `run_validator_suite.py work\rows_applied.jsonl`: summary.hard_status GREEN, dead_members []; on your rows the triage counters meet the baseline rule above.
3. RUN `ngram7.py work\rows_applied.jsonl --gate 10 --full-ids`: GREEN, no offending gram.
4. RUN `check_tiling.py work\rows_applied.jsonl --range John.1.1-John.21.25`: GREEN, 879 of 879.
5. RUN `cwo_sweep_john.py work\rows_applied.jsonl` with stdout captured to `work\cwo.json`: on your rows no row_defect hit listed above remains, and no hit appears that is not listed above.
6. Write your part's rows to `work\slice_W5.jsonl` and RUN `_validate_writer_part_john.py work\slice_W5.jsonl --part W5 --book-index work\rows_applied.jsonl`: GREEN.
7. By a script file, on your rows: each changed (row, field) is in the licence table and holds its kind (you may import `fx1_licence.check(kind, old, new, spans)` from its pinned path to test this); every field not licensed is equal as a JSON value to the pinned row; each exact span named in an order is gone or changed as ordered.

## Deliverables

- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W5\fixup1_W5_rows.jsonl`: one JSON object per line, the FULL revised row for every row you changed (and only those), in the pinned rows' order, every untouched field byte-identical as a JSON value.
- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W5\fixup1_W5_changes.json`:

```
{"attempt_id":"john_fixup1_W5_a1","execution_id":"john_fixup1_W5_a1#e1","rows_file_sha256":"<pinned rows digest>",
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
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W5

## YOUR FINAL MESSAGE (OW-8 evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"john_fixup1_W5_a1","execution_id":"john_fixup1_W5_a1#e1",
 "sources":["<exact paths you read, with sha256>"],
 "outcome":{"changed":[{"what":"<row.field>","why":"<ruling id>"}]},
 "verification":[{"claim":"...","how":"<tool + argument, or the exact bytes read>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"ran no listing, no glob, no recursive search, read no transcript; read only the exact paths named",
 "rows_sha256":"<sha256 of fixup1_W5_rows.jsonl>","changes_sha256":"<sha256 of fixup1_W5_changes.json>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
