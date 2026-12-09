"""Repository-wide pytest lifecycle hooks."""
from __future__ import annotations

import os
from pathlib import Path, PurePosixPath

import pytest

from scripts.run_profiled_pytest import (
    direct_run_blockers,
    research_plugin,
)
from scripts.validate_t475_generated_transition_state import (
    DEFERRED_PYTEST_NODES,
    T475TransitionError,
    detect_generated_state,
    validate_transition,
)
from scripts.validate_t477_baseline_reset import (
    T477BaselineError,
    current_task,
    validate_baseline_reset,
)

ROOT = Path(__file__).resolve().parent
T475_SKIP_REASON = (
    "exact T475 regenerated candidate: pre-T474 generated-baseline assertion "
    "is deferred until the T477-T479 migration"
)
T477_SKIP_REASON = (
    "post-T477 baseline reset: gold/chunker/pilot assertions remain deferred "
    "until the T478-T479 migration"
)
GENERATED_DATA_MARKER = "generated_data"
CLEAN_CLONE_PLUGIN = "logos-clean-clone-quarantine"
_CLEAN_CLONE_BLOCKERS: dict[str, str] = {}


def pytest_ignore_collect(collection_path: Path, config: pytest.Config) -> bool | None:
    try:
        relative = collection_path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return None
    return True if relative in _CLEAN_CLONE_BLOCKERS else None


def pytest_report_header(config: pytest.Config) -> list[str]:
    if not _CLEAN_CLONE_BLOCKERS:
        return []
    files = sum("::" not in selector for selector in _CLEAN_CLONE_BLOCKERS)
    return [
        f"logos: quarantined {files} test file(s) and {len(_CLEAN_CLONE_BLOCKERS) - files} test(s) "
        "whose archived or Windows-only prerequisites are absent from this checkout.",
        "logos: run `python scripts/run_profiled_pytest.py` for the strict release profile, "
        "which runs every test and lists each blocker.",
    ]


def apply_t475_transition_skips(items: list[pytest.Item], root: Path = ROOT) -> int:
    """Skip only declared stale-baseline nodes after exact candidate proof."""
    if detect_generated_state(root) != "candidate":
        return 0

    task = current_task(root)
    try:
        if task in {"T477", "T478"}:
            validate_baseline_reset(root)
            reason = T477_SKIP_REASON
        elif task == "T475":
            validate_transition(root)
            reason = T475_SKIP_REASON
        else:
            return 0
    except (OSError, T475TransitionError, T477BaselineError, ValueError) as exc:
        raise pytest.UsageError(f"generated-baseline migration is not exact: {exc}") from exc

    skipped = 0
    for item in items:
        if item.nodeid in DEFERRED_PYTEST_NODES:
            item.add_marker(pytest.mark.skip(reason=reason))
            skipped += 1
    return skipped


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    apply_t475_transition_skips(items)


def pytest_configure(config: pytest.Config) -> None:
    _CLEAN_CLONE_BLOCKERS.clear()
    _CLEAN_CLONE_BLOCKERS.update(direct_run_blockers(ROOT, windows=os.name == "nt"))
    if _CLEAN_CLONE_BLOCKERS and not config.pluginmanager.has_plugin(CLEAN_CLONE_PLUGIN):
        nodes = {selector for selector in _CLEAN_CLONE_BLOCKERS if "::" in selector}
        config.pluginmanager.register(research_plugin(pytest, ROOT, nodes), CLEAN_CLONE_PLUGIN)
    config.addinivalue_line(
        "markers",
        "generated_data(*paths): skip this test in a clean checkout when one or more "
        "declared data/canonical inputs are absent",
    )


def pytest_runtest_setup(item: pytest.Item) -> None:
    """Enforce explicit generated-sidecar dependencies at the test boundary."""
    marker = item.get_closest_marker(GENERATED_DATA_MARKER)
    if marker is None:
        return
    if not marker.args:
        raise pytest.UsageError("generated_data marker requires at least one repository-relative path")

    missing: list[str] = []
    for raw_path in marker.args:
        marker_path = PurePosixPath(raw_path) if isinstance(raw_path, str) else None
        if (
            marker_path is None
            or marker_path.is_absolute()
            or marker_path.parts[:2] != ("data", "canonical")
            or ".." in marker_path.parts
            or "\\" in raw_path
        ):
            raise pytest.UsageError(
                "generated_data marker paths must be repository-relative under data/canonical/"
            )
        path = ROOT / raw_path
        if not path.is_file():
            missing.append(raw_path)
    if missing:
        pytest.skip(
            "generated canonical sidecar(s) absent in clean checkout: "
            f"{', '.join(missing)}; run `python pipelines/ingest/usfm_importer.py "
            "--canonical-66-filter` before full-data verification"
        )
