"""Tests for how validate_all selects task-scope and parallel-safety gates."""
from __future__ import annotations

import pytest

from scripts import validate_all
from scripts import validate_task_scope

M8_PATHS = [
    ".ai/scratch/multi_model_bible_chunking/M8_fable/Rom/CYCLE_STATE.v1.json",
    ".ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/John/chunks.jsonl",
    "docs/bible-chunking-campaign/README.md",
]


def _gate_names(monkeypatch: pytest.MonkeyPatch, paths: list[str]) -> tuple[list[str], list[str]]:
    monkeypatch.setattr(validate_all, "changed_paths", lambda: list(paths))
    scope = [name for name, _ in validate_all.task_scope_gates()]
    safety = [name for name, _ in validate_all.parallel_execution_safety_gates()]
    return scope, safety


def test_diff_without_task_file_uses_current_focus_default(monkeypatch: pytest.MonkeyPatch) -> None:
    scope, safety = _gate_names(monkeypatch, M8_PATHS)
    assert scope == ["validate_task_scope.py"]
    assert safety == ["validate_parallel_execution_safety.py"]


def test_empty_diff_does_not_select_t417_or_t420(monkeypatch: pytest.MonkeyPatch) -> None:
    scope, safety = _gate_names(monkeypatch, [])
    assert not any("T417" in name or "T420" in name for name in scope + safety)


def test_t417_and_t420_task_files_keep_their_selection(monkeypatch: pytest.MonkeyPatch) -> None:
    scope, safety = _gate_names(monkeypatch, [".ai/tasks/T417.task.yaml", ".ai/tasks/T420.task.yaml"])
    assert scope == ["validate_task_scope.py --task-id T417"]
    assert safety == ["validate_parallel_execution_safety.py --task-id T420"]


def test_m8_diff_with_campaign_task_file_selects_m8_campaign(monkeypatch: pytest.MonkeyPatch) -> None:
    scope, safety = _gate_names(monkeypatch, [*M8_PATHS, ".ai/tasks/M8-CAMPAIGN.task.yaml"])
    assert scope == ["validate_task_scope.py --task-id M8-CAMPAIGN"]
    assert safety == ["validate_parallel_execution_safety.py --task-id M8-CAMPAIGN"]


def test_m8_campaign_scope_allows_m8_paths_and_readme() -> None:
    task_file = validate_all.ROOT / ".ai" / "tasks" / "M8-CAMPAIGN.task.yaml"
    validate_task_scope.validate_task_scope(
        task_file=task_file,
        changed_files=[*M8_PATHS, ".ai/tasks/M8-CAMPAIGN.task.yaml"],
    )


@pytest.mark.parametrize(
    "path",
    [
        ".ai/scratch/multi_model_bible_chunking/M7_sol/model_manifest.yaml",
        ".ai/scratch/multi_model_bible_chunking/manifest.yaml",
        "scripts/validate_all.py",
    ],
)
def test_m8_campaign_scope_rejects_paths_outside_the_m8_lane(path: str) -> None:
    task_file = validate_all.ROOT / ".ai" / "tasks" / "M8-CAMPAIGN.task.yaml"
    with pytest.raises(validate_task_scope.TaskScopeError):
        validate_task_scope.validate_task_scope(task_file=task_file, changed_files=[path])
