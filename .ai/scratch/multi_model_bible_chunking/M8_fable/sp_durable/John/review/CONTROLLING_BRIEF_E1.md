# CONTROLLING-AGENT RULINGS (round 1, execution #e1): John, S1's findings, the tool fixes and the fix-up wave's scope (M8_fable, OW-36 queue)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Gospel according to John, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (primary), SBLGNT (secondary) and the World English Bible, verify quotations byte-for-byte, and rule on proposed reading-unit boundaries and on review findings. The material is ancient scripture and its translation; the task is textual and literary review.

`SP` = `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`

## AUTHORITY (OW-36; it also travels in your launch message)

The owner authorized this Opus orchestration and its subagents for six books: 1 Corinthians, John, Romans,
Revelation, Hebrews and Matthew. The owner's answer, verbatim: "Your six-book queue (Recommended)". authorization_ref
`lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue`; verify in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines
3412-3434 only. You run on claude-opus-5-5 in the controlling agent's (Fable's) role, as a recorded grader_fallback
(OW-25): a recorded downgrade, not an equivalence. Your rulings go to Fable's end-of-campaign review (OW-28). You read
files under the worktree and write only under your OUT directory; the orchestrator lands your deliverable. You never run
git, never write a receipt and never touch the registry.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_ctl1` already exists. Write your deliverable directly to
`C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_ctl1\john_controlling_agent_rulings_r1_e1.v1.json`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A
shell wildcard is a glob. Private scratch goes in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_ctl1\work\`, created with os.makedirs(exist_ok=True) and never
tested first.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No listing, no glob,
no recursive search. State in your final message that you ran no listing and no glob.

**FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`,
`M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or
`comparison\`; every other book's directory under SP; the writers' and S1's OUT directories, receipts, final messages
and evidence notes; every `*_attempt_receipts.jsonl`; transcripts. Nothing from another book passes as John's
(E-65).

**Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` and run `python -B`. Never run any tool not marked RUN below. Never pass `--write`. Never edit any file under the
worktree.

## Your role

You are the CONTROLLING AGENT for John. Attempt `john_controlling_rulings_r1_a1`, execution `john_controlling_rulings_r1_a1#e1` (first execution). You authored none of
the rows, the strategy, the tools or the S1 review. S1, a distinct checker, landed on the combined writer draft:
verdict fit_with_changes, 16 findings (2 major, 9 minor, 5 note). The orchestrator's queue proposes a ruling for each finding,
for S1's open questions and for the gate. The orchestrator proposes; you rule. You may adopt, change or reject any
proposal, and you may add an id only for a defect you find in the bytes.

## PINNED INPUTS

These are the sha256 digests as this brief was built. Record the digest of each input as you read it; a mismatch is a
hard stop: report it and stop.

| input | sha256 |
|---|---|
| `SP\John\review\john_controlling_agent_queue_e1.v1.json` | `ab1125cb50cf6fab3045f6171e5997c37a18fafd84ce09010fca642c7de26298` |
| `SP\John\review\john_writer_wave_spot_review_S1.json` | `237f8dace9d8174465f630daeb36b04059d4a440148aa071786b56c03f89dd8b` |
| `SP\John\review\BRIEF_S1.md` | `fca239ac623bc4cb827b86da86c0cbf6f37c4f6b33aa05dbef95c48b1b059e9d` |
| `SP\John\book_strategy_John.md` | `c56b8e60982ba7b2ce90cbdb6e9627ad09a3b0afd7411b88e62a8b8eabef5dbf` |
| `SP\John\strategy_plan_John.json` | `84be6f41d6169b9b8658c7defa020dfbd1a574afe6102d7b5ad46db5ccd3667d` |
| `SP\John\tools\TOOLKIT.md` | `0c4a72bf0f0e9c1b76c3910e53c412a4f4a81be4019490c7bbc053e0f0160f49` |
| `SP\John\writer\draft_rows_combined.jsonl` | `6ac79882d151e4f997cca29f898837bf08d15081c5387e50f7fc370b29e644b0` |
| `SP\John\writer\draft_rows_combined.report.json` | `ef450953b2b055f6869332bce4c3238613ef9a096be2b8a460e29449938058a9` |
| `SP\John\John_rp.txt` | `8e426d949d31c8a6a3d036ee3e18393aa5b9890d64ab5f73b95ae350a30965b1` |
| `SP\John\John_sbl.txt` | `b6ee7075a4634b09ac06de69ae753f97f8d68c2da37d84f184e5396144c30194` |
| `SP\John\John_web_clean.txt` | `d05ef3d3f5081ab96f1a2f0f107f87ba5d7386776b8e142c7f6b207064043501` |
| `SP\John\john_device_inventory.json` | `e87fa3e45efe73937d7fd6774a7c27a45ae827b61d2fa2a7ca4e2957c3ecfb4e` |
| `SP\John\pmarks_John.json` | `4ad334ef40c71e4c9b16d4aa1ff8444539d941bc9f0266f52b07755217c098eb` |
| `SP\John\tools\ngram7.py` | `25b318f44ca8bf68468f565187b71e5f9bf97ef14308beb602c9b6f90327c1e5` |
| `SP\John\tools\run_validator_suite.py` | `59d7db369247643d1f71093f798b84c283ca437a7d4e4e6ad7c5ad23508645fa` |
| `SP\John\tools\check_universals.py` | `227c5445e98742e01670a6dd32c05c3482a5f87ab9b25543014c2d7e5d5c84de` |
| `SP\John\tools\check_register.py` | `a15e558b89e2a3f0d669a02b7df8b0b182312eb10372f0b3f6cbe19c29dd5cb7` |
| `SP\John\tools\check_refs_mirror.py` | `be69573ab1044cafaa3c3ae54403b709ca8aac6cf993396710de1ba6d244377c` |
| `SP\John\writer_lanes\_validate_writer_part_john.py` | `e8bcea89485e39627b39bb04e9f176d3133aad6db95040ddad1467803c9a4a1f` |
| `SP\John\tools\check_marks.py` | `843f121c00d8480fda146defeb55c0c49af5f8e09c126b0aaf19bb4b239f3a40` |
| `SP\John\tools\cap_sweep.py` | `30d4391087b59f2ad4c2fc9648260a66d4f1f3bf7aa3c16c02928edf376522b3` |
| `SP\John\tools\citation_sweep.py` | `dec3ab33e8efeab154794dcd33ec9c2da8f59b0410a488b871969ff62b9eb81b` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `d3d06fe6e9c3a6e0c8431f395879d4ced2cf5502a6a8500683f1be7572cc2478` |

How you may use each input:

- `SP\John\review\john_controlling_agent_queue_e1.v1.json`: READ in full. The items you rule on.
- `SP\John\review\john_writer_wave_spot_review_S1.json`: READ new_findings, ngram7, flags, confidence and unresolved_uncertainty in full; the rest where you check a fact.
- `SP\John\review\BRIEF_S1.md`: READ where you check what S1 was asked.
- `SP\John\book_strategy_John.md`: READ sections 6, 7, 8 and 11 in full; the rest where you check a fact. BINDING.
- `SP\John\strategy_plan_John.json`: READ where you check a fact.
- `SP\John\tools\TOOLKIT.md`: READ where you check a tool contract. Where it and a tool's code differ, the code is the contract.
- `SP\John\writer\draft_rows_combined.jsonl`: READ where you check a fact (the rows S1 reviewed).
- `SP\John\writer\draft_rows_combined.report.json`: READ where you check a fact. Its per_check.greek_normalize_dryrun is a truncated JSON string (an orchestrator defect, disclosed in CYCLE_STATE); the measured values are ok=1084 fixed=0 defects=0, which S1 reproduced.
- `SP\John\John_rp.txt`: READ where you check bytes (Robinson-Pierpont Byzantine text, the primary witness).
- `SP\John\John_sbl.txt`: READ where you check bytes (SBLGNT, the secondary witness, signs kept).
- `SP\John\John_web_clean.txt`: READ where you check bytes (WEB).
- `SP\John\john_device_inventory.json`: READ where you check a device class or key.
- `SP\John\pmarks_John.json`: READ where you check a mark.
- `SP\John\tools\ngram7.py`: READ; you may RUN it on a private copy in your OUT\work (it writes nothing).
- `SP\John\tools\run_validator_suite.py`: READ ONLY - NEVER RUN.
- `SP\John\tools\check_universals.py`: READ ONLY - NEVER RUN.
- `SP\John\tools\check_register.py`: READ ONLY - NEVER RUN.
- `SP\John\tools\check_refs_mirror.py`: READ ONLY - NEVER RUN.
- `SP\John\writer_lanes\_validate_writer_part_john.py`: READ ONLY - NEVER RUN.
- `SP\John\tools\check_marks.py`: READ ONLY - NEVER RUN.
- `SP\John\tools\cap_sweep.py`: READ ONLY - NEVER RUN.
- `SP\John\tools\citation_sweep.py`: READ ONLY - NEVER RUN.
- `SP\campaign\grader_models.v1.json`: READ. The OW-25 fallback model and its statement.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 only (OW-36, the owner's grant).

## What to rule on

**Every** item in the queue: S1-01, S1-02, S1-03, S1-04, S1-05, S1-06, S1-07, S1-08, S1-09, S1-10, S1-11, S1-12, S1-13, S1-14, S1-15, S1-16, S1-ROUTING, U-UNIVERSALS-COUNT, U-SCRUTINY-LIST, U-SEAM-EDGES, U-E19-S1, GATE-E1. One ruling per id; no id may be missing.

- Nothing here may weaken a HARD gate without saying so in words. A tool change that narrows what a HARD member
  counts must state why it cannot hide a real defect, and name the fixture that proves it.
- A class ruling that orders a sweep names its predicate and its fields exactly, in corpus_wide_orders, so the
  orchestrator runs it as its own sweep with its own coverage report (E-18).
- A fix-up order names the part, the rows and the exact spans or fields; the fix-up author changes nothing else.
- No ruling adjudicates a divided reading, selects a textual reading or source tradition, or settles a contested
  interpretation (for example the placement of 7:53-8:11, the 5:3b-4 difference, the 14:31/15:1 aporia or the speech extent at 3:16-21 and 3:31-36) in a boundary. Where a finding touches
  one, say so and route it to Fable's end review.
- Readiness wording you prescribe for S2 takes an ACCEPT form, with no red, reject*, blocker*, refut*, unfit or 'not
  fit'.
- **GATE-E1:** set `tool_fixes_before_fixup`, `fixup_may_launch`, `fixup_parts`, `s2_conditions` and
  `primaries_may_launch`. The primaries are the two blind lanes plus the ORIGINAL_LANGUAGE_OR_VERSIONAL lane
  (book strategy section 11, lens count 3).

## Deliverable: `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_ctl1\john_controlling_agent_rulings_r1_e1.v1.json`

```
{"attempt_id":"john_controlling_rulings_r1_a1","execution_id":"john_controlling_rulings_r1_a1#e1",
 "inputs_ruled_on":[{"path":"SP\\...","sha256":"<digest of the bytes you read>"}],
 "rulings":[{"id":"<queue id>","ruling":"ratify|ratify_with_changes|reverse|adopt|reject|close|keep_open|defer|amend|hold|cut","decision":"...",
             "reason":"...","evidence":["<exact path + ref or bytes>"],
             "orders":[{"to":"orchestrator|tool_fix|author_fixup:W<n>|s2|primaries|fable_end_review","order":"...","exact_spans":["..."]}]}],
 "corpus_wide_orders":[{"id":"CWO-JOHN-NN","predicate":"<exact>","fields":"<exact>","remedy":"...","coverage_report":"..."}],
 "gate":{"tool_fixes_before_fixup":["..."],"fixup_may_launch":false,"fixup_parts":["W<n>"],"s2_conditions":["..."],"primaries_may_launch":false},
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}]}
```

## Budget

Rule from the queue, S1's deliverable and the strategy; open rows, bytes and tools only where you check a fact. Keep to
roughly 50 tool calls. Report exactly what you ran and what it returned.

## Efficiency contract

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_ctl1

## YOUR FINAL MESSAGE (OW-8 evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"john_controlling_rulings_r1_a1","execution_id":"john_controlling_rulings_r1_a1#e1",
 "sources":["<exact paths you read>"],
 "outcome":{"changed":[{"what":"<your deliverable>","why":"..."}]},
 "verification":[{"claim":"...","how":"<tool + argument, or the exact bytes read>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"ran no listing, no glob, no recursive search, read no transcript; read only the exact paths named",
 "ruling_count":0,"deferred":[],"deliverable_sha256":"<sha256 of the deliverable bytes>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
