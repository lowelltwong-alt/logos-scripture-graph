# M8-CAMPAIGN handoff

This task file gives M8 campaign pull requests an explicit scope.

`scripts/validate_all.py` picks the task-scope gate from the `.ai/tasks/*.task.yaml` files a pull request changes. M8 pull requests used to change none, so the gate fell back to T417, whose scope rejects every `M8_fable/` path.

## Procedure for each M8 pull request

1. Set `last_checkpoint` in `.ai/tasks/M8-CAMPAIGN.task.yaml` to the book, the count and the closing commit, for example `Romans CLOSED 30/66 at <sha>`.
2. Keep every changed path inside `scope.allowed_paths`.

## Scope

- Allowed: `.ai/scratch/multi_model_bible_chunking/M8_fable/`, `docs/bible-chunking-campaign/README.md`, this task file and this handoff.
- Forbidden: `M7_sol/`, the shared `manifest.yaml`, `scripts/`, `data/`, workflows, pipelines and the registry.
