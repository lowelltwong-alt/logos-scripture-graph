#!/usr/bin/env python3
"""Run repository tests with exact prerequisite reporting in research CI."""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

try:
    from scripts.validate_all import ci_allows_research
except ModuleNotFoundError:  # Direct script execution.
    from validate_all import ci_allows_research


ROOT = Path(__file__).resolve().parent.parent
HOSEA_DIR = Path(".ai/scratch/multi_model_bible_chunking/M7_sol/reviews/Hos")
HOSEA_TEST_SUFFIXES = {
    3: ("",),
    4: ("", "_prepare_resume"),
    5: ("", "_prepare_resume"),
    6: ("", "_prepare_resume", "_transaction"),
    7: ("", "_prepare_resume", "_transaction"),
    8: ("", "_prepare_resume", "_transaction"),
}
WINDOWS_TEST = "tests/test_windows_nt_rooted_replace_v2.py"


def research_test_blockers(root: Path, *, windows: bool) -> dict[str, str]:
    """Find only known test prerequisites that are genuinely unavailable."""
    blockers = {}
    for version, variants in HOSEA_TEST_SUFFIXES.items():
        helper = HOSEA_DIR / f"rematerialize_semantic_prose_v{version}.py"
        target = root / helper
        if target.exists() or target.is_symlink():
            continue
        for variant in variants:
            test = f"tests/test_hos_semantic_prose_rematerialization_v{version}{variant}.py"
            blockers[test] = f"missing historical helper {helper.as_posix()}"
    if not windows:
        blockers[WINDOWS_TEST] = "requires the native Windows test environment"
    return blockers


def test_command(research_ci: bool, root: Path, *, windows: bool) -> tuple[list[str], dict[str, str]]:
    blockers = research_test_blockers(root, windows=windows) if research_ci else {}
    args = [sys.executable, "-m", "pytest", "-q"]
    args.extend(f"--ignore={path}" for path in blockers)
    return args, blockers


def main() -> int:
    base = os.environ.get("VALIDATION_BASE")
    try:
        research_ci = bool(base and base != "0" * 40 and ci_allows_research(base))
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"Cannot determine the pytest validation profile: {exc}", file=sys.stderr)
        return 1
    argv, blockers = test_command(research_ci, ROOT, windows=os.name == "nt")
    for path, reason in blockers.items():
        print(f"PROMOTION BLOCKER: research CI deferred {path} ({reason}).", flush=True)
    return subprocess.run(argv, cwd=ROOT).returncode


if __name__ == "__main__":
    raise SystemExit(main())
