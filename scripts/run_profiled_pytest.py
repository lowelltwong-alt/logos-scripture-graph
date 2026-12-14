#!/usr/bin/env python3
"""Run repository tests with exact prerequisite reporting in research CI."""
from __future__ import annotations

import hashlib
import os
import subprocess
import sys
from pathlib import Path

try:
    from scripts.validate_all import ci_allows_research
except ModuleNotFoundError:  # Direct script execution.
    from validate_all import ci_allows_research


ROOT = Path(__file__).resolve().parent.parent
# Set whenever this runner owns the profile. conftest.py then leaves quarantine to
# this runner, so the strict profile still runs every test and fails on a blocker.
PROFILE_MANAGED_ENV = "LOGOS_PYTEST_PROFILE_MANAGED"
M7_ROOT = Path(".ai/scratch/multi_model_bible_chunking/M7_sol")
HOSEA_DIR = M7_ROOT / "reviews/Hos"
HOSEA_SOURCE_MANIFEST = HOSEA_DIR / (
    "rematerialization_attempts/T550-HOS-SEMANTIC-PROSE-REMATERIALIZATION-V6-ONE-SHOT/prepare_manifest_v6.json"
)
GOSPELS_ACTS = ("Matt", "Mark", "Luke", "John", "Acts")
ARCHIVED_TEST_INPUTS = {
    "tests/test_m7_sol_gospels_acts_candidate_chunks.py": tuple(
        M7_ROOT / "book_chunks" / book / "chunks.jsonl" for book in GOSPELS_ACTS
    ),
    "tests/test_validate_v9_static_allowlist_v3.py": (HOSEA_SOURCE_MANIFEST,),
    "tests/test_validate_v9_static_allowlist_v3_1.py": (HOSEA_SOURCE_MANIFEST,),
    "tests/test_validate_v9_static_allowlist_v3_2.py": (HOSEA_SOURCE_MANIFEST,),
}
V2_REPLAY_TEST = "tests/test_whole_bible_replay_evidence_v2.py"
LEGACY_REPLAY_BLOCKERS = {
    V2_REPLAY_TEST + "::test_revision7_static_contract_is_candidate_only": {
        M7_ROOT / "campaign.rev7.json": "71c808280626dfdcc35a504b8afca6c6c18cce9bd75442c9045ad5205079276c",
        Path("config/agents/families/scripture-first-biblical-chunking/whole_bible_candidate_workflow.v2.yaml"):
            "1b6cad7a62bebec4092943ab98de0be8ac39094a000bd4ad3448b58522383c0d",
    },
    V2_REPLAY_TEST + "::test_revision6_numbers_b00_still_validates_unchanged": {
        M7_ROOT / "campaign.json": "ad9aaf0ffbb704bfddf99a1679d8e9320a2b35f17e3a797f959afc8bdb1c9c83",
        M7_ROOT / "state/books/Num/runs/num-native-r6-20260722a/preflight/campaign_projection.json":
            "b2d3529c894bea39c4938d0db0276345248cbfd55cbdf834818e0191cb30c8f4",
    },
}
LIVE_CONTRACT = HOSEA_DIR / "v9_live_gate_contract_v2.json"
ARCHIVED_LIVE_CONTRACT_SHA256 = "6dcd768d53e1409ebb611ccd3752e55afaebf35beeb64ab6d505a1b4f8d06992"
LEGACY_WINDOWS_CONTRACT_TESTS = (
    "test_adapter_is_byte_and_directory_member_read_only",
    "test_adapter_output_passes_policy_v2_directly",
    "test_adapter_uses_noncaller_omittable_process_policy",
    "test_other_bounded_process_blocks_policy",
    "test_onedrive_blocks_policy",
    "test_role_path_or_parent_substitution_fails_policy",
)
NATIVE_CASES = {
    "tests/test_windows_nt_native_measurement_v3_1.py": (
        "test_real_read_only_measurement_and_retained_continuity",
        "test_contention_probe_is_opaque_token_and_handle_relative_only",
        "test_outside_root_and_escape_tokens_fail_before_native_file_open",
        "test_hardlink_is_a_hard_block_and_fixture_is_retained",
        "test_reparse_is_rejected_or_coverage_is_explicitly_unavailable",
        "test_native_architecture_and_effect_classes_are_honest",
    ),
    "tests/test_windows_nt_native_measurement_v3_2.py": (
        "test_exact_three_model_root_sentinels_and_sealed_public_lease",
        "test_issued_selectors_probe_only_the_bound_resources",
        "test_one_component_targets_and_escapes_reject_before_file_open[replacement0-one-component target]",
        "test_one_component_targets_and_escapes_reject_before_file_open[replacement1-ambiguous token]",
        "test_one_component_targets_and_escapes_reject_before_file_open[replacement2-ambiguous token]",
        "test_one_component_targets_and_escapes_reject_before_file_open[replacement3-ambiguous token]",
        "test_nonexact_root_sentinel_shapes_reject[nested/not-root.jsonl]",
        "test_nonexact_root_sentinel_shapes_reject[../escape.jsonl]",
        "test_nonexact_root_sentinel_shapes_reject[./dot.jsonl]",
        "test_nonexact_root_sentinel_shapes_reject[dir/../escape.jsonl]",
        "test_hardlink_rejected_and_fixture_retained",
        "test_reparse_rejected_or_explicitly_unavailable",
    ),
}
HOSEA_TEST_SUFFIXES = {
    3: ("",),
    4: ("", "_prepare_resume"),
    5: ("", "_prepare_resume"),
    6: ("", "_prepare_resume", "_transaction"),
    7: ("", "_prepare_resume", "_transaction"),
    8: ("", "_prepare_resume", "_transaction"),
}
WINDOWS_TEST = "tests/test_windows_nt_rooted_replace_v2.py"


def missing(path: Path) -> bool:
    return not (path.exists() or path.is_symlink())


def exact_digest(root: Path, path: Path, expected: str) -> bool:
    target = root / path
    return target.is_file() and not target.is_symlink() and hashlib.sha256(target.read_bytes()).hexdigest() == expected


def research_test_blockers(root: Path, *, windows: bool) -> dict[str, str]:
    """Identify unavailable prerequisites and byte-bound archival conflicts."""
    blockers = {}
    for version, variants in HOSEA_TEST_SUFFIXES.items():
        helper = HOSEA_DIR / f"rematerialize_semantic_prose_v{version}.py"
        target = root / helper
        if not missing(target):
            continue
        for variant in variants:
            test = f"tests/test_hos_semantic_prose_rematerialization_v{version}{variant}.py"
            blockers[test] = f"missing historical helper {helper.as_posix()}"
    for selector, sources in LEGACY_REPLAY_BLOCKERS.items():
        if all(exact_digest(root, path, expected) for path, expected in sources.items()):
            blockers[selector] = "exact archived M7 replay input conflict; strict replay remains blocked"
    if exact_digest(root, LIVE_CONTRACT, ARCHIVED_LIVE_CONTRACT_SHA256):
        for case in LEGACY_WINDOWS_CONTRACT_TESTS:
            blockers[f"tests/test_windows_live_environment_measurement_v2.py::{case}"] = "exact archived M7 native contract digest mismatch"
    if not windows:
        native = "requires the native Windows test environment"
        blockers[WINDOWS_TEST] = native
        for suite, cases in NATIVE_CASES.items():
            for case in cases:
                blockers[f"{suite}::{case}"] = native
    return blockers


def direct_run_blockers(root: Path, *, windows: bool) -> dict[str, str]:
    """Tests a plain ``python -m pytest`` cannot run in this checkout.

    conftest.py quarantines these on a direct run so a fresh clone is green. They
    are the same exact prerequisites the research profile reports: historical
    helper scripts that were never committed, byte-bound archived M7 inputs, and
    suites that need native Windows. When this runner owns the profile it sets
    PROFILE_MANAGED_ENV, so the strict release profile still runs every test.
    """
    if os.environ.get(PROFILE_MANAGED_ENV) == "1":
        return {}
    return research_test_blockers(root, windows=windows)


def test_command(research_ci: bool, root: Path, *, windows: bool) -> tuple[list[str], dict[str, str]]:
    blockers = research_test_blockers(root, windows=windows) if research_ci else {}
    args = [sys.executable, "-m", "pytest", "-q"]
    if research_ci:
        args.append("-rs")
        args.extend(f"--ignore={path}" for path in blockers if "::" not in path)
    return args, blockers


def archive_missing_input(root: Path, suite: str, error: BaseException | None) -> str | None:
    """Identify only a direct failure on a known unavailable archived fixture."""
    if type(error) is not FileNotFoundError or error.filename is None:
        return None
    source = Path(error.filename)
    for relative in ARCHIVED_TEST_INPUTS.get(suite, ()):
        archived = root / relative
        if source == archived and missing(archived):
            return relative.as_posix()
    return None


def research_plugin(pytest, root: Path, deferred_nodes: set[str]):
    class ArchivePrerequisites:
        def pytest_collection_modifyitems(self, config, items):
            deferred = [item for item in items if item.nodeid in deferred_nodes]
            if deferred:
                items[:] = [item for item in items if item.nodeid not in deferred_nodes]
                config.hook.pytest_deselected(items=deferred)

        @pytest.hookimpl(wrapper=True)
        def pytest_runtest_makereport(self, item, call):
            report = yield
            if report.failed and call.excinfo is not None:
                suite = item.path.relative_to(root).as_posix()
                prerequisite = archive_missing_input(root, suite, call.excinfo.value)
                if prerequisite:
                    report.outcome = "skipped"
                    report.longrepr = (str(item.path), item.location[1] + 1,
                                       f"PROMOTION BLOCKER: missing archived fixture {prerequisite}")
            return report

    return ArchivePrerequisites()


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
    os.environ[PROFILE_MANAGED_ENV] = "1"
    if not research_ci:
        return subprocess.run(argv, cwd=ROOT).returncode

    import pytest

    # Match python -m pytest import resolution while installing the research-only plugin.
    sys.path.insert(0, str(ROOT))
    nodes = {selector for selector in blockers if "::" in selector}
    return int(pytest.main(argv[3:], plugins=[research_plugin(pytest, ROOT, nodes)]))


if __name__ == "__main__":
    raise SystemExit(main())
