# CONTROLLING-AGENT RULINGS (round 2, execution #e1): John, S2's required changes, the class rulings and the next fix-up wave's scope (M8_fable, OW-36 queue)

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

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_ctl2` already exists. Write your deliverable directly to
`C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_ctl2\john_controlling_agent_rulings_r2_e1.v1.json`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A
shell wildcard is a glob. Private scratch goes in `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_ctl2\work\`, created with os.makedirs(exist_ok=True) and never
tested first.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No listing, no glob,
no recursive search. State in your final message that you ran no listing and no glob.

**FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`,
`M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or
`comparison\`; every other book's directory under SP; the writers', the fix-up authors', S1's and S2's OUT
directories, receipts, final messages and evidence notes; every `*_attempt_receipts.jsonl`; transcripts. Nothing from
another book passes as John's (E-65).

**Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` and run `python -B`. Never run any tool not marked RUN below. Never pass `--write`. Never edit any file under the
worktree.

## Your role

You are the CONTROLLING AGENT for John, round 2. Attempt `john_controlling_rulings_r2_a1`, execution `john_controlling_rulings_r2_a1#e1` (first execution). You authored
none of the rows, the strategy, the tools, the round-1 rulings or the reviews. S2, a fresh distinct checker, read
the FIXUP-1 applied rows and recorded readiness fit_with_changes: 1 changes
required and 10 new findings (1 blocker, 1 major, 3 minor, 5 note). The orchestrator's queue proposes a ruling for each finding and for the
gate. The orchestrator proposes; you rule. You may adopt, change or reject any proposal, and you may add an id only for a
defect you find in the bytes. The round-1 rulings in `john_controlling_agent_rulings_r1_e1.v1.json` stand unless you amend one by id, in words.

## PINNED INPUTS

These are the sha256 digests as this brief was built. Record the digest of each input as you read it; a mismatch is a
hard stop: report it and stop.

| input | sha256 |
|---|---|
| `SP\John\review\john_controlling_agent_queue_e2.v1.json` | `1e2456833f85e8794e5ed7765765737136be08e7afecc3f5d3fbc180e38dc193` |
| `SP\John\review\john_fixup_wave_review_S2.json` | `d2ef46a718670bbe1f53a213119b34c13dfb63749c359693c87f85dedbf68cf5` |
| `SP\John\review\BRIEF_S2.md` | `7d529727e10cb340d36e77183249b31436a7029efebb3191447688a53ee81c20` |
| `SP\John\review\john_controlling_agent_rulings_r1_e1.v1.json` | `bd6f7e27d12bb4d7560831cc39c9bad1a7511b4721b5588381f7a80e69506998` |
| `SP\John\review\tool_fixes\s2_receipt_extract.v1.json` | `4ea0481b2974277649771944519a1f8ef859a25aedb631c1040bacf6641bb13a` |
| `SP\John\fixup\draft_rows_fixup1_applied.jsonl` | `5fd13617982e7c496313a684004479efde9e8879564f7132ef14a88242ca3cc7` |
| `SP\John\fixup\draft_rows_fixup1_applied.manifest.json` | `e0e2075b575b1fcb072bb6dab7a847b7d3123e37b5607f5853f4852b261cf6c6` |
| `SP\John\review\cwo_john_post_fixup1_report.v1.json` | `f4ebb41c2a378f7c425fbb1bc007b02dca6bd2c2e111596b0a38260191853fb7` |
| `SP\John\review\cwo_sweep_john.py` | `649b6c84a7eaaa909f2630e752161d9e58f7c127112c623d1bee72d7544e7b15` |
| `SP\John\book_strategy_John.md` | `c56b8e60982ba7b2ce90cbdb6e9627ad09a3b0afd7411b88e62a8b8eabef5dbf` |
| `SP\John\strategy_plan_John.json` | `84be6f41d6169b9b8658c7defa020dfbd1a574afe6102d7b5ad46db5ccd3667d` |
| `SP\John\tools\TOOLKIT.md` | `0c4a72bf0f0e9c1b76c3910e53c412a4f4a81be4019490c7bbc053e0f0160f49` |
| `SP\John\John_rp.txt` | `8e426d949d31c8a6a3d036ee3e18393aa5b9890d64ab5f73b95ae350a30965b1` |
| `SP\John\John_sbl.txt` | `b6ee7075a4634b09ac06de69ae753f97f8d68c2da37d84f184e5396144c30194` |
| `SP\John\John_web_clean.txt` | `d05ef3d3f5081ab96f1a2f0f107f87ba5d7386776b8e142c7f6b207064043501` |
| `SP\John\john_device_inventory.json` | `e87fa3e45efe73937d7fd6774a7c27a45ae827b61d2fa2a7ca4e2957c3ecfb4e` |
| `SP\John\pmarks_John.json` | `4ad334ef40c71e4c9b16d4aa1ff8444539d941bc9f0266f52b07755217c098eb` |
| `SP\John\tools\ngram7.py` | `25b318f44ca8bf68468f565187b71e5f9bf97ef14308beb602c9b6f90327c1e5` |
| `SP\John\tools\run_validator_suite.py` | `1d2376fee9e77a21ad1bb4198ec31b612cf9ccc6e07e9dc0fd0e535a8da99c92` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `d3d06fe6e9c3a6e0c8431f395879d4ced2cf5502a6a8500683f1be7572cc2478` |

How you may use each input:

- `SP\John\review\john_controlling_agent_queue_e2.v1.json`: READ in full. The items you rule on.
- `SP\John\review\john_fixup_wave_review_S2.json`: READ changes_required, new_findings, ruled_findings, carried_items, unresolved_uncertainty_bearing and unresolved_uncertainty in full; the rest where you check a fact.
- `SP\John\review\BRIEF_S2.md`: READ where you check what the review was asked.
- `SP\John\review\john_controlling_agent_rulings_r1_e1.v1.json`: READ in full. The standing rulings, corpus-wide orders and gate; they stand unless you amend them by id in words.
- `SP\John\review\tool_fixes\s2_receipt_extract.v1.json`: READ where you check a licence (the FIXUP-1 allowed-change maps are inlined in its launch rows).
- `SP\John\fixup\draft_rows_fixup1_applied.jsonl`: READ where you check a fact (the rows under review).
- `SP\John\fixup\draft_rows_fixup1_applied.manifest.json`: READ where you check a fact.
- `SP\John\review\cwo_john_post_fixup1_report.v1.json`: READ where you check a CWO classification.
- `SP\John\review\cwo_sweep_john.py`: READ; you may RUN it on a private copy with --out under your OUT\work only (it writes --out and nothing else).
- `SP\John\book_strategy_John.md`: READ sections 6, 7, 8 and 11 in full; the rest where you check a fact. BINDING.
- `SP\John\strategy_plan_John.json`: READ where you check a fact.
- `SP\John\tools\TOOLKIT.md`: READ where you check a tool contract. Where it and a tool's code differ, the code is the contract.
- `SP\John\John_rp.txt`: READ where you check bytes (Robinson-Pierpont Byzantine text, the primary witness).
- `SP\John\John_sbl.txt`: READ where you check bytes (SBLGNT, the secondary witness, signs kept).
- `SP\John\John_web_clean.txt`: READ where you check bytes (WEB).
- `SP\John\john_device_inventory.json`: READ where you check a device class or key.
- `SP\John\pmarks_John.json`: READ where you check a mark.
- `SP\John\tools\ngram7.py`: READ; you may RUN it on a private copy in your OUT\work (it writes nothing).
- `SP\John\tools\run_validator_suite.py`: READ ONLY - NEVER RUN.
- `SP\campaign\grader_models.v1.json`: READ. The OW-25 fallback model and its statement.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 only (OW-36, the owner's grant).

## What to rule on

**Every** item in the queue: S2-01, S2-02, S2-03, S2-04, S2-05, S2-06, S2-07, S2-08, S2-09, S2-10, GATE-E2. One ruling per id; no id may be missing.

- Nothing here may weaken a HARD gate without saying so in words. A tool change that narrows what a HARD member
  counts must state why it cannot hide a real defect, and name the fixture that proves it.
- A class ruling that orders a sweep names its predicate and its fields exactly, in corpus_wide_orders (new ids continue
  after the round-1 ids), so the orchestrator runs it as its own sweep with its own coverage report (E-18). A widened
  predicate states what it adds over the round-1 predicate and how its false positives are classified.
- A fix-up order names the part, the rows and the exact spans or fields; the fix-up author changes nothing else. Where an
  order needs a field or a ref element outside the round-1 licence, the ruling licenses it in words.
- No ruling adjudicates a divided reading, selects a textual reading or source tradition, or settles a contested
  interpretation (for example the placement of 7:53-8:11, the 5:3b-4 difference, the 14:31/15:1 aporia or the speech extent at 3:16-21 and 3:31-36) in a boundary. Where a finding touches
  one, say so and route it to Fable's end review.
- Readiness wording you prescribe for the next check takes an ACCEPT form, with no red, reject*, blocker*, refut*, unfit
  or 'not fit'.
- **GATE-E2:** set `tool_fixes_before_fixup`, `fixup_may_launch`, `fixup_parts`, `s2_conditions` and
  `primaries_may_launch`. The key `s2_conditions` keeps its round-1 name so the tools that read it still work; in this
  round it holds the conditions the next fresh distinct check, S3, tests on the next applied rows.

## Deliverable: `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_ctl2\john_controlling_agent_rulings_r2_e1.v1.json`

```
{"attempt_id":"john_controlling_rulings_r2_a1","execution_id":"john_controlling_rulings_r2_a1#e1",
 "inputs_ruled_on":[{"path":"SP\\...","sha256":"<digest of the bytes you read>"}],
 "rulings":[{"id":"<queue id>","ruling":"ratify|ratify_with_changes|reverse|adopt|reject|close|keep_open|defer|amend|hold|cut","decision":"...",
             "reason":"...","evidence":["<exact path + ref or bytes>"],
             "orders":[{"to":"orchestrator|tool_fix|author_fixup:W<n>|s3|primaries|fable_end_review","order":"...","exact_spans":["..."]}]}],
 "corpus_wide_orders":[{"id":"CWO-JOHN-NN","predicate":"<exact>","fields":"<exact>","remedy":"...","coverage_report":"..."}],
 "gate":{"tool_fixes_before_fixup":["..."],"fixup_may_launch":false,"fixup_parts":["W<n>"],"s2_conditions":["..."],"primaries_may_launch":false},
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}]}
```

## Budget

Rule from the queue, S2's deliverable, the round-1 rulings and the strategy; open rows, bytes and tools only where you
check a fact. Keep to roughly 40 tool calls. Report exactly what you ran and what it returned.

## Efficiency contract

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_ctl2

## YOUR FINAL MESSAGE (OW-8 evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"john_controlling_rulings_r2_a1","execution_id":"john_controlling_rulings_r2_a1#e1",
 "sources":["<exact paths you read>"],
 "outcome":{"changed":[{"what":"<your deliverable>","why":"..."}]},
 "verification":[{"claim":"...","how":"<tool + argument, or the exact bytes read>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"ran no listing, no glob, no recursive search, read no transcript; read only the exact paths named",
 "ruling_count":0,"deferred":[],"deliverable_sha256":"<sha256 of the deliverable bytes>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
