# Task Handoff

## Task

- task_id: T981
- title: M8 desktop lane - put the finished Romans in place of the lean Romans
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude (writer claude-opus-5-5 for the closed version, claude-opus-5-6 for the seven new passages; read by claude-opus-5-5, claude-fable-5-2, claude-sonnet-5-5 and claude-sonnet-5-6 for the closed version, and by claude-sonnet-5-6 for the seven new passages)
- mode: build
- stage: final
- updated_at: 2026-12-31T05:16:36+00:00
- handoff_id: e2c1125e57687b5f

## Files read

- the closed Romans record of the desktop campaign (84 passages), the 83 finished rows with the four approved changes, and the lean Romans files on `main` at 6452e4643b3f

## Files changed

- 2022 files added (12 of them record the four approved changes), 23 lean files moved to `sp_durable/Rom/lean_superseded/`, 2 replaced, 6 shared record files with lines added at the end, 1 progress entry, 1 shared checker
- shared checker: `.ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_quality_check.py`
- plan digest: 8716efb60ddb6b0d65e084a563a8c28c0abc0ff7f0bccbfdbe3d2a38ca3917e0
- `.ai/tasks/T981.task.yaml`, `.ai/handoffs/T981/handoff.md`, `ROADMAP_STATE.yaml`, `.ai/control/roadmap_events.jsonl`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/handoff_ledger.jsonl`

## Decisions made

- The finished Romans replaces the lean version (owner, 2026-12-09; confirmed on 2026-12-31).
- Romans 9:19-29 and Romans 11:16-24 each stay one passage (owner, 2026-12-22). Each had been two.
- Four changes to the breaks at 6:5-14, 8:9-17, 11:1-10 and 16:17-20 (owner, 2026-12-30). They turn 84 passages into 83.
- The closed version and the approved changes are kept apart as two layers, so the completion receipt still speaks only of the 84 passages that went through the closing checks.

## Validation run

- The 83 passages: every verse with words is covered once and in order, all ids are unique, and the whole-Bible map and the three registers agree with the rows. No fault found.
- All 23 lean files are in `sp_durable/Rom/lean_superseded/` with unchanged bytes. Every line that main had in the shared record files is still there, in the same order.
- 248 tests of the tools that built this change passed (91, 7, 84 and 66). They were run on two copies: `main` at a1c42d04, and the same copy with a test build of the repair of 32 books. Planted faults were found or refused.
- The plan was built again on a full copy of `main` at 6452e464, after the repair of 32 books, Matthew and Acts were merged. It writes 2,055 files and removes 21, and no file of that copy differed from main's own list.
- The repository's own checks were run on a full copy with that test build and this change: 135 of 139 passed. The same four fail without this change. The 5 test files that concern this campaign passed.
- Not run before opening: the automatic checks on GitHub.
- failures: none

## Known risks

- The two close readers read an earlier version with 86 passages. After that, two pairs of passages were joined (9:19-29 and 11:16-24), and no new pair of close readers read the 84.
- The 83 passages did not go through the closing checks again. One model wrote the seven new ones and a second model read them.
- Readers partly graded their own wording: some corrections use the words of the readers who had asked for them.
- All the models that wrote, read and judged come from one family, so their agreement is weaker evidence than that of independent readers. The closing receipt also records an owed transcript check as not met.
- The licence question on word data derived from outside sources is open (item ROM-FE-LATE-15). The word-by-word extracts themselves are left out.
- Ids M8-Rom-001 to M8-Rom-066 now mean other passages than they did in the lean version. Work that used the lean ids must be looked at again. The original-language sample in pull request 254 was made from the lean Romans.
- An older checker that is run by hand, checks/validate_exact_book_coverage.py, still asks for the empty verse Romans 16:25 and so reports 433 of 434 verses. The lean version passed it. The repository's automatic checks do not call it, and it is not changed here.
- No person has read the passages. They remain candidates.

## Open questions

- The licence question on derived word data (ROM-FE-LATE-15).
- The review of Romans planned for the end of the campaign has not been held.
- The original-language sample in pull request 254 used the lean Romans and needs a second look.

## Next agent instruction

Merge this pull request once its checks pass. Then look again at the Romans sample in pull request 254, and correct the statements listed in wrong_statements_known.json in a later repair.
