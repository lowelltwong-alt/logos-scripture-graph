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
        (lambda a: (a["source"].update(version="unpinned; pin a commit at intake"),
                    a["verification"].update(upstream_checked=True, checked_at="2026-12-09")), "needs a pinned source.version"),
        (lambda a: a["verification"].update(upstream_checked=True, checked_at=None), "needs checked_at"),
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


# ---------------------------------------------------------------------------
# Ontology packs (T990). Tests 1 and 2 read the live custody pack; the rest use a
# minimal in-test pack so they do not depend on it.
# ---------------------------------------------------------------------------

def _mini_pack():
    q = ["assertion_mode", "evidence_ref"]
    return {
        "object_type": "logos_ontology_pack",
        "schema_version": "logos_ontology_pack.v1",
        "namespace": "mini",
        "title": "Mini test pack",
        "task_id": "T990",
        "status": "proposed",
        "non_authorizing": True,
        "extends": "ontology_core.yaml",
        "authority": {k: False for k in v.AUTHORITY_KEYS},
        "disciplines": ["mini_studies"],
        "node_classes": [
            {"id": "Scribe", "layer": "world_of_the_text", "broader": "Person", "status": "proposed",
             "definition": "A person who copied a manuscript."},
            {"id": "Repository", "layer": "world_of_the_text", "broader": "PeopleGroup", "status": "proposed",
             "definition": "An institution that holds manuscripts."},
            {"id": "Decree", "layer": "interpretation_and_theology", "broader": "Work", "status": "proposed",
             "definition": "A formal act of an authority."},
        ],
        "predicates": [
            {"id": "copiedBy", "inverse": "isCopyistOf", "domain": ["Manuscript"], "range": ["Scribe"],
             "lane": "manuscript_textual_witness", "risk": "medium", "status": "proposed",
             "scholarly_label": "scribe", "definition": "Who copied a manuscript.",
             "required_qualifiers": list(q)},
            {"id": "keptAt", "inverse": "keeps", "domain": ["Manuscript"], "range": ["Repository"],
             "lane": "manuscript_textual_witness", "risk": "low", "status": "proposed",
             "scholarly_label": "holding", "definition": "Where an object is kept.",
             "time_indexed": True, "required_qualifiers": q + ["valid_during"]},
            {"id": "condemns", "inverse": "isCondemnedBy", "domain": ["Decree"], "range": ["Scribe"],
             "lane": "orthodox_creedal_theology", "risk": "high", "status": "proposed",
             "scholarly_label": "condemnation", "definition": "A formal act against a person.",
             "decision_rule": "Record the act and issuer. Use asserted_by_source or reviewed_semantic only, never a model candidate.",
             "example": "A decree names a scribe.", "not_example": "Saying the scribe was wrong.",
             "do_not_export": True, "required_qualifiers": q + ["claimant"]},
            {"id": "issues", "inverse": "isIssuedBy", "domain": ["Agent"], "range": ["Decree"],
             "lane": "historical_cultural_reception", "risk": "low", "status": "proposed",
             "scholarly_label": "issued", "definition": "An authority issued a decree.",
             "required_qualifiers": list(q)},
        ],
        "entity_facet_axes": [
            {"id": "mini_format", "applies_to": ["Scribe"], "values": ["lay", "monastic"]},
        ],
        "qualifiers": {
            "mini_note": {"status": "proposed", "values": ["plain", "fancy"]},
        },
        "node_properties": ["mini_shelfmark"],
        "competency_questions": [
            {"id": "MIQ01", "discipline": "mini_studies", "question": "Who copied it and where is it kept?",
             "needs": ["Scribe", "Repository", "copiedBy", "keptAt", "mini_format", "mini_note"],
             "expect": "answer"},
            {"id": "MIQ02", "discipline": "mini_studies", "question": "What was condemned?",
             "needs": ["Decree", "condemns", "issues", "claimant"], "expect": "keep_apart",
             "note": "The act and the truth of the charge stay separate."},
        ],
    }


@pytest.fixture()
def pack():
    return _mini_pack()


def _pack_errors(pack, reg, name="mini.pack.yaml", namespaces=None):
    rep = v.Report()
    v.validate_pack(pack, reg, rep, name, set() if namespaces is None else namespaces, {})
    return rep.errors


def _mini_pred(pack, pid):
    return next(p for p in pack["predicates"] if p["id"] == pid)


def test_custody_pack_validates(reg):
    packs = v.load_packs()
    assert [n for n, _ in packs] == ["custody.pack.yaml"] or any(n == "custody.pack.yaml" for n, _ in packs)
    for name, live in packs:
        assert _pack_errors(live, reg, name) == [], name


def test_main_reports_pack_counts(capsys):
    assert v.main([]) == 0
    out = capsys.readouterr().out
    assert "packs" in out and "pack custody" in out and "predicates" in out


def test_mini_pack_is_valid(reg, pack):
    assert _pack_errors(pack, reg) == []


def test_pack_term_usable_in_adapter(reg, pack, adapter_template):
    merged = v.merged_registry(reg, [pack])
    ad = copy.deepcopy(adapter_template)
    ad["mappings"][0].update(core_term="Repository", core_kind="node_class")
    rep = v.Report()
    v.validate_adapter(ad, merged, rep, "t.adapter.yaml", set())
    assert rep.errors == []
    rep = v.Report()
    v.validate_adapter(ad, reg, rep, "t.adapter.yaml", set())
    assert any("unknown node_class" in e for e in rep.errors)


def test_legacy_map_may_target_pack_term(reg, pack):
    merged = v.merged_registry(reg, [pack])
    lm = copy.deepcopy(v.load_yaml(v.LEGACY_MAP))
    lm["terms"][0].update(kind="predicate", canonical="copiedBy")
    rep = v.Report()
    v.validate_legacy_map(lm, merged, rep)
    assert not any("copiedBy" in e for e in rep.errors)
    rep = v.Report()
    v.validate_legacy_map(lm, reg, rep)
    assert any("copiedBy" in e for e in rep.errors)


def test_pack_question_may_name_core_and_pack_terms(reg, pack):
    pack["competency_questions"][0]["needs"] += ["Person", "quotesFrom", "event_type", "confidence"]
    assert _pack_errors(pack, reg) == []


def test_pack_subclass_of_core_class_ok(reg, pack):
    assert next(c for c in pack["node_classes"] if c["id"] == "Scribe")["broader"] == "Person"
    assert _pack_errors(pack, reg) == []


def test_core_competency_file_ignores_packs(reg, pack):
    cq = copy.deepcopy(v.load_yaml(v.COMPETENCY))
    cq["questions"][0]["needs"].append("Decree")
    rep = v.Report()
    v.validate_competency(cq, reg, rep)
    assert any("Decree" in e for e in rep.errors)


def _set(key, value):
    return lambda p: p.__setitem__(key, value)


def _pred_set(pid, **kw):
    return lambda p: _mini_pred(p, pid).update(kw)


def _drop_questions_using(term):
    def mutate(p):
        for q in p["competency_questions"]:
            q["needs"] = [t for t in q["needs"] if t != term]
    return mutate


def _add_axis(axis_id):
    return lambda p: p["entity_facet_axes"].append(
        {"id": axis_id, "applies_to": ["Scribe"], "values": ["a_value"]})


@pytest.mark.parametrize(
    "mutate, message",
    [
        (_set("object_type", "logos_ontology_core"), "object_type"),  # 8
        (_set("namespace", "logos"), "reserved"),  # 9
        (_set("namespace", "other"), "file stem"),  # 10
        (lambda p: p["authority"].update(imports_external_data=True), "authority.imports_external_data"),  # 12
        (_set("non_authorizing", False), "non_authorizing"),  # 13
        (_set("naming_rules", {}), "may not redefine the core"),  # 14a
        (_set("layers", []), "may not redefine the core"),  # 14b
        (lambda p: p["node_classes"][0].update(id="Person"), "collides with the core"),  # 15
        (_pred_set("copiedBy", id="memberOf"), "collides with the core"),  # 16
        (_pred_set("copiedBy", id="isQuotedBy"), "collides with the core"),  # 17
        (_pred_set("copiedBy", inverse="quotesFrom"), "collides with the core"),  # 18
        (_pred_set("copiedBy", id="appealsTo"), "reserved"),  # 19
        (_pred_set("copiedBy", id="memberof"), "nearly collides"),  # 20
        (lambda p: p["qualifiers"].update(claimant={"status": "proposed", "values": ["x"]}),
         "collides with the core"),  # 21
        (_add_axis("event_type"), "collides with the core"),  # 22
        (lambda p: p["disciplines"].append("biblical_studies"), "collides with the core"),  # 23
        (lambda p: p["node_classes"][0].update(status="registered"), "never 'registered'"),  # 24
        (lambda p: p["node_classes"][0].update(broader="Spaceship"), "broader"),  # 25
        (_pred_set("copiedBy", domain=["Spaceship"]), "not a node class"),  # 26
        (_pred_set("copiedBy", id="copied_by"), "lowerCamelCase"),  # 27
        (_pred_set("copiedBy", id="influences"), "banned vague verb"),  # 28
        (lambda p: _mini_pred(p, "condemns").pop("decision_rule"), "decision_rule required"),  # 29
        (_pred_set("condemns", required_qualifiers=["assertion_mode", "evidence_ref"]), "claimant must be"),  # 30
        (_pred_set("keptAt", required_qualifiers=["assertion_mode", "evidence_ref"]), "needs valid_during"),  # 31
        (_pred_set("copiedBy", required_qualifiers=["assertion_mode", "no_such_qualifier"]), "unknown qualifier"),  # 32
        (_pred_set("copiedBy", id="isHeretical"), "states a verdict"),  # 33
        (lambda p: p["entity_facet_axes"][0].update(values=["heretical", "lay"]), "verdict word"),  # 34
        (lambda p: p["competency_questions"][0]["needs"].append("timeMachineOf"), "unknown term"),  # 35
        (lambda p: p["competency_questions"][0]["needs"].append("isCopyistOf"), "unknown term"),  # 36
        (lambda p: p["competency_questions"][0].update(id="CQ77"), "belong to the core"),  # 37
        (lambda p: p["competency_questions"][0].update(id="CQ01"), "duplicate id"),  # 38
        (lambda p: p["competency_questions"][1].update(expect="answer"), "at least one keep_apart"),  # 39
        (_drop_questions_using("keptAt"), "used by no competency question"),  # 40
        (_pred_set("copiedBy", lane="no_such_lane"), "not a T450 lane"),  # 41
    ],
)
def test_pack_guards(reg, pack, mutate, message):
    mutate(pack)
    errors = _pack_errors(pack, reg)
    assert any(message in e for e in errors), errors


def test_namespace_reused_by_adapter_rejected(reg, pack, adapter_template):
    namespaces: set[str] = set()
    assert _pack_errors(pack, reg, namespaces=namespaces) == []
    ad = copy.deepcopy(adapter_template)
    ad["namespace"] = "mini"
    rep = v.Report()
    v.validate_adapter(ad, reg, rep, "mini.adapter.yaml", namespaces)
    assert any("already used" in e for e in rep.errors)
    assert any("already used" in e for e in _pack_errors(pack, reg, namespaces={"mini"}))


def test_adapter_excluded_field_also_mapped_rejected(reg, adapter_template):
    ad = copy.deepcopy(adapter_template)
    ad["licence_lane"] = 2
    ad["excluded_fields"] = [{"external_term": ad["mappings"][0]["external_term"], "reason": "no licence"}]
    rep = v.Report()
    v.validate_adapter(ad, reg, rep, "t.adapter.yaml", set())
    assert any("also mapped" in e for e in rep.errors)
    ad["excluded_fields"] = [{"external_term": "@ln", "reason": "permission only"}]
    rep = v.Report()
    v.validate_adapter(ad, reg, rep, "t.adapter.yaml", set())
    assert rep.errors == []
    ad["licence_lane"] = 4
    rep = v.Report()
    v.validate_adapter(ad, reg, rep, "t.adapter.yaml", set())
    assert any("licence_lane" in e for e in rep.errors)


def test_pack_term_collision_across_packs_rejected(reg, pack):
    rep = v.Report()
    seen: dict = {}
    v.validate_pack(pack, reg, rep, "mini.pack.yaml", set(), seen)
    other = copy.deepcopy(pack)
    other["namespace"] = "mini2"
    v.validate_pack(other, reg, rep, "mini2.pack.yaml", set(), seen)
    assert any("collides with another pack" in e for e in rep.errors)


def test_pack_dependency_cycle_and_unknown_rejected():
    rep = v.Report()
    v.validate_pack_dependencies({"a": {"depends_on_packs": ["b"]}, "b": {"depends_on_packs": ["a"]}}, rep)
    assert any("cycle" in e for e in rep.errors)
    rep = v.Report()
    v.validate_pack_dependencies({"a": {"depends_on_packs": ["zzz"]}}, rep)
    assert any("unknown pack" in e for e in rep.errors)


# ---------------------------------------------------------------------------
# Round 2: pack predicate floor, node property collisions, verdict qualifiers,
# provenance keys and adapter provenance (T990).
# ---------------------------------------------------------------------------

def _with_provenance(p):
    p["node_properties"] += ["mini_cite", "mini_hash"]
    p["entity_facet_axes"].append({"id": "mini_access", "applies_to": ["Decree"], "values": ["held", "recalled"]})
    p["required_node_properties"] = {"Decree": ["mini_cite", "mini_access"], "Repository": ["mini_hash"]}
    p["node_property_types"] = {"mini_hash": "sha256_hex"}
    p["provenance"] = {"copy_class": "Repository", "source_classes": ["Decree"],
                       "citation_property": "mini_cite", "access_axis": "mini_access"}
    return p


def test_mini_pack_with_provenance_is_valid(reg, pack):
    assert _pack_errors(_with_provenance(pack), reg) == []


def test_live_custody_pack_declares_provenance(reg):
    live = dict(v.load_packs())["custody.pack.yaml"]
    assert live["provenance"]["copy_class"] == "SourceCopy"
    assert "copy_status" in live["required_node_properties"]["SourceCopy"]
    held = live["conditional_required_node_properties"][0]
    assert "sha256" not in held["require"] and ["sha256", "files"] in held["one_of"]
    assert live["required_node_properties"]["SourceCopy"] == ["citation", "copy_status"]
    rules = {r["when"]["value"]: r for r in live["conditional_required_node_properties"]}
    assert "source_url" in held["require"]
    assert rules["planned"]["require"] == ["source_url"] and rules["link_only"]["require"] == ["source_url"]
    assert rules["upstream"]["one_of"] == [["source_url", "note"]]
    assert live["node_property_types"]["sha256"] == "sha256_hex"
    for p in live["predicates"]:
        assert {"assertion_mode", "evidence_ref"} <= set(p["required_qualifiers"]), p["id"]


@pytest.mark.parametrize(
    "mutate, message",
    [
        # V1: every pack predicate needs assertion_mode and evidence_ref
        (_pred_set("copiedBy", required_qualifiers=["assertion_mode"]), "must contain evidence_ref"),
        (_pred_set("copiedBy", required_qualifiers=["evidence_ref"]), "must contain assertion_mode"),
        # V2: pack node property may not repeat a core one (core list is under identifiers)
        (lambda p: p["node_properties"].append("osis_ref"), "collides with the core"),
        (lambda p: p["node_properties"].append("OsisRef"), "snake_case"),
        (lambda p: p["node_properties"].append("osisref"), "nearly collides"),
        # V3: a verdict word in a qualifier value needs claimant_bound
        (lambda p: p["qualifiers"]["mini_note"].update(values=["plain", "heretical"]), "verdict word"),
        (lambda p: p["qualifiers"]["mini_note"].update(values=["plain", "canonical"]), "verdict word"),
    ],
)
def test_pack_round2_guards(reg, pack, mutate, message):
    mutate(pack)
    errors = _pack_errors(pack, reg)
    assert any(message in e for e in errors), errors


def test_verdict_word_allowed_on_claimant_bound_qualifier(reg, pack):
    pack["qualifiers"]["mini_note"].update(values=["plain", "heretical"], claimant_bound=True)
    assert _pack_errors(pack, reg) == []


def test_near_collision_with_earlier_pack_rejected(reg, pack):
    rep = v.Report()
    seen: dict = {}
    v.validate_pack(pack, reg, rep, "mini.pack.yaml", set(), seen)
    other = copy.deepcopy(pack)
    other["namespace"] = "mini2"
    other["disciplines"] = ["other_studies"]
    other["node_classes"] = []
    other["predicates"] = []
    other["entity_facet_axes"] = []
    other["competency_questions"] = [{"id": "MIQ09", "discipline": "other_studies", "question": "q",
                                      "needs": ["Person"], "expect": "keep_apart", "note": "n"}]
    other["qualifiers"] = {"mi_ni_note": {"status": "proposed", "values": ["plain"]}}
    other["node_properties"] = []
    v.validate_pack(other, reg, rep, "mini2.pack.yaml", set(), seen)
    assert any("nearly collides with a term in another pack" in e for e in rep.errors), rep.errors


@pytest.mark.parametrize(
    "mutate, message",
    [
        (lambda p: p["required_node_properties"].update(Spaceship=["mini_cite"]), "not a node class"),
        (lambda p: p["required_node_properties"].update(Decree=[]), "non-empty list"),
        (lambda p: p["required_node_properties"].update(Decree=["mini_cite", "mini_cite"]), "without duplicates"),
        (lambda p: p["required_node_properties"].update(Decree=["mini_cite", "no_such_prop"]), "not a node property"),
        (lambda p: p["required_node_properties"].update(Scribe=["mini_access"]), "facet axis applying to Scribe"),
        (lambda p: p.update(required_node_properties=["mini_cite"]), "must map a class"),
        (lambda p: p["node_property_types"].update(mini_hash="nonsense_type"), "unknown type"),
        (lambda p: p["node_property_types"].update(no_such_prop="https_url"), "is not a node property"),
        (lambda p: p["provenance"].pop("access_axis"), "provenance needs"),
        (lambda p: p["provenance"].update(copy_class="Spaceship"), "copy_class"),
        (lambda p: p["provenance"].update(source_classes=[]), "non-empty list"),
        (lambda p: p["provenance"].update(source_classes=["Decree", "Decree"]), "without duplicates"),
        (lambda p: p["provenance"].update(source_classes=["Spaceship"]), "not a node class"),
        (lambda p: p["provenance"].update(citation_property="no_such_prop"), "citation_property"),
        (lambda p: p["provenance"].update(access_axis="no_such_axis"), "access_axis"),
        (lambda p: p["required_node_properties"].update(Decree=["mini_access"]), "must require mini_cite"),
        (lambda p: p["provenance"].update(source_classes=["Decree", "Scribe"]), "does not apply to Scribe"),
    ],
)
def test_provenance_key_guards(reg, pack, mutate, message):
    _with_provenance(pack)
    mutate(pack)
    errors = _pack_errors(pack, reg)
    assert any(message in e for e in errors), errors


def test_required_properties_inherit_through_broader(reg, pack):
    _with_provenance(pack)
    merged = v.merged_registry(reg, [pack])
    required = pack["required_node_properties"]
    required["Work"] = ["mini_cite"]
    # Decree is broader Work: it gets its own list plus Work's
    assert v.effective_required_properties(merged, "Decree", required) == ["mini_cite", "mini_access"]
    assert v.effective_required_properties(merged, "Scribe", required) == []
    # a source class that only inherits the citation requirement still satisfies the rule
    required["Decree"] = ["mini_access"]
    assert _pack_errors(pack, reg) == []


def _adapter_errors(reg, ad):
    rep = v.Report()
    v.validate_adapter(ad, reg, rep, "t.adapter.yaml", set())
    return rep.errors


@pytest.mark.parametrize(
    "mutate, message",
    [
        (lambda a: a["source"].pop("citation"), "source.citation required"),
        (lambda a: a["source"].pop("retrieved_at"), "source.retrieved_at required"),
        (lambda a: a["source"].update(retrieved_at="last Tuesday"), "ISO date or null"),
        (lambda a: a.pop("verification"), "verification needs"),
        (lambda a: a["verification"].update(upstream_checked="yes"), "verification needs"),
        (lambda a: a["verification"].update(method=""), "verification needs"),
        (lambda a: a["verification"].update(upstream_checked=True, checked_at=None), "needs checked_at"),
        (lambda a: a.update(status="reviewed"), "pinned source.version"),
        (lambda a: a.update(status="reviewed", source={**a["source"], "version": "v2.1"}), "source.retrieved_at"),
        (lambda a: a.update(status="reviewed", source={**a["source"], "version": "v2.1", "retrieved_at": "2026-01-02"}),
         "source.sha256"),
        (lambda a: a.update(status="reviewed", source={**a["source"], "version": "v2.1", "retrieved_at": "2026-01-02",
                                                       "sha256": "ab" * 32}), "upstream_checked true"),
    ],
)
def test_adapter_provenance_guards(reg, adapter_template, mutate, message):
    bad = copy.deepcopy(adapter_template)
    mutate(bad)
    assert any(message in e for e in _adapter_errors(reg, bad)), _adapter_errors(reg, bad)


def test_reviewed_adapter_with_full_provenance_passes(reg, adapter_template):
    ad = copy.deepcopy(adapter_template)
    ad["status"] = "reviewed"
    ad["source"].update(version="v2.1", retrieved_at="2026-01-02", sha256="ab" * 32)
    ad["verification"].update(upstream_checked=True, checked_at="2026-01-02")
    assert _adapter_errors(reg, ad) == []


def test_every_adapter_carries_provenance_and_unverified_ones_map_nothing():
    for path in sorted(v.ADAPTER_DIR.glob("*.adapter.yaml")):
        ad = v.load_yaml(path)
        assert ad["source"]["citation"], path.name
        assert "retrieved_at" in ad["source"], path.name
        if ad["verification"]["upstream_checked"] is not True and \
                ad["verification"]["method"].startswith("Not verified"):
            mapped = [m["external_term"] for m in ad.get("mappings") or [] if m["mapping_status"] == "mapped"]
            assert mapped == [], (path.name, mapped)


def test_main_reports_unverified_adapters(capsys):
    assert v.main([]) == 0
    assert "Adapters not verified against upstream: 29 of 29" in capsys.readouterr().out


# ---------------------------------------------------------------------------
# Custody reconciliation (T990): legacy map format, node properties, standing, condemns.
# ---------------------------------------------------------------------------

def _legacy_errors(lm, reg, reconciliation=None):
    rep = v.Report()
    v.validate_legacy_map(lm, reg, rep, reconciliation=reconciliation)
    return rep.errors


def _mini_lm(**term):
    """A small valid legacy map in the new format; `term` updates its single term."""
    entry = {"legacy": "x", "source": "s1", "kind": "predicate", "canonical": "quotesFrom", "match": "exact"}
    entry.update(term)
    return {"non_authorizing": True, "sources": [{"id": "s1", "path": "r:p", "artifact": "PW01"}],
            "terms": [entry]}


def test_new_format_legacy_map_is_valid(reg):
    assert _legacy_errors(_mini_lm(), reg) == []


@pytest.mark.parametrize(
    "term, message",
    [
        ({"kind": "node_property", "canonical": "no_such_prop"}, "is not a node_property"),
        ({"kind": "facet_axis", "canonical": "no_such_axis"}, "is not a facet_axis"),
        ({"kind": "facet_value", "axis": "event_type", "canonical": "no_such_value"}, "is not a value of facet axis"),
        ({"kind": "facet_value", "canonical": "healing"}, "is not a facet axis"),
        ({"kind": "qualifier", "canonical": "no_such_q"}, "is not a qualifier"),
        ({"kind": "qualifier_value", "canonical": "high"}, "is not a value of qualifier"),
        ({"legacy_kind": "wibble"}, "bad legacy_kind"),
        ({"direction": "forward"}, "direction must be"),
        ({"kind": "node_class", "canonical": "Person", "direction": "inverse"}, "only on a predicate"),
        ({"decision_ref": "OD-x"}, "not a known owner decision"),
        ({"do_not_export": "yes"}, "do_not_export"),
        ({"match": "none"}, "canonical null"),
        ({"match": "none", "canonical": None}, "needs a disposition"),
        ({"match": "none", "canonical": None, "disposition": "whatever", "note": "n"}, "needs a disposition"),
        ({"match": "none", "canonical": None, "disposition": "out_of_scope"}, "needs a note"),
        ({"match": "split", "note": "n", "targets": ["quotesFrom"]}, "at least two"),
        ({"match": "split", "note": "n", "targets": ["quotesFrom", "noSuchVerb"]}, "target"),
        ({"match": "split", "note": "n", "targets": ["alludesTo", "quotesFrom"]}, "first target"),
        ({"match": "exact", "targets": ["quotesFrom", "alludesTo"]}, "need match split"),
        ({"disposition": "out_of_scope"}, "only for match none"),
        ({"match": "fuzzy"}, "bad match"),
    ],
)
def test_legacy_map_new_rule_failures(reg, term, message):
    errors = _legacy_errors(_mini_lm(**term), reg)
    assert any(message in e for e in errors), errors


def test_legacy_map_new_rule_passes(reg):
    ok = [
        _mini_lm(kind="node_property", canonical="preferred_label", legacy_kind="field"),
        _mini_lm(kind="facet_axis", canonical="event_type"),
        _mini_lm(kind="facet_value", axis="event_type", canonical="healing", legacy_kind="enum_value"),
        _mini_lm(kind="qualifier", canonical="claimant"),
        _mini_lm(kind="qualifier_value", qualifier="confidence", canonical="high"),
        _mini_lm(direction="inverse", do_not_export=True, decision_ref="OD-2"),
        _mini_lm(match="none", canonical=None, disposition="verdict_name", note="n"),
        _mini_lm(match="split", note="n", targets=["quotesFrom", {"kind": "node_class", "id": "Person"}]),
    ]
    for lm in ok:
        assert _legacy_errors(lm, reg) == [], lm


def test_legacy_map_duplicate_key_includes_qualifier_and_axis(reg):
    lm = _mini_lm(kind="facet_value", axis="event_type", canonical="healing")
    lm["terms"].append(dict(lm["terms"][0], axis="word_class", canonical="noun"))
    assert not any("duplicate" in e for e in _legacy_errors(lm, reg))
    lm["terms"].append(dict(lm["terms"][0]))
    assert any("duplicate" in e for e in _legacy_errors(lm, reg))


def test_legacy_source_artifact_rules(reg):
    lm = _mini_lm()
    assert _legacy_errors(lm, reg, ({"PW01"}, set())) == []
    assert any("missing from the reconciliation" in e for e in _legacy_errors(lm, reg, ({"PW02"}, set())))
    del lm["sources"][0]["artifact"]
    assert any("needs artifact" in e for e in _legacy_errors(lm, reg))
    lm["sources"][0]["artifact"] = "W1"
    assert any("needs artifact" in e for e in _legacy_errors(lm, reg))


def test_legacy_decision_ref_checked_against_record(reg):
    lm = _mini_lm(decision_ref="OD-2")
    assert _legacy_errors(lm, reg, ({"PW01"}, {"OD-2"})) == []
    assert any("OD-2" in e for e in _legacy_errors(lm, reg, ({"PW01"}, {"OD-1"})))


def test_reconciliation_ids_read_only_when_file_exists(tmp_path):
    assert v.reconciliation_ids(tmp_path / "missing.yaml") is None
    f = tmp_path / "r.yaml"
    f.write_text("artifacts: [{id: PW01}]\nowner_decisions: [{id: OD-1}]\n", encoding="utf-8")
    assert v.reconciliation_ids(f) == ({"PW01"}, {"OD-1"})


def test_vocabulary_needs_a_term_for_every_value(reg):
    lm = _mini_lm()
    lm["vocabularies"] = [{"id": "v1", "source": "s1", "field": "verbs", "values": ["x"]}]
    assert _legacy_errors(lm, reg) == []
    lm["vocabularies"][0]["values"] = ["x", "y"]
    assert any("value 'y' has no term entry" in e for e in _legacy_errors(lm, reg))
    lm["vocabularies"][0].update(values=["x"], source="nope")
    assert any("unknown source" in e for e in _legacy_errors(lm, reg))


def test_crosswalk_prints_canonical_against_legacy_by_source(reg):
    lm = _mini_lm(kind="qualifier_value", qualifier="assertion_mode", canonical="asserted_by_source", legacy="asserted_textual")
    lm["terms"].append({"legacy": "foo", "source": "s1", "kind": "qualifier_value", "qualifier": "assertion_mode",
                        "match": "none", "canonical": None, "disposition": "out_of_scope", "note": "n"})
    rows = dict(v.crosswalk(lm, reg, "assertion_mode"))
    assert rows["asserted_by_source"] == {"s1": ["asserted_textual"]}
    assert rows["(none: out_of_scope)"] == {"s1": ["foo"]}
    assert "| assertion_mode | s1 |" in v.format_crosswalk("assertion_mode", list(rows.items()))


def test_crosswalk_cli(capsys):
    assert v.main(["--crosswalk", "rights_class"]) == 0
    assert "Crosswalk for rights_class" in capsys.readouterr().out
    assert v.main(["--crosswalk", "no_such_thing"]) == 1


def test_term_index_has_node_properties_and_axis_values(reg, pack):
    merged = v.merged_registry(reg, [pack])
    idx = v.term_index(merged)
    assert {"preferred_label", "mini_shelfmark"} <= idx["node_property"]
    assert idx["axis_values"]["mini_format"] == {"lay", "monastic"}
    assert idx["axis_values"]["textual_form"] is None


def test_pack_question_may_name_node_property(reg, pack):
    pack["competency_questions"][0]["needs"].append("mini_shelfmark")
    assert _pack_errors(pack, reg) == []
    pack["competency_questions"][0]["needs"].append("no_such_prop")
    assert any("unknown term" in e for e in _pack_errors(pack, reg))


def _with_conditional(p):
    _with_provenance(p)
    p["node_properties"] += ["mini_path", "mini_alt_path", "external_ids"]
    p["entity_facet_axes"].append({"id": "mini_status", "applies_to": ["Decree"], "values": ["held", "planned"]})
    p["conditional_required_node_properties"] = [
        {"class": "Decree", "when": {"axis": "mini_status", "value": "held"},
         "require": ["mini_hash"], "one_of": [["mini_path", "mini_alt_path"]]}]
    p["node_property_values"] = {"mini_path": ["a_kind", "b_kind"]}
    p["external_id_schemes"] = ["wikidata"]
    return p


def test_conditional_and_enum_keys_valid(reg, pack):
    assert _pack_errors(_with_conditional(pack), reg) == []


@pytest.mark.parametrize(
    "mutate, message",
    [
        (lambda p: p["conditional_required_node_properties"][0].update({"class": "Spaceship"}), "not a node class"),
        (lambda p: p["conditional_required_node_properties"][0]["when"].update(axis="no_axis"), "not a facet axis"),
        (lambda p: p["conditional_required_node_properties"][0]["when"].update(axis="mini_format"), "does not apply to Decree"),
        (lambda p: p["conditional_required_node_properties"][0]["when"].update(value="lost"), "not a value of mini_status"),
        (lambda p: p["conditional_required_node_properties"][0].update(require=["no_prop"]), "not a node property"),
        (lambda p: p["conditional_required_node_properties"][0].update(one_of=[["mini_path", "no_prop"]]), "not a node property"),
        (lambda p: p["conditional_required_node_properties"][0].update(one_of=[[]]), "non-empty lists"),
        (lambda p: p["conditional_required_node_properties"][0].update(require=[], one_of=[]), "needs require or one_of"),
        (lambda p: p.update(conditional_required_node_properties="x"), "must be a list"),
        (lambda p: p["node_property_values"].update(no_prop=["a"]), "is not a node property"),
        (lambda p: p["node_property_values"].update(mini_path=["a", "a"]), "without duplicates"),
        (lambda p: p["node_property_values"].update(mini_path=["Bad Value"]), "snake_case"),
        (lambda p: p.update(external_id_schemes=["Not-Snake"]), "snake_case"),
        (lambda p: p.update(external_id_schemes=["a", "a"]), "without duplicates"),
        (lambda p: p["node_property_types"].update(mini_path="file_list_x"), "unknown type"),
    ],
)
def test_conditional_and_enum_key_failures(reg, pack, mutate, message):
    _with_conditional(pack)
    mutate(pack)
    errors = _pack_errors(pack, reg)
    assert any(message in e for e in errors), errors


def test_new_property_types_accepted(reg, pack):
    _with_provenance(pack)
    pack["node_properties"] += ["mini_flag", "mini_count", "mini_files"]
    pack["node_property_types"].update(mini_flag="boolean", mini_count="integer", mini_files="file_list")
    assert _pack_errors(pack, reg) == []


def _standing_pack(p):
    p["qualifiers"]["doctrinal_standing"] = {"status": "proposed", "claimant_bound": True,
                                             "values": ["orthodox_core", "heterodox"]}
    q = ["assertion_mode", "evidence_ref", "claimant", "valid_during"]
    p["node_classes"].append({"id": "Position", "layer": "interpretation_and_theology", "status": "proposed",
                              "definition": "A DoctrinalPosition stand-in."})
    p["node_classes"].append({"id": "Body", "layer": "world_of_the_text", "broader": "PeopleGroup",
                              "status": "proposed", "definition": "A body."})
    for pid, inv in (("receives", "isReceivedBy"), ("rejects", "isRejectedBy")):
        p["predicates"].append(
            {"id": pid, "inverse": inv, "domain": ["Body"], "range": ["Position", "DoctrinalPosition"][:1],
             "lane": "orthodox_creedal_theology", "risk": "high", "status": "proposed", "scholarly_label": pid,
             "definition": "A body takes a stance.", "decision_rule": "dated claim", "example": "e",
             "not_example": "n", "time_indexed": True, "required_qualifiers": list(q),
             "allowed_qualifiers": ["doctrinal_standing"],
             "qualifier_requires": {"doctrinal_standing": ["claimant", "tradition_scope", "evidence_ref"]}})
    p["competency_questions"][0]["needs"] += ["Position", "Body", "receives", "rejects", "doctrinal_standing"]
    return p


def test_standing_on_receives_and_rejects_is_valid(reg, pack):
    errors = _pack_errors(_standing_pack(pack), reg)
    # the stand-in range is not named DoctrinalPosition, so only that rule fires
    assert [e for e in errors if "DoctrinalPosition" not in e] == [], errors


@pytest.mark.parametrize(
    "mutate, message",
    [
        (lambda p: p["qualifiers"]["doctrinal_standing"].update(claimant_bound=False), "claimant_bound"),
        (lambda p: p["node_properties"].append("doctrinal_standing"), "may not be a node property"),
        (lambda p: p["entity_facet_axes"].append({"id": "doctrinal_standing", "applies_to": ["Scribe"], "values": ["a"]}),
         "may not be a facet axis"),
        (lambda p: p["entity_facet_axes"][0].update(values=["lay", "orthodox_core"]), "never facet values"),
        (lambda p: p.update(node_property_values={"mini_shelfmark": ["heterodox"]}), "never node property values"),
        (lambda p: _mini_pred(p, "copiedBy").update(allowed_qualifiers=["doctrinal_standing"]), "only on receives and rejects"),
        (lambda p: _mini_pred(p, "rejects").update(qualifier_requires={"doctrinal_standing": ["claimant"]}), "must include"),
        (lambda p: _mini_pred(p, "receives").update(required_qualifiers=["assertion_mode", "evidence_ref", "valid_during"]),
         "claimant"),
        (lambda p: _mini_pred(p, "rejects").update(allowed_qualifiers=["no_such_q"]), "unknown qualifier"),
    ],
)
def test_standing_rule_failures(reg, pack, mutate, message):
    _standing_pack(pack)
    mutate(pack)
    errors = _pack_errors(pack, reg)
    assert any(message in e for e in errors), errors


@pytest.mark.parametrize(
    "mutate, message",
    [
        (_pred_set("condemns", domain=["Decree", "Scribe"]), "Council or Decree only"),
        (_pred_set("condemns", do_not_export=False), "do_not_export must be true"),
        (_pred_set("condemns", decision_rule="Record the act."), "limit assertion_mode"),
        (_pred_set("issues", domain=["Council"]), "predicate issues"),
        (_pred_set("issues", range=["Repository"]), "predicate issues"),
    ],
)
def test_condemns_rule_failures(reg, pack, mutate, message):
    mutate(pack)
    errors = _pack_errors(pack, reg)
    assert any(message in e for e in errors), errors


def test_condemns_rule_passes_on_mini_pack(reg, pack):
    assert _pack_errors(pack, reg) == []


def test_live_custody_pack_reconciliation_keys(reg):
    live = dict(v.load_packs())["custody.pack.yaml"]
    preds = {p["id"]: p for p in live["predicates"]}
    assert preds["keptAt"]["domain"] == ["Manuscript", "Artifact"]
    assert set(preds["hostedBy"]["domain"]) == {"ManuscriptImage", "Facsimile", "SourceCopy"}
    assert preds["copyOf"]["required_qualifiers"][-1] == "copy_method"
    assert set(preds["condemns"]["domain"]) == {"Council", "Decree"}
    assert preds["condemns"]["do_not_export"] is True
    assert live["qualifiers"]["doctrinal_standing"]["claimant_bound"] is True
    assert "rights_class" in {a["id"] for a in live["entity_facet_axes"]}
    assert "orthodoxy_status" not in live.get("node_properties", [])


# ---------------------------------------------------------------------------
# Baseline guard (T990): B0, B1, B2, B7 on the pack; B10 on adapters; B11, B12 on the legacy map.
# ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def merged(reg):
    return v.merged_registry(reg, [p for _, p in v.load_packs()])


@pytest.fixture()
def live():
    return copy.deepcopy(dict(v.load_packs())["custody.pack.yaml"])


def _live_errors(reg, live):
    return _pack_errors(live, reg, name="custody.pack.yaml")


def test_live_pack_baseline_is_valid_and_owner_gated(reg, live):
    assert _live_errors(reg, live) == []
    b = live["baseline"]
    assert b["owner_gated"] is True and b["status"] == "proposed"
    assert b["scripture"]["book_count"] == 66
    assert b["creed"]["nodes"] == ["creed.nicene_constantinopolitan_381"]
    assert b["creedal_test"]["reception_status"] == ["received"]
    assert set(b["pending_decisions"]) == {"OD-6"}  # creedal bodies await a source check
    assert set(b["decided_decisions"]) == {"OD-1", "OD-2", "OD-3", "OD-4", "OD-5"}


def test_baseline_values_exist_in_core_and_canon_file(reg, live, merged):
    b = live["baseline"]
    scopes = set(merged["qualifiers"]["tradition_scope"]["values"])
    s = b["scope_rules"]
    assert set(s["umbrella_scopes"] + s["non_confessional_scopes"]) <= scopes
    assert set(b["creedal_test"]["reception_status"]) <= set(merged["qualifiers"]["reception_status"]["values"])
    assert (v.ROOT / b["scripture"]["canon_profile_ref"]).is_file()
    assert set(b["candidate_edges_never_carry"]) <= set(merged["qualifiers"])


@pytest.mark.parametrize(
    "mutate, message",
    [
        (lambda p: p.pop("baseline"), "baseline block missing (B0)"),
        (lambda p: p["baseline"].update(owner_gated=False), "owner_gated must be true (B0)"),
        (lambda p: p["baseline"].pop("owner_gated"), "owner_gated must be true (B0)"),
        (lambda p: p["baseline"]["decision_refs"].append(" "), "decision_refs must be a non-empty list of non-empty references (B0)"),
        (lambda p: p["baseline"].update(decision_refs=[]), "decision_refs must be a non-empty list of non-empty references (B0)"),
        (lambda p: p["baseline"]["creedal_test"].pop("owner_confirmed_bodies"), "owner_confirmed_bodies must be a list"),
        (lambda p: p["baseline"]["creedal_test"].update(owner_confirmed_decision="OD-9"), "owner_confirmed_decision must be an OD-n id listed"),
        (lambda p: p["baseline"]["creedal_test"].update(review_status="reviewed"), "review_status must be a non-empty list"),
        (lambda p: p["baseline"]["creed"].update(nodes=[]), "creed.nodes must list declared creed node ids"),
        (lambda p: p["baseline"]["creed"].update(nodes=["Nicene"]), "creed.nodes must list declared creed node ids"),
        (lambda p: p["baseline"]["creedal_test"].update(object_in="creed.other"), "creedal_test.object_in must be creed.nodes"),
        (lambda p: p["baseline"]["scripture"].update(book_count=65), "book_count must be 66"),
        (lambda p: p["baseline"]["scripture"].update(deuterocanon="baseline"), "deuterocanon is never baseline"),
        (lambda p: p["baseline"]["scripture"].update(canon_profile_ref="config/canon/nope.yaml"), "canon_profile_ref"),
        (lambda p: p["baseline"].update(divine_persons=["divine.father", "divine.son"]), "exactly three"),
    ],
)
def test_baseline_b0_failures(reg, live, mutate, message):
    mutate(live)
    errors = _live_errors(reg, live)
    assert any(message in e for e in errors), errors


# B1 and F12: a forbidden key anywhere in the node vocabulary or the pack keys.
@pytest.mark.parametrize(
    "mutate, message",
    [
        (lambda p: p["node_properties"].append("default_tradition"), "node property 'default_tradition' (B1)"),
        (lambda p: p.update(profile={"x": 1}), "pack key 'profile' (B1)"),
        (lambda p: p.update(weighting={"x": 1}), "pack key 'weighting' (B1)"),
        (lambda p: p.update(ordering=["a"]), "pack key 'ordering' (B1)"),
        (lambda p: p["qualifiers"].update(rank={"status": "proposed", "values": ["a"]}), "qualifier 'rank' (B1)"),
        (lambda p: p["entity_facet_axes"].append({"id": "weight", "applies_to": ["Scribe"], "values": ["a"]}),
         "facet axis 'weight' (B1)"),
        (lambda p: p["entity_facet_axes"].append({"id": "stance", "applies_to": ["Scribe"], "values": ["orthodox"]}),
         "facet value 'orthodox' on axis 'stance' (B1)"),
    ],
)
def test_baseline_b1_forbidden_keys(reg, live, mutate, message):
    mutate(live)
    errors = _live_errors(reg, live)
    assert any(message in e for e in errors), errors


def test_baseline_block_itself_does_not_trip_b1(reg, live):
    assert "baseline" in live["baseline"]["forbidden_keys"]
    assert not any("(B1)" in e for e in _live_errors(reg, live))


@pytest.mark.parametrize(
    "mutate, message",
    [
        (lambda p: p["baseline"]["standing"]["claimant_classes"].append("Thinker"), "(B2)"),
        (lambda p: p["baseline"]["standing"]["claimant_classes"].append("Person"), "(B2)"),
        (lambda p: p["baseline"]["standing"]["claimant_classes"].append("Work"), "(B2)"),
        (lambda p: p["baseline"]["standing"]["claimant_classes"].append("Party"), "(B2)"),
        (lambda p: p["baseline"]["standing"]["claimant_classes"].append("Scribe"), "not in the domain of receives or rejects (B2)"),
        (lambda p: p["baseline"]["standing"].update(claimant_classes=[]), "claimant_classes must be non-empty (B2)"),
        (lambda p: p["baseline"]["candidate_edges_never_carry"].append("no_such_qualifier"), "unknown qualifier 'no_such_qualifier' (B7)"),
        (lambda p: p["baseline"].update(candidate_edges_never_carry=[]), "(B7)"),
    ],
)
def test_baseline_b2_and_b7_failures(reg, live, mutate, message):
    mutate(live)
    errors = _live_errors(reg, live)
    assert any(message in e for e in errors), errors


def test_pack_without_baseline_is_fine_unless_custody(reg, pack):
    assert _pack_errors(pack, reg) == []


# B10: an adapter mapping to a creedal-standing predicate needs needs_review or requires_claimant.
def _creedal_adapter(adapter_template, core_term, **extra):
    ad = copy.deepcopy(adapter_template)
    row = {"external_term": "X1", "external_label": "x", "core_term": core_term, "core_kind": "predicate",
           "match_type": "close_match", "mapping_status": "mapped", "rationale": "test"}
    row.update(extra)
    ad["mappings"] = [row]
    return ad


@pytest.mark.parametrize("term", ["belongsToTradition", "heldBy", "receives", "rejects", "advocates", "interprets",
                                  "groundedIn"])
def test_adapter_creedal_predicate_needs_claimant_or_review(merged, adapter_template, term):
    errors = _adapter_errors(merged, _creedal_adapter(adapter_template, term))
    assert any("creedal-standing predicate" in e for e in errors), errors


@pytest.mark.parametrize("extra", [{"mapping_status": "needs_review"}, {"requires_claimant": True}])
def test_adapter_creedal_predicate_passes_with_review_or_claimant(merged, adapter_template, extra):
    assert _adapter_errors(merged, _creedal_adapter(adapter_template, "belongsToTradition", **extra)) == []


def test_adapter_non_creedal_predicate_unaffected(merged, adapter_template):
    assert _adapter_errors(merged, _creedal_adapter(adapter_template, "quotesFrom")) == []


def test_wikidata_p140_never_establishes_creedal_standing():
    ad = v.load_yaml(v.ADAPTER_DIR / "wikidata.adapter.yaml")
    row = next(m for m in ad["mappings"] if m["external_term"] == "P140")
    assert row["mapping_status"] == "needs_review" and row["requires_claimant"] is True
    assert row["rationale"].startswith("Never establishes creedal standing.")
    assert "model_inferred_candidate" in row["rationale"]


# B11 and F17: a legacy term naming a default, profile, ordering or weighting never maps.
@pytest.mark.parametrize("legacy", ["evangelical_default", "roman_catholic_starting_profile", "ordering_x", "ai_weighting",
                                    "Default_Profile"])
def test_legacy_default_profile_mapped_rejected(reg, legacy):
    lm = _mini_lm(legacy=legacy)
    assert any("(B11)" in e for e in _legacy_errors(lm, reg)), legacy


def test_legacy_default_profile_with_null_canonical_passes(reg):
    lm = _mini_lm(legacy="evangelical_default", kind="node_class", canonical=None, match="none",
                  disposition="out_of_scope", note="User-interface profile outside the graph.")
    assert _legacy_errors(lm, reg) == []


# B12: a row mapping to a doctrinal_standing value needs OD-1 and the baseline-creed note.
def _standing_lm(**term):
    row = {"legacy": "orthodox_core", "source": "s1", "kind": "qualifier_value", "qualifier": "doctrinal_standing",
           "canonical": "orthodox_core", "match": "close", "decision_ref": "OD-1",
           "note": "An edge qualifier, measured against the baseline creed."}
    row.update(term)
    return {"non_authorizing": True, "sources": [{"id": "s1", "path": "r:p", "artifact": "PW01"}], "terms": [row]}


def test_legacy_standing_row_passes(merged):
    assert _legacy_errors(_standing_lm(), merged) == []


@pytest.mark.parametrize(
    "term, message",
    [
        ({"decision_ref": None}, "needs decision_ref OD-1 (B12)"),
        ({"decision_ref": "OD-2"}, "needs decision_ref OD-1 (B12)"),
        ({"note": "An edge qualifier."}, "measured against the baseline creed"),
    ],
)
def test_legacy_standing_row_failures(merged, term, message):
    errors = _legacy_errors(_standing_lm(**term), merged)
    assert any(message in e for e in errors), errors


def test_live_legacy_rows_follow_the_guard_decisions():
    lm = v.load_yaml(v.LEGACY_MAP)
    rows = {(t["legacy"], t["source"]): t for t in lm["terms"]}
    assert rows[("scholarly_claim", "boundary_claim_schema")]["canonical"] == "asserted_by_source"
    assert rows[("proposed_relationship", "genealogy_edge_schema")]["canonical"] == "model_inferred_candidate"
    assert rows[("false_attribution", "boundary_work_schema")]["canonical"] is None
    assert rows[("false_attribution", "boundary_work_schema")]["disposition"] == "claimant_edge_only"
    assert "targets" not in rows[("pseudepigraphal", "boundary_work_schema")]
    assert rows[("confessional_status", "governance_heresy_classification")]["canonical"] == "listsBook"
    assert rows[("authority_use_by_tradition", "boundary_work_schema")]["disposition"] == "core_gap_deferred"
    assert rows[("id", "church_fathers_manifest")]["disposition"] == "stays_in_source_repo"
    assert rows[("historical_only", "boundary_codex_pointer")]["disposition"] == "derived_view"
    assert ("source_basis_refs", "genealogy_node_schema") in rows
    assert ("source_basis", "genealogy_node_schema") not in rows
    assert "import_prior_archives.py refuses" in rows[("quarantine_unreviewed", "boundary_work_schema")]["note"]
    for k in ("strong", "partial", "mixed", "weak"):
        assert rows[(f"{k}_alignment", "governance_heresy_classification")]["disposition"] == "claimant_edge_only"
    for t in lm["terms"]:
        if any(w in str(t["legacy"]).lower() for w in ("default", "profile")) and t["source"] == "fractal_traditions":
            assert t["canonical"] is None and t["disposition"] == "out_of_scope"
