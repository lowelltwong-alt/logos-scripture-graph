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


importer = _load("import_prior_archives")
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
    ("no evidence", lambda g: _first(g, "condemns").pop("evidence_ref"), "0 edge_missing_field"),   # the stage-0 shape gate now catches it before check 3
    ("unresolved evidence", lambda g: _first(g, "condemns").update(evidence_ref=["work.nope"]), "3 evidence_unresolved"),
    ("evidence wrong class", lambda g: _first(g, "condemns").update(evidence_ref=["person.athanasius"]), "3 evidence_class"),
    ("bad confidence", lambda g: _first(g, "condemns").update(confidence="certain"), "3 confidence"),
    ("long quote", lambda g: _first(g, "condemns").update(quote="x" * 201), "3 quote_too_long"),
    ("missing claimant", lambda g: _first(g, "condemns").pop("claimant"), "4 missing_required_qualifier"),
    ("bad enum value", lambda g: _first(g, "condemns").update(condemnation_kind="burning"), "4 qualifier_value"),
    ("time indexed without valid_during", lambda g: _first(g, "receives").pop("valid_during"), "4 "),
    ("claimant is the project", lambda g: _first(g, "condemns").update(claimant="project"), "5 claimant_is_project"),
    ("tradition assertion without scope", lambda g: (_first(g, "condemns").update(assertion_mode="asserted_by_tradition"), _first(g, "condemns").pop("tradition_scope", None)), "5 tradition_without_scope"),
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


def _checked(g):
    return next(e for e in g["edges"] if e.get("evidence_checked") is True)


def _drop_edges(g, s, p):
    g["edges"] = [e for e in g["edges"] if not (e["s"] == s and e["p"] == p)]


def _dup(g):
    e = copy.deepcopy(g["edges"][5])
    e["id"] = "e9999"
    g["edges"].append(e)


@pytest.mark.parametrize("name,fn,key", [
    ("missing citation", lambda g: g["nodes"]["work.athanasius_de_decretis"].pop("citation"), "10 missing_required_property"),
    ("missing source_access", lambda g: g["nodes"]["work.athanasius_de_decretis"].pop("source_access"), "10 missing_required_property"),
    ("bad sha256", lambda g: g["nodes"]["copy.grc-tischendorf8"].update(sha256="abc123"), "10 malformed_property"),
    ("bad download date", lambda g: g["nodes"]["copy.grc-tischendorf8"].update(downloaded_at="last week"), "10 malformed_property"),
    ("held_copy without a SourceCopy", lambda g: g["nodes"]["work.arius_thalia"].update(source_access="held_copy"), "11 held_copy_without_source_copy"),
    ("a reproduced node that is not held_copy", lambda g: g["nodes"]["ed.uxlc"].update(source_access="recalled_unverified"), "11 source_copy_but_not_held_copy"),
    ("consulted_online without a url", lambda g: g["nodes"]["work.arius_thalia"].update(source_access="consulted_online"), "11 consulted_online_needs_source_url"),
    ("SourceCopy without obtainedFrom", lambda g: _drop_edges(g, "copy.grc-tischendorf8", "obtainedFrom"), "12 source_copy_without_obtainedFrom"),
    ("SourceCopy without a downloaded event", lambda g: g["nodes"]["ce.download_grc-tischendorf8"].update(custody_event_type="ingested"), "12 source_copy_without_downloaded_event"),
    ("mirrored field differs from the manifest", lambda g: g["nodes"]["copy.eng-kjv1769"].update(license="CC-BY-4.0"), "13 mirrored_field_differs"),
    ("manifest path does not exist", lambda g: g["nodes"]["copy.eng-kjv1769"].update(manifest_path="data/raw/library/nope/source_manifest.yaml"), "13 manifest_missing"),
    ("convention as evidence on a receives edge", lambda g: _first(g, "receives").update(evidence_ref=["work.ce_calendar_convention"]), "G1 convention_as_evidence"),
    ("convention on a locatedAt edge marked structural", lambda g: _first(g, "locatedAt").update(evidence_ref=["work.ce_calendar_convention"], assertion_mode="structural_deterministic"), "G1 "),
    ("evidence_checked without a locator", lambda g: _checked(g).pop("locator"), "14 checked_without_locator"),
    ("evidence_checked on evidence that is not a held copy", lambda g: _checked(g).update(evidence_ref=["work.athanasius_de_decretis"]), "14 checked_without_held_copy"),
    ("orphan node", lambda g: g["nodes"].update({"person.nobody": {"class": "Person", "preferred_label": "Nobody"}}), "G2 orphan_node"),
    ("duplicate edge", _dup, "G3 duplicate_edge"),
    ("a free edge field", lambda g: _first(g, "condemns").update(about="x"), "4 unknown_qualifier"),
    ("a free node field", lambda g: g["nodes"]["person.origen"].update(answer_status="disputed"), "7 unknown_node_property"),
    ("quote qualifier is a string", lambda g: _first(g, "condemns").update(quote=5), "4 qualifier_type"),
    ("hasSubject range", lambda g: _first(g, "hasSubject").update(o="tradition.lutheran"), "2 range"),
])
def test_validator_catches_provenance_and_graph_defects(graph, vocab, name, fn, key):
    errors = _mut(graph, fn, vocab)
    assert any(k.startswith(key) for k in errors), (name, list(errors))


def test_free_field_allowlists_are_empty():
    assert validator.EDGE_FREE == set() and validator.NODE_FREE == set()


def test_every_source_has_a_citation_and_an_access_value(graph, vocab):
    src = set(vocab["provenance"]["source_classes"])
    n_src = 0
    for nid, n in graph["nodes"].items():
        if set(validator.ancestors(vocab["classes"], n["class"])) & src:
            n_src += 1
            assert n.get("citation") and n.get("source_access"), nid
    assert n_src > 150


def test_source_access_is_honest(graph):
    c = Counter(n["source_access"] for n in graph["nodes"].values() if "source_access" in n)
    # almost everything was written from recall; only the stored copies are held
    assert c["recalled_unverified"] > 150
    held = {n["preferred_label"] for n in graph["nodes"].values() if n["class"] == "SourceCopy" and n["copy_status"] == "held"}
    assert len(held) == 7      # the boundary Irenaeus wikitext is an upstream copy until a manifest of this repository names it
    # held_copy nodes are exactly those a held SourceCopy reproduces
    reproduced = {e["o"] for e in graph["edges"] if e["p"] == "reproduces" and graph["nodes"][e["s"]]["copy_status"] == "held"}
    assert {k for k, n in graph["nodes"].items() if n.get("source_access") == "held_copy"} == reproduced
    # the four fixture manifests are project records; two works known only from a manifest are cited second hand
    assert c["convention"] == 1 and c["project_record"] == 5 and c["cited_secondhand"] == 2
    assert not set(c) & {"consulted_online", "consulted_print"}


def test_checked_edges_rest_on_held_copies_and_a_locator(graph):
    checked = [e for e in graph["edges"] if e.get("evidence_checked") is True]
    assert 10 <= len(checked) < len(graph["edges"]) / 10
    for e in checked:
        assert e.get("locator")
        assert any(graph["nodes"][x]["source_access"] == "held_copy" for x in e["evidence_ref"]), e["id"]


def test_each_source_copy_mirrors_its_manifest_and_has_a_chain(graph):
    sys_path = str(CUSTODY.parents[3] / "scripts")
    import sys
    sys.path.insert(0, sys_path)
    try:
        from validate_source_provenance import load_provenance
    finally:
        sys.path.pop(0)
    prov = load_provenance(CUSTODY.parents[3])
    copies = {nid: n for nid, n in graph["nodes"].items() if n["class"] == "SourceCopy" and "manifest_path" in n}
    assert {"copy.grc-tischendorf8", "copy.eng-kjv1769", "copy.lat-vulgate-clementine", "copy.tanach_us_uxlc", "copy.grc-lxx-brenton", "copy.sblgnt"} <= set(copies)
    for nid, n in copies.items():
        rec = prov[nid.split(".", 1)[1]]
        assert n["sha256"] == rec["sha256"] and n["manifest_path"] == rec["manifest_path"] and n["publisher"] == rec["publisher"]
        assert (CUSTODY.parents[3] / n["manifest_path"]).is_file()
        outp = {e["p"] for e in graph["edges"] if e["s"] == nid}
        assert {"reproduces", "obtainedFrom"} <= outp and "keptAt" not in outp
        assert n["copy_status"] == "held" and n["rights_class"] == "open" and isinstance(n["license_verified"], bool) and n["manifest_path"]
    # the chain from the Leningrad Codex text we hold back to the manuscript and forward to the downloader
    assert any(e["s"] == "ed.uxlc" and e["p"] == "basedOnWitness" and e["o"] == "ms.leningrad_codex" for e in graph["edges"])


def test_metric_claimant_not_author_of_evidence_is_reported(graph, vocab):
    r = validator.validate(graph, vocab)
    assert isinstance(r["metrics"]["claimant_not_author_of_evidence"], int)
    assert r["metrics"]["checked_edges"] >= 10 and r["metrics"]["total_edges"] == len(graph["edges"])
    # the nine Athanasius-as-claimant subscribesTo edges that rested on Socrates or the lists are fixed
    for e in _edges(graph, "subscribesTo"):
        ev = e["evidence_ref"][0]
        authors = [a["s"] for a in _edges(graph, "authorOf") if a["o"] == ev]
        assert e["claimant"] in authors or e["claimant"] == ev, e["id"]


def test_history_fixes(graph):
    nodes = graph["nodes"]
    issues = [(e["s"], e["claimant"]) for e in graph["edges"] if e["p"] == "issues" and e["o"] == "dec.origen_fifteen_anathemas"]
    assert ("council.home_synod_543", "thinker.hefele") in issues
    # the pre-council gathering of 553 is named separately from the council as the issuer (W2)
    assert ("council.pre_council_gathering_553", "thinker.diekamp") in issues and ("council.pre_council_gathering_553", "thinker.price") in issues
    adv = {e["s"] for e in _edges(graph, "advocates") if e["o"] == "thesis.erasmus_added_the_comma_on_a_promise"}
    assert "person.erasmus" not in adv and "thinker.metzger" in adv
    assert any(e["s"] == "person.erasmus" and e["o"] == "thesis.erasmus_added_the_comma_to_avoid_accusation" for e in _edges(graph, "advocates"))
    assert not [e for e in graph["edges"] if e["p"] == "advocates" and e["s"] == "work.westminster_confession_of_faith_1646"]
    assert any(e["p"] == "citesAuthority" and e["o"] == "work.westminster_confession_of_faith_1646" and e["claimant"] == "thinker.hills" for e in graph["edges"])
    assert not any(e.get("quote") == "ἦν ποτε ὅτε οὐκ ἦν" and e["evidence_ref"] == ["work.arius_letter_to_alexander"] for e in graph["edges"])
    assert all(n.get("tradition_scope") != "evangelical" for n in graph["edges"] if n["o"] in ("reading.1john5_7_long",))
    assert {nodes[x]["class"] for x in ("ed.erasmus_1516", "ed.stephanus_1550", "ed.beza_1598")} == {"Edition"} and nodes["ed.na28"]["class"] == "CriticalEdition"
    assert nodes["work.arius_letter_to_alexander"]["work_survival"] == "whole_in_quotation" and nodes["work.arius_thalia"]["work_survival"] == "fragments_in_quotation"
    assert nodes["canon.athanasius_festal_letter_39"]["stated_book_count"] == 22 and "book_count_stated" not in nodes["canon.athanasius_festal_letter_39"]
    assert not [e for e in graph["edges"] if e["p"] == "sidesWith" and e["s"] in ("person.valens_mursa", "person.ursacius") and graph["nodes"][e["valid_during"]]["not_before"] < 357]
    assert [e for e in graph["edges"] if e["p"] == "rejects" and e["s"] == "tradition.reformed" and e["o"] == "council.nicaea_787"]
    assert all(set(e) >= {"agreed_point", "remaining_difference"} for e in _edges(graph, "partiallyAlignsWith"))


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
        for k, v in exp.get("counts", {}).items():
            assert r["counts"][k]["count"] == v, (name, k, r["counts"].get(k))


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
            assert results[name]["status"] == expected[name]["status"], name
            # disputed comes from incompatible rows only, never from the number of claimants
            conflicts = results[name].get("policy", {}).get("conflicts", [])
            assert (results[name]["status"] == "disputed") == bool(conflicts) or name == "q_how_many_books", name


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
    councils = [c for c, n in graph["nodes"].items() if n["class"] == "Council" and n.get("council_scope") == "imperial_council" and 325 <= n["not_before"] <= 553]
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
        assert all(e.get("reception_status") == "not_addressed" and e.get("note") for e in an), c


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
    # four bodies each claim continuity; the graph asserts no exclusion between them, so the answer keeps them apart and does not call them incompatible
    assert results["q_apostolic_continuity"]["status"] == "tradition_only" and results["q_apostolic_continuity"]["keep_apart"] is True
    assert results["q_apostolic_continuity"]["policy"]["conflicts"] == []


def test_B8_every_keep_apart_query_shows_two_or_more_claimants(results, expected):
    keep = [n for n, e in expected.items() if e["kind"] == "K"]
    assert set(queries.KEEP_APART) >= set(keep)
    for name in keep:
        rows = results[name]["rows"]
        assert len(rows) >= 2, name
        # a claimant, or for a count the list that states it (a list is a source, not a claimant: none is invented)
        assert len({r.get("claimant") or r.get("list") for r in rows if r.get("claimant") or r.get("list")}) >= 2, name


# ================================================================ T990 reconcile: fixtures, importer, scenarios, new checks
FIXTURES = CUSTODY / "fixtures" / "prior_archives"
SOURCES = ["trust_archive_manifest", "manuscript_photo_catalog", "boundary_provenance_yaml", "church_fathers_manifest"]
# fields the vocabulary has no home for (reported, not invented); the legacy map entry (none + core_gap_deferred) replaces this list
KNOWN_NO_HOME = {"trust_archive_manifest": {"graph.event"}, "church_fathers_manifest": {"id"}, "manuscript_photo_catalog": set(), "boundary_provenance_yaml": set()}


def test_fixtures_exist_and_each_names_its_source_and_copy_date():
    names = sorted(p.name for p in FIXTURES.iterdir())
    assert len(names) == 4
    for fn in importer.FIXTURE_FILES.values():
        text = (FIXTURES / fn).read_text(encoding="utf-8")
        assert "2026-12-14" in text.splitlines()[0] or "2026-12-14" in text[:400]
        assert "Copied read-only" in text[:400] and ("/mnt/project-files/" in text[:400] or "/home/user/logos-boundary-literature/" in text[:400])


def test_no_test_or_tool_reads_the_original_paths():
    for p in (CUSTODY / "import_prior_archives.py", CUSTODY / "build_custody_graph.py", Path(__file__)):
        body = p.read_text(encoding="utf-8")
        for line in body.splitlines():
            if "open(" in line or "read_text(" in line or "Path(" in line:
                assert "/mnt/project-files" not in line, (p.name, line)


def test_fixture_values_are_the_originals_not_invented():
    _, rec = importer.load_fixture("trust_archive_manifest")
    sc = rec["custody"]["scans"][0]
    assert sc["physical_copy_held_by"] == "Wellesley College Library" and rec["licence_verified"] is False
    assert [f["md5"] for f in sc["expected_files"]][0] == "4a29307a7398a01060e2bd1419519b28"
    _, p = importer.load_fixture("boundary_provenance_yaml")
    assert len(p["files"]) == 6 and p["canonical_claim"] is False
    _, f = importer.load_fixture("church_fathers_manifest")
    assert f["id"] == "anf01" and "personal use only" in f["rights_call_needed"]


@pytest.mark.parametrize("source", SOURCES)
def test_every_fixture_field_has_a_home(source):
    mp = importer.load_map()
    rep = importer.field_report(source, mp)
    unhoused = {p for p, h in rep.items() if h is None}
    if importer.source_in_map(source, mp):
        assert unhoused == set(), sorted(unhoused)    # the legacy map covers the source: zero fields without an entry
    else:
        assert unhoused <= KNOWN_NO_HOME[source], sorted(unhoused)   # map not yet extended: the importer's fallback homes (RECONCILE 3.3) apply
    assert len(rep) >= 9


@pytest.mark.parametrize("source", SOURCES)
def test_importer_handling_agrees_with_the_legacy_map(source):
    mp = importer.load_map()
    assert importer.source_in_map(source, mp), "the legacy map has no entries for this source"
    rep = importer.field_report(source, mp)
    assert all(h["from"] == "map" for h in rep.values())
    assert importer.disagreements(source, mp) == []


def test_fields_housed_by_the_map_but_not_stored_are_the_two_known_ones():
    not_stored = {}
    for s in SOURCES:
        for p, h in importer.field_report(s).items():
            if h["kind"] in ("node_property", "predicate") and h["canonical"] is None and h["map_canonical"]:
                not_stored.setdefault(s, []).append(p)
    # the church-fathers manifest id is now filed under none / stays_in_source_repo (defect 9), so only the graph.event tag is housed but not stored
    assert not_stored == {"trust_archive_manifest": ["graph.event"]}


def test_importer_makes_typed_properties():
    r = importer.apply("trust_archive_manifest")
    scan = r["roles"]["scan"]
    assert scan["scan_date"] == "2009-05-09" and scan["license_verified"] is False
    assert all(len(f["md5"]) == 32 and len(f["sha1"]) == 40 and isinstance(f["size_bytes"], int) for f in scan["files"])
    assert r["facets"]["scan"]["rights_class"] == "open" and r["roles"]["work"]["acquisition_priority"] == 1
    assert importer.apply("church_fathers_manifest")["roles"]["copy"]["topic_tags"] == ["anthropology", "letters"]
    b = importer.apply("boundary_provenance_yaml")["roles"]["held"]
    assert b["canonical_claim"] is False and b["downloaded_at"] == "2026-12-09" and b["files"][1]["source_page"].endswith("Book I")


def _copy(g, cid):
    return g["nodes"][cid]


def test_irenaeus_chain_three_hops_two_licence_layers(graph):
    held = "copy.boundary_irenaeus_anf01_wikitext"
    chain, cur = [], held
    while cur:
        chain.append(cur)
        nxt = [e for e in _edges(graph, "copyOf") if e["s"] == cur]
        assert len(nxt) <= 1
        cur = nxt[0]["o"] if nxt else None
    assert chain == [held, "copy.wikisource_anf_vol1_irenaeus", "copy.googlebooks_anf_vol1"]
    assert any(e["s"] == chain[-1] and e["p"] == "reproduces" and e["o"] == "ed.anf_vol1_1885" for e in graph["edges"])
    methods = {e["s"]: e["copy_method"] for e in _edges(graph, "copyOf")}
    assert methods[held] == "download" and methods["copy.wikisource_anf_vol1_irenaeus"] == "transcription"
    n = _copy(graph, held)
    assert [x["layer"] for x in n["license_layers"]] == ["underlying_text", "markup_or_transcription"]
    assert n["canonical_claim"] is False and n["can_override_scripture"] is False and n["license_verified"] is True and len(n["files"]) == 6
    assert all(len(f["sha256"]) == 64 for f in n["files"]) and "sha256" not in n     # per-file checksums, no invented whole-set hash
    # the Google Books scan is known by name only: no source_url is invented for it
    assert "source_url" not in _copy(graph, "copy.googlebooks_anf_vol1")


def test_westcott_hort_host_holder_and_checksums(graph):
    scan, proj = _copy(graph, "copy.ia_newtestamentinor82west"), _copy(graph, "copy.project_westcott_hort_introduction")
    assert [e["o"] for e in _edges(graph, "hostedBy") if e["s"] == "copy.ia_newtestamentinor82west"] == ["repo.internet_archive"]
    assert scan["physical_copy_held_by"] == "Wellesley College Library"
    assert not [e for e in _edges(graph, "keptAt") if e["s"] in ("copy.ia_newtestamentinor82west", proj and "copy.project_westcott_hort_introduction")]
    assert all("md5" in f and "sha1" in f and "sha256" not in f for f in scan["files"])
    assert scan["license_verified"] is False and proj["license_verified"] is False and proj["copy_status"] == "planned"
    assert [e for e in _edges(graph, "copyOf") if e["s"] == "copy.project_westcott_hort_introduction"][0]["copy_method"] == "download"
    assert scan["external_ids"] == {"archive_org": "newtestamentinor82west"} and proj["nas_path"].startswith("10_open/")


def test_anf01_row_is_personal_use_because_the_file_layer_is(graph):
    n = _copy(graph, "copy.ccel_anf01_pdf")
    assert n["rights_class"] == "personal_use" and n["license_verified"] is False
    assert {(x["layer"], x["rights_class"]) for x in n["license_layers"]} == {("translation", "open"), ("digital_file", "personal_use")}
    assert "personal use only" in n["terms_note"]


def test_lake_facsimile_is_hosted_not_kept(graph):
    f = _copy(graph, "fac.lake_1911_new_testament")
    assert [e["o"] for e in _edges(graph, "hostedBy") if e["s"] == "fac.lake_1911_new_testament"] == ["repo.internet_archive"]
    assert not [e for e in _edges(graph, "keptAt") if graph["nodes"][e["s"]]["class"] in ("Facsimile", "ManuscriptImage", "SourceCopy")]
    assert f["rights_class"] == "open" and f["holder_note"].startswith("Oxford (Clarendon)") and f["external_ids"] == {"archive_org": "per_the-ancient-biblical-manuscripts_codex-sinaiticus-new-te_helen-and-kirsopp-lake"}
    assert [e["o"] for e in _edges(graph, "hostedBy") if e["s"] == "fac.codexsinaiticus_org"] == ["repo.british_library"]


def test_standing_is_claimed_not_labelled(graph):
    st = [e for e in graph["edges"] if "doctrinal_standing" in e]
    assert len(st) >= 1 and {e["p"] for e in st} <= {"receives", "rejects"}      # round 2 dropped the standing that rested on 1989/1990 joint-commission texts
    for e in st:
        assert e["needs_review"] is True and e["review_status"] == "unreviewed" and e["claimant"] and e["tradition_scope"] and e["evidence_ref"]
        assert graph["nodes"][e["o"]]["class"] == "DoctrinalPosition"
    assert not [k for k, n in graph["nodes"].items() if "doctrinal_standing" in n]
    pos = defaultdict(set)
    for e in st:
        pos[e["o"]].add(e["doctrinal_standing"])
    assert {e["claimant"] for e in st if e["o"] == "dp.humanity_absorbed_one_nature_after_union"} == {"communion.eastern_orthodox"}
    assert not [e for e in graph["edges"] if e["s"] == "communion.oriental_orthodox" and e["p"] == "rejects" and e["o"] == "dp.humanity_absorbed_one_nature_after_union" and "doctrinal_standing" in e]


def test_condemns_subjects_are_councils_or_decrees(graph):
    for e in _edges(graph, "condemns"):
        assert graph["nodes"][e["s"]]["class"] in ("Council", "Decree"), e["id"]
    assert not [e for e in _edges(graph, "translation_approach")]
    assert {n["translation_approach"] for n in graph["nodes"].values() if "translation_approach" in n} <= {"formal_equivalence", "mediating"}


def test_every_source_copy_has_status_and_held_ones_have_rights(graph):
    for nid, n in graph["nodes"].items():
        if n["class"] != "SourceCopy":
            continue
        assert n["copy_status"] in ("held", "upstream", "planned", "link_only"), nid
        if n["copy_status"] == "held":
            assert n["rights_class"] and isinstance(n["license_verified"], bool), nid


def _mutate(graph, vocab, fn):
    return _mut(graph, fn, vocab)


def _held(g):
    return g["nodes"]["copy.boundary_irenaeus_anf01_wikitext"]


def _first_standing(g):
    return next(e for e in g["edges"] if "doctrinal_standing" in e)


def _milne_without_claimant(g):
    for e in g["edges"]:
        if e["p"] == "authorOf" and e["o"] == "work.milne_skeat_scribes_and_correctors_1938":
            e.pop("claimant", None)


def _cycle(g):
    e = copy.deepcopy(next(x for x in g["edges"] if x["p"] == "copyOf"))
    e["id"], e["s"], e["o"] = "e9998", "copy.googlebooks_anf_vol1", "copy.boundary_irenaeus_anf01_wikitext"
    g["edges"].append(e)
    g["edges"].append(dict(e, id="e9997", s="copy.boundary_irenaeus_anf01_wikitext", o="copy.googlebooks_anf_vol1"))


@pytest.mark.parametrize("name,fn,key", [
    ("keptAt on a facsimile", lambda g: g["edges"].append({"id": "e9990", "s": "fac.lake_1911_new_testament", "p": "keptAt", "o": "repo.british_library", "assertion_mode": "asserted_by_source", "confidence": "high", "evidence_ref": ["work.nas_photo_catalog"], "valid_during": "period.1973_2026"}), "15 keptAt_on_digital_object"),
    ("keptAt on a source copy", lambda g: g["edges"].append({"id": "e9990", "s": "copy.eng-kjv1769", "p": "keptAt", "o": "repo.british_library", "assertion_mode": "asserted_by_source", "confidence": "high", "evidence_ref": ["work.repo_source_manifests"], "valid_during": "period.1973_2026"}), "15 keptAt_on_digital_object"),
    ("held copy without a checksum", lambda g: g["nodes"]["copy.eng-kjv1769"].pop("sha256"), "16 conditional_one_of_missing"),
    ("held copy without license_verified", lambda g: g["nodes"]["copy.eng-kjv1769"].pop("license_verified"), "16 conditional_requirement_missing"),
    ("held copy without rights_class", lambda g: g["nodes"]["copy.eng-kjv1769"].pop("rights_class"), "16 conditional_requirement_missing"),
    ("held copy without any storage", lambda g: g["nodes"]["copy.eng-kjv1769"].pop("manifest_path"), "16 conditional_requirement_missing"),   # a held SourceCopy must carry manifest_path (no local_path or sha256 substitute)
    ("held file list with one file lacking sha256", lambda g: (_held(g).update(copy_status="held"), _held(g)["files"][0].pop("sha256")), "16 files_entry_without_sha256"),   # no committed copy is held with a file list now, so the copy is mutated to held
    ("upstream copy with neither source_url nor note", lambda g: g["nodes"]["copy.googlebooks_anf_vol1"].pop("note"), "16 conditional_one_of_missing"),
    ("held copy without source_url (no code waiver)", lambda g: g["nodes"]["copy.eng-kjv1769"].pop("source_url"), "16 conditional_requirement_missing"),
    ("planned copy without source_url", lambda g: g["nodes"][next(k for k, n in g["nodes"].items() if n.get("copy_status") == "planned")].pop("source_url"), "16 conditional_requirement_missing"),
    ("authorOf on a multi-author work without a claimant", _milne_without_claimant, "11 authorOf_without_claimant"),
    ("authorOf on an ExtraBiblicalSource without a claimant", lambda g: g["nodes"]["work.arius_thalia"].update({"class": "ExtraBiblicalSource"}), "11 authorOf_without_claimant"),
    ("condemns as a model candidate", lambda g: _first(g, "condemns").update(assertion_mode="model_inferred_candidate"), "29 condemns_mode"),
    ("condemns as a tradition assertion", lambda g: _first(g, "condemns").update(assertion_mode="asserted_by_tradition"), "29 condemns_mode"),
    ("rights_class looser than a layer", lambda g: g["nodes"]["copy.ccel_anf01_pdf"].update(rights_class="open"), "17 rights_class_not_most_restrictive_layer"),
    ("rights_class stricter than every layer", lambda g: _held(g).update(rights_class="personal_use"), "17 rights_class_not_most_restrictive_layer"),
    ("unknown layer must give unknown", lambda g: (_held(g)["license_layers"][0].update(rights_class="unknown")), "17 rights_class_not_most_restrictive_layer"),
    ("canonical_claim true", lambda g: _held(g).update(canonical_claim=True), "18 guard_not_false"),
    ("can_override_scripture true", lambda g: _held(g).update(can_override_scripture=True), "18 guard_not_false"),
    ("guard not a boolean", lambda g: _held(g).update(can_override_scripture="no"), "18 guard_not_false"),
    ("standing on a wrong predicate", lambda g: _first(g, "condemns").update(doctrinal_standing="heterodox"), "19 standing_on_wrong_predicate"),
    ("standing without a claimant", lambda g: _first_standing(g).pop("claimant"), "19 standing_missing_claimant"),
    ("standing without a tradition scope", lambda g: _first_standing(g).pop("tradition_scope"), "19 standing_missing_tradition_scope"),
    ("standing on a non-position", lambda g: _first_standing(g).update(o="council.nicaea_325"), "19 standing_object_not_a_position"),
    ("standing as a node property", lambda g: g["nodes"]["dp.homoousios"].update(doctrinal_standing="orthodox_core"), "7 verdict_property"),
    ("standing value not in the list", lambda g: _first_standing(g).update(doctrinal_standing="correct"), "4 qualifier_value"),
    ("project record claims normative position", lambda g: _first_standing(g).update(claimant="work.nas_trust_manifest"), "20 project_record_claims_normative_position"),
    ("review_status reviewed but needs_review", lambda g: _first_standing(g).update(review_status="reviewed"), "21 review_status_disagrees_with_needs_review"),
    ("unreviewed but needs_review false", lambda g: _first_standing(g).update(needs_review=False), "21 review_status_disagrees_with_needs_review"),
    ("copyOf cycle", _cycle, "22 copyOf_cycle"),
    ("copy method not allowed", lambda g: _first(g, "copyOf").update(copy_method="teleport"), "4 qualifier_value"),
    ("copyOf without copy_method", lambda g: _first(g, "copyOf").pop("copy_method"), "4 missing_required_qualifier"),
    ("source copy that copies nothing", lambda g: g.update(edges=[e for e in g["edges"] if not (e["s"] == "copy.ccel_anf01_pdf" and e["p"] == "reproduces")]), "12 source_copy_without_reproduces_or_copyOf"),
    ("upstream copy without host", lambda g: g.update(edges=[e for e in g["edges"] if not (e["s"] == "copy.googlebooks_anf_vol1" and e["p"] == "hostedBy")]), "12 copy_without_host_or_provider"),
    ("a copy with no provider or host", lambda g: g.update(edges=[e for e in g["edges"] if not (e["s"] == "copy.boundary_irenaeus_anf01_wikitext" and e["p"] in ("obtainedFrom", "hostedBy"))]), "12 copy_without_host_or_provider"),
    ("copy_status not in the axis", lambda g: g["nodes"]["copy.ccel_anf01_pdf"].update(copy_status="maybe"), "7 facet_value_invalid"),
    ("rights_class not in the axis", lambda g: g["nodes"]["copy.ccel_anf01_pdf"].update(rights_class="free"), "7 facet_value_invalid"),
    ("rights_class on a class it does not apply to", lambda g: g["nodes"]["person.origen"].update(rights_class="open"), "7 facet_wrong_class"),
    ("license_verified as a string", lambda g: g["nodes"]["copy.ccel_anf01_pdf"].update(license_verified="no"), "10 malformed_property"),
    ("acquisition_priority as text", lambda g: g["nodes"]["fac.lake_1911_new_testament"].update(acquisition_priority="1"), "10 malformed_property"),
    ("bad scan_date", lambda g: g["nodes"]["copy.ia_newtestamentinor82west"].update(scan_date="20090509014211"), "10 malformed_property"),
    ("bad md5 in files", lambda g: g["nodes"]["copy.ia_newtestamentinor82west"]["files"][0].update(md5="xyz"), "10 malformed_property"),
    ("unknown key in files", lambda g: g["nodes"]["copy.ia_newtestamentinor82west"]["files"][0].update(colour="red"), "10 malformed_property"),
    ("topic_tags not a list", lambda g: g["nodes"]["copy.ccel_anf01_pdf"].update(topic_tags="letters"), "10 malformed_property"),
    ("external_ids scheme not listed", lambda g: g["nodes"]["copy.ia_newtestamentinor82west"].update(external_ids={"isbn": "x"}), "10 malformed_property"),
    ("license layer outside the list", lambda g: _held(g)["license_layers"][0].update(layer="paper"), "10 malformed_property"),
    ("license layer without a rights_class", lambda g: _held(g)["license_layers"][0].pop("rights_class"), "10 malformed_property"),
    ("a free node field on a copy", lambda g: _held(g).update(trust_score=3), "7 unknown_node_property"),
])
def test_validator_catches_reconcile_defects(graph, vocab, name, fn, key):
    errors = _mut(graph, fn, vocab)
    assert any(k.startswith(key) for k in errors), (name, list(errors))


def test_metrics_report_copies_with_unverified_licences(graph, vocab):
    m = validator.validate(graph, vocab)["metrics"]
    assert m["copies"] == 13 and m["copies_by_status"] == {"held": 7, "upstream": 4, "planned": 2}
    assert m["copies_license_unverified"] == 5          # the two fixture-planned copies, the Westcott-Hort scan, and the two held copies whose manifests record no owner decision
    assert "source_url_unknown_upstream" not in m           # no code waiver: the pack's upstream rule (source_url or note) is what holds
    gb = graph["nodes"]["copy.googlebooks_anf_vol1"]
    assert "source_url" not in gb and gb["note"] and gb["copy_status"] == "upstream"


def test_enum_properties_are_checked(graph, vocab):
    bad = _mut(graph, lambda g: g["nodes"]["fac.lake_1911_new_testament"].update(fetch_kind="carrier_pigeon"), vocab)
    assert any(k.startswith("10 property_value_not_allowed") for k in bad)
    bad = _mut(graph, lambda g: g["nodes"]["work.westcott_hort_introduction"].update(date_precision="eon"), vocab)
    assert any(k.startswith("10 property_value_not_allowed") for k in bad)


def test_the_new_queries_answer_and_keep_apart(results):
    assert results["q_copy_chain"]["status"] == "recorded_unverified" and results["q_copy_chain"]["edition"] == "ed.anf_vol1_1885"
    assert results["q_host_vs_holder"]["rows"][0]["kept_at_on_the_item"] == []
    assert results["q_host_vs_holder_scan"]["rows"][0]["physical_copy_held_by"] == "Wellesley College Library"
    assert {r["copy"]: r["rights_class"] for r in results["q_licence_layers"]["rows"]}["copy.ccel_anf01_pdf"] == "personal_use"
    r = results["q_standing_by_tradition"]
    assert r["status"] == "tradition_only" and r["node_labels"] == [] and r["pending_standing_rows"] == sum(1 for x in r["rows"] if x["standing"])      # every standing row is a pending body's own claim (round 2: a stance without standing is listed beside it)
    assert all(not x["claimant_is_creedal"] for x in r["rows"]) and all(x["claimant_creedal_state"] == "pending_owner_confirmation" for x in r["rows"] if x["standing"])


# ---------------------------------------------------------------- T990 baseline guard: queries and importer
def _walk(x):
    if isinstance(x, dict):
        yield x
        for v in x.values():
            yield from _walk(v)
    elif isinstance(x, list):
        for v in x:
            yield from _walk(v)


def test_no_query_returns_a_standing_row_without_a_claimant(results):
    for name, r in results.items():
        for d in _walk(r["rows"]):
            if "standing" in d or "doctrinal_standing" in d:
                assert d.get("claimant"), (name, d)


def test_row_raises_when_a_claimant_is_required_and_missing(graph):
    queries.reset()
    g = queries.graph()
    e = next(x for x in g["edges"] if x["p"] == "advocates")
    c = e.pop("claimant")
    try:
        with pytest.raises(ValueError):
            queries._row(e)
        e["p"] = "authorOf"                 # a predicate that needs no claimant still yields a row
        assert queries._row(e)["p"] == "authorOf"
        e["p"] = "advocates"
    finally:
        e["claimant"] = c
        queries.reset()


def test_standing_rows_carry_claimant_scope_evidence_and_three_state_creedal_flag(graph):
    queries.reset()
    rows = queries.standing_rows()
    states = {"confirmed", "pending_owner_confirmation", "pending_evidence_gap", "not_creedal"}
    assert rows and all(r["claimant"] and r["tradition_scope"] and r["evidence_ref"] and r["claimant_creedal_state"] in states for r in rows)
    # OD-6 is pending: owner_confirmed_bodies is empty, so no row is creedal and no body is a credential; the pending bodies are shown as pending
    assert queries.creedal_bodies() == set() and not any(r["claimant_is_creedal"] for r in rows)
    assert {r["claimant"] for r in rows} <= {"communion.eastern_orthodox", "communion.oriental_orthodox"}
    assert all(r["claimant_creedal_state"] == "pending_owner_confirmation" and r["standing_pending_owner_confirmation"] for r in rows)
    assert set(queries.creedal_state_map().values()) <= {"pending_owner_confirmation", "pending_evidence_gap"}   # round 3 (M4)


def test_ok_without_rows_or_with_derived_rows():
    queries.reset()
    assert queries._ok([{"x": 1}])["status"] == "no_supported_answer"
    assert queries._ok([])["status"] == "no_supported_answer"      # the full policy matrix is in test_codex_regressions.py (query section)


def test_ps22_and_canon_matrix_return_one_row_per_claim(results, graph):
    ps = results["q_ps22_interpretations"]["rows"]
    assert len(ps) == len(_edges(graph, "interprets")) and all(r["claimant"] for r in ps)
    cm = results["q_canon_matrix"]
    # one row per listsBook edge, keyed by the edge; the list is the source, not a claimant (none is invented)
    assert len(cm["rows"]) == len(_edges(graph, "listsBook")) and not any("claimant" in r for r in cm["rows"])
    assert len({r["edge"] for r in cm["rows"]}) == len(cm["rows"]) and len(cm["matrix"]) == len({(r["book"], r["list"]) for r in cm["rows"]})


# ---------------------------------------------------------------- importer: a quarantined work is refused
def test_importer_refuses_a_work_whose_source_status_is_quarantine_unreviewed(monkeypatch):
    wrapper, rec = importer.load_fixture("boundary_provenance_yaml")
    importer.refuse_quarantined(rec, wrapper)           # the real fixtures are admitted
    for s in SOURCES:
        importer.apply(s)
    bad = dict(rec, status="quarantine_unreviewed")
    with pytest.raises(importer.QuarantinedWork):
        importer.refuse_quarantined(bad, wrapper)
    monkeypatch.setattr(importer, "load_fixture", lambda source: (wrapper, bad))
    with pytest.raises(importer.QuarantinedWork):
        importer.apply("boundary_provenance_yaml")
    nested = dict(rec, boundary={"trust_level": "quarantine_unreviewed"})
    with pytest.raises(importer.QuarantinedWork):
        importer.refuse_quarantined(nested, wrapper)


def test_web_archive_fallback_and_missing_bounds(monkeypatch, tmp_path):
    default = CUSTODY.parents[3]
    missing = "data/canonical/scripture/passages/passages.jsonl"
    original = validator.os.path.isfile
    monkeypatch.setattr(validator.os.path, "isfile", lambda p: False if str(p).replace(chr(92), "/").endswith(missing) else original(p))
    idx = validator.verse_index(default)
    assert set(idx) == validator.OSIS66 and sum(map(len, idx.values())) == 1189
    assert idx["Gen"][1] == 31 and idx["Ps"][150] == 6 and idx["1John"][5] >= 7
    assert validator.verse_index(tmp_path) is None
    bad = tmp_path / "data/raw/bible/eng-web/usfm/eng-web_usfm.zip"
    bad.parent.mkdir(parents=True)
    bad.write_bytes(b"not the signed-off archive")
    assert validator.verse_index(tmp_path) is None
    for ref in ("Gen.999.999", "Gen.1.32"):
        assert validator._osis_point_problem(ref, "verse", validator.OSIS66, idx, True)
    assert validator._osis_point_problem("Gen.1.1", "verse", validator.OSIS66, None, True)
    assert not validator._osis_point_problem("Ps.21.17", "verse", validator.OSIS66, None, False)


def test_projected_answers_show_their_dependencies(results):
    for name in ("q_manuscripts_preserving_arius", "q_sinaiticus_custody_chain",
                 "q_sinaiticus_present_holders", "q_sinaiticus_images_and_rights"):
        result = results[name]
        assert result["rows"] and result["policy"]["basis_edges"]
        assert result["policy"]["counts"]["fact"] > 0
        assert result["status"] == "recorded_unverified"
    assert queries._ok([{"edge": "missing"}])["status"] == "no_supported_answer"


def test_candidate_dependency_is_not_a_custody_path(graph):
    g = copy.deepcopy(graph)
    try:
        queries.use_graph(g)
        original = queries.q_manuscripts_preserving_arius()["rows"]
        key = next(e["id"] for e in g["edges"] if e["p"] == "transmitsWork" and e["id"] in original[0]["source_edges"])
        target = next(e for e in g["edges"] if e["id"] == key)
        target["assertion_mode"] = "model_inferred_candidate"
        queries.use_graph(g)
        reduced = queries.q_manuscripts_preserving_arius()
        expected = [row for row in original if key not in row["source_edges"]]
        assert expected and reduced["rows"] == expected
        assert key not in reduced["policy"]["basis_edges"]
        g["edges"].remove(target)
        queries.use_graph(g)
        assert queries.q_manuscripts_preserving_arius() == reduced
        g["edges"].append(dict(target, id="test.new.path", assertion_mode="asserted_by_source"))
        queries.use_graph(g)
        assert len(queries.q_manuscripts_preserving_arius()["rows"]) == len(original)
    finally:
        queries.reset()


def test_generated_bounds_must_match_pinned_archive(monkeypatch, tmp_path):
    held = validator._web_bounds(CUSTODY.parents[3])
    monkeypatch.setattr(validator, "_web_bounds", lambda root: held)
    archive = tmp_path / "data/raw/bible/eng-web/usfm/eng-web_usfm.zip"
    archive.parent.mkdir(parents=True)
    archive.write_bytes(b"fixture using verified in-memory bounds")
    path = tmp_path / "data/canonical/scripture/passages/passages.jsonl"
    path.parent.mkdir(parents=True)
    rows = [dict(book=b, chapter=c, verse_end=v) for b, by_ch in held.items() for c, v in by_ch.items()]
    path.write_text("".join(json.dumps(r) + chr(10) for r in rows), encoding="utf8")
    assert validator.verse_index(tmp_path) == held
    next(r for r in rows if r["book"] == "Gen" and r["chapter"] == 1)["verse_end"] = 999
    path.write_text("".join(json.dumps(r) + chr(10) for r in rows), encoding="utf8")
    assert validator.verse_index(tmp_path) is None



def test_topic_and_candidate_edges_cannot_create_opposition(graph):
    g = copy.deepcopy(graph)
    left = "thesis.nicaea_318_bishops"
    right = "thesis.nicaea_more_than_250_bishops"
    try:
        for mode, expected in [(None, "tradition_only"), ("model_inferred_candidate", "tradition_only"),
                               ("asserted_by_source", "disputed")]:
            if mode:
                edge = dict(next(e for e in g["edges"] if e["p"] == "hasSubject" and e["s"] == left),
                            p="tensionsWith", s=left, o=right, id="test.explicit.opposition", assertion_mode=mode)
                g["edges"] = [e for e in g["edges"] if e["id"] != edge["id"]] + [edge]
            queries.use_graph(g)
            result = queries.q_nicaea_number_of_bishops()
            assert len(result["rows"]) == 2 and result["status"] == expected
            assert bool(result["policy"]["conflicts"]) == (expected == "disputed")
    finally:
        queries.reset()
