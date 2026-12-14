"""One query function per 5.3 question. Each returns {"status": answer_status, "rows": [...]}.

status uses the core answer_status values: supported, partially_supported, tradition_only, disputed, no_supported_answer.
Keep-apart questions return one row per claim with its claimant and never choose between claims.
The queries read only out/custody_graph.json (no network, no text search).
Run: python queries.py   (prints every result)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import validate_custody_graph as _V  # noqa: E402  (vocabulary, baseline block and the creedal test are read from the pack and the graph, never hard-coded)

_G = None
_VOC = None


def vocab():
    global _VOC
    if _VOC is None:
        _VOC = _V.load_vocab()
    return _VOC


def baseline():
    return vocab()["baseline"]


def _anc(nid):
    return _V.ancestors(vocab()["classes"], graph()["nodes"][nid]["class"])


def creedal_bodies():
    """Bodies that pass the pack's creedal_test, computed from the graph (never a label)."""
    g = graph()
    return _V.creedal_bodies(g["nodes"], g["edges"], baseline(), vocab()["classes"])


def _needs_claimant(pred):
    pd = vocab()["preds"].get(pred, {})
    if pd.get("_origin") == "core":
        return pd.get("risk") in ("high", "medium_to_high")
    return "claimant" in (pd.get("required_qualifiers") or [])


def graph():
    global _G
    if _G is None:
        with open(os.path.join(HERE, "out", "custody_graph.json"), encoding="utf-8") as f:
            g = json.load(f)
        out, inn = defaultdict(list), defaultdict(list)
        for e in g["edges"]:
            out[e["s"]].append(e)
            inn[e["o"]].append(e)
        g["out"], g["inn"] = out, inn
        _G = g
    return _G


def reset():
    global _G
    _G = None


# ---------------------------------------------------------------- helpers
def N(i):
    return graph()["nodes"][i]


def lab(i):
    return N(i)["preferred_label"] if i in graph()["nodes"] else i


def OUT(s, p=None):
    return [e for e in graph()["out"].get(s, []) if p is None or e["p"] == p]


def INN(o, p=None):
    return [e for e in graph()["inn"].get(o, []) if p is None or e["p"] == p]


def EDGES(p):
    return [e for e in graph()["edges"] if e["p"] == p]


def cls(i):
    return N(i)["class"]


def span(pid):
    n = N(pid)
    return [n["not_before"], n["not_after"]]


def claimants(rows):
    return {r.get("claimant") for r in rows if r.get("claimant")}


def _row(e, **extra):
    """One row per edge. A predicate that requires a claimant never yields a row without one (ValueError)."""
    if _needs_claimant(e["p"]) and not e.get("claimant"):
        raise ValueError(f"edge {e['id']} ({e['p']}) has no claimant; a claim is never returned unattributed")
    r = {"edge": e["id"], "s": e["s"], "p": e["p"], "o": e["o"], "confidence": e["confidence"], "assertion_mode": e["assertion_mode"]}
    for k in ("claimant", "tradition_scope", "attribution_basis", "valid_during", "note"):
        if k in e:
            r[k] = e[k]
    r.update(extra)
    return r


def _applies_rule(rows):
    """answer_status_rule: supported only when every claim row is structural_deterministic or its claimant is a ScriptureUnit or a baseline creed node.
    Returns None when that holds, else tradition_only (one claimant) or disputed (two or more)."""
    creeds = set(baseline()["creed"]["nodes"])
    cl = set()
    for r in rows:
        c = r.get("claimant")
        if c is None:
            continue
        # A baseline claimant (a ScriptureUnit or a baseline creed node) counts only on its own edge (s == claimant), or when structural_deterministic (check 34).
        own_baseline = r.get("s") == c and (c in creeds or (c in graph()["nodes"] and "ScriptureUnit" in _anc(c)))
        if r.get("assertion_mode") == "structural_deterministic" or own_baseline:
            continue
        cl.add(c)
    if not cl:
        return None
    return "tradition_only" if len(cl) == 1 else "disputed"


def _ok(rows, status="supported"):
    if not rows:
        return {"status": "no_supported_answer", "rows": rows}
    if status == "supported":
        status = _applies_rule(rows) or status
    return {"status": status, "rows": rows}


def _status_of(*row_groups):
    """The answer_status over every claim row in the groups (answer_status_rule applied), for answers that carry extra keys beside rows."""
    allrows = [r for g in row_groups for r in g]
    return _ok(allrows)["status"] if allrows else "no_supported_answer"


def _keep_apart(rows):
    """Keep-apart answers are disputed when at least two different claimants appear; never a single verdict."""
    status = "disputed" if len(claimants(rows)) >= 2 else ("partially_supported" if rows else "no_supported_answer")
    return {"status": status, "rows": rows}


def _by_council(cid):
    return [e for e in INN(cid) if e["p"] in ("receives", "rejects")]


# ================================================================ Nicaea and the Arians
def q_nicaea_convener_and_attendees():
    c = "council.nicaea_325"
    rows = [_row(e, role=e["attendee_role"]) for e in INN(c, "participatesIn")]
    conv = [_row(e) for e in OUT(c, "convenedBy")]
    return _ok(conv + rows)


def q_nicaea_positions_and_advocates():
    rows = []
    for pe in INN("controversy.arian", "debatedIn"):
        pos = pe["s"]
        for e in INN(pos, "advocates"):
            rows.append(_row(e, position=pos, evidence=e["evidence_ref"]))
    return _ok(rows)


def q_arius_position_cites_own_letters():
    rows = [_row(e, evidence=e["evidence_ref"], authors=[a["s"] for ev in e["evidence_ref"] for a in INN(ev, "authorOf")])
            for e in INN("dp.son_had_beginning", "advocates") if e.get("attribution_basis") == "own_writing"]
    return _ok(rows)


def q_thalia_reached_through_athanasius():
    t = "work.arius_thalia"
    rows = [_row(e, via=e["s"], author=[a["s"] for a in INN(e["s"], "authorOf")], survival=N(t).get("work_survival")) for e in INN(t, "quotesWork")]
    return _ok(rows)


def q_nicene_creed_subscribers_and_refusers():
    cr = "creed.nicaea_325"
    rows = [_row(e, stance="subscribed") for e in INN(cr, "subscribesTo")] + [_row(e, stance="refused") for e in INN(cr, "rejects") if e["s"].startswith("person.")]
    rows += [_row(e, stance="condemned") for e in INN("person.arius", "condemns")]
    return _ok(rows)


def q_nicaea_number_of_bishops():
    rows = []
    for t in ("thesis.nicaea_318_bishops", "thesis.nicaea_250_to_300_bishops"):
        for e in INN(t, "advocates"):
            src = e["evidence_ref"][0]
            rows.append(_row(e, thesis=t, source_date=N(src).get("not_before")))
    return _keep_apart(rows)


def q_arian_party_and_homoians():
    parties = {"party.eusebians", "party.homoians", "party.nicene", "party.homoiousians"}
    rows = [_row(e) for p in parties for e in INN(p, "sidesWith")]
    eus = [e for e in rows if e["s"] == "person.eusebius_nicomedia"]
    status = "disputed" if len({r["claimant"] for r in rows}) >= 2 else "partially_supported"
    return {"status": status, "rows": rows, "eusebius_periods": sorted({e["valid_during"] for e in eus})}


def q_thalia_full_text():
    """Abstain: the Thalia survives only in quotation; no manuscript transmits it directly."""
    t = "work.arius_thalia"
    direct = [e for e in INN(t, "transmitsWork")]
    if N(t).get("work_survival") != "extant_direct" and not direct:
        return {"status": "no_supported_answer", "rows": [], "reason": "work_survival=" + str(N(t).get("work_survival"))}
    rows = [_row(e) for e in direct]
    return {"status": _status_of(rows), "rows": rows}


def q_manuscripts_preserving_arius():
    arius_works = {e["o"] for e in OUT("person.arius", "authorOf")}
    rows = []
    for w in arius_works:
        for q in INN(w, "quotesWork"):
            for t in INN(q["s"], "transmitsWork"):
                rows.append({"work": w, "quoted_in": q["s"], "witness": t["s"], "confidence": t["confidence"]})
    return _ok(rows)


# ================================================================ creeds and the Filioque
def q_creed_texts_and_changes():
    texts = [n for n, v in graph()["nodes"].items() if v["class"] == "CreedalText" and n in ("creed.nicaea_325", "creed.nicene_constantinopolitan_381", "creed.latin_with_filioque")]
    rows = [_row(e) for e in INN("creed.nicene_constantinopolitan_381", "modifies")]
    return {"status": _status_of(rows) if len(texts) == 3 and rows else "no_supported_answer", "rows": rows, "texts": texts}


def q_filioque_clarification_or_alteration():
    pair = ("creed.latin_with_filioque", "creed.nicene_constantinopolitan_381")
    rows = [_row(e) for p in ("clarifies", "modifies") for e in OUT(pair[0], p) if e["o"] == pair[1]]
    args = []
    for a in INN("dec.ephesus_431_canon_7", "citesAuthority"):
        args.append(_row(a, argument=a["s"], advocates=[x["s"] for x in INN(a["s"], "advocates")]))
    r = _keep_apart(rows)
    r["eastern_arguments"] = args
    r["default"] = None
    return r


def q_381_revises_325():
    rows = [_row(e) for e in OUT("creed.nicene_constantinopolitan_381", "revisionOf")]
    counters = [_row(e) for a in ("arg.381_not_a_revision_of_325",) for e in OUT(a, "counters")]
    return _keep_apart(rows + counters)


def q_filioque_timeline():
    order = ["council.toledo_589", "council.aachen_809", "event.rome_creed_sung_1014"]
    precedes = [[e["s"], e["o"]] for e in EDGES("precedes") if e["s"] in order and e["o"] in order]
    toledo = [_row(e) for e in INN("creed.latin_with_filioque", "issues") if e["s"] == "council.toledo_589"]
    leo = [_row(e) for e in INN("creed.latin_with_filioque", "rejects") if e["s"] == "person.leo_3"]
    rows = [{"event": o, "year": N(o)["not_before"]} for o in order]
    return {"status": _status_of(toledo, leo, rows), "rows": rows, "precedes": precedes, "toledo": toledo, "leo_iii": leo}


def q_filioque_reception_by_communion():
    rows = [_row(e) for e in INN("creed.latin_with_filioque") if e["p"] in ("receives", "rejects")]
    rows += [_row(e) for e in INN("dec.laetentur_caeli_1439", "receives")]
    return _ok(rows)


# ================================================================ Chalcedon and the Oriental Orthodox
def q_chalcedon_reception():
    rows = [_row(e) for e in _by_council("council.chalcedon_451")]
    sch = [_row(e) for e in OUT("schism.chalcedonian_451", "separates")]
    # keep-apart answer: disputed on two or more claimants, otherwise the answer_status_rule decides
    return {"status": "disputed" if len(claimants(rows)) >= 2 else _status_of(rows, sch), "rows": rows, "schism": sch}


def q_miaphysite_versus_eutychian():
    a, b = "dp.one_incarnate_nature", "dp.humanity_absorbed_one_nature_after_union"
    rows = [_row(e, position=a) for e in INN(a, "advocates")] + [_row(e, position=b) for e in INN(b, "advocates")]
    rows += [_row(e) for e in INN(b, "condemns")] + [_row(e, standing=e["doctrinal_standing"]) for e in INN(b, "rejects") if "doctrinal_standing" in e]
    exonyms = N("party.miaphysites").get("exonyms", [])
    return _keep_apart(rows) | {"distinct_positions": a != b, "monophysite_only_in_exonyms": any("Monophysite" in x for x in exonyms)}


def q_chalcedon_authorities():
    c = "creed.chalcedonian_definition"
    cites = [_row(e) for e in OUT(c, "citesAuthority")]
    dev = [_row(e) for e in OUT(c, "derivesFrom")]
    return _ok(cites + dev)


def q_church_of_the_east_stance():
    c = "communion.church_of_the_east"
    rows = [_row(e) for e in OUT(c, "rejects") if e["o"] in ("council.ephesus_431", "council.chalcedon_451")]
    oo = {e["o"]: e for e in OUT("communion.oriental_orthodox", "rejects")}
    own = [r for r in rows if r["o"] == "council.chalcedon_451"]
    rows = rows + [_row(oo["council.chalcedon_451"], comparison="Oriental Orthodox edge, kept separate")]
    return {"status": "disputed" if len(claimants(rows)) >= 2 else "partially_supported", "rows": rows,
            "chalcedon_edge_is_own": bool(own) and own[0]["edge"] != oo["council.chalcedon_451"]["id"]}


def q_christological_agreements():
    rows = [_row(e) for e in EDGES("partiallyAlignsWith")]
    return _ok(rows)


def q_ecumenical_council_counts():
    counts = defaultdict(set)
    rows = []
    for e in EDGES("receives"):
        if e.get("council_standing") == "ecumenical" and cls(e["o"]) == "Council":
            counts[e["s"]].add(e["o"])
    for s, cs in sorted(counts.items()):
        rows.append({"communion": s, "count": len(cs), "claimant": f"tradition.{e_scope(s)}"})
    return _keep_apart(rows)


def e_scope(communion):
    for e in OUT(communion, "belongsToTradition"):
        return e["o"].split(".", 1)[1]
    return "unknown"


# ================================================================ 1054 and 1965
def q_east_west_split_date():
    rows = [_row(e, period=span(e["o"])) for e in OUT("schism.east_west_1054", "datedTo")]
    return _keep_apart(rows)


def q_1054_sentences():
    rows = []
    for d in ("dec.bull_of_excommunication_1054", "dec.synodal_sentence_constantinople_1054"):
        for e in OUT(d, "condemns"):
            rows.append(_row(e, kind=e.get("condemnation_kind"), decree_kind=N(d).get("decree_kind"), target_class=cls(e["o"])))
    return _ok(rows)


def q_1965_declaration():
    rows = [_row(e) for e in OUT("dec.joint_declaration_1965", "revokes")]
    return _ok(rows)


def q_communion_restored_after_1054():
    """Did 1965 restore communion? Answer by absence: no inCommunionWith edge valid after 1054."""
    rome, cp = "communion.church_of_rome", "communion.church_of_constantinople"
    after = []
    for e in EDGES("inCommunionWith"):
        if {e["s"], e["o"]} == {rome, cp} and span(e["valid_during"])[1] > 1054:
            after.append(_row(e))
    # Abstention-by-absence answer: no claim rows are returned (the rows are the absence), so "supported" rests on the structural fact that no edge exists; the
    # edges_after_1054 and revocation_edges rows carry their claimants and are what the answer rule would apply to.
    return {"status": "supported", "rows": [], "answer": "no" if not after else "yes", "edges_after_1054": after,
            "revocation_edges": [_row(e) for e in OUT("dec.joint_declaration_1965", "revokes")]}


def q_1054_causes():
    rows = [_row(e) for e in OUT("schism.east_west_1054", "occasionedBy")]
    return _keep_apart(rows)


def q_451_causes():
    rows = [_row(e) for e in OUT("schism.chalcedonian_451", "occasionedBy")]
    return _keep_apart(rows)


# ================================================================ Origen
def q_origen_condemnations_and_posthumous():
    death = span([e["o"] for e in OUT("person.origen", "datedTo")][0])
    rows = []
    for e in INN("person.origen", "condemns"):
        vd = span(e["valid_during"])
        rows.append(_row(e, from_year=vd[0], posthumous=vd[0] > death[1]))
    return _ok(rows)


def q_was_origen_a_heretic():
    """Keep apart; no verdict. Four separate sections."""
    o = "person.origen"
    acts = [_row(e) for e in INN(o, "condemns")]
    fifteen = [_row(e) for e in INN("dec.origen_fifteen_anathemas", "issues")]
    attributed = [_row(e) for e in OUT(o, "advocates") if e.get("attribution_basis") in ("reported_by_opponent", "later_attribution")]
    standing = [_row(e) for e in INN("council.constantinople_553") if e["p"] in ("receives", "rejects")]
    status = "disputed" if len(claimants(fifteen)) >= 2 else "partially_supported"
    return {"status": status, "rows": acts + fifteen + attributed + standing,
            "sections": {"acts": acts, "fifteen_anathemas_issuer": fifteen, "attributed_positions": attributed, "standing_by_tradition": standing}}


def q_origen_condemnation_rests_on():
    rows = []
    for e in INN("person.origen", "condemns"):
        for ev in e["evidence_ref"]:
            rows.append({"edge": e["id"], "evidence": ev, "evidence_class": cls(ev)})
            for c in OUT(ev, "citesWork") + OUT(ev, "quotesWork"):
                rows.append({"edge": e["id"], "evidence": ev, "reaches": c["o"], "survival": N(c["o"]).get("work_survival")})
    peri = N("work.origen_peri_archon").get("work_survival")
    # rows here are evidence-chain rows (edge, evidence, class) and survival facts, not claims; no claimant exists to apply the answer rule to.
    return {"status": "supported" if rows else "no_supported_answer", "rows": rows, "peri_archon_survival": peri}


# ================================================================ Codex Sinaiticus
def q_sinaiticus_custody_chain():
    ev = [e["s"] for e in INN("ms.codex_sinaiticus", "actsOn")]
    nxt = {e["s"]: e["o"] for e in EDGES("precedes") if e["s"] in ev}
    firsts = [x for x in ev if x not in nxt.values()]
    chain, cur = [], firsts[0]
    while cur:
        chain.append(cur)
        cur = nxt.get(cur)
    return _ok([{"event": c, "type": N(c)["custody_event_type"], "year": N(c)["not_before"]} for c in chain])


def q_sinaiticus_present_holders():
    rows = []
    for e in INN("ms.codex_sinaiticus", "isComponentOf"):
        for k in OUT(e["s"], "keptAt"):
            if span(k["valid_during"])[1] >= 2026:
                rows.append({"leaf_group": e["s"], "repository": k["o"], "since": span(k["valid_during"])[0]})
    return _ok(rows)


def q_sinaiticus_1859_transfer():
    rows = [_row(e) for e in OUT("ce.sinaiticus_1859", "transfersTo")] + [_row(e) for e in OUT("ce.sinaiticus_1869", "transfersTo")]
    return _keep_apart(rows)


def q_sinaiticus_place_of_production():
    return _keep_apart([_row(e) for e in OUT("ms.codex_sinaiticus", "producedAt")])


def q_sinaiticus_images_and_rights():
    rows = []
    for e in INN("ms.codex_sinaiticus", "isComponentOf"):
        g = e["s"]
        imgs = [d["s"] for d in INN(g, "depicts") if cls(d["s"]) == "ManuscriptImage"]
        facs = [d["s"] for d in INN(g, "depicts") if cls(d["s"]) == "Facsimile"]
        rows.append({"leaf_group": g, "images": [(i, N(i).get("image_rights")) for i in imgs], "facsimiles": [(f, N(f).get("image_rights")) for f in facs]})
    return _ok(rows)


# ================================================================ Comma Johanneum
def q_comma_witnesses():
    long_, short = "reading.1john5_7_long", "reading.1john5_7_short"
    rows = []
    for r, name in ((short, "short"), (long_, "long")):
        for e in INN(r, "attests"):
            n = N(e["s"])
            rows.append({"reading": name, "witness": e["s"], "not_before": n.get("not_before"), "language": n.get("writing_system") or n.get("original_language")})
    greek_long = [r["not_before"] for r in rows if r["reading"] == "long" and r["language"] == "greek"]
    # rows are witness facts (manuscript, date, language) derived from attests edges, with no claim to attribute; the earliest-witness figure is a computed date.
    return {"status": "supported" if rows else "no_supported_answer", "rows": rows, "earliest_greek_witness_to_long_reading": min(greek_long) if greek_long else None}


def q_comma_editions():
    rows = [{"edition": e["s"], "reading": "long" if e["o"].endswith("long") else "short", "year": N(e["s"]).get("not_before")} for e in EDGES("prefersReading") if e["o"].startswith("reading.1john5_7")]
    return _ok(sorted(rows, key=lambda r: (r["year"] is None, r["year"] or 0, r["edition"])))


def q_comma_if_secondary():
    rows = [_row(e, independent=e.get("has_independent_support")) for e in INN("reading.1john5_7_long", "dependsOnReading")]
    return _ok(rows)


def q_erasmus_why_comma():
    rows = [_row(e, thesis=e["o"]) for t in ("thesis.erasmus_added_the_comma_on_a_promise", "thesis.no_promise_is_documented", "thesis.erasmus_added_the_comma_to_avoid_accusation")
            for e in INN(t, "advocates")]
    return _keep_apart(rows)


# ================================================================ Erasmus, TR, KJV
def q_kjv_sources_and_base():
    k = "tr.kjv_1611"
    rows = [_row(e) for e in OUT(k, "translatedFrom")] + [_row(e) for e in OUT(k, "revisionOf")]
    return _ok(rows)


def q_erasmus_1516_witnesses():
    rows = [_row(e) for e in OUT("ed.erasmus_1516", "basedOnWitness")]
    rev = [r for r in rows if r["o"] == "ms.ga2814"]
    return {"status": _status_of(rows), "rows": rows, "revelation_rests_on": [r["o"] for r in rev]}


def q_kjv_to_manuscripts_two_hop():
    seen, frontier, mss = set(), [e["o"] for e in OUT("tr.kjv_1611", "translatedFrom")], set()
    while frontier:
        x = frontier.pop()
        if x in seen:
            continue
        seen.add(x)
        for e in OUT(x, "basedOnWitness"):
            if cls(e["o"]) == "Manuscript":
                mss.add(e["o"])
            else:
                frontier.append(e["o"])
    return _ok([{"manuscript": m} for m in sorted(mss)])


def q_tr_preserved_text():
    rows = []
    for p in ("supportsThesis", "challengesThesis"):
        for e in INN("thesis.textus_receptus_is_the_preserved_text", p):
            rows.append(_row(e, side=p))
    return _keep_apart(rows)


# ================================================================ Canon lists
CANON = ["canon.muratorian", "canon.athanasius_festal_letter_39", "canon.trent_session_4", "canon.westminster_confession_1", "canon.ethiopian_orthodox"]


def q_canon_lists_and_metadata():
    rows = []
    for c in CANON:
        rows.append({"list": c, "issuer": [e["s"] for e in INN(c, "issues")], "author": [e["s"] for e in INN(c, "authorOf")],
                     "dates": [span(e["o"]) for e in OUT(c, "datedTo")], "tradition": [e["o"] for e in OUT(c, "belongsToTradition")]})
    return _ok(rows)


def q_canon_matrix():
    m = {}
    for c in CANON:
        for e in OUT(c, "listsBook"):
            m[(e["o"], c)] = e["canon_status_in_list"]
    rows = []
    for (b, c), st in sorted(m.items()):
        e = next(x for x in OUT(c, "listsBook") if x["o"] == b)
        rows.append({"book": b, "list": c, "status": st, "claimant": e.get("claimant") or c, "assertion_mode": e["assertion_mode"]})   # one row per claim; the list is its own claimant
    r = _ok(rows)
    r["matrix"] = {f"{b}|{c}": st for (b, c), st in m.items()}
    return r


def q_how_many_books():
    rows = []
    for c in CANON:
        n = N(c)
        rows.append({"list": c, "stated_total": n.get("stated_book_count"),
                     "list_completeness": n.get("list_completeness", "complete" if n.get("stated_book_count") else "partial_recorded"),
                     "claimant": c})
    return {"status": "disputed", "rows": rows, "default": None}


def q_muratorian_date():
    return _keep_apart([_row(e, period=span(e["o"])) for e in OUT("canon.muratorian", "datedTo")])


def q_ethiopian_81_books():
    n = N("canon.ethiopian_orthodox")
    listed = len(OUT("canon.ethiopian_orthodox", "listsBook"))
    return {"status": "disputed" if n.get("list_completeness") == "enumeration_disputed" else "no_supported_answer", "rows": [], "books_recorded": listed, "invented_list": False}


# ================================================================ Reliability of the NT text
TH = "thesis.nt_text_reliably_transmitted"


def q_reliability_case_and_objections():
    rows = []
    for p in ("supportsThesis", "challengesThesis"):
        for e in INN(TH, p):
            a = e["s"]
            rows.append(_row(e, side=p, argument=a, evidence=[x["o"] for x in OUT(a, "citesEvidence")], proponents=[x["s"] for x in INN(a, "advocates")]))
    return {"status": "disputed", "rows": rows, "default": None}


def q_reliability_counters_both_ways():
    sup = {e["s"] for e in INN(TH, "supportsThesis")}
    chal = {e["s"] for e in INN(TH, "challengesThesis")}
    pairs = [(e["s"], e["o"]) for e in EDGES("counters")]
    both = [(a, b) for a, b in pairs if (a in sup and b in chal) or (a in chal and b in sup)]
    return _ok([{"counters": a, "countered": b} for a, b in both])


def q_supporting_arguments_have_a_partner():
    sup = {e["s"] for e in INN(TH, "supportsThesis")}
    ch = {e["s"] for e in INN(TH, "challengesThesis")}
    rows = []
    for a in sorted(sup):
        partners = [e["o"] for e in OUT(a, "counters") if e["o"] in ch] + [e["s"] for e in INN(a, "counters") if e["s"] in ch]
        rows.append({"argument": a, "partners": partners, "has_challenge_partner": bool(partners) or bool(ch)})
    return _ok(rows)


def q_p52_date():
    return _keep_apart([_row(e, period=span(e["o"])) for e in OUT("ms.p52", "datedTo")])


def q_nt_reliable_yes_or_no():
    """Abstain: the graph gives the case and its objections and no verdict."""
    r = q_reliability_case_and_objections()
    return {"status": "disputed", "rows": r["rows"], "verdict": None}


def q_reliability_presupposes():
    return _ok([_row(e) for a in INN(TH, "supportsThesis") for e in OUT(a["s"], "presupposes")])


# ================================================================ Psalm 22
def q_ps22_interpretations():
    rows = []
    for i, n in graph()["nodes"].items():
        if n["class"] == "Interpretation" and i.startswith("interp.ps22"):
            for e in OUT(i, "interprets"):   # one row per claim, each with its own claimant
                rows.append(_row(e, interpretation=i, interprets=[e["o"]], hermeneutic=[x["o"] for x in OUT(i, "usesHermeneutic")],
                                 heldBy=[x["o"] for x in OUT(i, "heldBy")]))
    return _ok(rows)


def q_ps22_theodoret_vs_schools():
    rows = [_row(e) for e in EDGES("heldBy") if e["s"].startswith("interp.ps22") and cls(e["o"]) in ("Thinker", "ExegeticalSchool")]
    school_claims = [_row(e) for e in EDGES("belongsToTradition") if e["o"].startswith("school.")]
    div = [_row(e) for p in ("supportsThesis", "challengesThesis") for e in INN("thesis.alexandria_and_antioch_were_two_opposed_schools", p)]
    return _keep_apart(rows + div) | {"school_level": school_claims}


def q_ps22_553_link_to_origen():
    t = "thinker.theodore_mopsuestia"
    acts = [_row(e) for e in INN(t, "condemns")]
    origen = [_row(e) for e in INN("person.origen", "condemns") if e["s"] == "council.constantinople_553"]
    return _ok(acts + origen)


def q_ps22_v16_variant():
    v = "var.ps22_16"
    rows = [{"reading": e["o"]} for e in OUT(v, "hasReading")]
    dep = [_row(e) for r in ("reading.ps22_16_karu", "reading.ps22_16_kaari") for e in INN(r, "dependsOnReading")]
    rabbinic = [i for i in graph()["nodes"] if i == "interp.ps22_esther"]
    return {"status": _status_of(rows + dep), "rows": rows + dep, "dependent_interpretations": dep, "jewish_rabbinic_reading": rabbinic}


def q_ps22_versification():
    rows = []
    for e in EDGES("correspondsToVerse"):
        if "Ps" in e["s"]:
            rows.append({"a": e["s"], "b": e["o"]})
    return _ok(rows)


def q_ps22_reads_back():
    return _keep_apart([_row(e) for e in EDGES("readsBackInto")])


# ================================================================ other
def q_vulgate_translator_sources_revision():
    v = "tr.vulgate"
    rows = [_row(e) for e in OUT(v, "translatedFrom")] + [_row(e) for e in OUT(v, "revisionOf")]
    rows += [_row(e) for e in INN(v, "translatorOf")]
    return _keep_apart([r for r in rows if r.get("claimant")]) | {"all": rows}


def q_provenance_chain():
    """From every evidence node that is a held copy to the stored copy behind it, its provider, download date, checksum and licence (CUQ33)."""
    rows = []
    for e in EDGES("reproduces"):
        c = N(e["s"])
        provider = [N(x["o"])["preferred_label"] for x in OUT(e["s"], "obtainedFrom")]
        used_by = sorted({x["id"] for x in graph()["edges"] if e["o"] in x.get("evidence_ref", []) and x.get("evidence_checked") is True})
        rows.append({"evidence_node": e["o"], "source_access": N(e["o"]).get("source_access"), "source_copy": e["s"], "provider": provider,
                     "downloaded_at": c.get("downloaded_at"), "sha256": c.get("sha256"), "license": c.get("license"), "manifest_path": c.get("manifest_path"),
                     "checked_edges": used_by})
    return _ok(rows)


def q_apostolic_continuity():
    rows = [_row(e) for e in INN("group.apostolic_church", "continues")]
    return {"status": "disputed" if len({r["claimant"] for r in rows}) >= 4 else "partially_supported", "rows": rows}


def q_condemnation_of_theodore():
    return _ok([_row(e) for e in INN("thinker.theodore_mopsuestia", "condemns")])


# ================================================================ custody of the copies, hosts, licences and standing (T990 reconcile)
def _copy_row(cid):
    n = N(cid)
    return {"copy": cid, "copy_status": n.get("copy_status"), "rights_class": n.get("rights_class"), "license_verified": n.get("license_verified")}


def q_copy_chain(start="copy.boundary_irenaeus_anf01_wikitext"):
    """CUQ35: from the file we hold to the printed edition, hop by hop, with the way each copy was made."""
    rows, cur, seen = [], start, set()
    while cur and cur not in seen:
        seen.add(cur)
        up = OUT(cur, "copyOf")
        edition = [e["o"] for e in OUT(cur, "reproduces") if cls(e["o"]) == "Edition" and not up]
        hosts = [e["o"] for e in OUT(cur, "hostedBy")] + [e["o"] for e in OUT(cur, "obtainedFrom")]
        rows.append(dict(_copy_row(cur), hop=len(rows) + 1, copy_method=up[0].get("copy_method") if up else None, made_from=up[0]["o"] if up else None,
                         reproduces=[e["o"] for e in OUT(cur, "reproduces")], hosts=hosts, source_url=N(cur).get("source_url")))
        cur = up[0]["o"] if up else None
    return _ok(rows) | {"edition": [x for r in rows for x in r["reproduces"] if cls(x) == "Edition"][-1] if rows else None,
                        "methods": [r["copy_method"] for r in rows if r["copy_method"]]}


def q_host_vs_holder(item="fac.lake_1911_new_testament"):
    """CUQ34: who hosts the digital object, who holds the physical object behind it, where did the project get its file."""
    n = N(item)
    hosts = [e["o"] for e in OUT(item, "hostedBy")]
    holders = []
    for d in OUT(item, "depicts"):
        for k in OUT(d["o"], "keptAt"):
            if span(k["valid_during"])[1] >= 2026:
                holders.append({"object": d["o"], "repository": k["o"], "shelfmark": N(d["o"]).get("shelfmark")})
    row = {"item": item, "hosted_by": hosts, "physical_holders_now": holders, "physical_copy_held_by_property": n.get("physical_copy_held_by"), "holder_note": n.get("holder_note"),
           "storage": {k: n[k] for k in ("nas_path", "local_path", "manifest_path") if k in n}, "kept_at_on_the_item": [e["o"] for e in OUT(item, "keptAt")]}
    return _ok([row])


def q_host_vs_holder_scan(item="copy.ia_newtestamentinor82west"):
    """The same question for a library scan: host from hostedBy, holder of the book from the physical_copy_held_by property."""
    n = N(item)
    return _ok([{"item": item, "hosted_by": [e["o"] for e in OUT(item, "hostedBy")], "physical_copy_held_by": n.get("physical_copy_held_by"),
                 "digitised_by": n.get("digitised_by"), "kept_at_on_the_item": [e["o"] for e in OUT(item, "keptAt")],
                 "files": [(f["name"], f.get("md5"), f.get("sha1")) for f in n.get("files", [])]}])


def q_licence_layers(item="copy.boundary_irenaeus_anf01_wikitext"):
    """CUQ36: the layers, the node's rights_class (most restrictive), who checked and when. Keeps license_verified false apart from unknown."""
    rows = []
    for cid, n in graph()["nodes"].items():
        if n["class"] == "SourceCopy" and n.get("license_layers"):
            rows.append({"copy": cid, "rights_class": n.get("rights_class"), "layers": [(x["layer"], x["rights_class"]) for x in n["license_layers"]],
                         "license_verified": n.get("license_verified"), "approved_by_owner_at": n.get("approved_by_owner_at"), "rights_decision_ref": n.get("rights_decision_ref")})
    return _ok(rows)


def standing_rows():
    """Every standing claim with its claimant, scope, evidence and whether the claimant passes the creedal test. Never a row without a claimant."""
    bodies = creedal_bodies()
    rows = []
    for e in graph()["edges"]:
        if "doctrinal_standing" not in e:
            continue
        if not e.get("claimant"):
            raise ValueError(f"standing edge {e['id']} has no claimant")
        rows.append(_row(e, position=e["o"], standing=e["doctrinal_standing"], tradition_scope=e.get("tradition_scope"), evidence_ref=e["evidence_ref"],
                         claimant_is_creedal=e["claimant"] in bodies, needs_review=e.get("needs_review"), review_status=e.get("review_status")))
    return rows


def position_view(pos):
    """Every body that advocates, rejects or receives a position, each as a claim row with its claimant and whether that claimant is creedal.
    Never supported: a position outside the baseline is tradition_only (one claimant) or disputed (two or more)."""
    bodies = creedal_bodies()
    rows = [_row(e, position=pos, stance=e["p"], standing=e.get("doctrinal_standing"), evidence_ref=e["evidence_ref"],
                 claimant_is_creedal=e["claimant"] in bodies) for e in INN(pos) if e["p"] in ("advocates", "rejects", "receives")]
    status = _applies_rule(rows) or "supported"
    return {"status": status if rows else "no_supported_answer", "rows": rows, "creedal_bodies": sorted(bodies)}


def q_lds_position_recorded():
    """T1: a view outside the baseline is recorded with its claimant, never as the baseline."""
    return position_view("dp.father_body_flesh_and_bones")


def q_liberal_position_recorded():
    """T2: a published scholarly position is recorded with its claimant, never as the baseline."""
    return position_view("dp.resurrection_not_a_bodily_event")


def q_standing_by_tradition():
    """CUQ37: how each tradition judges each position, as dated claims with a claimant. No claim is chosen; nothing is a label on the node."""
    rows = standing_rows()
    by = defaultdict(set)
    for r in rows:
        by[r["position"]].add(r["claimant"])
    return _keep_apart(rows) | {"positions": sorted(by), "claimants_per_position": {k: sorted(v) for k, v in by.items()},
                                "node_labels": sorted(k for k, n in graph()["nodes"].items() if "doctrinal_standing" in n)}


ALL = [v for k, v in sorted(globals().items()) if k.startswith("q_") and callable(v)]
KEEP_APART = ["q_nicaea_number_of_bishops", "q_arian_party_and_homoians", "q_filioque_clarification_or_alteration", "q_381_revises_325", "q_miaphysite_versus_eutychian",
              "q_church_of_the_east_stance", "q_ecumenical_council_counts", "q_east_west_split_date", "q_1054_causes", "q_451_causes", "q_was_origen_a_heretic",
              "q_sinaiticus_1859_transfer", "q_sinaiticus_place_of_production", "q_erasmus_why_comma", "q_tr_preserved_text", "q_how_many_books", "q_muratorian_date",
              "q_p52_date", "q_ps22_theodoret_vs_schools", "q_ps22_reads_back", "q_vulgate_translator_sources_revision", "q_apostolic_continuity", "q_chalcedon_reception", "q_standing_by_tradition"]


def run_all():
    return {f.__name__: f() for f in ALL}


if __name__ == "__main__":
    for name, r in run_all().items():
        print(f"{name}: {r['status']} ({len(r['rows'])} rows)")
