# Task Handoff

## Task

- task_id: T988
- title: M8: remove wording that cast doubt on Scripture, with public record and rules
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2027-01-01T15:15:24Z
- handoff_id: 7414667e196fa4a2

## Files read

- the six passages, the combined map, the shared lists, the two planning notes, the campaign guide, `AGENTS.md` and the control files as the T987 pull request leaves them
- the results of the full search and of the second reading

## Files changed

- `.ai/control/PROJECT_STATUS.md`
- `.ai/control/handoff_ledger.jsonl`
- `.ai/control/roadmap_events.jsonl`
- `.ai/handoffs/T988/handoff.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/atlas_candidate_feed.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/1Kgs/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/2Kgs/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Ezek/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Job/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/1Kgs.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/2Kgs.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/frontier_escalation_queue.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/low_confidence_register.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/scripture_wording_SW001_2027-01-01.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/whole_bible_chunk_map.jsonl`
- `.ai/tasks/T988.task.yaml`
- `AGENTS.md`
- `ROADMAP_STATE.yaml`
- `docs/bible-chunking-campaign/README.md`
- `docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULES.md`
- `docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md`

## Decisions made

- Twelve wordings in six passages of 1 Kings, 2 Kings, Ezekiel and Job no longer call a biblical account "legend" or "mythic". The combined map and the shared lists follow.
- The two planning notes the word came from are corrected in 7 places.
- A public record treats entries SW-001 to SW-008 as major issues and summarizes the milder and older wordings. It includes cases that are found but not yet fixed.
- The owner's rules are published, and `AGENTS.md` and the campaign guide point to them.
- No verse division, verse, confidence label or passage count changes.

## Validation run

- The repository's own checks (`scripts/validate_all.py`, 139 checks) on a full copy of `main` at 0a6dd4756986, before and after this change: 135 pass in both, and the same four fail in both, in a copy without git and without some record folders.
- The campaign's checks for the four books (29 checks): 9 pass in both and the same 20 fail in both, for older reasons that this change does not touch.
- The whole test suite (235 test files), before and after: 191 pass in both and the same 44 fail in both, in a copy without git and without generated data. No test fails that passed before.
- The repeated-wording count (runs of seven words shared by ten or more decisions, all fields): none is new in the four books.
- Not run before the pull request: the automatic checks on GitHub.

## Known risks

- More wordings of the same kind are listed in the public record as found and not yet fixed. They wait for the owner's decision.
- The automatic check named in rule 9 is not part of this change.
- AI models wrote and read the new wording. No person has reviewed it.

## Open questions

- Whether to apply the drafted wording for entries SW-002 to SW-010.

## Next agent instruction

Merge this pull request once its checks pass.
