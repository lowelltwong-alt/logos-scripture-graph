"""Tests for the T990 prior-work reconciliation validator: one pass and one failure per rule."""
from __future__ import annotations

import copy

import pytest

from scripts import validate_ontology_core as v
from scripts import validate_prior_work_reconciliation as r


@pytest.fixture(scope="module")
def good():
    reg = v.load_yaml(v.REGISTRY)
    merged = v.merged_registry(reg, [p for _, p in v.load_packs()])
    return v.load_yaml(v.RECONCILIATION), v.load_yaml(v.LEGACY_MAP), merged


def _errors(rec, lm, merged):
    rep = v.Report()
    r.validate_record(rec, lm, merged, rep)
    return rep.errors


def _art(rec, aid):
    return next(a for a in rec["artifacts"] if a["id"] == aid)


def test_repository_record_validates():
    assert r.validate_all() == []


def test_main_reports_ok(capsys):
    assert r.main() == 0
    assert "Prior-work reconciliation OK" in capsys.readouterr().out


def test_too_few_artifacts_rejected(good):
    rec, lm, merged = copy.deepcopy(good[0]), good[1], good[2]
    rec["artifacts"] = rec["artifacts"][:20]
    assert any("inventory_ref says 34" in e or "is missing" in e for e in _errors(rec, lm, merged))


def test_missing_artifact_id_rejected(good):
    rec = copy.deepcopy(good[0])
    rec["artifacts"] = [a for a in rec["artifacts"] if a["id"] != "PW07"]
    assert any("PW07 is missing" in e for e in _errors(rec, good[1], good[2]))


def test_duplicate_artifact_id_rejected(good):
    rec = copy.deepcopy(good[0])
    rec["artifacts"].append(copy.deepcopy(rec["artifacts"][0]))
    assert any("duplicate artifact ids" in e for e in _errors(rec, good[1], good[2]))


def test_bad_disposition_rejected(good):
    rec = copy.deepcopy(good[0])
    _art(rec, "PW01")["disposition"] = "done"
    assert any("bad disposition" in e for e in _errors(rec, good[1], good[2]))


def test_not_examined_rejected(good):
    rec = copy.deepcopy(good[0])
    _art(rec, "PW01")["examined"] = "not_examined"
    assert any("not_examined is not allowed" in e for e in _errors(rec, good[1], good[2]))


def test_mapped_without_terms_rejected(good):
    rec = copy.deepcopy(good[0])
    a = _art(rec, "PW01")
    a["legacy_sources"], a["pack_terms"] = [], []
    assert any("no legacy source with a term" in e for e in _errors(rec, good[1], good[2]))


def test_mapped_with_only_a_pack_term_passes(good):
    rec = copy.deepcopy(good[0])
    a = _art(rec, "PW06")
    assert a["disposition"] == "adopted" and a["legacy_sources"] == [] and a["pack_terms"]
    assert _errors(rec, good[1], good[2]) == []


def test_unknown_pack_term_rejected(good):
    rec = copy.deepcopy(good[0])
    _art(rec, "PW06")["pack_terms"] = ["noSuchTerm"]
    assert any("noSuchTerm" in e for e in _errors(rec, good[1], good[2]))


def test_out_of_scope_needs_reason(good):
    rec = copy.deepcopy(good[0])
    del _art(rec, "PW28")["reason"]
    assert any("PW28 is out_of_scope and needs a reason" in e for e in _errors(rec, good[1], good[2]))


def test_superseded_needs_reason(good):
    rec = copy.deepcopy(good[0])
    del _art(rec, "PW30")["reason"]
    assert any("PW30 is superseded and needs a reason" in e for e in _errors(rec, good[1], good[2]))


def test_item_without_disposition_rejected(good):
    rec = copy.deepcopy(good[0])
    _art(rec, "PW34")["items"][0]["disposition"] = "not_examined"
    assert any("needs a valid disposition" in e for e in _errors(rec, good[1], good[2]))


def test_pw34_items_cover_every_named_file(good):
    ids = {i["id"] for i in _art(good[0], "PW34")["items"]}
    assert {"T391", "T492", "T493", "T495", "T497", "bible_verse_passage_coverage_taxonomy"} <= ids


def test_legacy_source_missing_from_map_rejected(good):
    rec = copy.deepcopy(good[0])
    _art(rec, "PW01")["legacy_sources"].append("no_such_source")
    assert any("no_such_source" in e for e in _errors(rec, good[1], good[2]))


def test_legacy_source_assigned_to_other_artifact_rejected(good):
    rec = copy.deepcopy(good[0])
    _art(rec, "PW02")["legacy_sources"].append("scripture_predicate_registry")
    assert any("the map assigns it to PW01" in e for e in _errors(rec, good[1], good[2]))


def test_map_source_with_unknown_artifact_rejected(good):
    lm = copy.deepcopy(good[1])
    lm["sources"][0]["artifact"] = "PW99"
    assert any("PW99" in e for e in _errors(good[0], lm, good[2]))


def test_missing_conflict_rejected(good):
    rec = copy.deepcopy(good[0])
    rec["conflicts"] = [c for c in rec["conflicts"] if c["id"] != "C9"]
    assert any("C9 is missing" in e for e in _errors(rec, good[1], good[2]))


def test_gap_without_resolution_rejected(good):
    rec = copy.deepcopy(good[0])
    next(g for g in rec["gaps"] if g["id"] == "G4")["resolution"] = ""
    assert any("G4 is missing or has no resolution" in e for e in _errors(rec, good[1], good[2]))


def test_unknown_decision_ref_rejected(good):
    rec = copy.deepcopy(good[0])
    _art(rec, "PW17")["decision_ref"] = "OD-9"
    assert any("OD-9" in e for e in _errors(rec, good[1], good[2]))


def test_decision_ref_list_accepted(good):
    assert _art(good[0], "PW14")["decision_ref"] == ["OD-1", "OD-2"]
    assert _errors(good[0], good[1], good[2]) == []


def test_legacy_row_with_unknown_decision_ref_rejected(good):
    lm = copy.deepcopy(good[1])
    next(t for t in lm["terms"] if t.get("decision_ref"))["decision_ref"] = "OD-8"
    assert any("OD-8" in e for e in _errors(good[0], lm, good[2]))


def test_core_gap_missing_from_list_rejected(good):
    rec = copy.deepcopy(good[0])
    rec["core_gaps_deferred"].remove("hasToken")
    assert any("'hasToken'" in e and "core_gaps_deferred" in e for e in _errors(rec, good[1], good[2]))


def test_core_gap_list_covers_every_deferred_row(good):
    deferred = {t["legacy"] for t in good[1]["terms"] if t.get("disposition") == "core_gap_deferred"}
    assert deferred <= set(good[0]["core_gaps_deferred"])
    assert "academic_historical" not in good[0]["core_gaps_deferred"]  # now OD-4, pending


def test_missing_record_reported(tmp_path):
    assert any("does not exist" in e for e in r.validate_all(tmp_path / "nope.yaml"))


# ---------------------------------------------------------------------------
# Baseline guard (T990): every OD id the pack's baseline uses must exist in the record.
# ---------------------------------------------------------------------------

def _packs():
    return [copy.deepcopy(p) for _, p in v.load_packs()]


def _errors_with_packs(rec, lm, merged, packs):
    rep = v.Report()
    r.validate_record(rec, lm, merged, rep, packs=packs)
    return rep.errors


def test_baseline_od_ids_exist_in_record(good):
    packs = _packs()
    used = set().union(*(r.baseline_decision_ids(p) for p in packs))
    assert {"OD-1", "OD-4", "OD-5"} <= used
    assert _errors_with_packs(good[0], good[1], good[2], packs) == []


def test_baseline_unknown_od_rejected(good):
    packs = _packs()
    custody = next(p for p in packs if p["namespace"] == "custody")
    custody["baseline"]["pending_decisions"].append("OD-9")
    assert any("baseline uses OD-9" in e for e in _errors_with_packs(good[0], good[1], good[2], packs))


def test_baseline_od_named_only_in_creed_block_rejected(good):
    packs = _packs()
    custody = next(p for p in packs if p["namespace"] == "custody")
    custody["baseline"]["creed"].setdefault("pending_owner_decision", {})["OD-8"] = ["creed.x"]
    assert any("baseline uses OD-8" in e for e in _errors_with_packs(good[0], good[1], good[2], packs))


def test_removing_od4_or_od5_from_record_rejected(good):
    for od in ("OD-4", "OD-5"):
        rec = copy.deepcopy(good[0])
        rec["owner_decisions"] = [d for d in rec["owner_decisions"] if d["id"] != od]
        errors = _errors_with_packs(rec, good[1], good[2], _packs())
        assert any(f"baseline uses {od}" in e for e in errors), (od, errors)


def test_record_carries_owner_decisions_od1_to_od6(good):
    decisions = {d["id"]: d for d in good[0]["owner_decisions"]}
    for od in ("OD-1", "OD-2", "OD-3", "OD-4", "OD-5", "OD-6"):
        assert decisions[od]["status"] == "decided", od
        assert decisions[od]["decided"]["by"] == "owner" and decisions[od]["decided"]["date"] == "2026-12-14", od
    assert "academic_historical" in decisions["OD-4"]["question"]
    assert "Filioque" in decisions["OD-5"]["recommended"] or "Filioque" in decisions["OD-5"]["context"]
    assert "D1" in decisions["OD-5"]["context"] and "2026-12-09" in decisions["OD-5"]["context"]


def test_core_gaps_deferred_lists_authority_use_not_academic_historical(good):
    listed = set(good[0]["core_gaps_deferred"])
    assert "authority_use_by_tradition" in listed and "academic_historical" not in listed


@pytest.mark.parametrize("n", [1, 17, 31, 32, 34])
def test_removing_any_inventory_artifact_fails(good, n):
    rec = copy.deepcopy(good[0])
    pid = f"PW{n:02d}"
    rec["artifacts"] = [a for a in rec["artifacts"] if a["id"] != pid]
    assert any(f"{pid} is missing" in e for e in _errors(rec, good[1], good[2]))


def test_inventory_ref_count_must_match(good):
    rec = copy.deepcopy(good[0])
    rec["inventory_ref"] = "T990 prior-work inventory (31 artifacts)"
    assert any("inventory_ref says 31" in e for e in _errors(rec, good[1], good[2]))


def test_extra_artifact_outside_inventory_rejected(good):
    rec = copy.deepcopy(good[0])
    extra = copy.deepcopy(rec["artifacts"][0])
    extra["id"] = "PW35"
    rec["artifacts"].append(extra)
    errs = _errors(rec, good[1], good[2])
    assert any("outside the inventory" in e for e in errs)


def test_stale_decision_pending_on_decided_od_rejected(good):
    rec = copy.deepcopy(good[0])
    rec["owner_decisions"][0]["decision_pending"] = "OD-1"
    rec["artifacts"][0]["decision_pending"] = "OD-1"
    errs = _errors(rec, good[1], good[2])
    assert any("OD-1 is decided but still carries decision_pending" in e for e in errs)
    assert any("stale decision_pending OD-1" in e for e in errs)
