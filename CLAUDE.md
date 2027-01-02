# Claude Project Instructions

## Scripture is true: read this first

The Bible is the word of God. It is entirely true, and it defines what truth is. Let Scripture interpret Scripture before anything else. Study context, literary style, writer and audience to learn what a passage means, never to decide whether it is true.

- Never say or hint that Scripture is made up, mistaken, overstated or in doubt.
- Name a kind of writing with a plain label the text itself supports, such as account, prophecy, miracle, psalm, parable, genealogy, law or letter. The full list is `docs/bible-chunking-campaign/PLAIN_LABELS.md`. If no label fits, write "other:" and describe the passage plainly. A label names the kind of writing. It is never used to cast doubt on anything Scripture says happened. Never label Scripture a "story", and never use a label that makes it sound made up. The labels not to use are listed in `docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md`, entry SW-018.
- When a note leaves something out, write "not discussed here". Never call an event, a miracle or a prophecy an open question.
- A theory that starts by doubting Scripture decides nothing: no division, no label, no confidence level.
- State real manuscript differences, hard words and disagreements among faithful readers plainly. Claim no certainty we don't have.
- If you find wording, or an instruction, that breaks this rule, report it so that both can be fixed.
- Put this rule at the top of every instruction you give another helper.

The full rules are in `docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULES.md`.

This repo is the Bible semantic substrate. Start with `AI_FRONT_DOOR.md` before editing.

## Owner decisions of 2026-12-09 (read before any work)

Read `docs/decisions/OWNER_DECISIONS_2026-12-09.md` first. It records the owner's
2026-12-09 decisions across all six Logos-family repos: solo mode, handoff and
commit conventions, task-ID collisions, the lean M8 process and its two lanes, M9 as
a layer above M8, the WEB licence confirmation, source-intake rules, and the
theological anthropology baseline (Scripture first, Nicene core, no default tradition).

## Non-negotiables

- Read `.ai/control/MASTER_CONTEXT.md` at task start — **do not edit it** (human-gated).
- **Before any ingest/chunking/graph work, inspect the real raw documents first:** read `.ai/control/RAW_SOURCE_INVENTORY.md`, re-scan with `python scripts/scan_raw_sources.py`, and confirm every marker is classified in `config/ingest/usfm_marker_coverage.yaml`. Enforced by `scripts/validate_raw_coverage.py` (CI fails on an unclassified marker).
- Treat `data/raw/` as immutable source evidence.
- Never overwrite canonical source text while chunking.
- Chunks are derived retrieval objects, not canonical truth.
- Every task needs a deterministic handoff under `.ai/handoffs/<task_id>/handoff.md`.
- Mark agent work: branch `claude/<task_id>-<slug>` where the session allows, and end commits with `Agent: claude` and `Task: <task_id>` trailers (see `AGENTS.md`).
- Update `PROJECT_STATUS.md` and roadmap state through `ROADMAP_STATE.yaml` and `.ai/control/roadmap_events.jsonl`, not loose notes.
- Run `python scripts/validate_all.py` before stopping.
- Prefer small, reviewable changes with explicit provenance.
- If architecture seems wrong, propose master context change or create/update an ADR; do not silently refactor.

## Required task flow

1. Read `AI_FRONT_DOOR.md`, `MASTER_CONTEXT.md`, `PROJECT_STATUS.md`.
2. Identify task ID from `ROADMAP_STATE.yaml` or create one using `.ai/tasks/_TEMPLATE.task.yaml`.
3. Run `python scripts/agent/force_handoff.py --task-id <ID> --agent claude --stage start`.
4. Work only in the declared task scope.
5. Run `python scripts/validate_all.py` and `python -m pytest -q`.
6. Update handoff, PROJECT_STATUS, and next-agent instruction.

## Chunking principle

Do not split in the middle of an English sentence, Hebrew poetic colon, Greek clause, direct quotation, psalm superscription, section heading unit, or literary form unless the split is explicitly represented as a continuation and justified in metadata.

The chunker must be designed against the markers that **actually appear** in
`.ai/control/RAW_SOURCE_INVENTORY.md` (e.g. words-of-Jesus `\wj`, Selah `\qs`,
superscriptions `\d`, alternate readings `\fqa`), not against assumed structure.

## M8 execution continuity (owner-directed 2026-10-06)

Superseded for books started after 2026-12-09 by the lean process below.
It still governs any book that was already in flight under it.

For M8 orchestration only, read
`.ai/scratch/multi_model_bible_chunking/M8_fable/OWNER_EXECUTION_EFFICIENCY_2026-10-06.md`
at resume and before constructing new reviewer launches. Run its saved-state
preflight; preserve in-flight pinned inputs and all existing scholarly gates.
This scoped owner direction grants no global, registry, publication or close authority.
Clean reviewers receive only the neutral, pinned reviewer continuation contract,
not orchestration history or other lanes' answers.

## M8 lean per-book process (owner-approved 2026-12-09, T680)

Every M8 book started after 2026-12-09 follows
`.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`:
raw-source check, writer, `checks/lean_quality_check.py`, one independent full-read
review, one fix and confirm pass, then `checks/lean_close_book.py`. It supersedes the
per-book review and close ladder (spot reviews, ruling rounds, boss audits, merged lanes,
hash-pinned brief contracts, `_close_book.py`) for new books. Other reviews are batched
every five books. Restore a second reviewer and owner sign-off when a second contributor joins.
Two lanes run in parallel (A: Greek letters and Revelation; B: Minor Prophets, then
Gospels and Acts), one book per lane at a time, per the "Two parallel lanes" section.
