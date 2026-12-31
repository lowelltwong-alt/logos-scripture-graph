"""Regression coverage for the separation of research CI and promotion."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml

from scripts import run_profiled_pytest, validate_all, validate_t464_multi_model_decision_docket as docket
from scripts import validate_whole_bible_candidate_workflow as campaign


BASE = "a" * 40


@pytest.mark.parametrize(
    ("paths", "research"),
    [
        (b"docs/architecture/M9_BOOK_INDEX.md\0", True),
        (b".ai/scratch/multi_model_bible_chunking/M8_fable/marathon_progress.yaml\0", True),
        (b".ai/scratch/multi_model_bible_chunking/M8_fable/promotion_packet.yaml\0", False),
        (b".ai/tasks/unknown.task.yaml\0", True),
        (b".ai/handoffs/unknown/handoff.md\0", True),
        (b"ROADMAP_STATE.yaml\0.ai/control/PROJECT_STATUS.md\0.ai/control/roadmap_events.jsonl\0", True),
        (b"scripts/validate_repo.py\0tests/test_control_plane.py\0", True),
        (b".ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_close_book.py\0", True),
        (b"ROADMAP_STATE.yaml\0eval/chunking_gold/per_form/new.yaml\0", False),
        (b"docs/release_checklist.md\0", False),
        (b"config/agents/promotion_policy.yaml\0", False),
        (b"data/canonical/scripture/new.jsonl\0", False),
        (b"eval/chunking_gold/new.yaml\0", False),
        (b".ai/scratch/submissions/sub1/promotion_packet.yaml\0", False),
        (b"docs/architecture/M9_BOOK_INDEX.md\0config/chunking/form_registry.yaml\0", False),
        (b".ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/John/evidence/row.json\0", True),
        (b".ai/scratch/multi_model_bible_chunking/M8_fable/receipts/John_completion.json\0", True),
        (b".ai/scratch/multi_model_bible_chunking/M8_fable/CURRENT_STATE.v1.json.pre_3b3db3ff7703\0", True),
        (b"docs/bible-chunking-campaign/README.md\0", True),
        (b".ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/John/promotion_packet.yaml\0", False),
        (b".ai/scratch/multi_model_bible_chunking/M8_fable/reviewed_gold.jsonl\0", False),
        (b".ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/John/x.json\0data/canonical/new.jsonl\0", False),
    ],
)
def test_ci_scope_is_strict_for_promotion_paths(monkeypatch, paths, research):
    monkeypatch.setattr(validate_all.subprocess, "check_output", lambda *args, **kwargs: paths)
    assert validate_all.ci_allows_research(BASE) is research


def test_manual_full_data_validation_cannot_select_research():
    with pytest.raises(SystemExit, match="2"):
        validate_all.main(["--require-generated-data", "--research-ci"])


def test_family_digest_refresh_cannot_change_release_authority(monkeypatch):
    path = validate_all.FAMILY_PATH + "release.v1.yaml"
    before = {
        "release_status": "pilot_hold",
        "candidate_only": True,
        "activation": {"approved": False, "eligible": False},
        "constituent_hashes": [{
            "constituent_id": "knowledge_manifest",
            "source_path": validate_all.FAMILY_PATH + "knowledge_manifest.v1.yaml",
            "sha256": "sha256:" + "1" * 64,
        }],
    }
    monkeypatch.setattr(validate_all.subprocess, "check_output", lambda *args, **kwargs: yaml.safe_dump(before).encode())
    after = yaml.safe_load(yaml.safe_dump(before))
    after["constituent_hashes"][0]["sha256"] = "sha256:" + "2" * 64
    assert validate_all._family_digest_refresh(BASE, path, yaml.safe_dump(after).encode())
    after["activation"]["approved"] = True
    assert not validate_all._family_digest_refresh(BASE, path, yaml.safe_dump(after).encode())


@pytest.fixture
def research_snapshot(tmp_path, monkeypatch):
    books = [f"Book{i}" for i in range(66)]
    monkeypatch.setattr(docket, "canonical_books", lambda: books)
    scratch = tmp_path / ".ai/scratch/multi_model_bible_chunking"
    completed = [f"M{i}_fixture" if i != 5 else "M5_gemini_thinking" for i in range(1, 7)]
    research = "M8_fable"
    manifest = {
        "canon_promotion": "forbidden_in_scratch",
        "model_count": {"active_slots": completed + [research]},
        "models": {
            model: {"folder": f"{model}/", "status": "complete", "books_completed": 66, "books_total": 66}
            for model in completed
        },
    }
    manifest["models"][research] = {
        "folder": f"{research}/", "status": "pending_marathon_start", "books_completed": 0, "books_total": 66,
    }
    scratch.mkdir(parents=True)
    (scratch / "manifest.yaml").write_text(yaml.safe_dump(manifest), encoding="utf-8")
    for model in completed + [research]:
        folder = scratch / model
        folder.mkdir()
        finished = model in completed
        (folder / "model_manifest.yaml").write_text(yaml.safe_dump({
            "model_id": model, "status": "complete" if finished else "marathon_in_progress",
            "books_completed": 66 if finished else 1, "books_total": 66,
        }), encoding="utf-8")
        (folder / "marathon_progress.yaml").write_text(yaml.safe_dump({
            "model_id": model, "marathon_status": "complete" if finished else "in_progress",
            "books_completed": 66 if finished else 1, "books_total": 66,
        }), encoding="utf-8")
        if finished:
            for filename in docket.REQUIRED_MODEL_FILES - {"model_manifest.yaml", "marathon_progress.yaml"}:
                (folder / filename).touch()
        strategy = folder / "book_strategy"
        strategy.mkdir()
        for book in books if finished else books[:1]:
            chunks = folder / "book_chunks" / book
            chunks.mkdir(parents=True)
            record = {"book": book, "model_id": model, "non_authorizing": True}
            (chunks / "chunks.jsonl").write_text(json.dumps(record) + "\n", encoding="utf-8")
            (strategy / f"{book}.md").touch()
    comparison = scratch / "comparison"
    comparison.mkdir()
    for filename in docket.REQUIRED_COMPARISON_FILES:
        (comparison / filename).touch()
    (comparison / "model_agreement_matrix.yaml").write_text(yaml.safe_dump({
        "models_compared": completed, "complete_model_count": len(completed), "books_compared": books,
    }), encoding="utf-8")
    (comparison / "owner_decision_docket.yaml").write_text("statuses: {}\n", encoding="utf-8")
    return tmp_path, scratch


def test_unfinished_snapshot_is_visible_and_strictly_blocked(research_snapshot):
    root, _ = research_snapshot
    blockers = []
    assert docket.validate(root, research_blockers=blockers) == []
    assert any("M8_fable" in message and "unfinished" in message for message in blockers)
    assert any("missing canonical book chunks (65)" in message for message in blockers)
    assert any("missing canonical book chunks" in message for message in docket.validate(root))


def _finish_m8(root, scratch, monkeypatch, archived=True):
    folder = scratch / "M8_fable"
    manifest = yaml.safe_load((scratch / "manifest.yaml").read_text(encoding="utf-8"))
    manifest["models"]["M8_fable"].update(status="complete", books_completed=66)
    (scratch / "manifest.yaml").write_text(yaml.safe_dump(manifest), encoding="utf-8")
    for name, field, value in (
        ("model_manifest.yaml", "status", "marathon_complete"), ("marathon_progress.yaml", "marathon_status", "complete"),
    ):
        record = yaml.safe_load((folder / name).read_text(encoding="utf-8"))
        record.update({field: value, "books_completed": 66})
        (folder / name).write_text(yaml.safe_dump(record), encoding="utf-8")
    for filename in docket.REQUIRED_MODEL_FILES - {"model_manifest.yaml", "marathon_progress.yaml"}:
        (folder / filename).touch()
    for book in docket.canonical_books():
        chunks = folder / "book_chunks" / book
        chunks.mkdir(parents=True, exist_ok=True)
        record = {"book": book, "model_id": "M8_fable", "non_authorizing": True}
        (chunks / "chunks.jsonl").write_text(json.dumps(record) + "\n", encoding="utf-8")
        (folder / "book_strategy" / f"{book}.md").touch()
    if archived:
        digest = hashlib.sha256((scratch / "comparison/model_agreement_matrix.yaml").read_bytes()).hexdigest()
        monkeypatch.setattr(docket, "ARCHIVED_COMPARISON_SHA256", digest)
    return folder


def test_finished_later_lane_stays_out_of_archived_comparison_and_blocks_promotion(research_snapshot, monkeypatch):
    root, scratch = research_snapshot
    _finish_m8(root, scratch, monkeypatch)
    blockers = []
    assert docket.validate(root, research_blockers=blockers) == []
    assert any("M8_fable: finished after the archived comparison" in message for message in blockers)
    assert any("models_compared must match" in err for err in docket.validate(root))


def test_finished_later_lane_must_be_in_any_new_comparison(research_snapshot, monkeypatch):
    root, scratch = research_snapshot
    _finish_m8(root, scratch, monkeypatch, archived=False)
    assert any("models_compared must match" in err for err in docket.validate(root, research_blockers=[]))


def test_other_finished_lanes_get_no_exception(research_snapshot, monkeypatch):
    root, scratch = research_snapshot
    _finish_m8(root, scratch, monkeypatch)
    monkeypatch.setattr(docket, "FINISHED_AFTER_COMPARISON", set())
    assert any("models_compared must match" in err for err in docket.validate(root, research_blockers=[]))


@pytest.mark.parametrize(("fault", "message"), [
    ("strategy", "missing strategies (1)"),
    ("chunks", "missing canonical book chunks (1)"),
    ("aggregate", "missing "),
    ("progress", "must agree on 66-book completion"),
    ("authority", "non_authorizing"),
])
def test_finished_later_lane_must_really_be_complete(research_snapshot, monkeypatch, fault, message):
    root, scratch = research_snapshot
    folder = _finish_m8(root, scratch, monkeypatch)
    book = docket.canonical_books()[5]
    if fault == "strategy":
        (folder / "book_strategy" / f"{book}.md").unlink()
    elif fault == "chunks":
        (folder / "book_chunks" / book / "chunks.jsonl").unlink()
    elif fault == "aggregate":
        (folder / "whole_bible_chunk_map.jsonl").unlink()
    elif fault == "progress":
        path = folder / "marathon_progress.yaml"
        path.write_text(path.read_text(encoding="utf-8").replace("66", "65", 1), encoding="utf-8")
    else:
        record = {"book": book, "model_id": "M8_fable", "non_authorizing": False}
        (folder / "book_chunks" / book / "chunks.jsonl").write_text(json.dumps(record) + "\n", encoding="utf-8")
    assert any(message in err for err in docket.validate(root, research_blockers=[]))


def test_incomplete_lane_cannot_authorize_present_comparison_rows(research_snapshot):
    root, scratch = research_snapshot
    row = {"agreement_id": "A-1", "non_authorizing": True, "promotion_authority": "reviewed_gold",
           "docket_status": "consensus_low_risk_candidate"}
    (scratch / "comparison/agreement_chunks.jsonl").write_text(json.dumps(row) + "\n", encoding="utf-8")
    assert any("promotion_authority must be none" in err for err in docket.validate(root, research_blockers=[]))


def test_missing_comparison_file_is_fatal_in_research_mode(research_snapshot):
    root, scratch = research_snapshot
    (scratch / "comparison/owner_decision_docket.yaml").unlink()
    assert any("missing " in err and "owner_decision_docket.yaml" in err for err in docket.validate(root, research_blockers=[]))


def test_changed_digest_and_other_inputs_still_fail(monkeypatch, tmp_path):
    model = tmp_path / "model_manifest.yaml"
    other = tmp_path / "other.yaml"
    model.write_text("active: research\n", encoding="utf-8")
    other.write_text("different input\n", encoding="utf-8")
    monkeypatch.setattr(campaign, "ROOT", tmp_path)
    monkeypatch.setattr(campaign, "M7_MODEL_MANIFEST", model)
    observed = "sha256:" + hashlib.sha256(model.read_bytes()).hexdigest()
    monkeypatch.setattr(campaign, "ARCHIVED_MANIFEST_OBSERVED", observed)
    kwargs = {"archived_campaign": True}
    assert "archived M7 manifest mismatch" in campaign.validate_pinned_input(model, campaign.ARCHIVED_MANIFEST_PIN, "J-001", **kwargs)
    with pytest.raises(campaign.WorkflowValidationError, match="stale or placeholder"):
        campaign.validate_pinned_input(model, campaign.ARCHIVED_MANIFEST_PIN, "J-001", archived_campaign=False)
    with pytest.raises(campaign.WorkflowValidationError, match="stale or placeholder"):
        campaign.validate_pinned_input(other, campaign.ARCHIVED_MANIFEST_PIN, "J-001", **kwargs)
    model.write_text("active: changed\n", encoding="utf-8")
    with pytest.raises(campaign.WorkflowValidationError, match="stale or placeholder"):
        campaign.validate_pinned_input(model, campaign.ARCHIVED_MANIFEST_PIN, "J-001", **kwargs)
    model.unlink()
    with pytest.raises(campaign.WorkflowValidationError, match="pinned input missing"):
        campaign.validate_pinned_input(model, campaign.ARCHIVED_MANIFEST_PIN, "J-001", **kwargs)


def test_only_known_unbuilt_observation_manifest_is_reportable(monkeypatch, tmp_path):
    manifest = tmp_path / "scan_manifest.json"
    monkeypatch.setattr(campaign, "ROOT", tmp_path)
    monkeypatch.setattr(campaign, "OBSERVATION_MANIFEST", manifest)
    pin = campaign.ARCHIVED_OBSERVATION_PIN
    assert "generated observation manifest absent" in campaign.validate_pinned_input(manifest, pin, "J-001", archived_campaign=True)
    with pytest.raises(campaign.WorkflowValidationError, match="pinned input missing"):
        campaign.validate_pinned_input(manifest, pin, "J-001", archived_campaign=False)
    manifest.write_text("{}", encoding="utf-8")
    with pytest.raises(campaign.WorkflowValidationError, match="stale or placeholder"):
        campaign.validate_pinned_input(manifest, pin, "J-001", archived_campaign=True)


def test_lane_records_cannot_claim_authority_or_misstate_book(research_snapshot):
    root, scratch = research_snapshot
    chunk = scratch / "M8_fable/book_chunks/Book0/chunks.jsonl"
    row = json.loads(chunk.read_text(encoding="utf-8"))
    row["book"] = "Book1"
    row["graph_truth"] = True
    chunk.write_text(json.dumps(row) + "\n", encoding="utf-8")
    errors = docket.validate(root, research_blockers=[])
    assert any("must match its lane path" in error for error in errors)
    assert any("graph_truth=true" in error for error in errors)


def test_complete_slot_needs_matching_internal_markers_even_with_all_files(research_snapshot):
    root, scratch = research_snapshot
    local = scratch / "M1_fixture/model_manifest.yaml"
    record = yaml.safe_load(local.read_text(encoding="utf-8"))
    record["status"] = "in_progress"
    local.write_text(yaml.safe_dump(record), encoding="utf-8")
    for blockers in (None, []):
        errors = docket.validate(root, research_blockers=blockers)
        assert any("M1_fixture: registry, model manifest and progress must agree" in error for error in errors)


def test_archival_exception_requires_research_and_exact_campaign_bytes(monkeypatch):
    original = b'{"revision": 6}'
    monkeypatch.setattr(campaign, "ARCHIVED_CAMPAIGN_SHA256", hashlib.sha256(original).hexdigest())
    assert campaign.is_archived_research_campaign(original, research_ci=True)
    assert not campaign.is_archived_research_campaign(original, research_ci=False)
    assert not campaign.is_archived_research_campaign(original + b"\n", research_ci=True)


def test_lane_yaml_cannot_claim_authority(research_snapshot):
    root, scratch = research_snapshot
    model = scratch / "M8_fable/model_manifest.yaml"
    record = yaml.safe_load(model.read_text(encoding="utf-8"))
    record["promotion_authority"] = "reviewed_gold"
    model.write_text(yaml.safe_dump(record), encoding="utf-8")
    assert any("promotion_authority must be none" in err for err in docket.validate(root, research_blockers=[]))


def test_m5_archival_conflict_is_pinned_and_fails_strictly(research_snapshot, monkeypatch):
    root, scratch = research_snapshot
    model = scratch / "M5_gemini_thinking/model_manifest.yaml"
    record = yaml.safe_load(model.read_text(encoding="utf-8"))
    record["status"] = "in_progress"
    record["books_completed"] = 0
    model.write_text(yaml.safe_dump(record), encoding="utf-8")
    matrix = scratch / "comparison/model_agreement_matrix.yaml"
    monkeypatch.setattr(docket, "M5_ARCHIVED_MANIFEST_SHA256", hashlib.sha256(model.read_bytes()).hexdigest())
    monkeypatch.setattr(docket, "ARCHIVED_COMPARISON_SHA256", hashlib.sha256(matrix.read_bytes()).hexdigest())
    blockers = []
    assert docket.validate(root, research_blockers=blockers) == []
    assert any("archived comparison includes M5" in blocker for blocker in blockers)
    assert any("M5_gemini_thinking: registry" in err for err in docket.validate(root))
    matrix.write_bytes(matrix.read_bytes() + b"\n")
    assert any("M5_gemini_thinking: registry" in err for err in docket.validate(root, research_blockers=[]))


def test_only_exact_missing_historical_and_native_tests_are_deferred(tmp_path):
    runner = run_profiled_pytest
    helper = tmp_path / runner.HOSEA_DIR / "rematerialize_semantic_prose_v8.py"
    helper.parent.mkdir(parents=True)
    helper.write_text("# historical helper present\n", encoding="utf-8")
    command, blockers = runner.test_command(True, tmp_path, windows=False)
    assert runner.WINDOWS_TEST in blockers
    assert "tests/test_hos_semantic_prose_rematerialization_v7_transaction.py" in blockers
    assert all("_v8" not in name for name in blockers)
    assert command[4] == "-rs"
    assert set(command[5:]) == {f"--ignore={name}" for name in blockers if "::" not in name}
    assert "tests/test_m7_corrective_review_contract.py" not in blockers
    assert "tests/test_research_ci_profiles.py" not in blockers
    assert runner.WINDOWS_TEST not in runner.research_test_blockers(tmp_path, windows=True)
    strict_command, strict_blockers = runner.test_command(False, tmp_path, windows=False)
    assert strict_command[1:] == ["-m", "pytest", "-q"]
    assert strict_blockers == {}


def test_archived_runtime_test_deferral_requires_every_exact_input(tmp_path, monkeypatch):
    runner = run_profiled_pytest
    selector = runner.V2_REPLAY_TEST + "::test_revision7_static_contract_is_candidate_only"
    paths = [Path("campaign.json"), Path("workflow.yaml")]
    input_bytes = [b'{"execution": "held"}', b"non_authorizing: true\n"]
    fingerprints = {path: hashlib.sha256(raw).hexdigest() for path, raw in zip(paths, input_bytes)}
    monkeypatch.setattr(runner, "LEGACY_REPLAY_BLOCKERS", {selector: fingerprints})
    assert selector not in runner.research_test_blockers(tmp_path, windows=True)
    for path, raw in zip(paths, input_bytes):
        (tmp_path / path).write_bytes(raw)
    assert selector in runner.research_test_blockers(tmp_path, windows=True)
    (tmp_path / paths[1]).write_bytes(b"wrong present bytes")
    assert selector not in runner.research_test_blockers(tmp_path, windows=True)


def test_only_exact_node_id_is_deferred(tmp_path):
    runner = run_profiled_pytest
    source = "tests/test_native.py::test_platform[case-a]"
    deferred = []
    hook = SimpleNamespace(pytest_deselected=lambda items: deferred.extend(items))
    config = SimpleNamespace(hook=hook)
    original = [SimpleNamespace(nodeid=node) for node in (
        source, source + "_similar", "tests/test_native.py::test_platform[case-b]",
    )]
    items = original[:]
    plugin = runner.research_plugin(pytest, tmp_path, {source})
    plugin.pytest_collection_modifyitems(config, items)
    assert deferred == original[:1]
    assert items == original[1:]


def test_missing_fixture_only_matches_direct_exception_and_exact_suite(tmp_path):
    runner = run_profiled_pytest
    suite = "tests/test_validate_v9_static_allowlist_v3_2.py"
    source = tmp_path / runner.HOSEA_SOURCE_MANIFEST
    missing_fixture = FileNotFoundError(2, "no such file", str(source))
    assert runner.archive_missing_input(tmp_path, suite, missing_fixture) == runner.HOSEA_SOURCE_MANIFEST.as_posix()
    assert runner.archive_missing_input(tmp_path, "tests/test_native.py", missing_fixture) is None
    assert runner.archive_missing_input(tmp_path, suite, AssertionError("incorrect data")) is None
    other_missing = FileNotFoundError(2, "no such file", str(tmp_path / "other.json"))
    assert runner.archive_missing_input(tmp_path, suite, other_missing) is None
    source.parent.mkdir(parents=True)
    source.write_text("present", encoding="utf-8")
    assert runner.archive_missing_input(tmp_path, suite, missing_fixture) is None


@pytest.mark.parametrize(
    ("paths", "expected"),
    [
        (
            [
                ".ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/John/x.json",
                "docs/bible-chunking-campaign/README.md",
            ],
            ["T423"],
        ),
        (
            [".ai/scratch/multi_model_bible_chunking/M8_fable/x.json", "scripts/validate_all.py"],
            ["validate_task_scope.py"],
        ),
    ],
)
def test_campaign_only_diff_is_scoped_to_t423(monkeypatch, paths, expected):
    monkeypatch.setattr(validate_all, "changed_paths", lambda: paths)
    gates = validate_all.task_scope_gates()
    assert [Path(gate[1][-1]).name for gate in gates] == expected


def test_direct_pytest_quarantines_exactly_the_research_blockers(tmp_path, monkeypatch):
    runner = run_profiled_pytest
    monkeypatch.delenv(runner.PROFILE_MANAGED_ENV, raising=False)
    assert runner.direct_run_blockers(tmp_path, windows=False) == runner.research_test_blockers(
        tmp_path, windows=False
    )
    helper = tmp_path / runner.HOSEA_DIR / "rematerialize_semantic_prose_v8.py"
    helper.parent.mkdir(parents=True)
    helper.write_text("# historical helper present\n", encoding="utf-8")
    assert all("_v8" not in name for name in runner.direct_run_blockers(tmp_path, windows=False))


def test_profile_runner_disables_direct_pytest_quarantine(tmp_path, monkeypatch):
    runner = run_profiled_pytest
    monkeypatch.setenv(runner.PROFILE_MANAGED_ENV, "1")
    assert runner.direct_run_blockers(tmp_path, windows=False) == {}


def test_strict_profile_marks_the_run_as_profile_managed(monkeypatch):
    runner = run_profiled_pytest
    seen = {}
    monkeypatch.delenv("VALIDATION_BASE", raising=False)
    monkeypatch.setenv(runner.PROFILE_MANAGED_ENV, "0")

    def fake_run(argv, cwd):
        seen["argv"] = argv
        seen["managed"] = runner.os.environ.get(runner.PROFILE_MANAGED_ENV)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr(runner.subprocess, "run", fake_run)
    assert runner.main() == 0
    assert seen["argv"][1:] == ["-m", "pytest", "-q"]
    assert seen["managed"] == "1"
