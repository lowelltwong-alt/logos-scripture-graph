# Task Handoff

## Task

- task_id: T1050
- title: Refresh the model roster to current Claude 5 and GPT-6 models
- phase: phase_0
- status: complete_pending_merge

## Agent

- agent_name: claude (claude-fable-5-2)
- mode: build
- stage: start
- updated_at: 2026-12-14T14:52:02+00:00
- handoff_id: 146f0c0d1f8cf8ba

## Files read

- AGENTS.md, CLAUDE.md, AI_FRONT_DOOR.md, docs/decisions/OWNER_DECISIONS_2026-12-09.md
- .ai/control/MODEL_ROSTER.md, .ai/control/current_focus.yaml, config/agents/model_routing.yaml, .github/CODEOWNERS
- Vendor pages read 2026-12-14: Anthropic model deprecations, OpenAI Codex models

## Files changed

- .ai/control/MODEL_ROSTER.md (profile picks, dates, sources note, changelog row)
- .ai/control/current_focus.yaml (model_roster_reeval_by)
- AGENTS.md (commit-trailer example model)
- .ai/tasks/T1050.task.yaml, .ai/handoffs/T1050/handoff.md, .ai/control/handoff_ledger.jsonl, .ai/control/roadmap_events.jsonl

## Decisions made

- Reasoner: Claude Fable 5.2 or Claude Opus 5.5, backup GPT-6.3 Astra. Executor: GPT-6.2 Sol in Codex, backup Claude Sonnet 5.5. Orchestrator: Claude Haiku 5.5, backup GPT-6 Luna.
- Routing policy (config/agents/model_routing.yaml) and the provider allowlist tiers are unchanged. "o-series" was removed from the OpenAI label only.
- The T420 cadence file and the T410 escalation policy still name Claude Opus 4.8. They were left as written; the roster now says to read those mentions as the rostered reasoner model.
- The roster is CODEOWNER-gated. This is a proposal: merging the pull request is the owner approval.

## Validation run

- command: python scripts/validate_all.py ; python scripts/agent/validate_handoffs.py ; python scripts/validate_task_scope.py --task-id T1050 ; python scripts/validate_control_plane.py
- result: handoffs, task scope, control plane and parallel execution safety (after commit) pass. validate_all.py reports three failing gates.
- failures: validate_t464_multi_model_decision_docket.py, validate_whole_bible_candidate_workflow.py and validate_t475_usfm_shadow_delta_gate.py --require-artifacts fail the same way on unchanged origin/main in a clean checkout; not caused by T1050. pytest was not run (no code changed).

## Known risks

- No fixed-task bench (roster checklist step 3) was run. Picks follow vendor documentation and what recent tasks in this repo used.
- current_focus.yaml still lists the old monthly routine id with "next 2026-07-04"; whether that routine still exists could not be checked from the repo.

## Open questions

- Should Fable or Opus be the single named reasoner primary? Both are listed because recent M8 books used each.

## Next agent instruction

Owner: review and merge the T1050 pull request, or edit the picks first. Next roster review is due 2027-01-14.

---

## Handoff refresh: final

- agent_name: claude
- mode: build
- updated_at: 2026-12-14T14:52:21+00:00
- handoff_id: ef7f5cbe45baac79

## Integration follow-up · Codex · 2026-12-23

Preserve current handoff and roadmap history alongside the T1050 roster events. GitHub Actions will validate this revision. Check the run for its exact commit before merging. The owner retains the merge decision.
