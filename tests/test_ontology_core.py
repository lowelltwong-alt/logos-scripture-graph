"""Tests for the T990 ontology registry validator, including the failures it must catch."""
from __future__ import annotations

import copy

import pytest

from scripts import validate_ontology_core as v


@pytest.fixture(scope="module")
def reg():
    return v.load_yaml(v.REGISTRY)


@pytest.fixture(scope="module")
def adapter_template():
    return v.load_yaml(v.ADAPTER_DIR / "_TEMPLATE.adapter.yaml")


def _registry_errors(reg):
    rep = v.Report()
    v.validate_registry(reg, rep, predicate_registry=None, edge_types=None, axes=None, t450_lanes=None)
    return rep.errors


def _pred(reg, pid):
    return next(p for p in reg["predicates"] if p["id"] == pid)


def test_repository_files_validate():
    assert v.validate_all() == []


def test_main_reports_ok(capsys):
    assert v.main([]) == 0
    assert "Ontology registry OK" in capsys.readouterr().out


def test_registered_predicates_mirror_live_registry(reg):
    live = set(v.load_yaml(v.PREDICATE_REGISTRY)["predicates"])
    registered = {p["id"] for p in reg["predicates"] if p["status"] == "registered"}
    assert registered == live


def test_registry_is_non_authorizing(reg):
    assert reg["non_authorizing"] is True
    assert all(reg["authority"][k] is False for k in v.AUTHORITY_KEYS)


def test_snake_case_predicate_rejected(reg):
    bad = copy.deepcopy(reg)
    _pred(bad, "participatesIn")["id"] = "participates_in"
    assert any("lowerCamelCase" in e for e in _registry_errors(bad))


def test_plural_or_lowercase_node_class_rejected(reg):
    bad = copy.deepcopy(reg)
    bad["node_classes"][0]["id"] = "person_node"
    assert any("UpperCamelCase" in e for e in _registry_errors(bad))


def test_banned_vague_verb_rejected(reg):
    bad = copy.deepcopy(reg)
    _pred(bad, "informs")["id"] = "influences"
    assert any("banned vague verb" in e for e in _registry_errors(bad))


def test_missing_inverse_rejected(reg):
    bad = copy.deepcopy(reg)
    _pred(bad, "precedes").pop("inverse")
    assert any("inverse required" in e for e in _registry_errors(bad))


def test_duplicate_inverse_rejected(reg):
    bad = copy.deepcopy(reg)
    _pred(bad, "precedes")["inverse"] = "isQuotedBy"
    assert any("already used" in e for e in _registry_errors(bad))


def test_unknown_domain_class_rejected(reg):
    bad = copy.deepcopy(reg)
    _pred(bad, "locatedAt")["domain"] = ["Spaceship"]
    assert any("not a node class" in e for e in _registry_errors(bad))


def test_predicate_registry_drift_detected(reg):
    rep = v.Report()
    live = copy.deepcopy(v.load_yaml(v.PREDICATE_REGISTRY))
    live["predicates"]["newUnreviewedEdge"] = {}
    v.validate_registry(reg, rep, predicate_registry=live, edge_types=None, axes=None, t450_lanes=None)
    assert any("newUnreviewedEdge" in e for e in rep.errors)


def test_legacy_map_target_must_exist(reg):
    lm = copy.deepcopy(v.load_yaml(v.LEGACY_MAP))
    lm["terms"][0]["canonical"] = "quotesFromSomewhere"
    rep = v.Report()
    v.validate_legacy_map(lm, reg, rep)
    assert any("is not a predicate" in e for e in rep.errors)


@pytest.mark.parametrize(
    "mutate, message",
    [
        (lambda a: a.update(namespace="logos"), "reserved"),
        (lambda a: a.update(imports_data=True), "imports_data"),
        (lambda a: a.update(redefines_core=True), "redefine"),
        (lambda a: a.update(discipline="astrology"), "unknown discipline"),
        (lambda a: a["mappings"][0].update(core_term="Spaceship"), "unknown node_class"),
        (lambda a: a["mappings"][0].update(core_kind="predicate", core_term="relatedTo"), "banned vague verb"),
        (lambda a: a["mappings"][0].update(match_type="sort_of"), "bad match_type"),
        (lambda a: a["unmapped_terms"][0].update(reason=""), "needs a reason"),
    ],
)
def test_scholar_adapter_guards(reg, adapter_template, mutate, message):
    bad = copy.deepcopy(adapter_template)
    mutate(bad)
    rep = v.Report()
    v.validate_adapter(bad, reg, rep, "test.adapter.yaml", set())
    assert any(message in e for e in rep.errors), rep.errors


def test_template_adapter_is_valid(reg, adapter_template):
    rep = v.Report()
    v.validate_adapter(adapter_template, reg, rep, "_TEMPLATE.adapter.yaml", set())
    assert rep.errors == []


def test_duplicate_adapter_namespace_rejected(reg, adapter_template):
    rep = v.Report()
    seen: set[str] = set()
    v.validate_adapter(adapter_template, reg, rep, "a.adapter.yaml", seen)
    v.validate_adapter(adapter_template, reg, rep, "b.adapter.yaml", seen)
    assert any("already used" in e for e in rep.errors)


def test_theographic_adapter_is_data_free():
    ad = v.load_yaml(v.ADAPTER_DIR / "theographic.adapter.yaml")
    assert ad["imports_data"] is False
    assert ad["source"]["licence"] == "CC-BY-SA-4.0"


def test_competency_questions_cover_many_disciplines():
    cq = v.load_yaml(v.COMPETENCY)
    disciplines = {q["discipline"] for q in cq["questions"]}
    assert {"biblical_archaeology", "systematic_theology", "theological_anthropology",
            "ai_governance", "textual_criticism"} <= disciplines
    assert any(q["expect"] == "keep_apart" for q in cq["questions"])


def test_competency_question_with_unknown_term_rejected(reg):
    cq = copy.deepcopy(v.load_yaml(v.COMPETENCY))
    cq["questions"][0]["needs"].append("timeMachineOf")
    rep = v.Report()
    v.validate_competency(cq, reg, rep)
    assert any("timeMachineOf" in e for e in rep.errors)


def test_high_risk_predicate_needs_decision_card(reg):
    bad = copy.deepcopy(reg)
    _pred(bad, "fulfills").pop("decision_rule")
    assert any("decision_rule required" in e for e in _registry_errors(bad))


def test_deprecated_predicate_needs_replacement(reg):
    bad = copy.deepcopy(reg)
    _pred(bad, "informs").pop("replaced_by")
    assert any("replaced_by" in e for e in _registry_errors(bad))


def test_legacy_map_cannot_point_at_deprecated_term(reg):
    lm = copy.deepcopy(v.load_yaml(v.LEGACY_MAP))
    lm["terms"][0]["canonical"] = "informs"
    rep = v.Report()
    v.validate_legacy_map(lm, reg, rep)
    assert any("deprecated" in e for e in rep.errors)


def test_entity_facet_axis_must_name_known_class(reg):
    bad = copy.deepcopy(reg)
    bad["entity_facet_axes"][0]["applies_to"] = ["Spaceship"]
    assert any("not a node class" in e for e in _registry_errors(bad))


def test_every_question_kind_present():
    cq = v.load_yaml(v.COMPETENCY)
    assert {q["expect"] for q in cq["questions"]} == {"answer", "keep_apart", "abstain"}
