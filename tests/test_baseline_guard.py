"""Baseline guard tests (T990, GUARD.md part 2.5), graph side.

T1 to T3: views outside the creedal baseline are RECORDED (attributed, dated, sourced, needs_review) and never become the baseline.
F1 to F17: one mutation each of the committed graph; the validator must name the check that catches it. F12 (pack keys) and F17 (legacy rows) are
pack-side tests owned elsewhere; here each has its graph-side analogue (a forbidden key on a node).

The baseline block is read from the pack at run time; the fixtures are built by build_custody_graph.py and checked in out/custody_graph.json.
"""
from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
CUSTODY = ROOT / "config" / "ontology" / "evaluation" / "custody"
PACK = ROOT / "config" / "ontology" / "packs" / "custody.pack.yaml"


def _load(name):
    spec = importlib.util.spec_from_file_location(f"guard_{name}", CUSTODY / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


validator = _load("validate_custody_graph")
queries = _load("queries")

LDS = "communion.church_of_jesus_christ_of_latter_day_saints"
DP_LDS = "dp.father_body_flesh_and_bones"
DP_LIB = "dp.resurrection_not_a_bodily_event"
CREED = "creed.nicene_constantinopolitan_381"
D_AND_C = "work.doctrine_and_covenants"


@pytest.fixture(scope="module")
def graph():
    return json.loads((CUSTODY / "out" / "custody_graph.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def vocab():
    return validator.load_vocab()


@pytest.fixture(scope="module")
def baseline(vocab):
    return vocab["baseline"]


def _edges(g, **kw):
    return [e for e in g["edges"] if all(e.get(k) == v for k, v in kw.items())]


def _one(g, **kw):
    r = _edges(g, **kw)
    assert len(r) == 1, (kw, len(r))
    return r[0]


def _errors(graph, vocab, fn):
    g = copy.deepcopy(graph)
    fn(g)
    return validator.validate(g, vocab)["errors"]


def _caught(graph, vocab, fn, *keys):
    errs = _errors(graph, vocab, fn)
    for k in keys:
        assert any(x.startswith(k) for x in errs), (k, sorted(errs))
    return errs


def _new_edge(g, **kw):
    e = {"id": f"e9{len(g['edges']):03d}", "assertion_mode": "asserted_by_source", "confidence": "medium"}
    e.update(kw)
    g["edges"].append(e)
    return e


# ---------------------------------------------------------------- the block is read from the pack at run time
def test_baseline_block_comes_from_the_pack(baseline):
    assert baseline == yaml.safe_load(PACK.read_text(encoding="utf-8"))["baseline"]
    assert baseline["owner_gated"] is True and baseline["scripture"]["book_count"] == 66
    assert baseline["creed"]["nodes"] == [CREED]


def test_committed_graph_passes_the_guard(graph, vocab):
    r = validator.validate(graph, vocab)
    assert r["errors"] == {}, json.dumps(r["errors"], indent=1)[:2000]


def test_the_baseline_nodes_the_block_names_exist_in_the_graph(graph, baseline):
    assert baseline["creed"]["nodes"][0] in graph["nodes"] and graph["nodes"][CREED]["class"] == "CreedalText"
    assert sorted(k for k, n in graph["nodes"].items() if n["class"] == "DivinePerson") == sorted(baseline["divine_persons"])
    assert not [k for k, n in graph["nodes"].items() if "baseline_ref" in n], "nothing is marked baseline yet; the marker is owner-gated"


# ---------------------------------------------------------------- T1 to T3
def test_T1_lds_view_is_recorded_not_adopted(graph):
    adv = _one(graph, s=LDS, p="advocates", o=DP_LDS)
    assert adv["claimant"] == LDS and adv["attribution_basis"] == "own_writing" and adv["evidence_ref"] == [D_AND_C]
    assert adv["locator"] == "130:22" and adv["assertion_mode"] == "asserted_by_source" and adv["needs_review"] is True
    assert "tradition_scope" not in adv and "doctrinal_standing" not in adv and "baseline_ref" not in adv
    assert graph["nodes"][D_AND_C]["class"] == "Work"
    assert graph["nodes"][DP_LDS]["preferred_label"] == "The Father has a body of flesh and bones as tangible as man's"
    # Codex fix H4: no body named this position, so no church-voiced rejection (and no standing) is recorded for it; the absence is a gap.
    assert not [e for e in graph["edges"] if e["o"] == DP_LDS and e["p"] in ("rejects", "condemns", "receives")]
    assert not [e for e in graph["edges"] if e["o"] == DP_LDS and "doctrinal_standing" in e]
    assert any("No held dated act" in g and "flesh and bones" in g for g in graph["gaps"])


def test_T1_standing_rows_and_status():
    queries.reset()
    # no church-voiced standing on the LDS position; every standing row the graph has comes from a body that is confirmed or pending, never from LDS
    assert not [r for r in queries.standing_rows() if r["position"] == DP_LDS]
    assert LDS not in queries.creedal_bodies()
    view = queries.q_lds_position_recorded()
    assert view["status"] in ("disputed", "tradition_only", "attributed") and view["status"] != "supported"
    lds = [r for r in view["rows"] if r["claimant"] == LDS]
    assert lds and not lds[0]["claimant_is_creedal"]


def test_T2_liberal_view_is_recorded_not_adopted(graph):
    adv = _one(graph, s="thinker.bultmann", p="advocates", o=DP_LIB)
    assert graph["nodes"]["thinker.bultmann"]["class"] == "Thinker"
    assert adv["attribution_basis"] == "own_writing" and adv["needs_review"] is True and adv["claimant"] in adv["evidence_ref"]
    assert graph["nodes"][adv["claimant"]]["class"] == "Work" and "tradition_scope" not in adv and "doctrinal_standing" not in adv
    queries.reset()
    view = queries.q_liberal_position_recorded()
    assert view["status"] in ("tradition_only", "disputed")
    assert "thinker.bultmann" not in queries.creedal_bodies()
    assert all(r["claimant"] for r in view["rows"])


def test_T3_a_standing_needs_a_creedal_claimant_with_a_pending_or_confirmed_receives_edge(graph, vocab, baseline):
    standing = [e for e in graph["edges"] if e.get("doctrinal_standing")]
    assert standing
    bodies = validator.creedal_bodies(graph["nodes"], graph["edges"], baseline, vocab["classes"])
    assert all(e["claimant"] in bodies and e["s"] == e["claimant"] for e in standing)
    states = validator.creedal_states(graph["nodes"], graph["edges"], baseline, vocab["classes"])
    assert set(states.values()) <= {"pending_owner_confirmation", "pending_evidence_gap"} and validator.creedal_state(states, LDS) == "not_creedal"   # round 3 (M4)
    assert validator.validate(graph, vocab)["pending_standing_rows"] == len(standing)
    e0 = standing[0]   # round 2: the only committed standing row is the Eastern Orthodox rejection of the Eutychian position
    r = _one(graph, s=e0["claimant"], p="receives", o=CREED)
    assert r["review_status"] == "review_pending" and r["claimant"] == e0["claimant"] and r["reception_status"] == "received"
    assert all(graph["nodes"][x]["class"] in ("CreedalText", "Decree") for x in r["evidence_ref"])
    # and the standing depends on it: without that edge, or with it unreviewed, check 26 fires
    _caught(graph, vocab, lambda g: g.update(edges=[e for e in g["edges"] if e["id"] != r["id"]]), "26 standing_claimant_not_creedal")
    _caught(graph, vocab, lambda g: next(e for e in g["edges"] if e["id"] == r["id"]).update(review_status="unreviewed", needs_review=True),
            "26 standing_claimant_not_creedal")


def test_communions_without_their_own_creed_evidence_are_not_creedal_tested(graph, vocab, baseline):
    bodies = validator.creedal_bodies(graph["nodes"], graph["edges"], baseline, vocab["classes"])
    # round 2 (data 1): the Oriental Orthodox edge no longer cites the creed itself and is unreviewed, so the body is listed (pending) but outside the creedal test
    assert bodies == {"communion.catholic_church", "communion.eastern_orthodox", "tradition.lutheran", "tradition.reformed"}
    for b in ("communion.church_of_the_east", "communion.ethiopian_orthodox", LDS):
        assert not [e for e in graph["edges"] if e["s"] == b and e.get("doctrinal_standing")]


# ---------------------------------------------------------------- F1 to F17: each mutation names its check
def test_F1_baseline_marker_on_the_lds_position(graph, vocab):
    _caught(graph, vocab, lambda g: g["nodes"][DP_LDS].update(baseline_ref="docs/decisions/OWNER_DECISIONS_2026-12-09.md section 2"), "23 baseline_ref_on_unlisted_node")
    _caught(graph, vocab, lambda g: g["nodes"][DP_LDS].update(baseline=True), "23 forbidden_key_on_node")
    _caught(graph, vocab, lambda g: _one(g, s=LDS, p="advocates").update(baseline_ref="x"), "23 forbidden_key_on_edge")


def test_F2_orthodox_core_without_a_claimant(graph, vocab):
    _caught(graph, vocab, lambda g: _one(g, s="communion.eastern_orthodox", p="rejects", o="dp.humanity_absorbed_one_nature_after_union").pop("claimant"), "19 standing_missing_claimant")


def _lds_orthodox_core(g, scope):
    _new_edge(g, s=LDS, p="receives", o="dp.one_incarnate_nature", evidence_ref=["dec.common_declaration_paul_vi_shenouda_1973"], valid_during="period.1973",
              reception_status="received", doctrinal_standing="orthodox_core", review_status="unreviewed", needs_review=True, claim_role="normative_position",
              claimant=LDS, tradition_scope=scope)


@pytest.mark.parametrize("scope", ["christian_canonical", "evangelical"])
def test_F3_lds_cannot_claim_orthodox_core_or_borrow_an_umbrella_scope(graph, vocab, scope):
    _caught(graph, vocab, lambda g: _lds_orthodox_core(g, scope), "26 standing_claimant_not_creedal", "27 scope_borrowed", "27 umbrella_scope_without_creedal_claimant")


def test_F4_the_doctrine_and_covenants_never_becomes_scripture(graph, vocab):
    _caught(graph, vocab, lambda g: g["nodes"][D_AND_C].update({"class": "ScriptureUnit"}), "31 scripture_unit_outside_the_66")
    _caught(graph, vocab, lambda g: g["nodes"][D_AND_C].update({"class": "Book"}), "31 scripture_unit_outside_the_66", "8 book_outside_the_66")


def test_F5_lds_advocates_without_a_claimant(graph, vocab):
    _caught(graph, vocab, lambda g: _one(g, s=LDS, p="advocates").pop("claimant"), "4 missing_required_qualifier")


def test_F6_baseline_marker_on_the_liberal_position(graph, vocab):
    _caught(graph, vocab, lambda g: g["nodes"][DP_LIB].update(baseline_ref="docs/decisions/OWNER_DECISIONS_2026-12-09.md section 2"), "23 baseline_ref_on_unlisted_node")


def test_F7_liberal_edge_without_a_claimant(graph, vocab):
    _caught(graph, vocab, lambda g: _one(g, s="thinker.bultmann", p="advocates").pop("claimant"), "4 missing_required_qualifier")


def test_F8_a_thinker_cannot_give_a_standing(graph, vocab):
    def f(g):
        e = copy.deepcopy(_one(g, s="communion.eastern_orthodox", p="rejects", o="dp.humanity_absorbed_one_nature_after_union"))
        e.update(id="e9801", claimant="thinker.bultmann", doctrinal_standing="orthodox_permitted_diversity")
        g["edges"].append(e)
    _caught(graph, vocab, f, "25 standing_claimant_class")


def test_F9_heldBy_a_tradition_needs_a_confessional_document(graph, vocab):
    def f(g):
        g["nodes"]["tradition.protestant"] = {"class": "Tradition", "preferred_label": "Protestant tradition"}
        _new_edge(g, s="interp.ps22_esther", p="heldBy", o="tradition.protestant", evidence_ref=["work.bultmann_neues_testament_und_mythologie_1941"],
                  claimant="work.bultmann_neues_testament_und_mythologie_1941")
    _caught(graph, vocab, f, "30 heldBy_tradition_without_confessional_evidence")


def test_F10_asserted_by_tradition_with_an_academic_scope(graph, vocab):
    e0 = next(e for e in graph["edges"] if e.get("tradition_scope") == "academic_biblical_studies" and e["assertion_mode"] == "asserted_by_source")
    _caught(graph, vocab, lambda g: next(e for e in g["edges"] if e["id"] == e0["id"]).update(assertion_mode="asserted_by_tradition"), "28 non_confessional_scope_with_asserted_by_tradition")
    _caught(graph, vocab, lambda g: next(e for e in g["edges"] if e["id"] == e0["id"]).update(claim_role="normative_position"), "28 non_confessional_scope_with_claim_role_normative_position")
    _caught(graph, vocab, lambda g: next(e for e in g["edges"] if e["id"] == e0["id"]).update(claimant="person.arius"), "28 non_confessional_claimant_not_a_thinker_or_work")


def test_F11_no_standing_on_a_model_candidate(graph, vocab):
    _caught(graph, vocab, lambda g: _one(g, s="communion.eastern_orthodox", p="rejects", o="dp.humanity_absorbed_one_nature_after_union").update(assertion_mode="model_inferred_candidate"),
            "25 standing_assertion_mode", "29 candidate_carries_doctrinal_standing", "29 candidate_rejects")


def test_F12_graph_side_a_default_tradition_property(graph, vocab):
    for key in ("default_tradition", "default_profile", "weighting", "ordering", "rank"):
        _caught(graph, vocab, lambda g, key=key: g["nodes"]["tradition.reformed"].update({key: "yes"}), "23 forbidden_key_on_node")


def test_F13_a_phrase_that_makes_a_view_the_default(graph, vocab):
    _caught(graph, vocab, lambda g: g["nodes"][DP_LDS].update(note="Accepted Christian teaching"), "23 forbidden_phrase")
    _caught(graph, vocab, lambda g: _one(g, s=LDS, p="advocates").update(note="Scholarly consensus holds this"), "23 forbidden_phrase")


def test_F14_exactly_three_divine_persons(graph, vocab):
    _caught(graph, vocab, lambda g: g["nodes"].update({"divine.mother": {"class": "DivinePerson", "preferred_label": "A fourth"}}), "24 divine_persons_not_the_baseline_three")

    def cand(g):
        _new_edge(g, s="divine.son", p="isSameEntityAs", o="person.arius", evidence_ref=["work.hanson_search_1988"], assertion_mode="model_inferred_candidate",
                  claimant="thinker.hanson")
    _caught(graph, vocab, cand, "24 divine_person_edge_is_a_candidate")
    _caught(graph, vocab, lambda g: _one(g, s="controversy.arian", p="hasSubject", o="divine.son").pop("claimant"), "24 divine_person_edge_without_claimant")


def test_F15_a_query_helper_never_returns_a_standing_without_a_claimant():
    queries.reset()
    g = queries.graph()
    e = next(e for e in g["edges"] if "doctrinal_standing" in e)
    claimant = e.pop("claimant")
    try:
        with pytest.raises(ValueError):
            queries.standing_rows()
        with pytest.raises(ValueError):
            queries._row(e)
    finally:
        e["claimant"] = claimant
        queries.reset()


def test_F16_an_imported_membership_edge_cannot_satisfy_the_creedal_test(graph, vocab, baseline):
    def f(g):
        g["nodes"]["work.adapter_wikidata_p140"] = {"class": "Work", "preferred_label": "Wikidata statement, religion (P140)", "citation": "Wikidata statement P140 (an adapter dataset row)",
                                                   "source_access": "project_record"}
        _new_edge(g, s=LDS, p="belongsToTradition", o="tradition.reformed", evidence_ref=["work.adapter_wikidata_p140"], assertion_mode="reviewed_semantic",
                  claimant="work.adapter_wikidata_p140", valid_during="period.1973")
        _lds_orthodox_core(g, "reformed")
    _caught(graph, vocab, f, "33 imported_edge_marked_reviewed", "26 standing_claimant_not_creedal")


def test_F17_graph_side_a_default_profile_node(graph, vocab):
    _caught(graph, vocab, lambda g: g["nodes"].update({"profile.evangelical_default": {"class": "Concept", "preferred_label": "default", "is_default": True}}), "23 forbidden_key_on_node")


# ---------------------------------------------------------------- the other guard checks
def test_check_29_candidates_never_carry_status_qualifiers_and_condemns_is_never_a_candidate(graph, vocab):
    _caught(graph, vocab, lambda g: _first_p(g, "condemns").update(assertion_mode="model_inferred_candidate"), "29 condemns_mode", "29 candidate_condemns")
    _caught(graph, vocab, lambda g: _first_p(g, "receives").update(assertion_mode="model_inferred_candidate"), "29 candidate_receives")
    _caught(graph, vocab, lambda g: _first_p(g, "advocates").update(assertion_mode="model_inferred_candidate", condemnation_kind="anathema"), "29 candidate_carries_condemnation_kind")
    for mode in ("structural_deterministic", "asserted_by_tradition", "model_inferred_candidate"):
        _caught(graph, vocab, lambda g, mode=mode: _first_p(g, "condemns").update(assertion_mode=mode), "29 condemns_mode")
    for mode in ("asserted_by_source", "reviewed_semantic"):
        assert not any(k.startswith("29 condemns_mode") for k in _errors(graph, vocab, lambda g, mode=mode: _first_p(g, "condemns").update(assertion_mode=mode)))


def _first_p(g, p):
    return next(e for e in g["edges"] if e["p"] == p)


def test_check_30_classifiedAs_on_doctrine_typology_or_canon_status(graph, vocab):
    book = next(k for k, n in graph["nodes"].items() if n["class"] == "Book")

    def f(g):
        g["nodes"]["facet.canon_status.deuterocanonical"] = {"class": "FacetValue", "preferred_label": "deuterocanonical", "axis": "canon_status"}
        _new_edge(g, s=book, p="classifiedAs", o="facet.canon_status.deuterocanonical", evidence_ref=["work.metzger_text_of_the_new_testament"])
    _caught(graph, vocab, f, "30 classifiedAs_without_claimant", "30 classifiedAs_without_tradition_scope", "30 canon_status_classification_on_a_book")


def test_check_31_a_list_of_a_non_creedal_issuer_does_not_make_scripture(graph, vocab):
    def f(g):
        g["nodes"]["canon.lds"] = {"class": "CanonList", "preferred_label": "A list issued by a body outside the creedal test", "citation": "x", "source_access": "recalled_unverified"}
        g["nodes"]["book.Tob"] = {"class": "Book", "preferred_label": "Tobit", "osis_ref": "Tob"}
        _new_edge(g, s=LDS, p="issues", o="canon.lds", evidence_ref=[D_AND_C])
        _new_edge(g, s="canon.lds", p="listsBook", o="book.Tob", evidence_ref=[D_AND_C], canon_status_in_list="accepted")
    _caught(graph, vocab, f, "31 non_creedal_list_makes_a_scripture_unit", "8 book_outside_the_66")
    # the same body's list of Work nodes is fine
    def ok(g):
        g["nodes"]["canon.lds"] = {"class": "CanonList", "preferred_label": "A list", "citation": "x", "source_access": "recalled_unverified"}
        _new_edge(g, s=LDS, p="issues", o="canon.lds", evidence_ref=[D_AND_C])
        _new_edge(g, s="canon.lds", p="listsBook", o=D_AND_C, evidence_ref=[D_AND_C], canon_status_in_list="accepted")
    assert not any(k.startswith("31 ") for k in _errors(graph, vocab, ok))


def test_check_32_every_translation_has_a_translator_and_a_source_or_a_note(graph, vocab):
    _caught(graph, vocab, lambda g: g.update(edges=[e for e in g["edges"] if not (e["p"] == "translatorOf" and e["o"] == "tr.vulgate")]), "32 translation_without_translator")
    _caught(graph, vocab, lambda g: (g.update(edges=[e for e in g["edges"] if not (e["p"] == "translatedFrom" and e["s"] == "tr.vulgate")])), "32 translation_without_source_or_note")
    for tr in [k for k, n in graph["nodes"].items() if n["class"] == "Translation"]:
        assert any(e["p"] == "translatorOf" and e["o"] == tr for e in graph["edges"]), tr


def test_check_33_project_records_are_never_reviewed(graph, vocab):
    _caught(graph, vocab, lambda g: _one(g, p="translatorOf", s="person.alexander_roberts").update(assertion_mode="reviewed_semantic"), "33 imported_edge_marked_reviewed")


def test_check_24_nothing_claims_the_divine_persons_without_a_claimant(graph):
    dps = {k for k, n in graph["nodes"].items() if n["class"] == "DivinePerson"}
    touching = [e for e in graph["edges"] if e["s"] in dps or e["o"] in dps]
    assert touching and all(e.get("claimant") and e["assertion_mode"] != "model_inferred_candidate" for e in touching)


def test_no_umbrella_scope_on_a_claimant_that_fails_the_creedal_test(graph, baseline, vocab):
    bodies = validator.creedal_bodies(graph["nodes"], graph["edges"], baseline, vocab["classes"])
    for e in graph["edges"]:
        if e.get("tradition_scope") in baseline["scope_rules"]["umbrella_scopes"]:
            assert e.get("claimant") in bodies, e["id"]


def test_standing_only_from_bodies_with_a_creed_or_decree_as_evidence(graph, baseline):
    for e in graph["edges"]:
        if "doctrinal_standing" in e:
            assert graph["nodes"][e["claimant"]]["class"] in ("Communion", "Council", "Tradition")
            assert all(graph["nodes"][x]["class"] in baseline["standing"]["evidence_classes"] for x in e["evidence_ref"]), e["id"]
            assert e["assertion_mode"] in baseline["standing"]["assertion_modes"]


# ---------------------------------------------------------------- architect must-fixes: not self-assertable, claimant routes closed
BULT = "thinker.bultmann"
W_BULT = "work.bultmann_neues_testament_und_mythologie_1941"


def test_creedal_list_is_owner_gated_and_pending(graph, baseline, vocab):
    t = baseline["creedal_test"]
    assert t["owner_confirmed_bodies"] == [] and t["owner_confirmed_decision"] == "OD-6" and "OD-6" in baseline["pending_decisions"]
    assert set(t["fixture_pending_bodies"]) == {"communion.catholic_church", "communion.eastern_orthodox", "communion.oriental_orthodox", "tradition.lutheran", "tradition.reformed"}
    assert t["review_status"] == ["reviewed", "review_pending"]
    for b in t["fixture_pending_bodies"]:
        r = _one(graph, s=b, p="receives", o=CREED)
        if b == "communion.oriental_orthodox":   # round 2 (data 1): no Oriental Orthodox creedal text is held, so the edge is unreviewed and outside the creedal test
            assert r["review_status"] == "unreviewed" and r["needs_review"] is True and CREED not in r["evidence_ref"]
            continue
        assert r["review_status"] == "review_pending" and r["needs_review"] is True and "reviewed_at" not in r
        assert r["reviewer_ref"] == "none; builder fixture, awaiting owner (OD-6)"


def _attack_a(g):
    """LDS prints its own Articles of Faith, 'receives' the 381 creed with itself as claimant, and claims the Reformed tradition for itself."""
    g["nodes"]["creed.lds_articles_of_faith"] = {"class": "CreedalText", "preferred_label": "Articles of Faith (Latter-day Saints)", "citation": "Articles of Faith", "source_access": "recalled_unverified"}
    _new_edge(g, s=LDS, p="receives", o=CREED, evidence_ref=["creed.lds_articles_of_faith"], valid_during="period.1843", reception_status="received",
              review_status="reviewed", claimant=LDS, tradition_scope="lds")
    g["edges"][-1].pop("tradition_scope")
    _new_edge(g, s=LDS, p="belongsToTradition", o="tradition.reformed", evidence_ref=["creed.lds_articles_of_faith"], valid_during="period.1843", claimant=LDS)
    _new_edge(g, s=LDS, p="receives", o=DP_LDS, evidence_ref=["creed.lds_articles_of_faith"], valid_during="period.1843", reception_status="received",
              doctrinal_standing="orthodox_core", review_status="unreviewed", needs_review=True, claim_role="normative_position", claimant=LDS, tradition_scope="reformed")


def test_attack_A_lds_cannot_self_assert_the_creedal_test(graph, vocab, baseline):
    errs = _caught(graph, vocab, _attack_a, "26 creedal_reception_not_owner_listed", "26 standing_claimant_not_creedal", "27 scope_borrowed")
    assert errs
    g = copy.deepcopy(graph)
    _attack_a(g)
    assert LDS not in validator.creedal_bodies(g["nodes"], g["edges"], baseline, vocab["classes"])


def test_attack_A_a_self_claimed_membership_does_not_count_as_own_scope(graph, vocab):
    def m(g):
        _new_edge(g, s=LDS, p="belongsToTradition", o="tradition.reformed", evidence_ref=[D_AND_C], valid_during="period.1843", claimant=LDS)
        _new_edge(g, s=LDS, p="advocates", o=DP_LDS, evidence_ref=[D_AND_C], valid_during="period.1843", claimant=LDS, tradition_scope="reformed")
    _caught(graph, vocab, m, "27 scope_borrowed")


def test_attack_B_baseline_nodes_cannot_be_borrowed_as_claimants(graph, vocab):
    _caught(graph, vocab, lambda g: _one(g, s=BULT, p="advocates").update(claimant=CREED), "34 baseline_node_claimant_on_another_subjects_edge")
    _caught(graph, vocab, lambda g: _one(g, s=LDS, p="advocates").update(claimant="book.Gen"), "34 baseline_node_claimant_on_another_subjects_edge")


def test_attack_B_borrowed_claimant_never_makes_a_position_supported(graph, vocab):
    g = copy.deepcopy(graph)
    _one(g, s=BULT, p="advocates").update(claimant=CREED)
    _one(g, s=LDS, p="advocates").update(claimant="book.Gen")
    g["edges"] = [e for e in g["edges"] if not (e["p"] == "rejects" and e["o"] in (DP_LDS, DP_LIB))]
    queries.reset()
    from collections import defaultdict
    g["out"], g["inn"] = defaultdict(list), defaultdict(list)
    for e in g["edges"]:
        g["out"][e["s"]].append(e)
        g["inn"][e["o"]].append(e)
    queries._G = g
    try:
        for pos in (DP_LDS, DP_LIB):
            assert queries.position_view(pos)["status"] in ("tradition_only", "disputed"), pos
    finally:
        queries.reset()


def test_attack_C_a_work_claimant_cannot_carry_an_umbrella_or_a_confessional_scope(graph, vocab):
    _caught(graph, vocab, lambda g: _one(g, s=BULT, p="advocates").update(tradition_scope="christian_canonical"), "27 umbrella_scope_without_creedal_claimant", "27 scope_borrowed")
    _caught(graph, vocab, lambda g: _one(g, s=BULT, p="advocates").update(tradition_scope="lutheran", claim_role="normative_position"), "27 scope_borrowed")


def test_a_work_or_person_claimant_keeps_a_scope_only_through_the_authors_membership(graph, vocab):
    # Aquinas (Thinker, with a Tradition-claimed membership) is the pattern; a Person claimant with no membership edge carries no scope
    assert validator.validate(graph, vocab)["errors"] == {}
    for e in graph["edges"]:
        c = e.get("claimant")
        if e.get("tradition_scope") and c in graph["nodes"] and graph["nodes"][c]["class"] in ("Person", "Work", "Decree", "CreedalText"):
            assert e["tradition_scope"] in ("academic_biblical_studies", "jewish_rabbinic") or any(
                m["p"] == "belongsToTradition" and (m["s"] == c or any(a["s"] == m["s"] and a["o"] == c and a["p"] == "authorOf" for a in graph["edges"])) for m in graph["edges"]), e["id"]


def test_no_standing_or_church_claim_rests_on_the_builders_inference(graph):
    """Codex fix H4: the old test asserted the wording of a disclaimer on three church-voiced rejections; the defect was the rejections themselves."""
    for pos in (DP_LDS, DP_LIB):
        assert not [e for e in graph["edges"] if e["o"] == pos and e["p"] in ("rejects", "condemns", "receives")], pos
    for e in graph["edges"]:
        if e["assertion_mode"] == "model_inferred_candidate" or "Builder's inference" in e.get("note", ""):
            assert "doctrinal_standing" not in e and e.get("claim_role") != "normative_position", e["id"]
    assert sum("No held dated act" in g for g in graph["gaps"]) >= 3
    assert "Scripture of this graph" not in graph["nodes"][D_AND_C].get("citation", "") and "not Scripture of this graph" in graph["nodes"][D_AND_C]["note"]
