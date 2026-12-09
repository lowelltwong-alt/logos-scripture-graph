# FIXUP-1 AUTHOR BRIEF, part W8 (execution #e1): John, ruled row repairs (M8_fable, OW-36 queue)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Gospel of John, in Greek with a public-domain English translation) for a study corpus. You revise a few fields of candidate reading-unit rows under ruled orders. Quotations are short, sliced from public witnesses (Robinson-Pierpont Byzantine text, Unlicense; SBLGNT, CC BY 4.0; World English Bible, public domain), and carry their attribution.

`SP` = `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`

## AUTHORITY (OW-36; it also travels in your launch message)

The owner authorized this Opus orchestration and its subagents for six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew. The owner's answer, verbatim: "Your six-book queue (Recommended)". authorization_ref `lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue`; verify in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434 only. You run on claude-opus-5-5 as a recorded grader_fallback (OW-25). You read files under the worktree and write only under your OUT directory; the orchestrator lands and applies your deliverable. You never run git, never write a receipt and never touch the registry.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W8` already exists. Write your deliverables directly to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W8\fixup1_W8_rows.jsonl` and `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W8\fixup1_W8_changes.json`. Do not test for the directory, list it or glob it, and write nothing to any other directory. A shell wildcard is a glob. Private scratch goes in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W8\work\`, created with os.makedirs(exist_ok=True) and never tested first.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No listing, no glob, no recursive search. State in your final message that you ran no listing and no glob.

**FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or `comparison\`; every other book's directory under SP; every other part's fix-up OUT; the writers', the reviewers' and the controlling agent's OUT directories, receipts, final messages and evidence notes; every `*_attempt_receipts.jsonl`; transcripts; any file not named in this brief. Nothing from another book passes as John's (E-65).

**Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` and run `python -B`. Never run any tool not marked RUN below. Never pass `--write`. Never edit any file under the worktree. Put any script that holds a regular expression or a backslash in a file written whole, never through a shell heredoc or `python -c`.

## Your role

You are the FIXUP-1 AUTHOR for part W8. Attempt `john_fixup1_W8_a1`, execution `john_fixup1_W8_a1#e1`. You authored none of the rows, the reviews or the rulings. The controlling agent (execution john_controlling_rulings_r1_a1#e1) ruled on the S1 review; its orders to your part are quoted verbatim below. You carry out exactly those orders and nothing else changes. You do not adjudicate a divided reading, select a textual reading or tradition, settle a contested interpretation, move any seam or raise any confidence. Where an order gives an exact span or phrase, use it exactly. Where it asks you to reword, you author the words, under the order, from the witness bytes. Tier tags: a Greek wording read from a witness is EXTRACTED (TRANSCRIBED is accepted); a reading of structure is INFERRED; MEASURED is only for a count, an offset or a mark's presence.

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
- `SP\John\writer_lanes\_validate_writer_part_john.py`: RUN on a slice of your private copy holding only your part's rows, with `--part W8 --book-index <your private copy>` (it writes nothing).
- `SP\campaign\grader_models.v1.json`: READ where you check your model role (grader_fallback).
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 only (OW-36, the owner's grant).

## The orders to part W8 (quoted from the rulings file, sha256 bd6f7e27d12bb4d7560831cc39c9bad1a7511b4721b5588381f7a80e69506998)

### S1-01

Decision (verbatim): W8 fix-up, rows W8-001, 002, 003, 004, 005, 006, 007, 013, 014, 015, 016, 017, 018; fields boundary_rationale and strongest_rejected_alternative only. Every sentence in which an RP pilcrow is the grammatical subject of opens/marks/begins/starts/divides/returns/turns or the reason a rival is set aside is rewritten so that the text signal (formula, departure or arrival clause, new grammatical subject, speaker change, time or place clause) is the agent, and the pilcrow is reported beside it with its tier and the words 'informs only'. A rival is set aside on its text reason. Change from the queue: the pilcrow note is phrased per row, not as one fixed string, because 13 or more rows carrying the same 7-word sequence would cross the ngram7 HARD gate at 10.

Your order (verbatim): Rewrite only the pilcrow-as-agent sentences in the 13 named rows as described; tag every rewritten claim with its tier; vary the pilcrow note per row so that no 7-word sequence recurs in 10 or more rows; spans, parent_collection, unit_type, confidence (except as S1-09 orders) and refs unchanged.

Exact spans (verbatim): ["W8-001..W8-007 boundary_rationale, strongest_rejected_alternative", "W8-013..W8-018 boundary_rationale, strongest_rejected_alternative"]

### S1-02

Decision (verbatim): W8 fix-up: every claim in boundary_rationale of all 18 W8 rows (W8-001..W8-018) carries a tier tag. A Greek wording read from the pinned RP or SBLGNT witness is tagged EXTRACTED (the tag W1-W3, W5-W7 and W9 use for a wording read from the witness; TRANSCRIBED is also accurate and is accepted); a reading of structure is INFERRED; MEASURED only for a count, offset or mark presence. Change from the queue: extended from S1's nine rows to all 18, because the rows S1 did not list carry a tag only on the pilcrow sentence and leave their Greek quotes and scene readings untagged.

Your order (verbatim): Add tier tags to every untagged claim in boundary_rationale; change no wording beyond the tag and the S1-01 rewrites; Greek bytes unchanged.

Exact spans (verbatim): ["W8-001..W8-018 boundary_rationale"]

### S1-09

Decision (verbatim): W8-005, W8-013, W8-014 and W8-015 go from high to medium unless the author names, with a tier tag, a formula, a place change or a time clause at the onset (for W8-014 the author may weigh the time clause 'ὅτε ἐσταύρωσαν' in rp:John.19.23; a pilcrow plus resumption, or a new actor in a continuing scene, does not carry high). No grade is raised anywhere. Change from the queue: no order for W8-017. Its strongest_rejected_alternative already reads '19:35 is a direct address to the readers and stands apart in voice ... with 19:35 disclosed as an aside; grade C reading recorded for 19:35', which is the disclosure the queue asks for; W8-017 changes only under S1-01. The 19:35 split question goes to Fable under S1-16.

Your order (verbatim): Regrade or name the tier-tagged onset signal, per row; record which in the row's boundary_rationale.

Exact spans (verbatim): ["W8-005, W8-013, W8-014, W8-015 confidence and boundary_rationale"]

### CWO-JOHN-01 (corpus-wide order)

Predicate (verbatim): `per sentence (split on [.;] with John.C.V and abbreviation dots protected as check_universals PROTECT does): re.search(r"\b(?:pilcrows?|paragraph marks?|signs?|chapter divisions?|verse divisions?)\b(?:(?![.;]).){0,60}?\b(?:opens?|opening|marks?|sets?|begins?|closes?|decides?|decided|drives?|divides?|tipped|tips|settles?)\b", s, re.I) and not re.search(r"\binform(?:s|ed|ing)?\b|\bdecides nothing\b|\bdoes not decide\b|\bnever decides\b|\bnot deciding\b|\bnot weighed\b|\brather than the driver\b", s, re.I)`

Fields (verbatim): boundary_rationale, strongest_rejected_alternative, device_notes; all 153 rows of the applied combined draft

Remedy (verbatim): each hit dispositioned by content: row_defect -> a fix-up order on that exact sentence (text signal as agent, pilcrow informs only); not a boundary claim or a noun use ('close side', 'mark inventory', 'close seam, opening the following unit' as a position) -> recorded, and added to TF-1 as a negative vector. Pre-ruled here: row_defect W8 (S1-01 rows), W3-006, W2-014, W2-017, W5-009; not a defect W1-004, W2-002, W3-001 ('opens the description of the pool', row-internal), W3 grade sentences ('with a pilcrow at the close side'), W4 '(close seam, opening the following unit)' parentheticals.

### CWO hits on your rows (MEASURED by the installed sweep on the pinned draft; dispositions from the coverage report)

Every `row_defect` hit must be gone from your rows after your revision. A `not_defect_recorded` or `kept` hit may stay; if a licensed rewrite touches its sentence, do not turn it into a defect.

- CWO-JOHN-01 `W8-001.boundary_rationale` row_defect: "EXTRACTED: an RP pilcrow at 18:12 stands at the close seam, where the cohort and officers become the subject and the binding begins."
- CWO-JOHN-01 `W8-001.strongest_rejected_alternative` row_defect: "Running on to 18:14 was also weighed and set aside, since the RP pilcrow at 18:12 opens a transfer to Annas with a new grammatical subject."
- CWO-JOHN-01 `W8-002.boundary_rationale` row_defect: "EXTRACTED: RP pilcrow at 18:15, where Peter and another disciple come into view, marks the close seam."
- CWO-JOHN-01 `W8-003.boundary_rationale` row_defect: "EXTRACTED: RP pilcrow at 18:19 begins the high priest's questioning, the close seam of this unit."
- CWO-JOHN-01 `W8-003.strongest_rejected_alternative` row_defect: "the narrator alternates scenes, and the RP pilcrows at 18:19 and 18:25 divide the alternation, so the denials sit in two units with the hearing between them."
- CWO-JOHN-01 `W8-004.boundary_rationale` row_defect: "EXTRACTED: RP pilcrow at 18:25 returns to Peter at the fire and marks the close seam."
- CWO-JOHN-01 `W8-005.strongest_rejected_alternative` row_defect: "Attaching 18:25-27 to 18:15-18 as one denial unit was weighed and set aside because the hearing at 18:19-24 stands between them in the text and the RP pilcrow at 18:25 marks the return."
- CWO-JOHN-01 `W8-006.strongest_rejected_alternative` row_defect: "18:32 comments on the words just spoken about execution, so it closes this exchange, and the RP pilcrow at 18:33 marks the indoor move."
- CWO-JOHN-01 `W8-007.strongest_rejected_alternative` row_defect: "A cut at the RP mid-verse pilcrow in 18:38 is the main rival: it would set the outdoor Barabbas exchange apart from the indoor dialogue."
- CWO-JOHN-01 `W8-013.boundary_rationale` row_defect: "EXTRACTED: RP pilcrow at 19:23 turns to the soldiers and marks the close seam."
- CWO-JOHN-01 `W8-013.strongest_rejected_alternative` row_defect: "Joining 19:19-22 to the garment scene was also weighed and rejected because the RP pilcrow at 19:23 and the change of actors divide them."
- CWO-JOHN-01 `W8-015.boundary_rationale` row_defect: "EXTRACTED: RP pilcrow at 19:28 opens the death scene and marks the close seam."
- CWO-JOHN-01 `W8-015.strongest_rejected_alternative` row_defect: "Running on to 19:30 was also weighed and rejected because the RP pilcrow and the TRANSITION at 19:28 open a new movement."
- CWO-JOHN-01 `W8-016.strongest_rejected_alternative` row_defect: "the TRANSITION and the RP pilcrow at 19:28 mark a new movement, and 19:27 already closes with a time phrase."
- CWO-JOHN-01 `W8-017.boundary_rationale` row_defect: "EXTRACTED: RP pilcrow at 19:38 opens the burial request and marks the close seam."

## Notes on your orders (orchestrator; they restate the orders, never widen them)

- S1-01: vary the pilcrow note per row (a pilcrow informs; the text signal is the agent) so that no run of seven words recurs in 10 or more rows; ngram7 at --gate 10 is the judge.
- S1-09: for each of W8-005, W8-013, W8-014 and W8-015 either lower confidence to "medium" or name the onset signal with its tier tag; record which in that row's boundary_rationale. Never raise.
- After your rewrite, the register member's mark_as_agent class reads 0 on every W8 row (the installed TF-1 predicate, the same as CWO-JOHN-01's).
- boundary_evidence_refs, span, parent_collection, unit_type and every unlicensed field stay as they are, so any verse your new prose cites must already be in that row's boundary_evidence_refs (the refs_mirror member must report no worklist entry on your rows).

## What you may change (the lander refuses any other difference)

A row may differ from its pinned value ONLY in these (row, field) pairs, each under its kind. Every other field of every row stays byte-identical as a JSON value. Rows not listed are not yours to change.

| row | field | kind | orders |
|---|---|---|---|
| W8-001 | boundary_rationale | free | S1-01, S1-02, CWO-JOHN-01 |
| W8-001 | strongest_rejected_alternative | free | S1-01, CWO-JOHN-01 |
| W8-002 | boundary_rationale | free | S1-01, S1-02, CWO-JOHN-01 |
| W8-002 | strongest_rejected_alternative | free | S1-01 |
| W8-003 | boundary_rationale | free | S1-01, S1-02, CWO-JOHN-01 |
| W8-003 | strongest_rejected_alternative | free | S1-01, CWO-JOHN-01 |
| W8-004 | boundary_rationale | free | S1-01, S1-02, CWO-JOHN-01 |
| W8-004 | strongest_rejected_alternative | free | S1-01 |
| W8-005 | boundary_rationale | free | S1-01, S1-02, S1-09 |
| W8-005 | confidence | conf_medium | S1-09 |
| W8-005 | strongest_rejected_alternative | free | S1-01, CWO-JOHN-01 |
| W8-006 | boundary_rationale | free | S1-01, S1-02 |
| W8-006 | strongest_rejected_alternative | free | S1-01, CWO-JOHN-01 |
| W8-007 | boundary_rationale | free | S1-01, S1-02 |
| W8-007 | strongest_rejected_alternative | free | S1-01, CWO-JOHN-01 |
| W8-008 | boundary_rationale | tags | S1-02 |
| W8-009 | boundary_rationale | tags | S1-02 |
| W8-010 | boundary_rationale | tags | S1-02 |
| W8-011 | boundary_rationale | tags | S1-02 |
| W8-012 | boundary_rationale | tags | S1-02 |
| W8-013 | boundary_rationale | free | S1-01, S1-02, S1-09, CWO-JOHN-01 |
| W8-013 | confidence | conf_medium | S1-09 |
| W8-013 | strongest_rejected_alternative | free | S1-01, CWO-JOHN-01 |
| W8-014 | boundary_rationale | free | S1-01, S1-02, S1-09 |
| W8-014 | confidence | conf_medium | S1-09 |
| W8-014 | strongest_rejected_alternative | free | S1-01 |
| W8-015 | boundary_rationale | free | S1-01, S1-02, S1-09, CWO-JOHN-01 |
| W8-015 | confidence | conf_medium | S1-09 |
| W8-015 | strongest_rejected_alternative | free | S1-01, CWO-JOHN-01 |
| W8-016 | boundary_rationale | free | S1-01, S1-02 |
| W8-016 | strongest_rejected_alternative | free | S1-01, CWO-JOHN-01 |
| W8-017 | boundary_rationale | free | S1-01, S1-02, CWO-JOHN-01 |
| W8-017 | strongest_rejected_alternative | free | S1-01 |
| W8-018 | boundary_rationale | free | S1-01, S1-02 |
| W8-018 | strongest_rejected_alternative | free | S1-01 |

Kinds: `conf_medium`: stays, or becomes "medium"; nothing else; `free`: reword as the order says; `tags`: tier tags only (add, retag or qualify a tag); prose outside the tags stays.

If an order cannot be followed as written, or a rewrite would leave a seam without ground, leave that field at its pinned value and report it under `blocked` with the measured evidence. Do not improvise and do not widen a licence.

## Triage baseline on your rows (MEASURED by the suite on the pinned draft)

```
{"W8-001": {"register:mark_as_agent": 2}, "W8-002": {"register:mark_as_agent": 1}, "W8-003": {"register:mark_as_agent": 2}, "W8-004": {"register:mark_as_agent": 1}, "W8-005": {"register:mark_as_agent": 1}, "W8-006": {"register:mark_as_agent": 1}, "W8-007": {"register:mark_as_agent": 1}, "W8-013": {"register:mark_as_agent": 2}, "W8-015": {"register:mark_as_agent": 2}, "W8-016": {"register:mark_as_agent": 1}, "W8-017": {"register:mark_as_agent": 1}}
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

## How you check your work (in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W8\work\`)

1. Copy `SP\John\writer\draft_rows_combined.jsonl` byte-identically to `work\rows_applied.jsonl` and replace your part's changed rows with your revised rows (same order, same line form).
2. RUN `run_validator_suite.py work\rows_applied.jsonl`: summary.hard_status GREEN, dead_members []; on your rows the triage counters meet the baseline rule above.
3. RUN `ngram7.py work\rows_applied.jsonl --gate 10 --full-ids`: GREEN, no offending gram.
4. RUN `check_tiling.py work\rows_applied.jsonl --range John.1.1-John.21.25`: GREEN, 879 of 879.
5. RUN `cwo_sweep_john.py work\rows_applied.jsonl` with stdout captured to `work\cwo.json`: on your rows no row_defect hit listed above remains, and no hit appears that is not listed above.
6. Write your part's rows to `work\slice_W8.jsonl` and RUN `_validate_writer_part_john.py work\slice_W8.jsonl --part W8 --book-index work\rows_applied.jsonl`: GREEN.
7. By a script file, on your rows: each changed (row, field) is in the licence table and holds its kind (you may import `fx1_licence.check(kind, old, new, spans)` from its pinned path to test this); every field not licensed is equal as a JSON value to the pinned row; each exact span named in an order is gone or changed as ordered.

## Deliverables

- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W8\fixup1_W8_rows.jsonl`: one JSON object per line, the FULL revised row for every row you changed (and only those), in the pinned rows' order, every untouched field byte-identical as a JSON value.
- `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W8\fixup1_W8_changes.json`:

```
{"attempt_id":"john_fixup1_W8_a1","execution_id":"john_fixup1_W8_a1#e1","rows_file_sha256":"<pinned rows digest>",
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
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx1\W8

## YOUR FINAL MESSAGE (OW-8 evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"john_fixup1_W8_a1","execution_id":"john_fixup1_W8_a1#e1",
 "sources":["<exact paths you read, with sha256>"],
 "outcome":{"changed":[{"what":"<row.field>","why":"<ruling id>"}]},
 "verification":[{"claim":"...","how":"<tool + argument, or the exact bytes read>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"ran no listing, no glob, no recursive search, read no transcript; read only the exact paths named",
 "rows_sha256":"<sha256 of fixup1_W8_rows.jsonl>","changes_sha256":"<sha256 of fixup1_W8_changes.json>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
