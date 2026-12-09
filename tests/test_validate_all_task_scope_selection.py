"""Tests for how validate_all selects task-scope and parallel-safety gates."""
from __future__ import annotations

import pytest

from scripts import validate_all

M8_PATHS = [
    ".ai/scratch/multi_model_bible_chunking/M8_fable/Rom/CYCLE_STATE.v1.json",
    "docs/bible-chunking-campaign/README.md",
]


def _gate_names(monkeypatch: pytest.MonkeyPatch, paths: list[str]) -> tuple[list[str], list[str]]:
    monkeypatch.setattr(validate_all, "changed_paths", lambda: list(paths))
    scope = [name for name, _ in validate_all.task_scope_gates()]
    safety = [name for name, _ in validate_all.parallel_execution_safety_gates()]
    return scope, safety


def test_task_less_diff_outside_campaign_uses_current_focus_default(monkeypatch: pytest.MonkeyPatch) -> None:
    scope, safety = _gate_names(monkeypatch, ["README.md", "scripts/validate_repo.py"])
    assert scope == ["validate_task_scope.py"]
    assert safety == ["validate_parallel_execution_safety.py"]


def test_empty_diff_does_not_select_t417_or_t420(monkeypatch: pytest.MonkeyPatch) -> None:
    scope, safety = _gate_names(monkeypatch, [])
    assert not any("T417" in name or "T420" in name for name in scope + safety)


def test_task_less_campaign_diff_keeps_t423_and_skips_t420(monkeypatch: pytest.MonkeyPatch) -> None:
    scope, safety = _gate_names(monkeypatch, M8_PATHS)
    assert scope == ["validate_task_scope.py --task-id T423"]
    assert safety == ["validate_parallel_execution_safety.py"]


def test_t417_and_t420_task_files_keep_their_selection(monkeypatch: pytest.MonkeyPatch) -> None:
    scope, safety = _gate_names(monkeypatch, [".ai/tasks/T417.task.yaml", ".ai/tasks/T420.task.yaml"])
    assert scope == ["validate_task_scope.py --task-id T417"]
    assert safety == ["validate_parallel_execution_safety.py --task-id T420"]
