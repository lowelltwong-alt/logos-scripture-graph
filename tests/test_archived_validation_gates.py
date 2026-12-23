"""T1901: archived one-off gates run in CI only when a diff touches their trigger paths."""
from __future__ import annotations

from scripts import validate_all

PROTECTED = {
    "scripts/validate_t423_literary_quality_protocol.py",
    "scripts/validate_t467_chunking_harness_hardening.py",
    "scripts/validate_t468_owner_faithful_chunking_policy.py",
    "scripts/validate_t474_usfm_marker_anchor_contract.py",
    "scripts/validate_wj_speaker_discourse_policy.py",
    "scripts/validate_t464_multi_model_decision_docket.py",
    "scripts/validate_whole_bible_candidate_workflow.py",
    "scripts/validate_raw_coverage.py",
    "scripts/validate_chunking_gold.py",
    "scripts/validate_source_metadata_authority.py",
    "scripts/validate_fast_canonical_qa.py",
}


def _script(cmd):
    return next(part for part in cmd[1:] if part.endswith(".py"))


def test_archived_records_match_real_gates_and_spare_quality_checks():
    archived = validate_all.archived_gate_triggers()
    assert len(archived) == 68
    assert not PROTECTED & set(archived)
    wired = {validate_all.Path(_script(cmd)).relative_to(validate_all.ROOT).as_posix() for _, cmd in validate_all.build_gates()}
    assert set(archived) <= wired


def test_gate_list_has_no_duplicates():
    names = [name for name, _ in validate_all.build_gates()]
    assert len(names) == len(set(names))


def test_archived_gate_runs_only_when_touched():
    root = validate_all.ROOT
    gates = [
        ("a.py", ["py", str(root / "scripts" / "a.py")]),
        ("b.py", ["py", str(root / "scripts" / "b.py")]),
        ("core.py", ["py", str(root / "scripts" / "core.py")]),
    ]
    archived = {"scripts/a.py": ["scripts/a.py", ".ai/control/a.yaml"], "scripts/b.py": ["scripts/b.py", "docs/b"]}
    kept, skipped = validate_all.select_archived_gates(gates, ["ROADMAP_STATE.yaml"], archived)
    assert [n for n, _ in kept] == ["core.py"] and skipped == ["a.py", "b.py"]
    kept, _ = validate_all.select_archived_gates(gates, [".ai/control/a.yaml", "docs/b/x.md"], archived)
    assert [n for n, _ in kept] == ["a.py", "b.py", "core.py"]
    kept, _ = validate_all.select_archived_gates(gates, ["docs/bx.md"], archived)
    assert [n for n, _ in kept] == ["core.py"]
