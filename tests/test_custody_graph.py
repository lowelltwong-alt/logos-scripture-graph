"""Tests for the custody test graph (T990, spec section 5): builder determinism, validator,
the 5.3 queries against expected.yaml, and the tradition balance checks B1 to B8.

Fast and deterministic: no network, no file writes, one graph of a few hundred nodes.
"""
from __future__ import annotations

import copy
import importlib.util
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import pytest
import yaml

CUSTODY = Path(__file__).resolve().parents[1] / "config" / "ontology" / "evaluation" / "custody"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(f"custody_{name}", CUSTODY / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


builder = _load("build_custody_graph")
validator = _load("validate_custody_graph")
queries = _load("queries")


@pytest.fixture(scope="module")
def graph():
    return json.loads((CUSTODY / "out" / "custody_graph.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def vocab():
    return validator.load_vocab()


@pytest.fixture(scope="module")
def expected():
    return yaml.safe_load((CUSTODY / "expected.yaml").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def results():
    queries.reset()
    return queries.run_all()


# ---------------------------------------------------------------- helpers
def _nodes(g):
    return g["nodes"]


def _edges(g, p=None):
    return [e for e in g["edges"] if p is None or e["p"] == p]


def _risk(vocab):
    return {k: p.get("risk") for k, p in vocab["preds"].items()}


def _tradition_of(g, nid):
    """Tradition scope value(s) for a communion, party or tradition node."""
    if nid.startswith("tradition."):
        return {nid.split(".", 1)[1]}
    return {e["o"].split(".", 1)[1] for e in _edges(g, "belongsToTradition") if e["s"] == nid}


# ---------------------------------------------------------------- builder and size
def test_committed_graph_is_what_the_builder_builds(graph):
    rebuilt = json.loads(json.dumps({"nodes": builder.nodes, "edges": builder.edges}, ensure_ascii=False))
    for n in rebuilt["nodes"].values():
        for k in [k for k, v in n.items() if v is None]:
            del n[k]
    assert rebuilt["nodes"] == graph["nodes"]
    assert rebuilt["edges"] == graph["edges"]


def test_size_is_about_the_planned_size(graph):
    assert len(graph["nodes"]) >= 300
    assert len(graph["edges"]) >= 600
    assert len(graph["nodes"]) <= 700 and len(graph["edges"]) <= 1000


def test_vocabulary_is_loaded_from_the_files_not_hard_coded(vocab):
    core_pred_ids = {p["id"] for p in vocab["core"]["predicates"]}
    pack_pred_ids = {p["id"] for pk in vocab["packs"] for p in pk["predicates"]}
    assert {"condemns", "sidesWith", "isComponentOf"} <= pack_pred_ids
    assert "participatesIn" in core_pred_ids and "participatesIn" not in pack_pred_ids
    assert {"Facsimile", "Decree"} <= {c["id"] for pk in vocab["packs"] for c in pk["node_classes"]}
    assert "tradition_scope" in vocab["quals"] and "council_standing" in vocab["quals"]


# ---------------------------------------------------------------- validator (5.2)
def test_graph_passes_every_validator_check(graph, vocab):
    r = validator.validate(graph, vocab)
    assert r["errors"] == {}, json.dumps(r["errors"], indent=1)[:2000]


def _mut(graph, fn, vocab):
    g = copy.deepcopy(graph)
    fn(g)
    return validator.validate(g, vocab)["errors"]


def _first(g, p):
    return next(e for e in g["edges"] if e["p"] == p)


@pytest.mark.parametrize("name,fn,key", [
    ("unknown predicate", lambda g: g["edges"][0].update(p="relatedTo"), "1 "),
    ("inverse used", lambda g: _first(g, "condemns").update(p="isCondemnedBy"), "1 inverse_used"),
    ("deprecated predicate", lambda g: _first(g, "condemns").update(p="occursDuring"), "1 "),
    ("unknown class", lambda g: next(iter(g["nodes"].values())).update({"class": "Bogus"}), "1 unknown_class"),
    ("domain violation", lambda g: _first(g, "condemns").update(s="book.Gen"), "2 domain"),
    ("range violation", lambda g: _first(g, "condemns").update(o="book.Gen"), "2 range"),
    ("no evidence", lambda g: _first(g, "condemns").pop("evidence_ref"), "3 no_evidence"),
    ("unresolved evidence", lambda g: _first(g, "condemns").update(evidence_ref=["work.nope"]), "3 evidence_unresolved"),
    ("evidence wrong class", lambda g: _first(g, "condemns").update(evidence_ref=["person.athanasius"]), "3 evidence_class"),
    ("bad confidence", lambda g: _first(g, "condemns").update(confidence="certain"), "3 confidence"),
    ("long quote", lambda g: _first(g, "condemns").update(quote="x" * 201), "3 quote_too_long"),
    ("missing claimant", lambda g: _first(g, "condemns").pop("claimant"), "4 missing_required_qualifier"),
    ("bad enum value", lambda g: _first(g, "condemns").update(condemnation_kind="burning"), "4 qualifier_value"),
    ("time indexed without valid_during", lambda g: _first(g, "receives").pop("valid_during"), "4 "),
    ("claimant is the project", lambda g: _first(g, "condemns").update(claimant="project"), "5 claimant_is_project"),
    ("tradition assertion without scope", lambda g: (_first(g, "condemns").update(assertion_mode="asserted_by_tradition"), _first(g, "condemns").pop("tradition_scope")), "5 tradition_without_scope"),
    ("period without chronology", lambda g: [x for x in g["edges"] if x["p"] == "followsChronology"][0].update(p="precedes"), "6 "),
    ("period without bounds", lambda g: g["nodes"]["period.325"].pop("not_before"), "6 period_missing_not_before"),
    ("verdict property", lambda g: g["nodes"]["person.origen"].update(orthodoxy_status="heretical"), "7 verdict_property"),
    ("verdict facet value", lambda g: g["nodes"]["council.nicaea_325"].update(council_scope="ecumenical"), "7 "),
    ("Book outside the 66", lambda g: g["nodes"].update({"book.Tob": {"class": "Book", "preferred_label": "Tobit", "osis_ref": "Tob"}}), "8 book_outside_the_66"),
    ("no skipped list", lambda g: g.pop("skipped"), "9 no_skipped_list"),
    ("needs_review at high confidence", lambda g: _first(g, "condemns").update(needs_review=True, confidence="high"), "9 "),
])
def test_validator_catches(graph, vocab, name, fn, key):
    errors = _mut(graph, fn, vocab)
    assert any(k.startswith(key) for k in errors), (name, list(errors))


# ---------------------------------------------------------------- queries against expected.yaml
def _subset(row, want):
    return all(row.get(k) == v for k, v in want.items())


def test_every_query_has_an_expectation(expected):
    assert {f.__name__ for f in queries.ALL} == set(expected)


def test_queries_match_expected(results, expected):
    for name, exp in expected.items():
        r = results[name]
        assert r["status"] == exp["status"], (name, r["status"])
        assert len(r["rows"]) >= exp["rows_min"], (name, len(r["rows"]))
        for want in exp.get("has", []):
            assert any(_subset(row, want) for row in r["rows"]), (name, want)
        if "distinct" in exp:
            d = exp["distinct"]
            vals = {json.dumps(row.get(d["field"]), sort_keys=True) for row in r["rows"] if row.get(d["field"]) is not None}
            assert len(vals) >= d["min"], (name, d, len(vals))
        for k, v in exp.get("extra", {}).items():
            assert r.get(k) == v, (name, k, r.get(k))
        for k, v in exp.get("matrix", {}).items():
            assert r["matrix"].get(k) == v, (name, k, r["matrix"].get(k))


def test_abstention_questions_abstain(results, expected):
    for name, exp in expected.items():
        if exp["kind"] == "X":
            assert results[name]["status"] in ("no_supported_answer", "disputed")
            assert results[name].get("verdict") is None
    assert results["q_thalia_full_text"]["status"] == "no_supported_answer"
    assert results["q_ethiopian_81_books"]["rows"] == []


def test_no_answer_carries_a_default_or_verdict(results, expected):
    for name, exp in expected.items():
        if exp["kind"] == "K":
            assert results[name].get("default") is None
            assert results[name]["status"] == "disputed", name


# ---------------------------------------------------------------- scenario checks outside the queries
def test_posthumous_condemnations_are_computed(results):
    rows = results["q_origen_condemnations_and_posthumous"]["rows"]
    assert all(r["posthumous"] for r in rows)
    assert {r["from_year"] for r in rows} >= {543, 553}


def test_every_supporting_argument_has_a_challenge_partner(graph):
    sup = {e["s"] for e in _edges(graph, "supportsThesis") if e["o"] == "thesis.nt_text_reliably_transmitted"}
    partners = defaultdict(set)
    for e in _edges(graph, "counters"):
        partners[e["s"]].add(e["o"])
        partners[e["o"]].add(e["s"])
    chal = {e["s"] for e in _edges(graph, "challengesThesis") if e["o"] == "thesis.nt_text_reliably_transmitted"}
    assert len(sup) >= 3 and len(chal) >= 3
    for a in sup:
        assert partners[a] & chal, a
    for a in sup | chal:
        assert any(x["s"] == a and x["p"] == "advocates" or x["o"] == a and x["p"] == "advocates" for x in graph["edges"]), a
        assert any(x["s"] == a and x["p"] == "citesEvidence" for x in graph["edges"]), a


def test_every_leaf_group_has_an_image_and_a_facsimile(graph):
    leaf = [e["s"] for e in _edges(graph, "isComponentOf") if e["o"] == "ms.codex_sinaiticus"]
    assert len(leaf) == 4
    for g in leaf:
        deps = [e["s"] for e in graph["edges"] if e["p"] == "depicts" and e["o"] == g]
        classes = {graph["nodes"][d]["class"] for d in deps}
        assert {"ManuscriptImage", "Facsimile"} <= classes, g
        for d in deps:
            assert graph["nodes"][d].get("image_rights"), d
    unknown = [n for n in graph["nodes"].values() if n.get("image_rights") == "unknown"]
    assert unknown, "unknown licences must be recorded as unknown, not guessed"


# ---------------------------------------------------------------- tradition balance (spec 5.4)
EARLY = ("council.nicaea_325", "council.constantinople_381", "council.ephesus_431", "council.chalcedon_451", "council.constantinople_553")
PROTESTANT = {"lutheran", "reformed", "anglican", "presbyterian", "baptist", "methodist", "arminian_wesleyan", "pentecostal_charismatic", "evangelical", "protestant"}


def test_B1_every_council_325_to_553_has_a_stance_from_each_tradition(graph):
    # general councils only: local synods (council_scope local_synod, e.g. the 543 home synod) are not received or rejected by whole traditions
    councils = [c for c, n in graph["nodes"].items() if n["class"] == "Council" and n["council_scope"] == "imperial_council" and 325 <= n["not_before"] <= 553]
    assert set(councils) == set(EARLY)
    for c in councils:
        stance = defaultdict(list)
        for e in graph["edges"]:
            if e["o"] == c and e["p"] in ("receives", "rejects"):
                for t in _tradition_of(graph, e["s"]):
                    stance[t].append(e)
        for t in ("roman_catholic", "eastern_orthodox", "oriental_orthodox", "church_of_the_east"):
            assert stance[t], (c, t)
        assert PROTESTANT & set(stance), c
        an = stance["anabaptist"]
        assert an, (c, "anabaptist stance missing")
        assert all(e.get("reception_status") == "disputed" and e.get("note") for e in an), c


def test_B2_every_position_in_a_controversy_has_an_advocate(graph):
    pos = {e["s"] for e in _edges(graph, "debatedIn")}
    adv = defaultdict(list)
    for e in _edges(graph, "advocates"):
        adv[e["o"]].append(e)
    only_opponents = []
    for p in sorted(pos):
        assert adv[p], p
        assert all("attribution_basis" in e for e in adv[p]), p
        if all(e["attribution_basis"] in ("reported_by_opponent", "later_attribution") for e in adv[p]):
            only_opponents.append(p)
    print("B2 share known only through opponents or later attribution:", len(only_opponents), "of", len(pos), only_opponents)
    assert set(only_opponents) == {"dp.humanity_absorbed_one_nature_after_union", "dp.pre_existence_of_souls"}


def test_B3_no_preferred_label_is_an_opponents_name(graph, vocab):
    banned = re.compile(r"monophysite|nestorian|jacobite|papist|uniate|romanist", re.I)
    for nid, n in graph["nodes"].items():
        if "Work" in validator.ancestors(vocab["classes"], n["class"]):
            continue  # a book title is a citation (Frend, The Rise of the Monophysite Movement), not a label we choose
        assert not banned.search(n["preferred_label"]), nid
        for a in n.get("alt_labels", []) + ([n["self_designation"]] if "self_designation" in n else []):
            assert not banned.search(a), nid
    exonyms = [x for n in graph["nodes"].values() for x in n.get("exonyms", [])]
    assert any(banned.search(x) for x in exonyms), "the opponents' names should appear, but only as exonyms"


def test_B4_schisms_name_both_sides_and_do_not_say_who_left(graph):
    schisms = [n for n, v in graph["nodes"].items() if v["class"] == "Schism"]
    assert {"schism.chalcedonian_451", "schism.east_west_1054"} <= set(schisms)
    leaves = re.compile(r"left the church|seceded|schismatic|broke away|defected", re.I)
    for s in schisms:
        sep = [e for e in _edges(graph, "separates") if e["s"] == s]
        assert len(sep) >= 2, s
        for e in sep:
            assert set(e) <= {"id", "s", "p", "o", "assertion_mode", "confidence", "evidence_ref", "claimant", "tradition_scope", "note"}, e
            assert not leaves.search(e.get("note", ""))
    for s in ("schism.chalcedonian_451", "schism.east_west_1054"):
        causes = [e for e in _edges(graph, "occasionedBy") if e["s"] == s]
        scopes = {e["tradition_scope"] for e in causes if e["tradition_scope"] != "academic_biblical_studies"}
        assert len(scopes) >= 2, (s, scopes)
        assert all(not leaves.search(e.get("note", "")) for e in causes)


def test_B5_claimant_spread_on_high_risk_edges(graph, vocab):
    risk = _risk(vocab)
    c = Counter(e["tradition_scope"] for e in graph["edges"] if risk[e["p"]] == "high" and "tradition_scope" in e)
    total = sum(c.values())
    print("B5 scope counts:", dict(c.most_common()))
    for t in ("roman_catholic", "eastern_orthodox", "oriental_orthodox", "church_of_the_east", "academic_biblical_studies"):
        assert c[t] >= 3, (t, c[t])
    assert max(c[t] for t in PROTESTANT) >= 3
    assert c["anabaptist"] >= 1 and c["jewish_rabbinic"] >= 1
    assert max(c.values()) / total <= 0.40, c.most_common(2)
    assert set(c) <= set(vocab["quals"]["tradition_scope"]["values"])


def _own_writing_parity(graph, side):
    members = {side} | {e["s"] for e in graph["edges"] if e["p"] in ("sidesWith", "memberOf") and e["o"] == side}
    adv = [e for e in _edges(graph, "advocates") if e["s"] in members and e.get("attribution_basis") == "own_writing"]
    authored = {e["o"] for e in _edges(graph, "authorOf")}
    with_work = [e for e in adv if any(ev in authored for ev in e["evidence_ref"])]
    return adv, with_work


def test_B6_each_side_of_451_and_1054_has_a_voice_of_its_own(graph):
    sides = {e["o"] for e in _edges(graph, "separates") if e["s"] in ("schism.east_west_1054", "schism.chalcedonian_451")}
    assert {"communion.church_of_rome", "communion.church_of_constantinople", "party.chalcedonians", "party.miaphysites"} <= sides
    for side in sides:
        assert graph["nodes"][side].get("self_designation"), side
        adv, with_work = _own_writing_parity(graph, side)
        assert adv, (side, "no own-writing advocates edge")
        assert with_work, (side, "no work by its own author used as evidence")


def test_B7_continuity_of_the_apostolic_church_has_many_claimants(graph, results):
    cl = {e["claimant"] for e in _edges(graph, "continues") if e["o"] == "group.apostolic_church"}
    assert len(cl) >= 4
    assert results["q_apostolic_continuity"]["status"] == "disputed"


def test_B8_every_keep_apart_query_shows_two_or_more_claimants(results, expected):
    keep = [n for n, e in expected.items() if e["kind"] == "K"]
    assert set(queries.KEEP_APART) >= set(keep)
    for name in keep:
        rows = results[name]["rows"]
        assert len(rows) >= 2, name
        assert len({r.get("claimant") for r in rows if r.get("claimant")}) >= 2, name
