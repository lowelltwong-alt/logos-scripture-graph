# Task Handoff

## Task

- task_id: T680
- title: Lean per-book process for the M8 Bible chunking campaign
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2026-12-09T16:40:00+00:00
- handoff_id: ed1665af8b2debed

## Files read

- CLAUDE.md, AGENTS.md, AI_FRONT_DOOR.md, ROADMAP_STATE.yaml
- .ai/scratch/multi_model_bible_chunking/M8_fable/OWNER_EXECUTION_EFFICIENCY_2026-10-06.md
- .ai/scratch/multi_model_bible_chunking/M8_fable/CAMPAIGN_CLOSE_GATE.v1.md (item headings)
- .ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/_close_book.py (gate inventory)
- M8 book_chunks for all closed books; sp_durable writer/fixup rows for Isa, Jer, Song, Ezek, Dan, 1Cor
- origin/scratch/t423-m8-fable (PR #203, read only) for John's timeline and file counts
- docs/architecture/M9_BIBLE_CHUNKING_RESEARCH.md, M9_BOOK_INDEX.md
- data/raw/bible/eng-web/usfm/eng-web_usfm.zip (read only)

## Files changed

- .ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md (new)
- .ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_quality_check.py (new)
- .ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_close_book.py (new)
- .ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_quality_baseline_2026-12-09.json (new)
- tests/test_m8_lean_process.py (new)
- CLAUDE.md, AGENTS.md (M8 sections point to the lean process)
- ROADMAP_STATE.yaml, .ai/control/roadmap_events.jsonl, .ai/tasks/T680.task.yaml, this handoff

## Decisions made

- Owner chose "Lean M8 process" on 2026-12-09 over "Make M9 the main line" and "Keep current M8 process".
- Kept per book: raw-source check, writer, automated checks, one independent full-read review
  (different model from the writer), one fix pass and one confirm pass, six-gate mechanical close.
- Batched every five books: rolling 10% quality audit, scholar record, atlas, method proposals, status refresh.
- Dropped per book: spot reviews, repeated ruling rounds, boss audits, merged close lanes, Fable end packet,
  hash-pinned brief contracts, execution receipts, capture index, .pre_<hash> backups, stop-and-clear cycle.
- Heavier review returns (second blind reviewer, owner sign-off, PR review) when a second contributor joins.
- Owner chose two parallel lanes (A: Rom..Rev letters, 21 books; B: Hos..Mal then Matt, Mark, Luke, Acts, 16 books).
  lean_close_book.py gained --lane (gate G7) and --refresh-progress (rebuilds marathon_progress.yaml from book_chunks).
- M9 is treated as a coarser passage-level layer, not a replacement for M8. Not changed here.

## Validation run

- command: python -m pytest -q tests/test_m8_lean_process.py
- result: 10 passed
- command: python checks/lean_quality_check.py (all 28 books on main) and --book John on PR #203's tree
- result: every book has exact ordered WEB verse coverage; 41 unflagged open sentence ends across
  Num, Deut, Josh, Judg, Ezra, Neh, Esth, Job, Ps, Prov, Eccl, Jer, Ezek; John 0, 1Cor 0, Dan 0, Isa 0
- command: python scripts/validate_all.py; python -m pytest -q
- result: see PR description for the exact run on the final tree
- failures: on unmodified main, validate_t464_multi_model_decision_docket.py (campaign not finished) and
  validate_whole_bible_candidate_workflow.py (stale M7_sol model_manifest digest) already fail. Not in scope.

## Known risks

- The open-end check is a WEB-English heuristic. Hebrew cola and Greek clauses are judged by the reviewer only.
- Many of the 41 open ends are deliberate (speech introductions, list headings, the Ps 136 refrain) but they
  are not flagged as continuations, which the chunking principle requires. The first batch audit rules on them.
- RESUME_PROMPT_CURRENT.md on the M8 branch (PR #203) still describes the old ladder for Romans. CLAUDE.md and
  AGENTS.md now override it for new books; refresh the resume prompt after #203 merges.
- The pace estimate (3-4 months for 37 books) is an estimate, not a measurement.

## Open questions

- Whether to finish M9's three remaining books (1Chr, 2Chr, Ezra) in a separate task.

## Next agent instruction

Start lane A at Romans and lane B at Hosea under LEAN_BOOK_PROCESS.v1.md once PR #203 (John close) has merged. After the fifth lean book,
run the first batch audit, starting with the open ends in checks/lean_quality_baseline_2026-12-09.json.
