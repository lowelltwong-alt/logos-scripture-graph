#!/usr/bin/env python3
"""Validate T464 multi-model comparison and owner-decision docket artifacts."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.t423_chunk_map_utils import canonical_books

SCRATCH_ROOT = ROOT / ".ai" / "scratch" / "multi_model_bible_chunking"
COMPARISON = SCRATCH_ROOT / "comparison"
MANIFEST = SCRATCH_ROOT / "manifest.yaml"
CODEX_MODEL_ID = "M4_codex_gpt55"
FABLE_MODEL_ID = "M6_fable5"
STALE_MODEL_IDS = {"M2_codex", "M3_claude", "M4_gemini", "M5_composer_alt"}
DECISION_STATUSES = {
    "consensus_low_risk_candidate",
    "codex_fable_recommended_candidate",
    "frontier_review_required",
    "owner_decision_required",
    "harness_fix_or_rerun_required",
    "phase2_deferred",
}
REQUIRED_COMPARISON_FILES = {
    "agreement_chunks.jsonl",
    "disagreement_delta.jsonl",
    "model_agreement_matrix.yaml",
    "delta_focus_queue.yaml",
    "delta_summary.md",
    "owner_decision_docket.yaml",
    "frontier_review_queue.jsonl",
    "harness_improvement_queue.md",
}
REQUIRED_MODEL_FILES = {
    "model_manifest.yaml",
    "marathon_progress.yaml",
    "whole_bible_chunk_map.jsonl",
    "low_confidence_register.jsonl",
    "frontier_escalation_queue.jsonl",
    "atlas_candidate_feed.jsonl",
    "model_quality_summary.md",
}


def _rel(path: Path) -> str:
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def _read_yaml(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        parts = text.split("---\n", 2)
        if len(parts) == 3:
            text = parts[1] + "\n" + parts[2]
    data = yaml.safe_load(text)
    if not isinstance(data, dict):
        raise ValueError(f"{_rel(path)}: expected YAML mapping")
    return data


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    if not path.is_file():
        return rows
    with path.open("r", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            row = json.loads(stripped)
            if not isinstance(row, dict):
                raise ValueError(f"{_rel(path)}:{line_no}: expected JSON object")
            rows.append(row)
    return rows


def _active_models(manifest: dict[str, Any]) -> list[str]:
    active = manifest.get("model_count", {}).get("active_slots", [])
    if not isinstance(active, list):
        return []
    return [str(item) for item in active]


def _assert_non_authorizing(row: dict[str, Any], label: str, errors: list[str]) -> None:
    if row.get("non_authorizing") is not True:
        errors.append(f"{label}: non_authorizing must be true")
    _assert_no_authority(row, label, errors)


def _assert_no_authority(row: dict[str, Any], label: str, errors: list[str]) -> None:
    for key in ("promotion_authority", "atlas_promotion_authority"):
        if row.get(key) not in (None, "none"):
            errors.append(f"{label}: {key} must be none")
    forbidden_truth = (
        "reviewed_gold",
        "chunk_output",
        "child_span_authority",
        "route_behavior_authority",
        "evaluator_behavior_authority",
        "graph_truth",
        "retrieval_truth",
        "vector_truth",
        "theology_authority",
        "working_title_is_boundary_authority",
    )
    for key in forbidden_truth:
        if row.get(key) is True:
            errors.append(f"{label}: forbidden authority field {key}=true")


RESEARCH_SLOTS = {
    "M7_sol": ("pending_marathon_start", "corrective_rereview_in_progress"),
    "M8_fable": ("pending_marathon_start", "marathon_in_progress"),
}
# Slots that finished all 66 books after the archived comparison was made. They must meet every completeness
# rule of a finished slot. They only stay out of a comparison that was made without them.
FINISHED_AFTER_COMPARISON = {"M8_fable"}
M7_ARCHIVED_PROGRESS_SHA256 = "32c2b6f582e3c4c18a3ac1393f2b6cac5c1a5c42eb0ac4cf44b6be2ff1e6d0b6"
M5_ARCHIVED_MANIFEST_SHA256 = "88b2ea40e23ab2a199b0e2e171baba756d1e8caa1d36a0bbd6aeb6bb92f2b90d"
ARCHIVED_COMPARISON_SHA256 = "e151cadf919ed3c3f146c75063f4ae26febdf62e74493eb0ff22c167e9790430"



def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _classify_slots(
    root: Path, manifest: dict[str, Any], active: list[str], errors: list[str], blockers: list[str] | None
) -> set[str]:
    if manifest.get("canon_promotion") != "forbidden_in_scratch":
        errors.append("research CI requires canon_promotion: forbidden_in_scratch")
    registry = manifest.get("models")
    if not isinstance(registry, dict):
        errors.append("manifest models must be a mapping")
        return set()
    research = set()
    for model_id in active:
        entry = registry.get(model_id)
        if not isinstance(entry, dict) or entry.get("folder") != f"{model_id}/":
            errors.append(f"manifest slot {model_id}: missing or misdirected model record")
            continue
        local_manifest = root / model_id / "model_manifest.yaml"
        local_progress = root / model_id / "marathon_progress.yaml"
        if not local_manifest.is_file() or not local_progress.is_file():
            errors.append(f"{model_id}: missing model manifest or progress")
            continue
        metadata = _read_yaml(local_manifest)
        progress = _read_yaml(local_progress)
        if metadata.get("model_id") != model_id or progress.get("model_id") != model_id:
            errors.append(f"{model_id}: model identity disagrees with its manifest or progress")
            continue
        registry_complete = entry.get("status") == "complete" and entry.get("books_completed") == entry.get("books_total") == 66
        if registry_complete:
            progress_complete = progress.get("marathon_status") == "complete" and progress.get("books_completed") == progress.get("books_total") == 66
            if progress_complete and metadata.get("status") in {"complete", "marathon_complete"} and metadata.get("books_completed") == metadata.get("books_total") == 66:
                continue
            matrix = root / "comparison" / "model_agreement_matrix.yaml"
            if (
                blockers is not None and model_id == "M5_gemini_thinking" and progress_complete
                and _sha256(local_manifest) == M5_ARCHIVED_MANIFEST_SHA256
                and matrix.is_file() and _sha256(matrix) == ARCHIVED_COMPARISON_SHA256
            ):
                blockers.append("M5_gemini_thinking: archived comparison includes M5, but its model manifest conflicts with the completed progress record")
                continue
            errors.append(f"{model_id}: registry, model manifest and progress must agree on 66-book completion")
            continue
        expected = RESEARCH_SLOTS.get(model_id)
        if blockers is None or expected is None:
            errors.append(f"{model_id}: a declared complete 66-book slot is required")
            continue
        completed = metadata.get("books_completed")
        progress_matches = progress.get("marathon_status") in {"in_progress", expected[1]} and progress.get("books_completed") == completed
        archived_m7 = (
            model_id == "M7_sol"
            and progress.get("marathon_status") == "complete"
            and progress.get("books_completed") == 66
            and _sha256(local_progress) == M7_ARCHIVED_PROGRESS_SHA256
        )
        if (
            entry.get("status") != expected[0]
            or entry.get("books_completed") != 0
            or entry.get("books_total") != 66
            or metadata.get("status") != expected[1]
            or type(completed) is not int
            or not 0 <= completed < 66
            or not (progress_matches or archived_m7)
            or progress.get("books_total") != 66
        ):
            errors.append(f"{model_id}: inconsistent unfinished research identity, status, or reported coverage")
            continue
        if completed > sum(1 for path in (root / model_id).glob("book_chunks/*/chunks.jsonl") if path.is_file()):
            errors.append(f"{model_id}: reported coverage exceeds available per-book evidence")
            continue
        for record, label in ((entry, f"registry slot {model_id}"), (metadata, _rel(local_manifest)), (progress, _rel(local_progress))):
            _assert_research_non_authorizing(record, label, errors)
        _validate_present_research_artifacts(root / model_id, errors)
        if archived_m7:
            blockers.append("M7_sol: archived 66-book progress conflicts with the active corrective rereview manifest")
        research.add(model_id)
    return research


def _assert_research_non_authorizing(record: dict[str, Any], label: str, errors: list[str]) -> None:
    for field in ("non_authorizing", "candidate_only"):
        if field in record and record[field] is not True:
            errors.append(f"{label}: {field} must be true")
    _assert_no_authority(record, label, errors)


def _validate_present_research_artifacts(folder: Path, errors: list[str]) -> None:
    """Check present research outputs even when whole-Bible outputs cannot exist yet."""
    chunks = sorted(folder.glob("book_chunks/*/chunks.jsonl"))
    aggregate_files = [
        folder / name for name in sorted(REQUIRED_MODEL_FILES) if name.endswith(".jsonl")
    ]
    for path in chunks + aggregate_files:
        if not path.is_file():
            continue
        rows = _read_jsonl(path)
        is_book = path.name == "chunks.jsonl"
        if is_book and not rows:
            errors.append(f"{_rel(path)}: present book chunk file must contain records")
        for i, row in enumerate(rows, start=1):
            label = f"{_rel(path)}:{i}"
            if is_book and (row.get("book") != path.parent.name or row.get("model_id") != folder.name):
                errors.append(f"{label}: record book and model must match its lane path")
            _assert_research_non_authorizing(row, label, errors)


def _validate_models(
    root: Path,
    active_models: list[str],
    errors: list[str],
    *,
    research: set[str],
    blockers: list[str],
) -> None:
    canon = set(canonical_books())
    for model_id in active_models:
        folder = root / model_id
        if not folder.is_dir():
            errors.append(f"missing model folder {_rel(folder)}")
            continue
        missing_sink = blockers if model_id in research else errors
        for filename in sorted(REQUIRED_MODEL_FILES):
            if not (folder / filename).is_file():
                missing_sink.append(f"missing {_rel(folder / filename)}")
        manifest_path = folder / "model_manifest.yaml"
        if manifest_path.is_file():
            model_manifest = _read_yaml(manifest_path)
            if model_manifest.get("model_id") != model_id:
                errors.append(f"{_rel(manifest_path)}: model_id must be {model_id}")
        chunks = folder / "book_chunks"
        book_dirs = {path.name for path in chunks.iterdir() if path.is_dir()} if chunks.is_dir() else set()
        chunks_present = {book for book in book_dirs if (chunks / book / "chunks.jsonl").is_file()}
        if missing_books := sorted(canon - chunks_present):
            missing_sink.append(f"{_rel(folder)}: missing canonical book chunks ({len(missing_books)}): {missing_books}")
        if extra_books := sorted(book_dirs - canon):
            errors.append(f"{_rel(folder)}: noncanonical book chunk dirs {extra_books}")
        strategy_dir = folder / "book_strategy"
        strategy_books = {path.stem for path in strategy_dir.glob("*.md") if path.is_file()}
        if missing_strategies := sorted(canon - strategy_books):
            missing_sink.append(f"{_rel(strategy_dir)}: missing strategies ({len(missing_strategies)}): {missing_strategies}")
        if extra_strategies := sorted(strategy_books - canon):
            errors.append(f"{_rel(strategy_dir)}: noncanonical strategies {extra_strategies}")


def _validate_outputs(
    *,
    active_models: list[str],
    agreements: list[dict[str, Any]],
    deltas: list[dict[str, Any]],
    matrix: dict[str, Any],
    docket: dict[str, Any],
    frontier_rows: list[dict[str, Any]],
    errors: list[str],
) -> None:
    if matrix.get("models_compared") != active_models:
        errors.append("model_agreement_matrix.yaml models_compared must match manifest active_slots")
    if matrix.get("complete_model_count") != len(active_models):
        errors.append("model_agreement_matrix.yaml complete_model_count mismatch")
    if set(matrix.get("books_compared", [])) != set(canonical_books()):
        errors.append("model_agreement_matrix.yaml must compare all 66 canonical books")

    ids_in_docket: set[str] = set()
    statuses = docket.get("statuses", {})
    if not isinstance(statuses, dict):
        errors.append("owner_decision_docket.yaml statuses must be a mapping")
        statuses = {}
    for status, entries in statuses.items():
        if status not in DECISION_STATUSES:
            errors.append(f"owner_decision_docket.yaml unknown status {status}")
        if not isinstance(entries, list):
            errors.append(f"owner_decision_docket.yaml statuses.{status} must be a list")
            continue
        for index, entry in enumerate(entries, start=1):
            if not isinstance(entry, dict):
                errors.append(f"owner_decision_docket.yaml statuses.{status}[{index}] must be a mapping")
                continue
            _assert_non_authorizing(entry, f"docket {status}[{index}]", errors)
            source_id = str(entry.get("source_id", ""))
            if source_id:
                ids_in_docket.add(source_id)

    agreement_ids: set[str] = set()
    for index, row in enumerate(agreements, start=1):
        label = f"agreement_chunks.jsonl:{index}"
        _assert_non_authorizing(row, label, errors)
        agreement_id = str(row.get("agreement_id", ""))
        if not agreement_id:
            errors.append(f"{label}: missing agreement_id")
        agreement_ids.add(agreement_id)
        if row.get("docket_status") not in DECISION_STATUSES:
            errors.append(f"{label}: invalid docket_status")
        if "variant_hot_zone" in set(row.get("risk_flags", [])) and row.get("docket_status") != "frontier_review_required":
            errors.append(f"{label}: variant hot zone must route to frontier_review_required")
        if row.get("requires_frontier_review") is True and row.get("docket_status") != "frontier_review_required":
            errors.append(f"{label}: frontier-required agreement must route to frontier_review_required")
        models_agreeing = set(row.get("models_agreeing", []))
        if not models_agreeing.issubset(set(active_models)):
            errors.append(f"{label}: models_agreeing outside active model set")

    delta_ids: set[str] = set()
    for index, row in enumerate(deltas, start=1):
        label = f"disagreement_delta.jsonl:{index}"
        _assert_non_authorizing(row, label, errors)
        delta_id = str(row.get("delta_id", ""))
        if not delta_id:
            errors.append(f"{label}: missing delta_id")
        delta_ids.add(delta_id)
        if row.get("docket_status") not in DECISION_STATUSES:
            errors.append(f"{label}: invalid docket_status")
        if "variant_hot_zone" in set(row.get("risk_flags", [])) and row.get("docket_status") != "frontier_review_required":
            errors.append(f"{label}: variant hot zone must route to frontier_review_required")
        if row.get("decision_route") != row.get("docket_status"):
            errors.append(f"{label}: decision_route must equal docket_status")
        if row.get("requires_frontier_review") is True and row.get("docket_status") != "frontier_review_required":
            errors.append(f"{label}: frontier-required delta must route to frontier_review_required")
        models = row.get("models", {})
        if isinstance(models, dict):
            model_keys = set(str(key) for key in models)
            if not model_keys.issubset(set(active_models)):
                errors.append(f"{label}: delta model set contains inactive model id")
            m4 = models.get(CODEX_MODEL_ID)
            m6 = models.get(FABLE_MODEL_ID)
            if isinstance(m4, str) and isinstance(m6, str) and m4 == m6:
                if row.get("recommended_candidate_basis") != "codex_fable_alignment":
                    errors.append(f"{label}: M4/M6 agreement must be marked codex_fable_alignment")

    missing_from_docket = (agreement_ids | delta_ids) - ids_in_docket
    if missing_from_docket:
        errors.append(f"owner_decision_docket.yaml missing source ids: {sorted(missing_from_docket)[:10]}")

    for index, row in enumerate(frontier_rows, start=1):
        label = f"frontier_review_queue.jsonl:{index}"
        _assert_non_authorizing(row, label, errors)
        if row.get("source_id") not in agreement_ids | delta_ids:
            errors.append(f"{label}: source_id must reference agreement or delta ledger")


def _finished_after_comparison(
    root: Path, active: list[str], research: set[str], errors: list[str], blockers: list[str] | None
) -> set[str]:
    """Finished slots that the unchanged archived comparison does not cover. Always empty in the strict profile."""
    matrix = root / "comparison" / "model_agreement_matrix.yaml"
    if blockers is None or not matrix.is_file() or _sha256(matrix) != ARCHIVED_COMPARISON_SHA256:
        return set()
    later = {model for model in active if model in FINISHED_AFTER_COMPARISON and model not in research}
    for model_id in sorted(later):
        for filename in ("model_manifest.yaml", "marathon_progress.yaml"):
            path = root / model_id / filename
            if path.is_file():
                _assert_research_non_authorizing(_read_yaml(path), _rel(path), errors)
        _validate_present_research_artifacts(root / model_id, errors)
    return later


def validate(root: Path = ROOT, *, research_blockers: list[str] | None = None) -> list[str]:
    errors: list[str] = []
    scratch = root / ".ai" / "scratch" / "multi_model_bible_chunking"
    comparison = scratch / "comparison"
    manifest_path = scratch / "manifest.yaml"
    if not manifest_path.is_file():
        return [f"missing {_rel(manifest_path)}"]
    manifest = _read_yaml(manifest_path)
    active_models = _active_models(manifest)
    if len(active_models) != len(set(active_models)):
        errors.append("manifest active_slots contains duplicate model IDs")
    if any(not re.fullmatch(r"M[0-9]+_[A-Za-z0-9_]+", model) for model in active_models):
        errors.append("manifest active_slots contains an invalid model ID")
        return errors
    stale_active = sorted(set(active_models).intersection(STALE_MODEL_IDS))
    if stale_active:
        errors.append(f"manifest active_slots contains stale model ids: {stale_active}")

    blockers = research_blockers if research_blockers is not None else []
    research = _classify_slots(scratch, manifest, active_models, errors, research_blockers)
    finished_later = _finished_after_comparison(scratch, active_models, research, errors, research_blockers)
    comparison_models = [model for model in active_models if model not in research | finished_later]
    if len(comparison_models) < 6:
        errors.append("T464 requires six active complete model slots")
    blockers.extend(f"{model}: unfinished, excluded from the completed comparison" for model in sorted(research))
    blockers.extend(
        f"{model}: finished after the archived comparison and not in it. A new comparison is required before promotion"
        for model in sorted(finished_later)
    )
    _validate_models(scratch, active_models, errors, research=research, blockers=blockers)

    for filename in REQUIRED_COMPARISON_FILES:
        if not (comparison / filename).is_file():
            errors.append(f"missing {_rel(comparison / filename)}")
    if errors:
        return errors

    agreements = _read_jsonl(comparison / "agreement_chunks.jsonl")
    deltas = _read_jsonl(comparison / "disagreement_delta.jsonl")
    frontier_rows = _read_jsonl(comparison / "frontier_review_queue.jsonl")
    matrix = _read_yaml(comparison / "model_agreement_matrix.yaml")
    docket = _read_yaml(comparison / "owner_decision_docket.yaml")

    for path in REQUIRED_COMPARISON_FILES:
        text = (comparison / path).read_text(encoding="utf-8")
        for stale in STALE_MODEL_IDS:
            pattern = rf"(?<![A-Za-z0-9_]){re.escape(stale)}(?![A-Za-z0-9_])"
            if re.search(pattern, text):
                errors.append(f"{_rel(comparison / path)} contains stale model id {stale}")

    _validate_outputs(
        active_models=comparison_models,
        agreements=agreements,
        deltas=deltas,
        matrix=matrix,
        docket=docket,
        frontier_rows=frontier_rows,
        errors=errors,
    )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--research-ci", action="store_true", help="Inventory explicitly unfinished slots without granting promotion readiness.")
    args = parser.parse_args()
    blockers = [] if args.research_ci else None
    try:
        errors = validate(research_blockers=blockers)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        errors = [str(exc)]
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    if blockers:
        print("T464 research CI: existing completed comparison validated. Promotion remains blocked.")
        for item in blockers:
            print(f"PROMOTION BLOCKER: {item}")
    else:
        print("T464 multi-model comparison decision docket validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
