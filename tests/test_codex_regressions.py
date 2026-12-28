"""Codex review regressions, validator side (T990 PR 232 review at 4076b522; W1).

Every case of the review's replay that the graph validator must reject is reproduced twice: on a FRESH id (a new edge or node the committed fixture
does not know) and on the NAMED fixture (the committed edge or node the review mutated, found by its subject, predicate and object because the
regenerated graph renumbers ids). The positive controls show that a faithful record of the Latter-day Saints and Bultmann positions with their own
claimant, and a legitimate baseline_ref on the 381 creed node, still validate.

Query-side cases (answer statuses, permutation) are appended by the query workstream.
"""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
CUSTODY = ROOT / "config" / "ontology" / "evaluation" / "custody"


def _load(name):
    sys.path.insert(0, str(CUSTODY))
    try:
        spec = importlib.util.spec_from_file_location(f"codex_{name}", CUSTODY / f"{name}.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    finally:
        sys.path.pop(0)
    return mod


validator = _load("validate_custody_graph")
binding = _load("evidence_binding")

LDS = "communion.church_of_jesus_christ_of_latter_day_saints"
DP_LDS = "dp.father_body_flesh_and_bones"
DP_LIB = "dp.resurrection_not_a_bodily_event"
CREED = "creed.nicene_constantinopolitan_381"
LATIN = "creed.latin_with_filioque"
D_AND_C = "work.doctrine_and_covenants"
BULT = "thinker.bultmann"
REF_TRAD = "tradition.reformed"
REF0 = None  # set from the pack's decision_refs in the fixture


@pytest.fixture(scope="module")
def vocab():
    return validator.load_vocab()


@pytest.fixture(scope="module")
def prov():
    return validator._load_provenance(str(ROOT))


@pytest.fixture(scope="module")
def graph():
    return json.loads((CUSTODY / "out" / "custody_graph.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def base_errors(graph, vocab, prov):
    return validator.validate(graph, vocab, provenance=prov)["errors"]


@pytest.fixture
def run(vocab, prov):
    def _run(g):
        return validator.validate(g, vocab, provenance=prov)
    return _run


def edge_of(g, **kw):
    r = [e for e in g["edges"] if all(e.get(k) == v for k, v in kw.items())]
    assert r, kw
    return r[0]


_n = [0]


def fresh_id(g):
    _n[0] += 1
    return f"zq{_n[0]:05d}"


def add(g, s, p, o, ev, **kw):
    e = dict(id=fresh_id(g), s=s, p=p, o=o, evidence_ref=[ev] if isinstance(ev, str) else list(ev), assertion_mode="asserted_by_source", confidence="medium")
    e.update(kw)
    g["edges"].append(e)
    return e


def fresh_position(g, nid="dp.fresh_probe"):
    g["nodes"][nid] = dict(g["nodes"][DP_LIB], preferred_label="A fresh probe position")
    return nid


def new_errors(run, graph, base_errors, mutate):
    g = copy.deepcopy(graph)
    mutate(g)
    errs = run(g)["errors"]
    return {k: v for k, v in errs.items() if k not in base_errors or v != base_errors[k]}


def assert_caught(run, graph, base_errors, mutate, *prefixes):
    new = new_errors(run, graph, base_errors, mutate)
    for p in prefixes:
        assert any(k.startswith(p) for k in new), (p, sorted(new))
    return new


# ------------------------------------------------------------------ baseline and positive controls
def test_baseline_graph_has_no_errors(base_errors):
    assert base_errors == {}, json.dumps(base_errors, indent=1)[:1500]


def test_positive_control_faithful_lds_and_bultmann_records_validate(graph, run, base_errors):
    """LDS and Bultmann are recorded with their own claimant and their own text: a second such position by each still validates."""
    g = copy.deepcopy(graph)
    p1, p2 = fresh_position(g, "dp.fresh_lds"), fresh_position(g, "dp.fresh_bult")
    add(g, LDS, "advocates", p1, D_AND_C, claimant=LDS, attribution_basis="own_writing", valid_during="period.1843", locator="130:22", needs_review=True)
    bw = edge_of(g, s=BULT, p="advocates", o=DP_LIB)
    add(g, BULT, "advocates", p2, bw["evidence_ref"][0], claimant=bw["claimant"], attribution_basis="own_writing", valid_during=bw["valid_during"], needs_review=True)
    assert run(g)["errors"] == {}
    # and the committed records themselves
    lds = edge_of(graph, s=LDS, p="advocates", o=DP_LDS)
    assert lds["claimant"] == LDS and "doctrinal_standing" not in lds and "tradition_scope" not in lds
    assert edge_of(graph, s=BULT, p="advocates", o=DP_LIB)["claimant"] in graph["nodes"]


def test_positive_control_legitimate_baseline_ref_on_the_381_node(graph, vocab, run):
    g = copy.deepcopy(graph)
    g["nodes"][CREED]["baseline_ref"] = vocab["baseline"]["decision_refs"][0]
    errs = run(g)["errors"]
    assert not any(k.startswith(("7 ", "23 ")) for k in errs), errs
    assert errs == {}


def test_positive_control_membership_that_meets_every_condition_unlocks_a_scope(graph, run, base_errors):
    """Mechanism test on a synthetic person: a membership claimed by the Tradition itself, from a non-adapter source, not a candidate, overlapping in time."""
    def f(g):
        g["nodes"]["person.synthetic"] = {"class": "Person", "preferred_label": "A synthetic probe"}
        mem = edge_of(g, p="belongsToTradition", o="tradition.roman_catholic")
        add(g, "person.synthetic", "belongsToTradition", "tradition.roman_catholic", mem["evidence_ref"], claimant="tradition.roman_catholic",
            valid_during="period.1843", tradition_scope="roman_catholic")
        pos = fresh_position(g)
        add(g, "person.synthetic", "advocates", pos, D_AND_C, claimant="person.synthetic", attribution_basis="own_writing", valid_during="period.1843",
            tradition_scope="roman_catholic")
    new = new_errors(run, graph, base_errors, f)
    assert not any(k.startswith("27 ") for k in new), new


# ------------------------------------------------------------------ H1: baseline nodes as claimants (checks 34, 29)
@pytest.mark.parametrize("claimant", [CREED, "book.Gen"])
def test_baseline_node_as_claimant_on_a_fresh_edge_and_the_named_edges(graph, run, base_errors, claimant):
    for mutate in (
        lambda g: add(g, LDS, "advocates", fresh_position(g), D_AND_C, claimant=claimant, attribution_basis="own_writing", valid_during="period.1843"),
        lambda g: edge_of(g, s=LDS, p="advocates", o=DP_LDS).update(claimant=claimant),
        lambda g: edge_of(g, s=BULT, p="advocates", o=DP_LIB).update(claimant=claimant),
    ):
        assert_caught(run, graph, base_errors, mutate, "34 baseline_node_claimant_on_another_subjects_edge", "34 baseline_node_claimant_on_forbidden_predicate")


@pytest.mark.parametrize("mode", ["asserted_by_source", "model_inferred_candidate"])
def test_creed_advocating_a_fresh_position_as_its_own_claimant_is_refused(graph, run, base_errors, mode):
    """The creed advocates the fresh revisionist position, itself the claimant, citing Doctrine and Covenants: supported in the old replay."""
    def f(g):
        pos = fresh_position(g)
        add(g, CREED, "advocates", pos, D_AND_C, claimant=CREED, valid_during="period.1843", attribution_basis="own_writing", assertion_mode=mode)
    assert_caught(run, graph, base_errors, f, "34 baseline_node_claimant_on_forbidden_predicate")


def test_creed_as_subject_and_claimant_on_the_named_liberal_edge(graph, run, base_errors):
    """Fable and the review: the named liberal-position edge made the creed its own subject and claimant (model candidate, same object)."""
    def f(g):
        e = edge_of(g, s=BULT, p="advocates", o=DP_LIB)
        e.update(s=CREED, claimant=CREED, assertion_mode="model_inferred_candidate")
    assert_caught(run, graph, base_errors, f, "34 baseline_node_claimant_on_forbidden_predicate")


def test_a_book_interprets_a_book_as_a_model_candidate_with_itself_as_claimant(graph, run, base_errors):
    def f(g):
        add(g, "book.Gen", "interprets", "book.John", D_AND_C, assertion_mode="model_inferred_candidate", claimant="book.Gen")
    assert_caught(run, graph, base_errors, f, "34 baseline_node_claimant_on_forbidden_predicate")


def test_self_attestation_is_allowed_only_for_the_closed_predicates(graph, run, base_errors):
    """A baseline node may speak for itself with a listed predicate and evidence_ref == [itself]; the same edge with a second evidence node fails."""
    def ok(g):
        add(g, "book.Gen", "partOf", "book.Gen" if False else "chapter.eng.Ps.22", "book.Gen", claimant="book.Gen", assertion_mode="structural_deterministic")
    new = new_errors(run, graph, base_errors, ok)
    assert not any(k.startswith("34 baseline_node_claimant_on_forbidden_predicate") for k in new)


# ------------------------------------------------------------------ normative_position
def test_normative_position_needs_a_claimant_that_is_not_baseline_and_is_never_a_candidate(graph, run, base_errors):
    pos_label = graph["nodes"][DP_LIB]["preferred_label"]
    w = "work.bultmann_neues_testament_und_mythologie_1941"
    bare = lambda g: add(g, w, "citesPassage", "book.John", D_AND_C, claim_role="normative_position", note=pos_label)
    cand = lambda g: add(g, w, "citesPassage", "book.John", D_AND_C, claim_role="normative_position", note=pos_label, assertion_mode="model_inferred_candidate")
    base = lambda g: add(g, w, "citesPassage", "book.John", D_AND_C, claim_role="normative_position", claimant=CREED)
    assert_caught(run, graph, base_errors, bare, "34 normative_position_without_claimant")
    assert_caught(run, graph, base_errors, cand, "29 candidate_claim_role_normative_position", "34 normative_position_without_claimant")
    assert_caught(run, graph, base_errors, base, "34 normative_position_claimant_is_baseline")


# ------------------------------------------------------------------ standing (25 to 27)
STAND_EDGES = lambda g: [e for e in g["edges"] if "doctrinal_standing" in e]


def test_every_standing_value_needs_a_creedal_claimant_including_heterodox(graph, run, base_errors):
    def fresh(g):
        add(g, LDS, "rejects", "dp.two_natures_one_person", "creed.chalcedonian_definition", claimant=LDS, valid_during="period.1843",
            doctrinal_standing="heterodox", tradition_scope="reformed")
    new = assert_caught(run, graph, base_errors, fresh, "26 standing_claimant_not_creedal", "27 scope_borrowed")
    assert any("heterodox" in x for x in new["26 standing_claimant_not_creedal"])

    def named(g):
        e = STAND_EDGES(g)[0]
        e.update(s=LDS, claimant=LDS, tradition_scope="reformed")
    assert_caught(run, graph, base_errors, named, "26 standing_claimant_not_creedal")


def test_fable_case_lds_issues_heterodox_on_a_reformed_position_through_a_candidate_membership_edge(graph, run, base_errors):
    def f(g):
        g["nodes"]["work.wd"] = {"class": "Work", "preferred_label": "Wikidata", "citation": "P140", "source_access": "project_record", "source_family": "adapter_wikidata"}
        add(g, LDS, "belongsToTradition", REF_TRAD, "work.wd", claimant=REF_TRAD, valid_during="period.325", assertion_mode="model_inferred_candidate")
        add(g, LDS, "rejects", "dp.two_natures_one_person", "creed.chalcedonian_definition", claimant=LDS, valid_during="period.1843",
            doctrinal_standing="heterodox", tradition_scope="reformed")
    assert_caught(run, graph, base_errors, f, "26 standing_claimant_not_creedal", "27 scope_borrowed")


def test_standing_subject_must_be_the_claimant(graph, run, base_errors):
    stand = STAND_EDGES(graph)[0]
    fresh = lambda g: add(g, "communion.catholic_church", stand["p"], stand["o"], stand["evidence_ref"], claimant=stand["claimant"], valid_during=stand["valid_during"],
                          doctrinal_standing=stand["doctrinal_standing"], tradition_scope=stand["tradition_scope"],
                          **({"reception_status": "received"} if stand["p"] == "receives" else {}))
    named = lambda g: next(e for e in STAND_EDGES(g) if e["id"] == stand["id"]).update(s="communion.catholic_church")
    assert_caught(run, graph, base_errors, fresh, "25 standing_subject_is_not_the_claimant")
    assert_caught(run, graph, base_errors, named, "25 standing_subject_is_not_the_claimant")


def test_rejects_never_carries_orthodox_and_receives_never_heterodox(graph, run, base_errors):
    rej = next(e for e in STAND_EDGES(graph) if e["p"] == "rejects")
    # round 2 dropped the committed receives standing edge (a joint-commission text is no synodal act), so the receives case is built fresh
    assert_caught(run, graph, base_errors, lambda g: next(e for e in g["edges"] if e["id"] == rej["id"]).update(doctrinal_standing="orthodox_core"),
                  "25 standing_value_wrong_for_predicate")
    rec_fresh = lambda g: add(g, rej["s"], "receives", DP_LIB, rej["evidence_ref"], claimant=rej["claimant"], valid_during=rej["valid_during"], reception_status="received",
                              doctrinal_standing="heterodox", tradition_scope=rej["tradition_scope"])
    assert_caught(run, graph, base_errors, rec_fresh, "25 standing_value_wrong_for_predicate")
    fresh = lambda g: add(g, rej["s"], "rejects", rej["o"], rej["evidence_ref"], claimant=rej["claimant"], valid_during=rej["valid_during"],
                          doctrinal_standing="orthodox_permitted_diversity", tradition_scope=rej["tradition_scope"])
    assert_caught(run, graph, base_errors, fresh, "25 standing_value_wrong_for_predicate")


def test_a_council_cannot_give_a_standing(graph, run, base_errors, vocab):
    assert "Council" not in vocab["baseline"]["standing"]["claimant_classes"]
    f = lambda g: add(g, "council.nicaea_325", "receives", "dp.two_natures_one_person", "creed.chalcedonian_definition", claimant="council.nicaea_325",
                      valid_during="period.1843", reception_status="received", tradition_scope="reformed", doctrinal_standing="heterodox")
    assert_caught(run, graph, base_errors, f, "25 standing_claimant_class", "25 standing_value_wrong_for_predicate")


def test_standing_cannot_be_backdated_before_its_evidence(graph, run, base_errors):
    stand = next(e for e in STAND_EDGES(graph) if graph["nodes"][e["evidence_ref"][0]].get("not_before", 0) > 325)
    named = lambda g: next(e for e in g["edges"] if e["id"] == stand["id"]).update(valid_during="period.325")
    fresh = lambda g: add(g, stand["s"], stand["p"], stand["o"], stand["evidence_ref"], claimant=stand["claimant"], valid_during="period.325",
                          doctrinal_standing=stand["doctrinal_standing"], tradition_scope=stand["tradition_scope"],
                          **({"reception_status": "received"} if stand["p"] == "receives" else {}))
    assert_caught(run, graph, base_errors, named, "25 standing_backdated")
    assert_caught(run, graph, base_errors, fresh, "25 standing_backdated")


def test_pending_standing_is_not_an_error_but_is_counted(graph, run):
    # round 3 (M2): an orthodox_* standing needs review_status reviewed, so the pending row here carries disputed_within_orthodoxy
    base = run(graph)["pending_standing_rows"]
    assert base == len(STAND_EDGES(graph))     # every committed standing row is from a pending body; none is confirmed
    g = copy.deepcopy(graph)
    rec = edge_of(g, s="tradition.reformed", p="receives", o=CREED)
    add(g, "tradition.reformed", "receives", DP_LIB, rec["evidence_ref"], claimant="tradition.reformed", valid_during="period.1941", reception_status="received",
        tradition_scope="reformed", doctrinal_standing="disputed_within_orthodoxy")
    r = run(g)
    assert r["pending_standing_rows"] == base + 1
    assert not any(k.startswith(("25 ", "26 ")) for k in r["errors"]), r["errors"]


# ------------------------------------------------------------------ scope (27)
def _adapter_node(g):
    g["nodes"]["work.wd"] = {"class": "Work", "preferred_label": "Wikidata", "citation": "P140", "source_access": "project_record", "source_family": "adapter_wikidata"}


@pytest.mark.parametrize("variant", ["self_claimant", "adapter_asserted", "candidate", "nonoverlapping", "edition_subject"])
def test_a_membership_edge_unlocks_scope_only_if_it_is_clean(graph, run, base_errors, variant):
    def f(g):
        _adapter_node(g)
        l = edge_of(g, s=LDS, p="advocates", o=DP_LDS)
        l["tradition_scope"] = "reformed"
        ev, vd, mode, claimant, subj = "work.wd", "period.1843", "asserted_by_source", REF_TRAD, LDS
        if variant == "self_claimant":
            claimant = LDS
        if variant == "candidate":
            mode = "model_inferred_candidate"
        if variant == "nonoverlapping":
            vd, ev = "period.325", D_AND_C
        if variant == "edition_subject":
            subj, ev, vd = "ed.tischendorf_8", D_AND_C, "period.1843"
            l["claimant"] = "ed.tischendorf_8"
        if variant in ("self_claimant", "adapter_asserted", "candidate"):
            vd = "period.1843"
        add(g, subj, "belongsToTradition", REF_TRAD, ev, claimant=claimant, valid_during=vd, assertion_mode=mode)
    assert_caught(run, graph, base_errors, f, "27 scope_borrowed")


def test_direct_borrowing_of_reformed_scope_on_the_named_and_a_fresh_edge(graph, run, base_errors):
    assert_caught(run, graph, base_errors, lambda g: edge_of(g, s=LDS, p="advocates", o=DP_LDS).update(tradition_scope="reformed"), "27 scope_borrowed")
    f = lambda g: add(g, LDS, "advocates", fresh_position(g), D_AND_C, claimant=LDS, attribution_basis="own_writing", valid_during="period.1843", tradition_scope="reformed")
    assert_caught(run, graph, base_errors, f, "27 scope_borrowed")


def test_an_edition_cannot_borrow_a_confessional_scope(graph, run, base_errors):
    scoped = next(e for e in graph["edges"] if e.get("tradition_scope") == "reformed")

    def named(g):
        next(e for e in g["edges"] if e["id"] == scoped["id"]).update(claimant="ed.tischendorf_8")
    f = lambda g: add(g, "ed.tischendorf_8", "prefersReading", edge_of(g, p="prefersReading")["o"], "ed.tischendorf_8", claimant="ed.tischendorf_8", tradition_scope="reformed")
    assert_caught(run, graph, base_errors, named, "27 scope_borrowed")
    assert_caught(run, graph, base_errors, f, "27 scope_borrowed")


# ------------------------------------------------------------------ identity (8, 36, 37, 38)
def test_creed_identity_is_pinned_by_recension_language_filioque_label_and_citation(graph, run, base_errors, vocab):
    pin = vocab["baseline"]["creed"]["pinned_identity"][CREED]
    assert pin == {"recension": "constantinopolitan_381", "language": "grc", "filioque": False, "not_before": 381, "not_after": 381,
                   "preferred_label": graph["nodes"][CREED]["preferred_label"], "citation": graph["nodes"][CREED]["citation"]}

    def relabel(g):
        g["nodes"][CREED].update(preferred_label=g["nodes"][LATIN]["preferred_label"], citation=g["nodes"][LATIN]["citation"], baseline_ref=vocab["baseline"]["decision_refs"][0])
    swapped = lambda g: g["nodes"].__setitem__(CREED, dict(g["nodes"][LATIN]))
    chalc = lambda g: g["nodes"][CREED].update(preferred_label="Definition of Chalcedon", citation="Chalcedon 451")
    flag = lambda g: g["nodes"][CREED].update(filioque=True)
    for m in (relabel, swapped, chalc, flag):
        assert_caught(run, graph, base_errors, m, "38 creed_identity_differs")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][LATIN].update(filioque=False), "38 filioque_node_not_filioque")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][CREED].pop("recension"), "38 creed_identity_differs")


def test_chalcedon_never_carries_the_baseline_marker(graph, run, base_errors, vocab):
    ref = vocab["baseline"]["decision_refs"][0]
    assert_caught(run, graph, base_errors, lambda g: g["nodes"]["creed.chalcedonian_definition"].update(baseline_ref=ref), "23 baseline_ref_on_unlisted_node")


def test_book_identity_alias_and_label_conflation(graph, run, base_errors, vocab):
    def alias(g):
        g["nodes"]["book.other"] = dict(g["nodes"]["book.Gen"], preferred_label="Doctrine and Covenants")
        edge_of(g, s=LDS, p="advocates", o=DP_LDS)["evidence_ref"].append("book.other")
    new = assert_caught(run, graph, base_errors, alias, "8 book_osis_ref_not_unique", "8 book_id_not_canonical")
    assert "book.other" not in validator.scripture_ids(copy.deepcopy(graph)["nodes"] | {"book.other": dict(graph["nodes"]["book.Gen"])})
    assert_caught(run, graph, base_errors, lambda g: g["nodes"]["book.Gen"].update(preferred_label=g["nodes"][D_AND_C]["preferred_label"]), "8 book_label_shared_with_a_non_book")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"]["book.Gen"].update(osis_ref="Tob"), "8 book_outside_the_66")


@pytest.mark.parametrize("ref,ok", [("Gen.1.1", True), ("Gen.1.31", True), ("Gen.1.32", False), ("Gen.999.999", False), ("Gen.0.1", False), ("Enoch.1.1", False),
                                    ("Gen.1", False), ("Gen", False), ("1John.5.7", True), ("Ps.150.6", True), ("Ps.150.7", False)])
def test_verse_coordinates_are_checked_against_the_66_and_the_verse_index(graph, run, base_errors, ref, ok):
    def f(g):
        g["nodes"]["verse.probe"] = {"class": "Verse", "preferred_label": "probe", "osis_ref": ref}
        add(g, "verse.probe", "liesWithin", "book.Gen", "work.ce_calendar_convention", assertion_mode="structural_deterministic")
    new = new_errors(run, graph, base_errors, f)
    coord = [x for k, v in new.items() if k.startswith("36 osis_ref_invalid") for x in v]
    assert bool(coord) == (not ok), (ref, new)


def test_lieswithin_parent_must_match_the_osis_prefix(graph, run, base_errors):
    def f(g):
        g["nodes"]["verse.probe"] = {"class": "Verse", "preferred_label": "probe", "osis_ref": "John.3.16"}
        add(g, "verse.probe", "liesWithin", "book.Gen", "work.ce_calendar_convention", assertion_mode="structural_deterministic")
    assert_caught(run, graph, base_errors, f, "36 liesWithin_parent_does_not_match_osis_prefix")


def test_the_named_pseudo_verse_with_a_scripture_label(graph, run, base_errors):
    def f(g):
        g["nodes"]["verse.other"] = {"class": "Verse", "osis_ref": "Gen.999.999", "preferred_label": "Doctrine and Covenants 130:22", "canonical_claim": True}
        edge_of(g, s=LDS, p="advocates", o=DP_LDS)["evidence_ref"] = ["verse.other"]
    assert_caught(run, graph, base_errors, f, "36 osis_ref_invalid")


def test_an_equivalence_predicate_never_touches_a_divine_person(graph, run, base_errors):
    for p in ("isSameEntityAs", "identifiedWith"):
        f = lambda g, p=p: add(g, "divine.son", p, "person.arius", "work.hanson_search_1988", claimant="thinker.hanson")
        assert_caught(run, graph, base_errors, f, "37 equivalence_touches_a_divine_person")
        g2 = lambda g, p=p: add(g, "person.arius", p, "divine.holy_spirit", "work.hanson_search_1988", claimant="thinker.hanson")
        assert_caught(run, graph, base_errors, g2, "37 equivalence_touches_a_divine_person")


# ------------------------------------------------------------------ evidence binding (14), held copies, images
def _checked(g):
    return next(e for e in g["edges"] if e.get("evidence_checked") is True)


def test_the_committed_checked_quotes_are_found_in_the_held_archives(graph, prov):
    n = 0
    for e in graph["edges"]:
        if e.get("evidence_checked"):
            for q in e["checked_quotes"]:
                node_copy = next(c for c, nd in graph["nodes"].items() if nd.get("class") == "SourceCopy" and nd.get("manifest_path")
                                 and any(x["p"] == "reproduces" and x["s"] == c and x["o"] == q["evidence"] for x in graph["edges"]))
                rec = next(r for r in prov.values() if r["manifest_path"] == graph["nodes"][node_copy]["manifest_path"])
                assert binding.verify_quote(rec, q["member"], q["quote"], str(ROOT), q.get("markup"), q.get("ref")), (e["id"], q["member"])
                assert q["quote_sha256"] == binding.quote_digest(q["quote"])
                n += 1
    assert n >= 15


def test_the_free_quote_replaced_on_a_checked_edge_is_caught(graph, run, base_errors):
    def tamper_text(g):
        _checked(g)["checked_quotes"][0]["quote"] = "Contrary to the cited text"
    def tamper_both(g):
        q = _checked(g)["checked_quotes"][0]
        q["quote"] = "Contrary to the cited text"
        q["quote_sha256"] = binding.quote_digest(q["quote"])
    def free_quote(g):
        _checked(g)["quote"] = "Contrary to the cited text"
    assert_caught(run, graph, base_errors, tamper_text, "14 checked_quote_malformed")
    assert_caught(run, graph, base_errors, tamper_both, "14 checked_quote_not_in_archive")
    assert_caught(run, graph, base_errors, free_quote, "14 checked_edge_has_free_quote")


def test_checked_evidence_is_bound_to_each_held_copy_in_evidence_ref(graph, run, base_errors):
    held = next(k for k, n in graph["nodes"].items() if n.get("source_access") == "held_copy" and k not in _checked(graph)["evidence_ref"])

    def append_unrelated(g):
        _checked(g)["evidence_ref"].append(held)
    def drop_entries(g):
        _checked(g).pop("checked_quotes")
    def entry_not_in_ref(g):
        _checked(g)["checked_quotes"][0]["evidence"] = held
    def unchecked_with_quotes(g):
        _checked(g)["evidence_checked"] = False
    def traversal(g):
        _checked(g)["checked_quotes"][0]["member"] = "../../../etc/passwd"
    def unknown_markup(g):
        _checked(g)["checked_quotes"][0]["markup"] = "strip_everything"
    assert_caught(run, graph, base_errors, append_unrelated, "14 held_copy_evidence_without_checked_quote")
    assert_caught(run, graph, base_errors, drop_entries, "14 checked_without_checked_quotes")
    assert_caught(run, graph, base_errors, entry_not_in_ref, "14 checked_quote_evidence_not_in_evidence_ref")
    assert_caught(run, graph, base_errors, unchecked_with_quotes, "14 checked_quotes_without_evidence_checked")
    assert_caught(run, graph, base_errors, traversal, "14 checked_quote_malformed")     # a USFM entry names its book in the ref; the member no longer agrees
    xml_edge = next(e for e in graph["edges"] if e.get("evidence_checked") is True and e["checked_quotes"][0].get("markup") == "xml")
    assert_caught(run, graph, base_errors,
                  lambda g: next(e for e in g["edges"] if e["id"] == xml_edge["id"])["checked_quotes"][0].update(member="../../../etc/passwd"), "14 checked_quote_not_in_archive")
    assert_caught(run, graph, base_errors, unknown_markup, "14 checked_quote_malformed")


def test_a_fresh_checked_edge_with_unverified_evidence_is_caught(graph, run, base_errors):
    """The replay's 'checked unverified': the Latter-day Saints edge marked checked with an unrelated held edition appended."""
    def f(g):
        e = edge_of(g, s=LDS, p="advocates", o=DP_LDS)
        e.update(evidence_checked=True, evidence_ref=[D_AND_C, "ed.tischendorf_8"])
    assert_caught(run, graph, base_errors, f, "14 checked_without_checked_quotes")


def test_evidence_binding_module_contract(prov):
    assert binding.normalize("  a  b\n\tc ") == "a b c"
    assert binding.normalize("é") == binding.normalize("é")
    assert binding.quote_digest("x  y") == hashlib.sha256(b"x y").hexdigest()
    rec = next(r for r in prov.values() if "tisch" in r["archive_path"])
    assert binding.verify_quote(rec, "68-1JNgrc-tisch.usfm", "ὅτι τρεῖς εἰσιν οἱ μαρτυροῦντες,", str(ROOT), "usfm", "1JN 5:7")
    assert not binding.verify_quote(rec, "68-1JNgrc-tisch.usfm", "ὅτι τρεῖς εἰσιν οἱ μαρτυροῦντες,", str(ROOT), "usfm", "1JN 5:8")   # D5: the verse range binds
    assert not binding.verify_quote(rec, "68-1JNgrc-tisch.usfm", "ὅτι τρεῖς εἰσιν οἱ μαρτυροῦντες,", str(ROOT), "usfm")             # a USFM quote needs its ref
    assert not binding.verify_quote(rec, "68-1JNgrc-tisch.usfm", "Contrary to the cited text", str(ROOT), "usfm", "1JN 5:7")
    assert not binding.verify_quote(rec, "no/such/member", "ὅτι", str(ROOT))
    assert not binding.verify_quote(rec, "../../x", "ὅτι", str(ROOT))
    assert not binding.verify_quote(rec, "68-1JNgrc-tisch.usfm", "ὅτι", str(ROOT), "no_such_rule")
    assert not binding.verify_quote({"archive_path": "outside/raw.zip"}, "x", "x", str(ROOT))
    assert binding.normalize(binding.strip_usfm_markup('\\v 7 \\w Ὅτι|lemma="x"\\w* τρεῖς \\f + \\ft note\\f* εἰσιν')) == "Ὅτι τρεῖς εἰσιν"
    assert binding.normalize(binding.strip_xml_markup('<v n="1">a <k>b</k></v>')) == "a b"


def test_a_held_copy_names_its_manifest_and_an_image_carries_its_rights(graph, run, base_errors):
    def no_manifest(g):
        n = g["nodes"]["copy.sblgnt"]
        n.pop("manifest_path")
        n.update(local_path="unheld.zip", sha256="0" * 64)
    assert_caught(run, graph, base_errors, no_manifest, "16 conditional_requirement_missing")
    img = next(k for k, n in graph["nodes"].items() if n["class"] == "ManuscriptImage")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][img].pop("image_rights"), "10 missing_required_property")


# ------------------------------------------------------------------ shape gate, root, facets, cycles, verdicts (0, 4, 7, 23, 35, 39)
def test_stage_zero_shape_gate_never_raises(graph, run):
    for mutate, key in (
        (lambda g: g.update(default_profile="reformed"), "0 root_key_not_allowed"),
        (lambda g: g.update(default_profile="reformed"), "23 forbidden_key_on_root"),
        (lambda g: g["edges"][0].pop("s"), "0 edge_missing_field"),
        (lambda g: g["edges"][0].pop("evidence_ref"), "0 edge_missing_field"),
        (lambda g: g["edges"][0].update(confidence=None), "0 edge_missing_field"),
        (lambda g: g["edges"].append(copy.deepcopy(g["edges"][0])), "0 duplicate_edge_id"),
        (lambda g: g.update(nodes=[]), "0 nodes_not_an_object"),
        (lambda g: g["nodes"].update(broken="x"), "0 node_shape"),
        (lambda g: g["edges"].append("x"), "0 edge_not_an_object"),
        (lambda g: g.pop("edges"), "0 root_key_missing"),
        (lambda g: g["edges"][0].update(claimant=7), "0 edge_field_type"),
    ):
        g = copy.deepcopy(graph)
        mutate(g)
        errs = run(g)["errors"]
        assert key in errs, (key, sorted(errs))
    assert "0 graph_not_an_object" in run([])["errors"]


def test_blank_claimant_and_claimant_bound_qualifiers(graph, run, base_errors):
    assert_caught(run, graph, base_errors, lambda g: edge_of(g, p="receives", s="tradition.lutheran").update(claimant=None), "4 missing_required_qualifier")
    council = edge_of(graph, p="participatesIn", o="council.nicaea_325")
    named = lambda g: next(e for e in g["edges"] if e["id"] == council["id"]).update(council_standing="invalid")
    named_claimed = lambda g: next(e for e in g["edges"] if e["id"] == council["id"]).update(council_standing="ecumenical")
    assert_caught(run, graph, base_errors, named, "4 claimant_bound_qualifier_without_claimant")
    assert_caught(run, graph, base_errors, named_claimed, "7 verdict_qualifier_value")


def test_verdict_words_are_closed_in_labels_phrases_and_free_facets(graph, run, base_errors):
    pos = graph["nodes"][DP_LDS]["preferred_label"]
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][DP_LDS].update(preferred_label="Orthodox: " + pos), "23 forbidden_phrase")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][DP_LIB].update(note="Accepted as orthodox by all Christians"), "23 forbidden_phrase")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][DP_LDS].update(preferred_label="orthodox"), "7 verdict_label")

    def free_facet(g):
        g["nodes"]["facets.unverified"] = {"class": "FacetValue", "preferred_label": "Orthodox"}
        add(g, "book.John", "classifiedAs", "facets.unverified", D_AND_C)
    assert_caught(run, graph, base_errors, free_facet, "35 facet_value_without_known_axis", "7 verdict_facet_value")

    def bad_value(g):
        g["nodes"]["facet.event_type.heterodox"] = {"class": "FacetValue", "preferred_label": "x", "axis": "event_type"}
    assert_caught(run, graph, base_errors, bad_value, "35 facet_value_not_in_axis")


def test_a_model_edge_cannot_carry_an_answer_status(graph, run, base_errors):
    assert_caught(run, graph, base_errors, lambda g: add(g, "work.bultmann_neues_testament_und_mythologie_1941", "citesPassage", "book.John", D_AND_C, answer_status="supported"),
                  "23 computed_key_stored_on_edge")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][DP_LDS].update(answer_status="supported"), "23 computed_key_stored_on_node")


def test_cycles_and_self_loops_in_strict_orders_and_derivations(graph, run, base_errors):
    assert_caught(run, graph, base_errors, lambda g: add(g, "period.325", "precedes", "period.325", D_AND_C), "39 self_loop_on_precedes")
    assert_caught(run, graph, base_errors, lambda g: add(g, "ms.codex_sinaiticus", "copiedFrom", "ms.codex_sinaiticus", D_AND_C, claimant=D_AND_C), "39 self_loop_on_copiedFrom")

    def edition_cycle(g):
        add(g, "ed.erasmus_1516", "basedOnWitness", "ed.erasmus_1522", D_AND_C)
        add(g, "ed.erasmus_1522", "basedOnWitness", "ed.erasmus_1516", D_AND_C)
    assert_caught(run, graph, base_errors, edition_cycle, "39 cycle_in_basedOnWitness")


def test_raw_verdict_property_default_profile_and_baseline_marker_on_a_disputed_position(graph, run, base_errors, vocab):
    for key in ("profile", "default"):
        assert_caught(run, graph, base_errors, lambda g, key=key: g["nodes"][DP_LDS].update({key: "reformed"}), "23 forbidden_key_on_node")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][DP_LDS].update(doctrinal_standing="orthodox_core"), "7 verdict_property")
    ref = vocab["baseline"]["decision_refs"][0]
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][DP_LIB].update(baseline_ref=ref), "23 baseline_ref_on_unlisted_node")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"]["period.325"].update(not_before=999, not_after=1), "6 period_reversed")


def test_candidate_standing_and_a_candidate_church_rejection_on_the_named_edge(graph, run, base_errors):
    stand = next(e for e in STAND_EDGES(graph) if e["p"] == "rejects")
    f = lambda g: next(e for e in g["edges"] if e["id"] == stand["id"]).update(assertion_mode="model_inferred_candidate")
    assert_caught(run, graph, base_errors, f, "25 standing_assertion_mode", "29 candidate_carries_doctrinal_standing", "29 candidate_rejects")


# =====================================================================================================================================================
# QUERY SIDE (W3). The answer policy (answer_policy.py) and the queries that use it. Appended after the validator section; nothing above is changed.
# One policy decides every status: supported needs a CONFIRMED creedal claimant on a row about what the baseline fixes (none exists while OD-6 is
# pending), attributed is a verified quotation of the claimant's own words and never endorsement, disputed needs incompatible rows, and a claim is
# never returned without its claimant.
# =====================================================================================================================================================
import contextlib  # noqa: E402
import random  # noqa: E402

queries = _load("queries")
policy_mod = _load("answer_policy")

WESTMINSTER = "canon.westminster_confession_1"
ATHANASIUS_39 = "canon.athanasius_festal_letter_39"


def _q_graph():
    return json.loads((CUSTODY / "out" / "custody_graph.json").read_text(encoding="utf-8"))


@contextlib.contextmanager
def installed(g, confirmed=(), canonical=True):
    """Install a patched graph in the query layer; optionally treat bodies as owner-confirmed (a stand-in for a future OD-6 decision, in memory only)."""
    base = queries.baseline
    if confirmed:
        patched = copy.deepcopy(base())
        patched["creedal_test"]["owner_confirmed_bodies"] = list(confirmed)
        queries.baseline = lambda: patched
    queries.use_graph(g, canonical=canonical)
    try:
        yield queries
    finally:
        queries.baseline = base
        queries.reset()


def _find(g, s, p, o):
    return next(e for e in g["edges"] if (e["s"], e["p"], e["o"]) == (s, p, o))


def _qadd(g, s, p, o, ev, **kw):
    e = dict(id="q%04d" % (len(g["edges"]) + 1), s=s, p=p, o=o, evidence_ref=[ev], assertion_mode="asserted_by_source", confidence="medium")
    e.update(kw)
    g["edges"].append(e)
    return e


def _status_of_edge(g, e, confirmed=()):
    with installed(g, confirmed) as q:
        r = q._row(next(x for x in q.graph()["edges"] if x["id"] == e["id"]))
    return r


def test_no_claim_row_is_supported_while_od6_is_pending():
    with installed(_q_graph()) as q:
        res = q.run_all()
    statuses = set(policy_mod.ANSWER_STATUSES)
    for name, r in res.items():
        assert r["status"] in statuses, (name, r["status"])
        for row in r["rows"]:
            assert row.get("row_status") != "supported", (name, row)
            assert row.get("claimant_is_creedal") in (None, False), (name, row)
        counts = r.get("policy", {}).get("counts", {})
        if any(counts.get(k) for k in ("tradition_only", "pending_owner_confirmation", "attributed")):
            assert r["status"] != "supported", name


def test_creedal_state_is_three_valued_and_only_confirmed_is_creedal():
    g = _q_graph()
    with installed(g) as q:
        assert set(q.creedal_state_map().values()) <= {"pending_owner_confirmation", "pending_evidence_gap"} and q.creedal_bodies() == set()
        pol = q.policy()
        assert pol.creedal_state("tradition.reformed") == "pending_owner_confirmation" and pol.creedal_state(LDS) == "not_creedal" and pol.creedal_state(None) is None
    with installed(g, confirmed=["tradition.reformed"]) as q:
        assert q.policy().creedal_state("tradition.reformed") == "confirmed" and q.creedal_bodies() == {"tradition.reformed"}


def test_confirmed_body_receiving_the_baseline_creed_is_supported_pending_is_pending_other_is_tradition_only():
    g = _q_graph()
    e_pending = _find(g, "tradition.reformed", "receives", CREED)
    e_pending_ref = e_pending["id"]
    row = _status_of_edge(g, e_pending)
    assert row["row_status"] == "pending_owner_confirmation" and row["claimant_creedal_state"] == "pending_owner_confirmation" and row["claimant_is_creedal"] is False
    with installed(g, confirmed=["tradition.reformed"]) as q:
        r = q._row(next(x for x in q.graph()["edges"] if x["id"] == e_pending_ref))
        assert r["row_status"] == "supported" and r["claimant_creedal_state"] == "confirmed" and r["claimant_is_creedal"] is True
        assert q._ok([r])["status"] == "supported"
        # a confirmed body's claim about anything beyond what the baseline fixes is still only its own claim
        h = copy.deepcopy(g)
        extra = _qadd(h, "tradition.reformed", "advocates", DP_LDS, "work.belgic_confession", claimant="tradition.reformed", attribution_basis="own_writing")
    with installed(h, confirmed=["tradition.reformed"]) as q:
        assert q._row(next(x for x in q.graph()["edges"] if x["id"] == extra["id"]))["row_status"] == "tradition_only"
    lds = _find(g, LDS, "advocates", DP_LDS)
    assert _status_of_edge(g, lds)["row_status"] == "tradition_only"


def test_one_pending_row_makes_the_answer_pending_a_mixed_answer_is_tradition_only():
    g = _q_graph()
    with installed(g) as q:
        pend = q._row(_find(q.graph(), "tradition.reformed", "receives", CREED))
        trad = q._row(_find(q.graph(), LDS, "advocates", DP_LDS))
        assert q._ok([pend])["status"] == "pending_owner_confirmation"
        assert q._ok([pend, trad])["status"] == "tradition_only"


def test_claims_reformed_unbound_claimant_never_counts_toward_supported_or_creedal():
    """The uncovered attack: a row whose claimant is neither the subject nor an author of the cited evidence (and has no attribution_basis) is attribution_unbound."""
    g = _q_graph()
    bult = _find(g, "thinker.bultmann", "advocates", DP_LIB)
    h = copy.deepcopy(g)
    e = _find(h, "thinker.bultmann", "advocates", DP_LIB)
    e.update(claimant="tradition.reformed", tradition_scope="reformed")
    e.pop("attribution_basis", None)
    for confirmed in ((), ("tradition.reformed",)):
        with installed(h, confirmed) as q:
            r = q._row(_find(q.graph(), "thinker.bultmann", "advocates", DP_LIB))
            assert r["attribution_unbound"] is True and r["row_status"] == "tradition_only" and "attribution_unbound" in r["flags"]
            assert r["claimant_is_creedal"] is False and r["claimant_creedal_state"] == "not_creedal"
            res = q.q_liberal_position_recorded()
            assert res["status"] == "tradition_only" and res["creedal_bodies"] == sorted(confirmed)
    # the faithful record (own claimant, own text) is bound
    assert "attribution_unbound" not in _status_of_edge(g, bult)
    # D1: an attribution_basis never binds by itself. own_writing binds only the subject, the evidence or its author; a reported basis does not bind a body
    for basis in ("own_writing", "reported_by_opponent", "later_attribution", "conciliar_record", "reported_by_ally"):
        e.update(attribution_basis=basis)
        assert _status_of_edge(h, _find(h, "thinker.bultmann", "advocates", DP_LIB))["attribution_unbound"] is True, basis
    # but a reported basis does bind a claimant that is not a pending or confirmed body (Flavian reports on Eutyches)
    e.update(attribution_basis="reported_by_opponent", claimant="person.flavian")
    assert "attribution_unbound" not in _status_of_edge(h, _find(h, "thinker.bultmann", "advocates", DP_LIB))
    e.update(attribution_basis="own_writing")
    assert _status_of_edge(h, _find(h, "thinker.bultmann", "advocates", DP_LIB))["attribution_unbound"] is True


def test_a_baseline_node_is_never_a_claimant_beyond_its_own_text():
    g = copy.deepcopy(_q_graph())
    e = _qadd(g, CREED, "advocates", DP_LIB, D_AND_C, claimant=CREED, attribution_basis="own_writing")
    r = _status_of_edge(g, e)
    assert r["row_status"] == "tradition_only" and "baseline_claimant_outside_its_own_text" in r["flags"] and r["claimant_is_creedal"] is False
    bible = _qadd(g, "book.Gen", "interprets", "book.John", D_AND_C, assertion_mode="model_inferred_candidate", claimant="book.Gen")
    r2 = _status_of_edge(g, bible)
    assert r2["row_status"] == "candidate_only" and "baseline_claimant_outside_its_own_text" in r2["flags"]
    # structural facts about the baseline are fine, and with a claimant too
    own = _qadd(g, "book.Gen", "partOf", "book.John", D_AND_C, assertion_mode="structural_deterministic")
    assert _status_of_edge(g, own)["row_status"] == "structural"


def test_candidates_never_count_and_never_create_a_dispute():
    g = copy.deepcopy(_q_graph())
    # LDS advocates the position; a candidate edge rejects it. The candidate must not turn the answer into disputed.
    cand = _qadd(g, "communion.catholic_church", "rejects", DP_LDS, D_AND_C, assertion_mode="model_inferred_candidate", claimant="communion.catholic_church", valid_during="period.325")
    with installed(g) as q:
        r = q.q_lds_position_recorded()
        assert r["status"] == "tradition_only" and r["policy"]["conflicts"] == []
        assert next(x for x in r["rows"] if x["edge"] == cand["id"])["row_status"] == "candidate_only"
        only = q._ok([x for x in r["rows"] if x["edge"] == cand["id"]])
        assert only["status"] == "candidate_only"


def test_bare_normative_position_and_unclaimed_claim_rows_are_errors_not_skipped():
    g = copy.deepcopy(_q_graph())
    bare = _qadd(g, "work.bultmann_neues_testament_und_mythologie_1941", "citesPassage", "book.John", D_AND_C, claim_role="normative_position")
    unclaimed = _qadd(g, LDS, "advocates", "dp.new", D_AND_C)
    with installed(g) as q:
        with pytest.raises(ValueError):
            q._row(bare)
        with pytest.raises(ValueError):
            q._row(unclaimed)
        with pytest.raises(ValueError):
            q.position_view("dp.new")


def test_a_candidate_normative_position_is_candidate_only_and_flagged():
    g = copy.deepcopy(_q_graph())
    e = _qadd(g, "work.bultmann_neues_testament_und_mythologie_1941", "citesPassage", "book.John", D_AND_C, assertion_mode="model_inferred_candidate",
              claim_role="normative_position", claimant="work.bultmann_neues_testament_und_mythologie_1941")
    r = _status_of_edge(g, e)
    assert r["row_status"] == "candidate_only" and "candidate_normative_position" in r["flags"]


def _quote_edge(g, claimant, evidence, quote, digest=None, basis="own_writing", s=None):
    subj = s or claimant
    return _qadd(g, subj, "advocates", "dp.son_had_beginning", evidence, claimant=claimant, attribution_basis=basis, evidence_checked=True,
                 locator="p. 1", assertion_sha256=policy_mod.assertion_digest(subj, "advocates", "dp.son_had_beginning", claimant, "p. 1"),
                 checked_quotes=[{"evidence": evidence, "member": "m", "locator": "p. 1", "quote": quote,
                                  "quote_sha256": digest or policy_mod.quote_digest(quote)}])


def test_attributed_is_a_verified_quotation_of_the_claimants_own_words_never_endorsement():
    g = copy.deepcopy(_q_graph())
    held = next(k for k, n in g["nodes"].items() if n.get("source_access") == "held_copy")
    author = "person.arius"
    g["edges"].append(dict(id="qauth", s=author, p="authorOf", o=held, assertion_mode="asserted_by_source", confidence="medium", evidence_ref=[held]))
    good = _quote_edge(g, author, held, "ἦν ποτε ὅτε οὐκ ἦν")
    bad_sha = _quote_edge(g, author, held, "ἦν ποτε ὅτε οὐκ ἦν", digest="0" * 64)
    not_author = _quote_edge(g, "person.athanasius", held, "ἦν ποτε ὅτε οὐκ ἦν", s="person.athanasius")
    unchecked = _qadd(g, author, "advocates", "dp.son_had_beginning", held, claimant=author, attribution_basis="own_writing")
    r = {k: _status_of_edge(g, e) for k, e in dict(good=good, bad=bad_sha, notauthor=not_author, unchecked=unchecked).items()}
    assert r["good"]["row_status"] == "attributed" and r["good"]["endorsement"] is False and r["good"]["claimant_is_creedal"] is False
    assert r["bad"]["row_status"] == "tradition_only"                       # a quote whose digest does not match is not verified
    assert r["unchecked"]["row_status"] == "tradition_only"                 # evidence_checked is what makes a quotation verified
    assert r["notauthor"]["row_status"] == "tradition_only"                 # Athanasius quoting Arius' words is not Athanasius' own words
    with installed(g) as q:
        res = q._ok([q._row(good)])
        assert res["status"] == "attributed"
        # an attributed row beside a plain tradition row is only tradition_only: attribution never lifts the answer
        assert q._ok([q._row(good), q._row(unchecked)])["status"] == "tradition_only"
    # a confirmed claimant's attributed row about a non-baseline position is still attributed, never supported
    with installed(g, confirmed=[author]) as q:
        assert q._row(good)["row_status"] == "attributed"


def test_disagreement_comes_from_incompatible_rows_not_from_claimant_count():
    g = copy.deepcopy(_q_graph())
    # two more bodies receiving a council the others already receive: more claimants, no new incompatibility
    ref = "work.seven_ecumenical_councils_npnf"
    agree = [_qadd(g, c, "receives", "council.nicaea_325", ref, claimant=c, valid_during="period.325",
                   reception_status="received", council_standing="ecumenical", tradition_scope="eastern_orthodox") for c in ("communion.church_of_constantinople", "communion.church_of_rome")]
    with installed(g) as q:
        rows = [q._row(e) for e in q.EDGES("receives") if e["o"] == "council.nicaea_325" and e["id"] != "x"]
        res = q._keep_apart(rows)
        assert len(res["policy"]["claimants"]) >= 4 and res["policy"]["conflicts"] == [] and res["status"] == "tradition_only"
        # a rejection of the same council in the same years is incompatible
        rej = _qadd(q.graph(), "communion.church_of_the_east", "rejects", "council.nicaea_325", ref, claimant="communion.church_of_the_east", valid_during=agree[0]["valid_during"],
                    reception_status=None, council_standing="not_binding", tradition_scope="church_of_the_east")
        q.use_graph(q.graph())
        rows2 = [q._row(e) for e in q.EDGES("receives") + q.EDGES("rejects") if e["o"] == "council.nicaea_325"]
        assert q._keep_apart(rows2)["status"] == "disputed"
        # ... but not when the periods do not overlap
        rej["valid_during"] = "period.1054"
        q.use_graph(q.graph())
        old = [q._row(e) for e in q.EDGES("receives") + q.EDGES("rejects") if e["o"] == "council.nicaea_325" and e["id"] in (rej["id"], agree[0]["id"])]
        assert agree[0]["valid_during"] != "period.1054" and q._keep_apart(old)["policy"]["conflicts"] == []
    g2 = copy.deepcopy(_q_graph())
    a = _qadd(g2, LDS, "advocates", DP_LDS, D_AND_C, claimant=LDS, valid_during="period.325")
    b = _qadd(g2, "communion.catholic_church", "rejects", DP_LDS, "work.conciliorum_oecumenicorum_decreta", claimant="communion.catholic_church", valid_during="period.1054")
    with installed(g2) as q:
        r = q.position_view(DP_LDS)
        assert r["status"] == "tradition_only" and r["policy"]["conflicts"] == []       # different centuries: not comparable
        b["valid_during"] = "period.325"
    with installed(g2) as q:
        assert q.position_view(DP_LDS)["status"] == "disputed"
    # scope: a scholarly (academic) claim and a confessional one are not rivals
    b["tradition_scope"], a["tradition_scope"] = "roman_catholic", "academic_biblical_studies"
    with installed(g2) as q:
        assert q.position_view(DP_LDS)["status"] == "tradition_only"


def test_canon_matrix_is_keyed_per_edge_and_reports_a_conflict_instead_of_last_write():
    g = _q_graph()
    book = "book.John"
    base = _find(g, ATHANASIUS_39, "listsBook", book)
    assert base["canon_status_in_list"] == "accepted"
    results = []
    for reverse in (False, True):
        h = copy.deepcopy(g)
        _qadd(h, ATHANASIUS_39, "listsBook", book, D_AND_C, canon_status_in_list="rejected")
        if reverse:
            h["edges"].reverse()
        with installed(h, canonical=False) as q:
            r = q.q_canon_matrix()
        results.append(r)
        assert r["matrix"][f"{book}|{ATHANASIUS_39}"] == "conflict" and r["status"] == "disputed"
        conflict = r["matrix_conflicts"][f"{book}|{ATHANASIUS_39}"]
        assert {c["status"] for c in conflict} == {"accepted", "rejected"}
        assert not any("claimant" in x for x in r["rows"])                      # the list is the source; no claimant is synthesised
    assert policy_mod.stable(results[0]) == policy_mod.stable(results[1])
    with installed(g) as q:
        plain = q.q_canon_matrix()
    assert plain["matrix"][f"{book}|{ATHANASIUS_39}"] == "accepted" and plain["matrix_conflicts"] == {}


def test_canon_lists_that_disagree_across_traditions_are_disputed():
    with installed(_q_graph()) as q:
        r = q.q_canon_matrix()
    assert r["status"] == "disputed" and r["policy"]["conflicts"]


def test_status_and_claimant_come_from_the_same_edge():
    with installed(_q_graph()) as q:
        r = q.q_canon_matrix()
        by_edge = {e["id"]: e for e in q.graph()["edges"]}
        for row in r["rows"]:
            e = by_edge[row["edge"]]
            assert row["status"] == e["canon_status_in_list"] and (row.get("claimant") == e.get("claimant"))


def test_communion_after_1054_tests_the_requested_year_by_interval_overlap():
    g = _q_graph()
    with installed(g) as q:
        denied = q.q_communion_restored_after_1054(1964)
        assert denied["status"] == "explicit_denial" and denied["answer"] == "no" and denied["sentences_in_force"]
        none = q.q_communion_restored_after_1054(1965)
        assert none["status"] == "no_evidence" and none["answer"] == "not_established" and none["revocation_edges"]
        assert q.q_communion_restored_after_1054()["status"] == "no_evidence"        # the default year is the one the question names
        assert q.q_communion_restored_after_1054(1100)["answer"] != "yes"
    # the attack: a communion edge valid in 1843 must not answer for 1965, and 1843 itself says yes (as a recorded claim, never supported)
    h = copy.deepcopy(g)
    _qadd(h, "communion.church_of_rome", "inCommunionWith", "communion.church_of_constantinople", D_AND_C, claimant=D_AND_C, valid_during="period.1843")
    with installed(h) as q:
        assert q.q_communion_restored_after_1054(1965)["answer"] == "not_established"
        y = q.q_communion_restored_after_1054(1843)
        assert y["answer"] == "claimed" and y["status"] == "tradition_only"   # D6: "yes" only when the policy status is supported
        # an edge that does not cover the year does not answer for it (the old test looked only at the edge's end year); 1900 falls in the sentences' years
        assert q.q_communion_restored_after_1054(1900)["status"] == "explicit_denial"


def test_earliest_greek_witness_to_the_long_comma_is_an_interval():
    with installed(_q_graph()) as q:
        e = q.q_comma_witnesses()["earliest_greek_witness_to_long_reading"]
    assert e["interval"] == [e["not_before"], e["not_after"]] and e["not_after"] >= e["not_before"] and e["witness"].startswith("ms.")


def test_how_many_books_gives_each_count_with_its_scope_and_no_total():
    with installed(_q_graph()) as q:
        r = q.q_how_many_books()
    rows = {x["list"]: x for x in r["rows"]}
    assert r["default"] is None and r["canon_totals"] == [66]
    assert rows[ATHANASIUS_39]["stated_total"] == 22 and rows[ATHANASIUS_39]["is_canon_total"] is False and rows[ATHANASIUS_39]["count_scope"].endswith("not_a_canon_total")
    assert rows[WESTMINSTER]["count_scope"] == "computed_from_enumeration_not_a_stated_total" and all("claimant" not in x for x in r["rows"])
    # a second, different canon total (a list that states 73) makes the answer disputed
    g = _q_graph()
    g["nodes"]["canon.trent_session_4"]["stated_book_count"] = 73
    with installed(g) as q:
        assert q.q_how_many_books()["status"] == "disputed"


def test_council_counts_never_synthesise_a_claimant():
    g = _q_graph()
    with installed(g) as q:
        r = q.q_ecumenical_council_counts()
        by_edge = {e["id"]: e for e in q.graph()["edges"]}
    assert all(row.get("claimant") == by_edge[row["edge"]].get("claimant") for row in r["rows"])
    assert not any(str(row.get("claimant", "")).startswith("tradition.") and by_edge[row["edge"]].get("claimant") != row["claimant"] for row in r["rows"])
    assert r["counts"]["communion.catholic_church"]["count"] == 21 and "claimant" not in r["counts"]["communion.catholic_church"]


def test_position_views_record_lds_and_bultmann_with_their_own_claimant():
    with installed(_q_graph()) as q:
        lds, lib = q.q_lds_position_recorded(), q.q_liberal_position_recorded()
    for r, claimant in ((lds, LDS), (lib, "work.bultmann_neues_testament_und_mythologie_1941")):
        assert r["status"] == "tradition_only" and {x["claimant"] for x in r["rows"]} == {claimant}
        assert all(x["claimant_is_creedal"] is False and x["row_status"] == "tradition_only" for x in r["rows"])
        assert r["creedal_bodies"] == []


def test_standing_by_tradition_counts_pending_standing_and_never_calls_it_creedal():
    with installed(_q_graph()) as q:
        r = q.q_standing_by_tradition()
    assert r["pending_standing_rows"] == sum(1 for x in r["rows"] if x["standing"]) == 1 and len(r["rows"]) >= 2 and all(x["claimant_is_creedal"] is False for x in r["rows"])   # round 2: one standing row; the other row is a stance without standing


QUERY_PERMUTATIONS = [("reversed", None), ("seed 1", 1), ("seed 2", 2), ("seed 3", 3)]


def _permuted(g, how):
    h = copy.deepcopy(g)
    if how is None:
        h["edges"].reverse()
    else:
        random.Random(how).shuffle(h["edges"])
        items = list(h["nodes"].items())
        random.Random(how + 100).shuffle(items)
        h["nodes"] = dict(items)
    return h


@pytest.fixture(scope="module")
def query_reference():
    g = _q_graph()
    with installed(g) as q:
        return {k: policy_mod.stable(v) for k, v in q.run_all().items()}


@pytest.mark.parametrize("label,how", QUERY_PERMUTATIONS)
def test_every_query_returns_identical_results_on_reordered_edges(query_reference, label, how):
    """Exact equality (sorted rows included) when the loader canonicalises; the same answers, order aside, when it does not."""
    g = _permuted(_q_graph(), how)
    with installed(g) as q:
        got = {k: policy_mod.stable(v) for k, v in q.run_all().items()}
    assert got.keys() == query_reference.keys()
    for name in got:
        assert got[name] == query_reference[name], (label, name)
    with installed(g, canonical=False) as q:
        raw = {k: policy_mod.stable(v) for k, v in q.run_all().items()}
    for name in raw:
        assert raw[name] == query_reference[name], (label, "uncanonicalised", name)


def test_rows_are_sorted_so_the_loader_order_cannot_show():
    g = _q_graph()
    with installed(g) as q:
        a = q.q_nicaea_convener_and_attendees()["rows"]
    with installed(_permuted(g, 5), canonical=False) as q:
        b = q.q_nicaea_convener_and_attendees()["rows"]
    assert a == b


def test_keep_apart_results_list_claimants_and_keep_a_none_default():
    with installed(_q_graph()) as q:
        for name in queries.KEEP_APART:
            r = getattr(q, name)()
            assert r.get("default") is None and r.get("keep_apart") is True, name


# ---------------------------------------------------------------- T990 lead follow-up: check 40 and verdict prefixes

def test_check40_normative_position_claimant_must_be_bound(graph, run):
    g = copy.deepcopy(graph)
    e = next(x for x in g["edges"] if x.get("claim_role") == "normative_position" and x.get("claimant") == x["s"])
    e.pop("attribution_basis", None)
    e["claimant"] = "tradition.lutheran" if e["claimant"] != "tradition.lutheran" else REF_TRAD
    assert "40 normative_position_claimant_unbound" in run(g)["errors"]


def test_check40_bound_claimant_passes(graph, run):
    g = copy.deepcopy(graph)
    assert "40 normative_position_claimant_unbound" not in run(g)["errors"]


def test_verdict_prefix_only_at_start(graph, run):
    g = copy.deepcopy(graph)
    nid = next(k for k, n in g["nodes"].items() if n.get("class") == "DoctrinalPosition")
    g["nodes"][nid]["note"] = "Recorded as held by the Eastern Orthodox: see the cited text."
    assert "23 forbidden_phrase" not in run(g)["errors"]
    g["nodes"][nid]["note"] = "Orthodox: accepted"
    assert "23 forbidden_phrase" in run(g)["errors"]


# =====================================================================================================================================================
# ROUND 2 (Fable's check of round 1, 1b56a26e): D1 to D7, over-broad rules, data 1 to 8. Each case is built on a FRESH id and, where a committed
# fixture is involved, on the NAMED fixture too.
# =====================================================================================================================================================
def _named_lds_advocates(g):
    return edge_of(g, s=LDS, p="advocates", o=DP_LDS)


# ------------------------------------------------------------------ D1: attribution_basis never binds by itself
@pytest.mark.parametrize("basis", ["own_writing", "reported_by_ally", "reported_by_opponent", "later_attribution", "conciliar_record"])
def test_d1_a_pending_body_cannot_claim_another_partys_position_by_naming_a_basis(graph, run, base_errors, basis):
    fresh = lambda g: add(g, LDS, "advocates", fresh_position(g), D_AND_C, claimant=REF_TRAD, attribution_basis=basis, valid_during="period.1843",
                          **{"claim_role": "normative_position"})
    named = lambda g: _named_lds_advocates(g).update(claimant=REF_TRAD, attribution_basis=basis)
    assert_caught(run, graph, base_errors, fresh, "40 normative_position_claimant_unbound")
    assert_caught(run, graph, base_errors, named, "40 body_claimant_unbound")


def test_d1_the_body_check_covers_every_edge_not_only_normative_position(graph, run, base_errors):
    f = lambda g: add(g, LDS, "advocates", fresh_position(g), D_AND_C, claimant=REF_TRAD, attribution_basis="own_writing", valid_during="period.1843")
    assert_caught(run, graph, base_errors, f, "40 body_claimant_unbound")


def test_d1_own_writing_binds_the_subject_the_evidence_or_its_author_only(graph, run, base_errors):
    ok_subject = lambda g: add(g, LDS, "advocates", fresh_position(g), D_AND_C, claimant=LDS, attribution_basis="own_writing", valid_during="period.1843")
    ok_evidence = lambda g: add(g, REF_TRAD, "advocates", fresh_position(g), "work.belgic_confession", claimant="work.belgic_confession",
                                attribution_basis="own_writing", valid_during="period.1561")
    for f in (ok_subject, ok_evidence):
        new = new_errors(run, graph, base_errors, f)
        assert not any(k.startswith("40 ") for k in new), new
    # a reported basis binds a claimant that is not a body (Flavian reporting on Eutyches is the committed case) and the committed graph carries it
    assert "40 body_claimant_unbound" not in base_errors and "40 normative_position_claimant_unbound" not in base_errors
    ok_reported = lambda g: add(g, "person.eutyches", "advocates", fresh_position(g), "work.severus_select_letters", claimant="person.flavian",
                                attribution_basis="reported_by_opponent", valid_during="period.448_451")
    assert not any(k.startswith("40 ") for k in new_errors(run, graph, base_errors, ok_reported))


def test_d1_every_unbound_row_is_a_non_body_scholarly_or_conciliar_claim_and_none_reaches_supported(graph):
    with installed(_q_graph()) as q:
        pol, unbound = q.policy(), []
        for e in q.graph()["edges"]:
            st, fl = pol.classify_edge(e)
            if "attribution_unbound" in fl:
                unbound.append(e)
                assert st == "tradition_only" and e["claimant"] not in pol.states, e["id"]   # never a pending or confirmed body, never above tradition_only
        # 66 rows: 49 are a Tradition speaking for its own communion (receives, rejects, continues; the tie is the belongsToTradition membership, which
        # D2 no longer lets bind) and 17 are scholarly or traditional characterisations of a schism, a thesis or a text by a non-body claimant.
        tradition_voiced = [e for e in unbound if q.N(e["claimant"])["class"] == "Tradition" and q.N(e["s"])["class"] == "Communion"]
        assert len(unbound) == 66 and len(tradition_voiced) == 49 and len(unbound) - len(tradition_voiced) == 17, (len(unbound), len(tradition_voiced))
        assert {e["p"] for e in tradition_voiced} == {"receives", "rejects", "continues"}


def test_d1_declared_qualifier_attribution_basis_only_where_the_predicate_declares_it(graph, run, base_errors):
    fresh = lambda g: add(g, LDS, "rejects", "dp.two_natures_one_person", "creed.chalcedonian_definition", claimant=LDS, attribution_basis="own_writing", valid_during="period.1843")
    rec = edge_of(graph, s=REF_TRAD, p="receives", o=CREED)
    named = lambda g: next(e for e in g["edges"] if e["id"] == rec["id"]).update(attribution_basis="own_writing")
    assert_caught(run, graph, base_errors, fresh, "4 qualifier_not_declared_on_predicate")
    assert_caught(run, graph, base_errors, named, "4 qualifier_not_declared_on_predicate")


# ------------------------------------------------------------------ D2: about_baseline needs claimant == subject; tied ignores candidates and membership
def test_d2_about_baseline_requires_the_claimant_to_be_the_subject():
    g = _q_graph()
    mine = _find(g, "tradition.reformed", "receives", CREED)
    other = dict(mine, id="x1", claimant="tradition.lutheran")           # Lutherans speaking about the Reformed reception
    with installed(g) as q:
        pol = q.policy()
        assert pol.about_baseline(mine) is True
        assert pol.about_baseline(other) is False
    h = copy.deepcopy(g)
    h["edges"].append(other)
    assert _status_of_edge(h, other)["row_status"] == "tradition_only"
    with installed(h, confirmed=["tradition.lutheran", "tradition.reformed"]) as q:
        assert q._row(next(x for x in q.graph()["edges"] if x["id"] == "x1"))["row_status"] == "tradition_only"
        assert q._row(next(x for x in q.graph()["edges"] if x["id"] == mine["id"]))["row_status"] == "supported"


def test_d2_membership_and_candidate_edges_never_tie_a_claimant_to_a_row():
    g = copy.deepcopy(_q_graph())
    pos = "dp.d2_probe"
    g["nodes"][pos] = dict(g["nodes"][DP_LIB], preferred_label="A d2 probe position")
    g["nodes"]["dp.d2_other"] = dict(g["nodes"][DP_LIB], preferred_label="Another d2 probe position")
    row = _qadd(g, pos, "tensionsWith", "dp.d2_other", D_AND_C, claimant=REF_TRAD)
    assert _status_of_edge(g, row)["attribution_unbound"] is True
    _qadd(g, pos, "belongsToTradition", REF_TRAD, D_AND_C, claimant=REF_TRAD, valid_during="period.1843")      # membership no longer ties (and is out of domain anyway)
    _qadd(g, LDS, "memberOf", REF_TRAD, D_AND_C, claimant=REF_TRAD)
    cand = _qadd(g, REF_TRAD, "advocates", pos, D_AND_C, claimant=REF_TRAD, assertion_mode="model_inferred_candidate", attribution_basis="own_writing", valid_during="period.1843")
    assert _status_of_edge(g, row).get("attribution_unbound") is True        # a candidate advocates edge ties nothing
    cand["assertion_mode"] = "asserted_by_source"
    assert "attribution_unbound" not in _status_of_edge(g, row)               # the same edge, asserted, does


# ------------------------------------------------------------------ D3: no unclaimed claim row; the fact list is closed; nothing hard-coded supported
def test_d3_unclaimed_rows_outside_the_closed_fact_list_raise_and_the_validator_names_them(graph, run, base_errors, vocab):
    facts = set(vocab["baseline"]["unclaimed_fact_predicates"])
    assert "inCommunionWith" not in facts and "contrastsWith" not in facts and "usesHermeneutic" not in facts
    g = copy.deepcopy(_q_graph())
    for p, s_, o_ in (("contrastsWith", "interp.ps22_christ_speaks", "interp.ps22_esther"), ("usesHermeneutic", "interp.ps22_esther", "hermeneutic.historical")):
        e = _qadd(g, s_, p, o_, D_AND_C)
        with installed(g) as q:
            with pytest.raises(ValueError):
                q._row(next(x for x in q.graph()["edges"] if x["id"] == e["id"]))
    f = lambda gg: add(gg, "interp.ps22_christ_speaks", "contrastsWith", "interp.ps22_esther", D_AND_C)
    assert_caught(run, graph, base_errors, f, "41 unclaimed_edge_outside_the_fact_predicates")


def test_d3_in_communion_with_and_membership_of_a_body_need_a_claimant(graph, run, base_errors, vocab):
    assert "claimant" in vocab["preds"]["inCommunionWith"]["required_qualifiers"]
    fresh_comm = lambda g: add(g, "communion.church_of_rome", "inCommunionWith", "communion.church_of_constantinople", "work.runciman_eastern_schism_1955", valid_during="period.1843")
    named_comm = lambda g: next(e for e in g["edges"] if e["p"] == "inCommunionWith" and e.get("claimant")).pop("claimant")
    assert_caught(run, graph, base_errors, fresh_comm, "4 missing_required_qualifier", "41 unclaimed_edge_outside_the_fact_predicates")
    assert_caught(run, graph, base_errors, named_comm, "4 missing_required_qualifier")
    fresh_mem = lambda g: add(g, "communion.coptic_orthodox", "memberOf", "communion.oriental_orthodox", "dec.agreed_statement_anba_bishoy_1989")
    named_mem = lambda g: next(e for e in g["edges"] if e["p"] == "memberOf" and e["s"] == "communion.coptic_orthodox").pop("claimant")
    assert_caught(run, graph, base_errors, fresh_mem, "41 membership_of_a_body_without_claimant")
    assert_caught(run, graph, base_errors, named_mem, "41 membership_of_a_body_without_claimant")
    with installed(_q_graph()) as q:   # the policy raises for the same rows
        g = copy.deepcopy(q.graph())
    e = _qadd(g, "communion.coptic_orthodox", "memberOf", "communion.oriental_orthodox", "dec.agreed_statement_anba_bishoy_1989")
    with installed(g) as q:
        with pytest.raises(ValueError):
            q._row(next(x for x in q.graph()["edges"] if x["id"] == e["id"]))


def test_d3_the_origen_chain_takes_its_status_from_the_policy_not_a_hard_coded_word():
    with installed(_q_graph()) as q:
        r = q.q_origen_condemnation_rests_on()
        assert r["status"] == "tradition_only" and r["policy"]["counts"].get("tradition_only")
        assert all("row_status" not in x and "edge" not in x for x in r["rows"])
    h = _q_graph()
    h["edges"] = [e for e in h["edges"] if not (e["p"] == "condemns" and e["o"] == "person.origen")]
    with installed(h) as q:
        assert q.q_origen_condemnation_rests_on()["status"] == "no_supported_answer"


def test_d3_a_closed_fact_row_may_stay_unclaimed_and_is_still_structural_or_fact():
    g = _q_graph()
    with installed(g) as q:
        e = next(x for x in q.graph()["edges"] if x["p"] == "keptAt" and not x.get("claimant"))
        assert q._row(e)["row_status"] == "fact"


# ------------------------------------------------------------------ D4: Communion or Party joins a tradition only when owner-listed or reviewed
def _membership_case(g, review=None, listed=False):
    g["nodes"]["communion.d4_probe"] = {"class": "Communion", "preferred_label": "A d4 probe communion", "citation": "probe", "source_access": "recalled_unverified"}
    kw = {}
    if review:
        kw = {"review_status": review, "needs_review": review != "reviewed"}
    add(g, "communion.d4_probe", "belongsToTradition", REF_TRAD, "work.belgic_confession", claimant=REF_TRAD, valid_during="period.1561_2026", **kw)
    add(g, "communion.d4_probe", "advocates", fresh_position(g), "work.belgic_confession", claimant="communion.d4_probe", valid_during="period.1561_2026",
        tradition_scope="reformed")


def test_d4_an_unreviewed_membership_does_not_unlock_a_scope_for_a_communion_or_party(graph, run, base_errors):
    assert_caught(run, graph, base_errors, lambda g: _membership_case(g), "27 scope_borrowed")
    assert_caught(run, graph, base_errors, lambda g: _membership_case(g, review="review_pending"), "27 scope_borrowed")
    ok = new_errors(run, graph, base_errors, lambda g: _membership_case(g, review="reviewed"))
    assert "27 scope_borrowed" not in ok, ok


def test_d4_the_named_party_edges_carry_no_scope_borrowed_from_an_unlisted_membership(graph):
    for pid, p, o in (("party.nicene", "advocates", "dp.homoousios"), ("party.homoians", "advocates", "dp.homoios"), ("party.chalcedonians", "advocates", "dp.two_natures_one_person")):
        assert "tradition_scope" not in edge_of(graph, s=pid, p=p, o=o), pid


def test_d4_an_owner_listed_communion_keeps_its_membership_scope(graph, run, base_errors):
    """The five committed bodies are owner-listed (pending), so their own membership edges still unlock their own scope."""
    assert not any(k.startswith("27 ") for k in base_errors)
    assert any(e["s"] == "communion.catholic_church" and e.get("tradition_scope") == "roman_catholic" for e in graph["edges"])


# ------------------------------------------------------------------ D5: evidence bound to the assertion
def _checked_edge(g):
    return next(e for e in g["edges"] if e.get("evidence_checked") is True and e["p"] == "affects" and e["evidence_ref"] == ["ed.tischendorf_8", "ed.tr_boyd"])


def test_d5_a_checked_edge_may_cite_only_held_copies(graph, run, base_errors):
    pad = next(k for k, n in graph["nodes"].items() if n.get("source_access") == "recalled_unverified" and n["class"] == "Work")
    f = lambda g: _checked_edge(g)["evidence_ref"].append(pad)
    assert_caught(run, graph, base_errors, f, "14 checked_edge_cites_evidence_that_is_not_a_held_copy")


def test_d5_quotations_are_bound_to_the_assertion_by_assertion_sha256(graph, run, base_errors):
    e0 = _checked_edge(graph)
    assert e0["assertion_sha256"] == binding.assertion_digest(e0["s"], e0["p"], e0["o"], e0.get("claimant"), e0.get("locator"))
    assert policy_mod.assertion_digest(e0["s"], e0["p"], e0["o"], e0.get("claimant"), e0.get("locator")) == e0["assertion_sha256"]
    # named: the same checked quotations moved to another assertion (another object) keep a digest that no longer matches
    named = lambda g: next(e for e in g["edges"] if e["id"] == e0["id"]).update(o="verse.eng.1John.5.8")
    assert_caught(run, graph, base_errors, named, "14 assertion_sha256_does_not_match_the_edge")
    # fresh: a new edge that copies the quotations and the digest of another edge
    def fresh(g):
        src = _checked_edge(g)
        add(g, src["s"], "affects", "verse.eng.1John.5.8", src["evidence_ref"], evidence_checked=True, locator=src["locator"], checked_quotes=copy.deepcopy(src["checked_quotes"]),
            assertion_sha256=src["assertion_sha256"], assertion_mode="asserted_by_source")
    assert_caught(run, graph, base_errors, fresh, "14 assertion_sha256_does_not_match_the_edge")
    # a locator change breaks the digest too, and a missing digest is an error
    assert_caught(run, graph, base_errors, lambda g: _checked_edge(g).update(locator="1 John 5:9"), "14 assertion_sha256_does_not_match_the_edge")
    assert_caught(run, graph, base_errors, lambda g: _checked_edge(g).pop("assertion_sha256"), "14 assertion_sha256_does_not_match_the_edge")


def test_d5_a_usfm_quotation_is_checked_inside_its_chapter_and_verse(graph, run, base_errors):
    e0 = _checked_edge(graph)
    assert all(q["ref"].split()[1] in ("5:7", "5:8") for q in e0["checked_quotes"] if q.get("markup") == "usfm")
    wrong_verse = lambda g: _checked_edge(g)["checked_quotes"][0].update(ref="1JN 5:8" if _checked_edge(g)["checked_quotes"][0]["ref"] == "1JN 5:7" else "1JN 5:7")
    no_ref = lambda g: _checked_edge(g)["checked_quotes"][0].pop("ref")
    wrong_book = lambda g: _checked_edge(g)["checked_quotes"][0].update(ref="2JN 1:7")
    elsewhere = lambda g: _checked_edge(g)["checked_quotes"][0].update(ref="1JN 1:1")
    assert_caught(run, graph, base_errors, wrong_verse, "14 checked_quote_not_in_archive")
    assert_caught(run, graph, base_errors, elsewhere, "14 checked_quote_not_in_archive")
    assert_caught(run, graph, base_errors, no_ref, "14 checked_quote_malformed")
    assert_caught(run, graph, base_errors, wrong_book, "14 checked_quote_malformed")


def test_d5_attributed_needs_the_claimant_to_author_every_quoted_evidence_node():
    g = copy.deepcopy(_q_graph())
    held = [k for k, n in g["nodes"].items() if n.get("source_access") == "held_copy"][:2]
    author = "person.arius"
    for h_ in held[:1]:
        g["edges"].append(dict(id="qauth1", s=author, p="authorOf", o=h_, assertion_mode="asserted_by_source", confidence="medium", evidence_ref=[h_]))
    quote = "ἦν ποτε ὅτε οὐκ ἦν"
    subj, locator = author, "p. 1"
    e = _qadd(g, subj, "advocates", "dp.son_had_beginning", held[0], claimant=author, attribution_basis="own_writing", evidence_checked=True, locator=locator,
              assertion_sha256=policy_mod.assertion_digest(subj, "advocates", "dp.son_had_beginning", author, locator),
              checked_quotes=[{"evidence": x, "member": "m", "locator": locator, "quote": quote, "quote_sha256": policy_mod.quote_digest(quote)} for x in held])
    e["evidence_ref"] = list(held)
    assert _status_of_edge(g, e)["row_status"] == "tradition_only"                    # the claimant authors only one of the two quoted works
    g["edges"].append(dict(id="qauth2", s=author, p="authorOf", o=held[1], assertion_mode="asserted_by_source", confidence="medium", evidence_ref=[held[1]]))
    assert _status_of_edge(g, e)["row_status"] == "attributed"
    # an edge with an unrelated, non-held evidence node riding along is never verified
    g["edges"][-1]["id"] = "qauth3"
    pad = next(k for k, n in g["nodes"].items() if n.get("source_access") == "recalled_unverified" and n["class"] == "Work")
    e["evidence_ref"] = held + [pad]
    assert _status_of_edge(g, e)["row_status"] == "tradition_only"
    # and a digest of another assertion is not verified
    e["evidence_ref"] = held
    e["assertion_sha256"] = "0" * 64
    assert _status_of_edge(g, e)["row_status"] == "tradition_only"


# ------------------------------------------------------------------ D6: the communion query
def test_d6_communion_query_excludes_candidates_and_says_claimed_unless_supported():
    h = copy.deepcopy(_q_graph())
    h["nodes"]["period.d6_probe"] = {"class": "Period", "preferred_label": "d6 probe", "not_before": 1100, "not_after": 1200}
    cand = _qadd(h, "communion.church_of_rome", "inCommunionWith", "communion.church_of_constantinople", D_AND_C, assertion_mode="model_inferred_candidate", valid_during="period.d6_probe")
    with installed(h) as q:
        r = q.q_communion_restored_after_1054(1150)
        assert r["answer"] != "yes" and r["answer"] != "claimed" and not r["edges_after_1054"]
        assert r["status"] in ("no_evidence", "explicit_denial")
    live = _qadd(h, "communion.church_of_rome", "inCommunionWith", "communion.church_of_constantinople", D_AND_C, claimant=D_AND_C, valid_during="period.d6_probe")
    live["id"] = "qlive"
    with installed(h) as q:
        r = q.q_communion_restored_after_1054(1150)
        assert r["answer"] == "claimed" and r["status"] == "tradition_only" and [x["edge"] for x in r["edges_after_1054"]] == ["qlive"]
    with installed(h, confirmed=["communion.church_of_rome"]):
        pass   # a confirmed claimant would still need a row about the baseline for supported; "yes" is only ever the policy's supported
    assert not any(k for k in ("yes",) if k == "claimed")


# ------------------------------------------------------------------ D7: identity from data
def test_d7_versification_comes_from_a_property_not_an_id_segment(graph, run, base_errors, vocab):
    vid = "verse.lxx.Ps.21.17"
    assert graph["nodes"][vid]["versification"] == "lxx"
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][vid].pop("versification"), "36 osis_ref_invalid")      # the id says lxx, the node says eng
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][vid].update(versification="eng"), "36 osis_ref_invalid")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][vid].update(versification="klingon"), "10 property_value_not_allowed", "36 osis_ref_invalid")
    # a fresh lxx verse still needs a book in the 66 and positive integers, but is not bounded by the English index
    def fresh(book, ch, v, nid):
        def f(g):
            g["nodes"][nid] = {"class": "Verse", "preferred_label": f"{book}.{ch}.{v} (lxx)", "osis_ref": f"{book}.{ch}.{v}", "versification": "lxx"}
        return f
    for bad in (("Tob", 1, 1, "verse.lxx.Tob.1.1"), ("Ps", 0, 1, "verse.lxx.Ps.0.1"), ("Ps", 21, 0, "verse.lxx.Ps.21.0")):
        assert_caught(run, graph, base_errors, fresh(*bad), "36 osis_ref_invalid")
    assert "36 osis_ref_invalid" not in new_errors(run, graph, base_errors, fresh("Ps", 21, 999, "verse.lxx.Ps.21.999"))   # unbounded numbering, but well formed
    assert_caught(run, graph, base_errors, lambda g: g["nodes"].update({"verse.eng.Ps.22.999": {"class": "Verse", "preferred_label": "Ps.22.999 (eng)", "osis_ref": "Ps.22.999"}}),
                  "36 osis_ref_invalid")


def test_d7_a_scripture_label_must_start_with_its_book(graph, run, base_errors):
    f = lambda g: g["nodes"].update({"verse.eng.Gen.1.1": {"class": "Verse", "preferred_label": "Doctrine and Covenants 130:22", "osis_ref": "Gen.1.1"}})
    named = lambda g: g["nodes"]["verse.eng.1John.5.7"].update(preferred_label="Doctrine and Covenants 130:22")
    assert_caught(run, graph, base_errors, f, "36 scripture_label_not_its_book")
    assert_caught(run, graph, base_errors, named, "36 scripture_label_not_its_book")
    ok = lambda g: g["nodes"].update({"verse.eng.Gen.1.1": {"class": "Verse", "preferred_label": "Genesis 1:1 (English versification)", "osis_ref": "Gen.1.1"}})
    assert "36 scripture_label_not_its_book" not in new_errors(run, graph, base_errors, ok)


def test_d7_the_creed_date_is_pinned_and_a_note_is_forbidden(graph, run, base_errors):
    for k, v in (("not_before", 325), ("not_after", 451)):
        assert_caught(run, graph, base_errors, lambda g, k=k, v=v: g["nodes"][CREED].update({k: v}), "38 creed_identity_differs")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][CREED].update(note="Orthodox: a verdict smuggled in a note"), "38 creed_node_carries_forbidden_key")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"][CREED].update(note="a neutral note"), "38 creed_node_carries_forbidden_key")


def test_d7_divine_person_labels_are_reserved_to_the_three_baseline_nodes(graph, run, base_errors):
    for lab in ("God the Father", "Father", "Holy Spirit", "holy ghost"):   # round 3: exact reserved labels only; "God the Lion" is no longer reserved
        f = lambda g, lab=lab: g["nodes"].update({"person.d7_probe": {"class": "Person", "preferred_label": lab, "citation": "p", "source_access": "recalled_unverified"}})
        assert_caught(run, graph, base_errors, f, "24 divine_person_label_reserved")
    named = lambda g: g["nodes"]["person.athanasius"].update(preferred_label="God the Son")
    assert_caught(run, graph, base_errors, named, "24 divine_person_label_reserved")
    assert not any(k.startswith("24 divine_person_label") for k in base_errors)


def test_d7_book_labels_are_pinned_to_the_canon_table(graph, run, base_errors, vocab):
    table = vocab["baseline"]["book_labels"]
    assert len(table) == 66 and all(graph["nodes"]["book." + n["osis_ref"]]["preferred_label"] == table[n["osis_ref"]] for n in graph["nodes"].values() if n["class"] == "Book")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"]["book.Gen"].update(preferred_label="Genesis (Mormon edition)"), "8 book_label_not_the_canon_label")
    assert_caught(run, graph, base_errors, lambda g: g["nodes"]["book.Matt"].update(preferred_label="Gospel of Matthew"), "8 book_label_not_the_canon_label")


# ------------------------------------------------------------------ over-broad rules narrowed
def test_label_clash_with_a_book_is_only_against_work_like_nodes(graph, run, base_errors):
    person = lambda g: g["nodes"].update({"person.john_probe": {"class": "Person", "preferred_label": "John", "citation": "p", "source_access": "recalled_unverified"}})
    work = lambda g: g["nodes"].update({"work.john_probe": {"class": "Work", "preferred_label": "John", "citation": "p", "source_access": "recalled_unverified"}})
    assert "8 book_label_shared_with_a_non_book" not in new_errors(run, graph, base_errors, person)
    assert_caught(run, graph, base_errors, work, "8 book_label_shared_with_a_non_book")


def test_backdating_uses_the_earliest_evidence_not_the_latest(graph, run, base_errors):
    """Evidence 381 (the creed) and 451 (Chalcedon): a standing valid from 400 is not before its earliest evidence, so it is not backdated; from 325 it is."""
    def mk(vd):
        def f(g):
            add(g, "tradition.reformed", "receives", DP_LIB, [CREED, "creed.chalcedonian_definition"], claimant="tradition.reformed", valid_during=vd, reception_status="received",
                tradition_scope="reformed", doctrinal_standing="orthodox_core")
        return f
    assert "25 standing_backdated" not in new_errors(run, graph, base_errors, mk("period.381_2026"))
    assert "25 standing_backdated" not in new_errors(run, graph, base_errors, mk("period.399_430"))     # between the earliest (381) and the latest (451) evidence
    assert_caught(run, graph, base_errors, mk("period.325"), "25 standing_backdated")


@pytest.mark.parametrize("text,fires", [
    ("there is no scholarly consensus on the date", False),
    ("Not scholarly consensus but a minority view", False),
    ("the Eastern Orthodox teaching on the point", False),
    ("an Oriental Orthodox teaching", False),
    ("Greek Orthodox teaching", False),
    ("this is orthodox teaching", True),
    ("Orthodox teaching holds this", True),
    ("the scholarly consensus is clear", True),
    ("there is no doubt: scholarly consensus holds", True),
    ("unorthodox teaching", False),
    ("the christian view", True),
    ("orthodox: accepted", True),
    ("Eastern Orthodox: a communion", False)])
def test_forbidden_phrases_match_whole_phrases_with_a_negation_allowance(graph, run, base_errors, text, fires):
    nid = next(k for k, n in graph["nodes"].items() if n["class"] == "DoctrinalPosition")
    g = copy.deepcopy(graph)
    g["nodes"][nid]["note"] = text
    assert ("23 forbidden_phrase" in run(g)["errors"]) is fires, text


# ------------------------------------------------------------------ data 1 to 8
def test_data1_oriental_orthodox_reception_is_not_circular_and_stays_out_of_the_creedal_test(graph, vocab):
    e = edge_of(graph, s="communion.oriental_orthodox", p="receives", o=CREED)
    assert CREED not in e["evidence_ref"] and e["review_status"] == "unreviewed" and e["needs_review"] is True and e["confidence"] == "low"
    ct = vocab["baseline"]["creedal_test"]
    assert "communion.oriental_orthodox" in ct["fixture_pending_bodies"] and ct["owner_confirmed_bodies"] == []     # list untouched
    states = validator.creedal_states(graph["nodes"], graph["edges"], vocab["baseline"], vocab["classes"])
    assert states["communion.oriental_orthodox"] == "pending_evidence_gap" and set(states.values()) == {"pending_owner_confirmation", "pending_evidence_gap"}   # round 3 (M4)
    assert any("Oriental Orthodox creedal text" in x for x in graph["gaps"])


def test_data2_lutheran_and_reformed_notes_say_the_filioque_text(graph):
    for body in ("tradition.lutheran", "tradition.reformed"):
        e = edge_of(graph, s=body, p="receives", o=CREED)
        assert "Filioque" in e["note"] and "creed.latin_with_filioque" in e["note"], body
        assert edge_of(graph, s=body, p="receives", o=LATIN)


def test_data3_joint_commission_statements_give_no_standing(graph):
    for s_, p, o in (("communion.oriental_orthodox", "rejects", "dp.humanity_absorbed_one_nature_after_union"), ("communion.eastern_orthodox", "receives", "dp.one_incarnate_nature")):
        e = edge_of(graph, s=s_, p=p, o=o)
        assert "doctrinal_standing" not in e and e["needs_review"] is True, (s_, p)
    assert any("joint-commission" in x and "doctrinal_standing" in x for x in graph["gaps"])


def test_data4_oriental_orthodox_membership_edges_have_a_claimant_and_are_needs_review(graph):
    for s_ in ("communion.coptic_orthodox", "communion.ethiopian_orthodox"):
        e = edge_of(graph, s=s_, p="memberOf", o="communion.oriental_orthodox")
        assert e["claimant"] == "communion.oriental_orthodox" and e["needs_review"] is True and e["confidence"] == "medium", s_
        assert "venue" not in e["note"] or "not evidence" in e["note"]


def test_data5_the_pre_553_gathering_has_no_council_scope(graph):
    assert "council_scope" not in graph["nodes"]["council.pre_council_gathering_553"]


def test_data6_the_nicaea_thesis_is_renamed(graph):
    assert "thesis.nicaea_more_than_250_bishops" in graph["nodes"] and "thesis.nicaea_250_to_300_bishops" not in graph["nodes"]
    assert any(e["o"] == "thesis.nicaea_more_than_250_bishops" for e in graph["edges"])
    assert "250_to_300" not in (CUSTODY / "queries.py").read_text(encoding="utf-8") + (CUSTODY / "expected.yaml").read_text(encoding="utf-8")


def test_data7_a_gap_records_that_no_family_wide_oriental_orthodox_act_is_held(graph):
    assert any("family-wide Oriental Orthodox act" in x and "dp.one_incarnate_nature" in x for x in graph["gaps"])


def test_data8_the_reconciliation_header_no_longer_says_decision_pending():
    head = (ROOT / "config" / "ontology" / "PRIOR_WORK_RECONCILIATION.yaml").read_text(encoding="utf-8").split("object_type:")[0]
    assert "Decision_pending" not in head and "2026-12-14" in head


# ================================================================== round 3 (M1 to M4 and minors)
def _r3_kjv_quote(graph):
    e = next(x for x in graph["edges"] if x.get("evidence_checked") and x["evidence_ref"] == ["tr.kjv_1769"])
    return copy.deepcopy(e["checked_quotes"][0]), e["locator"]


def _r3_checked_advocates(g, graph, claimant, **kw):
    cq, loc = _r3_kjv_quote(graph)
    e = add(g, claimant, "advocates", fresh_position(g), "tr.kjv_1769", claimant=claimant, attribution_basis="own_writing", valid_during="period.1843",
            evidence_checked=True, locator=loc, checked_quotes=[cq], **kw)
    e["assertion_sha256"] = binding.assertion_digest(e["s"], e["p"], e["o"], e.get("claimant"), e.get("locator"))
    return e


def test_r3_m1_unclaimed_edge_into_the_baseline_creed_is_an_error_fresh_and_named(graph, run, base_errors):
    assert_caught(run, graph, base_errors, lambda g: add(g, LDS, "issues", CREED, D_AND_C), "42 unclaimed_edge_into_baseline_creed")

    def named(g):   # the committed council edge, with its claimant taken away again
        e = edge_of(g, s="council.constantinople_381", p="issues", o=CREED)
        e.pop("claimant")
    assert_caught(run, graph, base_errors, named, "42 unclaimed_edge_into_baseline_creed", "42 issues_below_high_confidence_without_claimant")


def test_r3_m1_the_381_issues_edge_has_the_chalcedon_record_as_claimant(graph):
    e = edge_of(graph, s="council.constantinople_381", p="issues", o=CREED)
    assert e["claimant"] == "work.acts_of_chalcedon" and e["needs_review"] is True and "debated" in e["note"]


def test_r3_m1_issues_below_high_confidence_needs_a_claimant(graph, run, base_errors):
    assert all(e.get("claimant") for e in graph["edges"] if e["p"] == "issues" and e["confidence"] != "high")
    def fresh(g):
        add(g, "council.nicaea_325", "issues", "dec.constantine_exile_of_arius", "work.socrates_church_history", confidence="medium")
    assert_caught(run, graph, base_errors, fresh, "42 issues_below_high_confidence_without_claimant")


def test_r3_m1_fact_only_answers_are_recorded_unverified_not_supported(graph):
    with installed(copy.deepcopy(graph)) as q:
        for name in ("q_nicaea_convener_and_attendees", "q_comma_witnesses", "q_thalia_reached_through_athanasius"):
            r = getattr(q, name)()
            assert r["status"] == "recorded_unverified" and r["recorded_unverified_fact_rows"] >= 1, name
        assert "recorded_unverified" in policy_mod.ANSWER_STATUSES
    g = copy.deepcopy(graph)
    e1 = add(g, "canon.westminster_confession_1", "listsBook", "book.John", "canon.westminster_confession_1", canon_status_in_list="accepted")
    with installed(g) as q:
        r = q._ok([q._row(e1)])
        assert r["status"] == "recorded_unverified" and r["recorded_unverified_fact_rows"] == 1 and r["status"] != "supported"


def test_r3_m2_orthodox_standing_needs_review_status_reviewed_fresh_and_named(graph, run, base_errors):
    def fresh(g):
        pos = fresh_position(g)
        add(g, REF_TRAD, "receives", pos, "work.belgic_confession", claimant=REF_TRAD, tradition_scope="reformed", reception_status="received",
            valid_during="period.1941", doctrinal_standing="orthodox_permitted_diversity", claim_role="normative_position", review_status="review_pending",
            needs_review=True, reviewer_ref="none; test")
    assert_caught(run, graph, base_errors, fresh, "25 orthodox_standing_not_reviewed")

    def named(g):   # the committed Bultmann edge, given to the Reformed tradition
        b = edge_of(g, s=BULT, p="advocates")
        add(g, REF_TRAD, "receives", b["o"], "work.belgic_confession", claimant=REF_TRAD, tradition_scope="reformed", reception_status="received",
            valid_during="period.1941", doctrinal_standing="orthodox_permitted_diversity", claim_role="normative_position", review_status="unreviewed", needs_review=True)
    assert_caught(run, graph, base_errors, named, "25 orthodox_standing_not_reviewed")


def test_r3_m3_a_bible_verse_is_never_the_checked_evidence_of_what_lds_or_bultmann_advocate(graph, run, base_errors):
    for who in (LDS, BULT):
        assert_caught(run, graph, base_errors, lambda g, who=who: _r3_checked_advocates(g, graph, who), "14 checked_claimant_not_the_evidence_or_its_author")

    def named(g):   # the committed LDS edge made a checked edge on the KJV
        e = edge_of(g, s=LDS, p="advocates", o=DP_LDS)
        cq, loc = _r3_kjv_quote(graph)
        e.update(evidence_ref=["tr.kjv_1769"], evidence_checked=True, locator=loc, checked_quotes=[cq])
        e["assertion_sha256"] = binding.assertion_digest(e["s"], e["p"], e["o"], e.get("claimant"), e.get("locator"))
    assert_caught(run, graph, base_errors, named, "14 checked_claimant_not_the_evidence_or_its_author")


def test_r3_m4_an_owner_listed_body_without_a_qualifying_edge_is_a_pending_evidence_gap_with_no_credit(graph, vocab):
    nodes, edges, base = graph["nodes"], graph["edges"], vocab["baseline"]
    states = validator.creedal_states(nodes, edges, base, vocab["classes"])
    assert states["communion.oriental_orthodox"] == "pending_evidence_gap"
    assert states["communion.catholic_church"] == "pending_owner_confirmation"
    assert validator.creedal_state(states, LDS) == "not_creedal"
    assert validator.creedal_bodies(nodes, edges, base, vocab["classes"]) .isdisjoint({"communion.oriental_orthodox"})
    with installed(copy.deepcopy(graph)) as q:
        assert q.creedal_state_map()["communion.oriental_orthodox"] == "pending_evidence_gap" and q.creedal_bodies() == set()
        row = q._row(edge_of(graph, s="communion.oriental_orthodox", p="receives", o=CREED))
        assert row["claimant_is_creedal"] is False and row["row_status"] != "supported"


def test_r3_minor_scripture_units_carry_no_note(graph, run, base_errors):
    assert not [k for k, n in graph["nodes"].items() if n["class"] in ("Book", "Chapter", "Verse", "ScripturePassage") and "note" in n]
    for nid in ("book.Gen", "verse.eng.1John.5.7"):
        assert_caught(run, graph, base_errors, lambda g, nid=nid: g["nodes"][nid].update(note="a verdict"), "38 scripture_unit_carries_forbidden_key")


def test_r3_minor_reserved_labels_are_exact_and_negation_allowance_is_wider(graph, run, base_errors):
    def label(text):
        def m(g):
            g["nodes"]["thesis.r3_label"] = dict(g["nodes"][next(k for k, n in g["nodes"].items() if n["class"] == "Thesis")], preferred_label=text)
        return m
    for bad in ("God the Father", "holy ghost", "Son", "God the Holy Spirit"):
        assert_caught(run, graph, base_errors, label(bad), "24 divine_person_label_reserved")
    for ok in ("God the Word became flesh", "Father Damien", "The Son is homoousios"):
        assert "24 divine_person_label_reserved" not in new_errors(run, graph, base_errors, label(ok)), ok

    def note(text):
        return lambda g: g["nodes"][CREED].__setitem__("preferred_label", g["nodes"][CREED]["preferred_label"]) or g["nodes"][DP_LIB].update(note=text)
    for ok in ("It is not the orthodox teaching of any council", "Critics deny any scholarly consensus here", "There is no scholarly consensus"):
        assert "23 forbidden_phrase" not in new_errors(run, graph, base_errors, note(ok)), ok
    assert_caught(run, graph, base_errors, note("This is the orthodox teaching of all churches"), "23 forbidden_phrase")


def test_r3_minor_about_baseline_scripture_branch_honours_reception_status(graph):
    g = copy.deepcopy(graph)
    e_ok = add(g, REF_TRAD, "receives", "book.John", "work.belgic_confession", claimant=REF_TRAD, reception_status="received")
    e_no = add(g, REF_TRAD, "receives", "book.John", "work.belgic_confession", claimant=REF_TRAD, reception_status="not_addressed")
    with installed(g, confirmed=[REF_TRAD]) as q:
        pol = q.policy()
        assert pol.about_baseline(e_ok) and not pol.about_baseline(e_no)
