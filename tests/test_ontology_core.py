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
             "decision_rule": "Record the act and issuer.", "example": "A decree names a scribe.",
             "not_example": "Saying the scribe was wrong.",
             "required_qualifiers": q + ["claimant"]},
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
             "needs": ["Decree", "condemns", "claimant"], "expect": "keep_apart",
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
    assert "sha256" in live["required_node_properties"]["SourceCopy"]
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
        (lambda p: p["node_property_types"].update(mini_hash="md5_hex"), "unknown type"),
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
