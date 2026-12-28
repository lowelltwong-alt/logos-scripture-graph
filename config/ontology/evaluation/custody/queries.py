"""One query function per 5.3 question. Each returns {"status": answer_status, "rows": [...]}.

Every status comes from answer_policy (one policy for every query): supported, attributed, tradition_only, disputed, pending_owner_confirmation,
candidate_only, no_supported_answer, no_evidence, explicit_denial, recorded_unverified (round 3: only unclaimed fact rows, not all quote-verified:
recorded from recalled or unverified sources, not a supported answer; carries recorded_unverified_fact_rows). Keep-apart questions return one row per claim with its claimant and never choose between
claims; they are disputed only when two rows make incompatible assertions, never because two claimants appear.
The queries read only out/custody_graph.json (no network, no text search).
Run: python queries.py   (prints every result)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import answer_policy as AP  # noqa: E402
import validate_custody_graph as _V  # noqa: E402  (vocabulary, baseline block and the creedal test are read from the pack and the graph, never hard-coded)

_G = None
_POL = None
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
    """Bodies whose creedal state is confirmed (owner_confirmed_bodies AND the creedal-test edge). Pending bodies are not included."""
    return {b for b, st in policy().states.items() if st == "confirmed"}   # a pending body is not a creedal credential


def _needs_claimant(pred):
    pd = vocab()["preds"].get(pred, {})
    if pd.get("_origin") == "core":
        return pd.get("risk") in ("high", "medium_to_high")
    return "claimant" in (pd.get("required_qualifiers") or [])


def graph():
    global _G
    if _G is None:
        with open(os.path.join(HERE, "out", "custody_graph.json"), encoding="utf-8") as f:
            use_graph(json.load(f))
    return _G


def use_graph(g, canonical=True):
    """Install a graph dict (the committed file, or a patched copy in a test). canonical=True sorts nodes and edges so the answers cannot depend on the
    order the file lists them in; canonical=False keeps the given order (the permutation test uses it to prove the query code itself is order-free)."""
    global _G, _POL
    g = dict(g)
    g["nodes"] = {k: g["nodes"][k] for k in sorted(g["nodes"])} if canonical else dict(g["nodes"])
    g["edges"] = sorted(g["edges"], key=lambda e: (e["s"], e["p"], e["o"], e["id"])) if canonical else list(g["edges"])
    out, inn = defaultdict(list), defaultdict(list)
    for e in g["edges"]:
        out[e["s"]].append(e)
        inn[e["o"]].append(e)
    g["out"], g["inn"] = out, inn
    _G, _POL = g, None
    return g


def reset():
    global _G, _POL
    _G, _POL = None, None


def policy():
    """The answer policy bound to the installed graph (creedal states come from the validator's creedal_states, never from a label)."""
    global _POL
    if _POL is None:
        g = graph()
        states = _V.creedal_states(g["nodes"], g["edges"], baseline(), vocab()["classes"])
        _POL = AP.Policy(g["nodes"], g["edges"], baseline(), vocab()["classes"], states, _needs_claimant, _V.ancestors, _V.scripture_ids(g["nodes"]))
    return _POL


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


def _backing(traverse, *args):
    """Only asserted relationships can form a path behind a derived result."""
    return [e for e in traverse(*args) if e["assertion_mode"] != "model_inferred_candidate"]


def cls(i):
    return N(i)["class"]


def span(pid):
    n = N(pid)
    return [n["not_before"], n["not_after"]]


def claimants(rows):
    return {r.get("claimant") for r in rows if r.get("claimant")}


ROW_KEYS = ("claimant", "tradition_scope", "attribution_basis", "valid_during", "note", "reception_status", "council_standing", "doctrinal_standing",
            "canon_status_in_list")


def _row(e, **extra):
    """One row per edge, carrying the policy fields (row_status, claimant_creedal_state, claimant_is_creedal, flags). A predicate that requires a claimant
    never yields a row without one (ValueError); a claimant is never synthesised from a list, a tradition or a count."""
    r = {"edge": e["id"], "s": e["s"], "p": e["p"], "o": e["o"], "confidence": e["confidence"], "assertion_mode": e["assertion_mode"]}
    for k in ROW_KEYS:
        if k in e:
            r[k] = e[k]
    policy().annotate(e, r)
    r.update(extra)
    return r


def _lkey(x):
    return json.dumps(x, sort_keys=True, default=str)


def _rowkey(r):
    return json.dumps({k: r.get(k) for k in ("s", "p", "o", "edge", "list", "book", "event", "witness", "manuscript", "copy", "argument")}, sort_keys=True, default=str) + json.dumps(r, sort_keys=True, default=str)


def _result(rows, basis=(), conflict=None, ordered=False, **extra):
    """The one place an answer status is decided: every query calls it. rows are the answer rows; basis are edges the rows were derived from
    (rows without an edge of their own). The status is answer_policy.aggregate over both."""
    rows = [{k: (sorted(v, key=_lkey) if isinstance(v, list) else v) for k, v in r.items()} for r in rows]   # no list inside a row depends on edge order
    rows = rows if ordered else sorted(rows, key=_rowkey)
    pol = policy()
    # Attribute every derived answer to the assertions used in its projection.
    by_id = {e["id"]: e for e in basis}
    if any(pol.by_id.get(key) != e for key, e in by_id.items()):
        raise ValueError("unknown or stale basis edge")
    brows = [_row(by_id[key]) for key in sorted(by_id)]
    status, info = AP.aggregate(pol, rows + brows, conflict)
    if brows:
        info["basis_edges"] = sorted(by_id)
    if not rows:
        status = "no_supported_answer"
    elif brows and status == "supported" and any(r["row_status"] == "candidate_only" for r in brows):
        status = "candidate_only"
    out = {"status": status, "rows": rows, "policy": info}
    if status == "recorded_unverified":
        out["recorded_unverified_fact_rows"] = info["recorded_unverified_fact_rows"]
    out.update(extra)
    return out


def _ok(rows, status=None, basis=(), conflict=None, ordered=False, **extra):
    """status=None lets the policy decide. A status passed in can only lower the answer (no_supported_answer, no_evidence, explicit_denial)."""
    r = _result(rows, basis, conflict, ordered, **extra)
    if status in ("no_supported_answer", "no_evidence", "explicit_denial"):
        r["status"] = status
    return r


def _status_of(*row_groups, basis=(), conflict=None):
    """The answer status over every row in the groups, for answers that carry extra keys beside rows."""
    allrows = [r for g in row_groups for r in g]
    return _result(allrows, basis, conflict)["status"]


def _keep_apart(rows, basis=(), conflict=None, **extra):
    """Keep-apart answers never choose between claims (default is None). The status is the policy's: disputed only when two rows are incompatible
    assertions under comparable scope and time; otherwise tradition_only or whatever the rows earn. The claimants are listed, not counted."""
    r = _result(rows, basis, conflict, keep_apart=True, default=None, **extra)
    return r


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
    for t in ("thesis.nicaea_318_bishops", "thesis.nicaea_more_than_250_bishops"):
        for e in INN(t, "advocates"):
            src = e["evidence_ref"][0]
            rows.append(_row(e, thesis=t, source_date=N(src).get("not_before")))
    return _keep_apart(rows)


def q_arian_party_and_homoians():
    parties = {"party.eusebians", "party.homoians", "party.nicene", "party.homoiousians"}
    rows = [_row(e) for p in parties for e in INN(p, "sidesWith")]
    eus = [e for e in rows if e["s"] == "person.eusebius_nicomedia"]
    return _keep_apart(rows, eusebius_periods=sorted({e["valid_during"] for e in eus}))


def q_thalia_full_text():
    """Abstain: the Thalia survives only in quotation; no manuscript transmits it directly."""
    t = "work.arius_thalia"
    direct = [e for e in INN(t, "transmitsWork")]
    if N(t).get("work_survival") != "extant_direct" and not direct:
        return {"status": "no_supported_answer", "rows": [], "reason": "work_survival=" + str(N(t).get("work_survival"))}
    rows = [_row(e) for e in direct]
    return {"status": _status_of(rows), "rows": rows}


def q_manuscripts_preserving_arius():
    rows, basis = [], []
    for author in _backing(OUT, "person.arius", "authorOf"):
        w = author["o"]
        for q in _backing(INN, w, "quotesWork"):
            for t in _backing(INN, q["s"], "transmitsWork"):
                basis.extend((author, q, t))
                rows.append({"work": w, "quoted_in": q["s"], "witness": t["s"], "confidence": t["confidence"],
                             "source_edges": [author["id"], q["id"], t["id"]]})
    return _ok(rows, basis=basis)


# ================================================================ creeds and the Filioque
def q_creed_texts_and_changes():
    texts = [n for n, v in graph()["nodes"].items() if v["class"] == "CreedalText" and n in ("creed.nicaea_325", "creed.nicene_constantinopolitan_381", "creed.latin_with_filioque")]
    rows = [_row(e) for e in INN("creed.nicene_constantinopolitan_381", "modifies")]
    return {"status": _status_of(rows) if len(texts) == 3 and rows else "no_supported_answer", "rows": rows, "texts": sorted(texts)}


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
    precedes = sorted(([e["s"], e["o"]] for e in EDGES("precedes") if e["s"] in order and e["o"] in order), key=lambda x: (order.index(x[0]), order.index(x[1])))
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
    sch = OUT("schism.chalcedonian_451", "separates")
    return _keep_apart(rows, basis=sch, schism=[_row(e) for e in sch])


def q_miaphysite_versus_eutychian():
    a, b = "dp.one_incarnate_nature", "dp.humanity_absorbed_one_nature_after_union"
    rows = [_row(e, position=a) for e in INN(a, "advocates")] + [_row(e, position=b) for e in INN(b, "advocates")]
    rows += [_row(e) for e in INN(b, "condemns")] + [_row(e, standing=e.get("doctrinal_standing")) for e in INN(b, "rejects")]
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
    return _keep_apart(rows, chalcedon_edge_is_own=bool(own) and own[0]["edge"] != oo["council.chalcedon_451"]["id"])


def q_christological_agreements():
    rows = [_row(e) for e in EDGES("partiallyAlignsWith")]
    return _ok(rows)


def q_ecumenical_council_counts():
    """Per communion, how many councils its own receives edges mark ecumenical. Rows are the edges (each with its own claimant); the counts are computed
    from them and carry no claimant of their own. Edges marking the same council not_binding or local_binding are kept apart from the ecumenical ones."""
    edges = [e for p_ in ("receives", "rejects") for e in EDGES(p_) if e.get("council_standing") and cls(e["o"]) == "Council"]
    rows = [_row(e) for e in edges]
    counts = defaultdict(set)
    for e in edges:
        if e["council_standing"] == "ecumenical" and e["p"] == "receives":
            counts[e["s"]].add(e["o"])
    per = {s: {"count": len(cs), "councils": sorted(cs), "count_scope": "councils this communion's own receives edges mark ecumenical",
               "edges": sorted(e["id"] for e in edges if e["s"] == s and e["council_standing"] == "ecumenical")} for s, cs in sorted(counts.items())}
    return _keep_apart(rows, counts=per)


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


def q_communion_restored_after_1054(year=1965):
    """Was communion between Rome and Constantinople in force in `year` (after 1054)? Tested by interval overlap, not by the end year of an edge.
    yes: an inCommunionWith edge between the two whose valid_during contains the year (and the year is after 1054) and the policy status is supported;
    claimed: such an edge exists but its status is not supported (a claimant's claim, never a bare yes). Candidate edges take no part.
    explicit_denial: no such edge, and excommunication sentences between the sides (condemns, condemnation_kind excommunication) are in force that year:
    valid_during contains the year and no later revokes edge from a decree dated on or before the year has lifted them.
    no_evidence: neither; the graph then says nothing about the year (the 1965 lifting is returned as revocation_edges: it is a revocation, never a restoration)."""
    rome, cp = "communion.church_of_rome", "communion.church_of_constantinople"
    pol = policy()

    def holds(e):
        sp = pol.span(e.get("valid_during"))
        return sp is not None and sp[0] <= year <= sp[1]

    live = lambda e: e["assertion_mode"] != "model_inferred_candidate"   # D6: a candidate edge neither shows communion nor lifts a sentence
    after = [e for e in EDGES("inCommunionWith") if live(e) and {e["s"], e["o"]} == {rome, cp} and holds(e) and year > 1054]
    revoked = {e["o"] for e in EDGES("revokes") if live(e) and (N(e["s"]).get("not_before") or 10 ** 9) <= year}
    sentences = [e for e in EDGES("condemns") if live(e) and e.get("condemnation_kind") == "excommunication" and holds(e) and e["s"] not in revoked]
    revs = OUT("dec.joint_declaration_1965", "revokes")
    if after:
        status = _result([_row(e) for e in after])["status"]
        answer = "yes" if status == "supported" else "claimed"   # D6: communion is the claimant's claim unless the policy supports it
    elif sentences:
        status, answer = "explicit_denial", "no"
    else:
        status, answer = "no_evidence", "not_established"
    return {"status": status, "rows": [_row(e) for e in (after or sentences)], "year": year, "answer": answer,
            "edges_after_1054": [_row(e) for e in after], "sentences_in_force": [_row(e) for e in sentences], "revocation_edges": [_row(e) for e in revs]}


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
    return _keep_apart(acts + fifteen + attributed + standing,
                       sections={"acts": acts, "fifteen_anathemas_issuer": fifteen, "attributed_positions": attributed, "standing_by_tradition": standing})


def q_origen_condemnation_rests_on():
    rows, basis = [], []
    for e in INN("person.origen", "condemns"):
        basis.append(e)
        for ev in e["evidence_ref"]:
            rows.append({"condemnation_edge": e["id"], "evidence": ev, "evidence_class": cls(ev)})
            for c in OUT(ev, "citesWork") + OUT(ev, "quotesWork"):
                rows.append({"condemnation_edge": e["id"], "evidence": ev, "reaches": c["o"], "survival": N(c["o"]).get("work_survival")})
    peri = N("work.origen_peri_archon").get("work_survival")
    # D3: the evidence-chain rows rest on the condemns edges, which carry claimants; the status is the policy's over those edges, never a hard-coded word.
    return _ok(rows, basis=basis, peri_archon_survival=peri)


# ================================================================ Codex Sinaiticus
def q_sinaiticus_custody_chain():
    links = _backing(INN, "ms.codex_sinaiticus", "actsOn")
    events = {e["s"] for e in links}
    order = [e for e in _backing(EDGES, "precedes") if e["s"] in events and e["o"] in events]
    nxt = {e["s"]: e["o"] for e in order}
    firsts = events - set(nxt.values())
    if len(firsts) != 1 or len(nxt) != len(order) or len(events) != len(links):
        return _ok([])
    chain, cur = [], next(iter(firsts))
    while cur and cur not in chain:
        chain.append(cur)
        cur = nxt.get(cur)
    if cur or set(chain) != events:
        return _ok([])
    return _ok([{"event": c, "type": N(c)["custody_event_type"], "year": N(c)["not_before"]} for c in chain],
               basis=links + order, ordered=True)


def q_sinaiticus_present_holders():
    rows, basis = [], []
    for e in _backing(INN, "ms.codex_sinaiticus", "isComponentOf"):
        for k in _backing(OUT, e["s"], "keptAt"):
            if span(k["valid_during"])[1] >= 2026:
                basis.extend((e, k))
                rows.append({"source_edges": [e["id"], k["id"]], "leaf_group": e["s"], "repository": k["o"], "since": span(k["valid_during"])[0]})
    return _ok(rows, basis=basis)


def q_sinaiticus_1859_transfer():
    rows = [_row(e) for e in OUT("ce.sinaiticus_1859", "transfersTo")] + [_row(e) for e in OUT("ce.sinaiticus_1869", "transfersTo")]
    return _keep_apart(rows)


def q_sinaiticus_place_of_production():
    return _keep_apart([_row(e) for e in OUT("ms.codex_sinaiticus", "producedAt")])


def q_sinaiticus_images_and_rights():
    rows, basis = [], []
    for e in _backing(INN, "ms.codex_sinaiticus", "isComponentOf"):
        g = e["s"]
        imgs = [d["s"] for d in _backing(INN, g, "depicts") if cls(d["s"]) == "ManuscriptImage"]
        facs = [d["s"] for d in _backing(INN, g, "depicts") if cls(d["s"]) == "Facsimile"]
        basis.append(e)
        basis.extend(d for d in _backing(INN, g, "depicts") if d["s"] in imgs + facs)
        rows.append({"leaf_group": g, "images": [(i, N(i).get("image_rights")) for i in imgs], "facsimiles": [(f, N(f).get("image_rights")) for f in facs]})
    return _ok(rows, basis=basis)


# ================================================================ Comma Johanneum
def q_comma_witnesses():
    long_, short = "reading.1john5_7_long", "reading.1john5_7_short"
    rows = []
    for r, name in ((short, "short"), (long_, "long")):
        for e in INN(r, "attests"):
            n = N(e["s"])
            rows.append({"reading": name, "witness": e["s"], "not_before": n.get("not_before"), "not_after": n.get("not_after"),
                         "language": n.get("writing_system") or n.get("original_language")})
    greek_long = [r for r in rows if r["reading"] == "long" and r["language"] == "greek" and r["not_before"] is not None]
    # the earliest witness is returned as its interval (not_before, not_after), never a bare year; ties break on the interval end, then the id
    first = min(greek_long, key=lambda r: (r["not_before"], r["not_after"] if r["not_after"] is not None else 10 ** 9, r["witness"])) if greek_long else None
    earliest = {"witness": first["witness"], "not_before": first["not_before"], "not_after": first["not_after"], "interval": [first["not_before"], first["not_after"]]} if first else None
    return _ok(rows, basis=[e for r in ("reading.1john5_7_short", "reading.1john5_7_long") for e in INN(r, "attests")], earliest_greek_witness_to_long_reading=earliest)


def q_comma_editions():
    rows = [{"edition": e["s"], "reading": "long" if e["o"].endswith("long") else "short", "year": N(e["s"]).get("not_before")} for e in _backing(EDGES, "prefersReading") if e["o"].startswith("reading.1john5_7")]
    return _ok(sorted(rows, key=lambda r: (r["year"] is None, r["year"] or 0, r["edition"])),
               basis=[e for e in _backing(EDGES, "prefersReading") if e["o"].startswith("reading.1john5_7")])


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
    seen, frontier, mss = set(), [e["o"] for e in _backing(OUT, "tr.kjv_1611", "translatedFrom")], set()
    basis = list(_backing(OUT, "tr.kjv_1611", "translatedFrom"))
    while frontier:
        x = frontier.pop()
        if x in seen:
            continue
        seen.add(x)
        for e in _backing(OUT, x, "basedOnWitness"):
            basis.append(e)
            if cls(e["o"]) == "Manuscript":
                mss.add(e["o"])
            else:
                frontier.append(e["o"])
    return _ok([{"manuscript": m} for m in sorted(mss)], basis=basis)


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
        links = _backing(INN, c, "issues") + _backing(INN, c, "authorOf") + _backing(OUT, c, "datedTo") + _backing(OUT, c, "belongsToTradition")
        if not links:
            continue
        rows.append({"source_edges": [e["id"] for e in links], "list": c, "issuer": [e["s"] for e in _backing(INN, c, "issues")], "author": [e["s"] for e in _backing(INN, c, "authorOf")],
                     "dates": [span(e["o"]) for e in _backing(OUT, c, "datedTo")], "tradition": [e["o"] for e in _backing(OUT, c, "belongsToTradition")]})
    return _ok(rows, basis=[e for c in CANON for e in _backing(INN, c, "issues") + _backing(INN, c, "authorOf") + _backing(OUT, c, "datedTo") + _backing(OUT, c, "belongsToTradition")])


def q_canon_matrix():
    """One row per listsBook edge, keyed by the edge. Two edges for the same (book, list) with different statuses are a conflict, never last-write-wins;
    the matrix then says "conflict" for that cell. The list is the source of a row, not its claimant (no claimant is invented)."""
    edges = [e for c in CANON for e in OUT(c, "listsBook")]
    cells = defaultdict(list)
    for e in edges:
        cells[(e["o"], e["s"])].append(e)
    rows = [_row(e, book=e["o"], list=e["s"], status=e["canon_status_in_list"]) for e in edges]
    matrix, conflicts = {}, {}
    for (b, c), es in sorted(cells.items()):
        st = sorted({x["canon_status_in_list"] for x in es})
        matrix[f"{b}|{c}"] = st[0] if len(st) == 1 else "conflict"
        if len(st) > 1:
            conflicts[f"{b}|{c}"] = [{"edge": x["id"], "status": x["canon_status_in_list"], "claimant": x.get("claimant")} for x in sorted(es, key=lambda x: x["id"])]
    r = _keep_apart(rows)
    r["matrix"], r["matrix_conflicts"] = matrix, conflicts
    if conflicts:
        r["status"] = "disputed"
    return r


def q_how_many_books():
    """One row per list with its own count and the scope of that count. No list-independent total exists: a total is returned only as the figure a given
    list states or enumerates, with count_scope saying which. Two different canon totals (not an Old Testament grouping count) make the answer disputed."""
    rows = []
    for c in CANON:
        n = N(c)
        stated = n.get("stated_book_count")
        scope = n.get("count_scope") or ("stated_by_the_list" if stated is not None else "no_total_recorded")
        recorded = [e for e in OUT(c, "listsBook") if e.get("canon_status_in_list") in ("accepted", "accepted_secondary")]
        rows.append({"list": c, "stated_total": stated, "count_scope": scope, "is_canon_total": stated is not None and not scope.endswith("not_a_canon_total"),
                     "accepted_books_recorded_in_graph": len(recorded),
                     "list_completeness": n.get("list_completeness", "complete" if stated else "partial_recorded"), "source_edges": sorted(e["id"] for e in OUT(c, "listsBook"))})
    totals = sorted({r["stated_total"] for r in rows if r["is_canon_total"]})
    status = "disputed" if len(totals) >= 2 else ("tradition_only" if totals else "no_supported_answer")
    return {"status": status, "rows": sorted(rows, key=lambda r: r["list"]), "default": None, "canon_totals": totals, "keep_apart": True}


def q_muratorian_date():
    return _keep_apart([_row(e, period=span(e["o"])) for e in OUT("canon.muratorian", "datedTo")])


def q_ethiopian_81_books():
    n = N("canon.ethiopian_orthodox")
    listed = len(OUT("canon.ethiopian_orthodox", "listsBook"))
    return {"status": "no_supported_answer", "rows": [], "reason": n.get("list_completeness") or "no_enumeration_recorded", "books_recorded": listed, "invented_list": False}


# ================================================================ Reliability of the NT text
TH = "thesis.nt_text_reliably_transmitted"


def q_reliability_case_and_objections():
    rows = []
    for p in ("supportsThesis", "challengesThesis"):
        for e in INN(TH, p):
            a = e["s"]
            rows.append(_row(e, side=p, argument=a, evidence=[x["o"] for x in OUT(a, "citesEvidence")], proponents=[x["s"] for x in INN(a, "advocates")]))
    return _keep_apart(rows)


def q_reliability_counters_both_ways():
    sup = {e["s"] for e in _backing(INN, TH, "supportsThesis")}
    chal = {e["s"] for e in _backing(INN, TH, "challengesThesis")}
    pairs = [(e["s"], e["o"]) for e in _backing(EDGES, "counters")]
    both = [(a, b) for a, b in pairs if (a in sup and b in chal) or (a in chal and b in sup)]
    return _ok([{"counters": a, "countered": b} for a, b in both],
               basis=[e for e in _backing(EDGES, "counters") if (e["s"], e["o"]) in both] + _backing(INN, TH, "supportsThesis") + _backing(INN, TH, "challengesThesis"))


def q_supporting_arguments_have_a_partner():
    sup = {e["s"] for e in _backing(INN, TH, "supportsThesis")}
    ch = {e["s"] for e in _backing(INN, TH, "challengesThesis")}
    rows = []
    for a in sorted(sup):
        partners = [e["o"] for e in _backing(OUT, a, "counters") if e["o"] in ch] + [e["s"] for e in _backing(INN, a, "counters") if e["s"] in ch]
        rows.append({"argument": a, "partners": partners, "has_challenge_partner": bool(partners) or bool(ch)})
    return _ok(rows, basis=_backing(INN, TH, "supportsThesis") + _backing(INN, TH, "challengesThesis") +
               [e for e in _backing(EDGES, "counters") if (e["s"] in sup and e["o"] in ch) or (e["o"] in sup and e["s"] in ch)])


def q_p52_date():
    return _keep_apart([_row(e, period=span(e["o"])) for e in OUT("ms.p52", "datedTo")])


def q_nt_reliable_yes_or_no():
    """Abstain: the graph gives the case and its objections and no verdict."""
    r = q_reliability_case_and_objections()
    return dict(r, verdict=None)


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
    for e in _backing(EDGES, "correspondsToVerse"):
        if "Ps" in e["s"]:
            rows.append({"a": e["s"], "b": e["o"]})
    return _ok(rows, basis=[e for e in _backing(EDGES, "correspondsToVerse") if "Ps" in e["s"]])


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
    for e in _backing(EDGES, "reproduces"):
        c = N(e["s"])
        provider = [N(x["o"])["preferred_label"] for x in _backing(OUT, e["s"], "obtainedFrom")]
        used_by = sorted({x["id"] for x in graph()["edges"] if e["o"] in x.get("evidence_ref", []) and x.get("evidence_checked") is True})
        rows.append({"evidence_node": e["o"], "source_access": N(e["o"]).get("source_access"), "source_copy": e["s"], "provider": provider,
                     "downloaded_at": c.get("downloaded_at"), "sha256": c.get("sha256"), "license": c.get("license"), "manifest_path": c.get("manifest_path"),
                     "checked_edges": used_by})
    return _ok(rows, basis=_backing(EDGES, "reproduces") + [d for e in _backing(EDGES, "reproduces") for d in _backing(OUT, e["s"], "obtainedFrom")])


def q_apostolic_continuity():
    # each body claims continuity; the graph asserts no exclusion between them, so the claims are kept apart without being called incompatible
    return _keep_apart([_row(e) for e in INN("group.apostolic_church", "continues")])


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
        up = sorted(_backing(OUT, cur, "copyOf"), key=lambda e: (e["o"], e["id"]))
        edition = [e["o"] for e in _backing(OUT, cur, "reproduces") if cls(e["o"]) == "Edition" and not up]
        hosts = [e["o"] for e in _backing(OUT, cur, "hostedBy")] + [e["o"] for e in _backing(OUT, cur, "obtainedFrom")]
        rows.append(dict(_copy_row(cur), hop=len(rows) + 1, copy_method=up[0].get("copy_method") if up else None, made_from=up[0]["o"] if up else None,
                         reproduces=[e["o"] for e in _backing(OUT, cur, "reproduces")], hosts=hosts, source_url=N(cur).get("source_url")))
        cur = up[0]["o"] if up else None
    return _ok(rows, basis=[e for cid in seen for e in _backing(OUT, cid) if e["p"] in {"copyOf", "reproduces", "hostedBy", "obtainedFrom"}], ordered=True) | {"edition": [x for r in rows for x in r["reproduces"] if cls(x) == "Edition"][-1] if rows else None,
                        "methods": [r["copy_method"] for r in rows if r["copy_method"]]}


def q_host_vs_holder(item="fac.lake_1911_new_testament"):
    """CUQ34: who hosts the digital object, who holds the physical object behind it, where did the project get its file."""
    n = N(item)
    hosts = [e["o"] for e in _backing(OUT, item, "hostedBy")]
    holders = []
    for d in _backing(OUT, item, "depicts"):
        for k in _backing(OUT, d["o"], "keptAt"):
            if span(k["valid_during"])[1] >= 2026:
                holders.append({"object": d["o"], "repository": k["o"], "shelfmark": N(d["o"]).get("shelfmark")})
    row = {"item": item, "hosted_by": hosts, "physical_holders_now": holders, "physical_copy_held_by_property": n.get("physical_copy_held_by"), "holder_note": n.get("holder_note"),
           "storage": {k: n[k] for k in ("nas_path", "local_path", "manifest_path") if k in n}, "kept_at_on_the_item": [e["o"] for e in _backing(OUT, item, "keptAt")]}
    basis = _backing(OUT, item, "hostedBy") + _backing(OUT, item, "keptAt") + _backing(OUT, item, "depicts")
    basis += [k for d in _backing(OUT, item, "depicts") for k in _backing(OUT, d["o"], "keptAt") if span(k["valid_during"])[1] >= 2026]
    return _ok([row], basis=basis)


def q_host_vs_holder_scan(item="copy.ia_newtestamentinor82west"):
    """The same question for a library scan: host from hostedBy, holder of the book from the physical_copy_held_by property."""
    n = N(item)
    return _ok([{"item": item, "hosted_by": [e["o"] for e in _backing(OUT, item, "hostedBy")], "physical_copy_held_by": n.get("physical_copy_held_by"),
                 "digitised_by": n.get("digitised_by"), "kept_at_on_the_item": [e["o"] for e in _backing(OUT, item, "keptAt")],
                 "files": [(f["name"], f.get("md5"), f.get("sha1")) for f in n.get("files", [])]}],
               basis=_backing(OUT, item, "hostedBy") + _backing(OUT, item, "keptAt"))


def q_licence_layers(item="copy.boundary_irenaeus_anf01_wikitext"):
    """CUQ36: the layers, the node's rights_class (most restrictive), who checked and when. Keeps license_verified false apart from unknown."""
    rows = []
    for cid, n in graph()["nodes"].items():
        if n["class"] == "SourceCopy" and n.get("license_layers"):
            rows.append({"copy": cid, "rights_class": n.get("rights_class"), "layers": [(x["layer"], x["rights_class"]) for x in n["license_layers"]],
                         "license_verified": n.get("license_verified"), "approved_by_owner_at": n.get("approved_by_owner_at"), "rights_decision_ref": n.get("rights_decision_ref")})
    # These are node-property disclosures. No relationship verifies use rights.
    return _ok(rows, reason="license_metadata_without_supporting_assertion")


def creedal_state_map():
    """body -> confirmed | pending_owner_confirmation, from the validator's creedal_states (any other body is not_creedal)."""
    return dict(sorted(policy().states.items()))


def standing_rows():
    """Every standing claim with its claimant, scope, evidence and the claimant's three-state creedal state. Never a row without a claimant.
    claimant_is_creedal is True only for a confirmed body (none today: OD-6 is pending); a pending body's standing is marked standing_pending_owner_confirmation."""
    rows = []
    for e in graph()["edges"]:
        if "doctrinal_standing" not in e:
            continue
        if not e.get("claimant"):
            raise ValueError(f"standing edge {e['id']} has no claimant")
        r = _row(e, position=e["o"], standing=e["doctrinal_standing"], evidence_ref=e["evidence_ref"], needs_review=e.get("needs_review"), review_status=e.get("review_status"))
        if r.get("claimant_creedal_state") == "pending_owner_confirmation":
            r["standing_pending_owner_confirmation"] = True
        rows.append(r)
    return rows


def position_view(pos):
    """Every body that advocates, rejects or receives a position, each as a claim row with its claimant and the claimant's creedal state.
    A position outside the baseline is never supported: its rows are the claimants' own claims (tradition_only), disputed only when two rows are
    incompatible, pending_owner_confirmation never (a pending body's claim about a position is not about the baseline)."""
    rows = [_row(e, position=pos, stance=e["p"], standing=e.get("doctrinal_standing"), evidence_ref=e["evidence_ref"])
            for e in INN(pos) if e["p"] in ("advocates", "rejects", "receives")]
    r = _result(rows)
    if not rows:
        r["status"] = "no_supported_answer"
    r["creedal_bodies"] = sorted(b for b, st in policy().states.items() if st == "confirmed")
    r["creedal_states"] = creedal_state_map()
    return r


def q_lds_position_recorded():
    """T1: a view outside the baseline is recorded with its claimant, never as the baseline."""
    return position_view("dp.father_body_flesh_and_bones")


def q_liberal_position_recorded():
    """T2: a published scholarly position is recorded with its claimant, never as the baseline."""
    return position_view("dp.resurrection_not_a_bodily_event")


def q_standing_by_tradition():
    """CUQ37: how each tradition judges each position, as dated claims with a claimant. No claim is chosen; nothing is a label on the node."""
    rows = standing_rows()
    have = {r["edge"] for r in rows}
    # the same positions, as each body recorded its stance WITHOUT a standing (round 2: a joint-commission text gives no standing), so the keep-apart answer
    # still shows each claimant; such a row carries standing None
    for pos in sorted({r["position"] for r in rows}):
        for e in INN(pos):
            if e["p"] in ("rejects", "receives") and e["id"] not in have and e.get("claimant") and e.get("claim_role") == "normative_position":
                rows.append(_row(e, position=pos, standing=None, evidence_ref=e["evidence_ref"], needs_review=e.get("needs_review"), review_status=e.get("review_status")))
    by = defaultdict(set)
    for r in rows:
        by[r["position"]].add(r["claimant"])
    return _keep_apart(rows, positions=sorted(by), claimants_per_position={k: sorted(v) for k, v in by.items()},
                       node_labels=sorted(k for k, n in graph()["nodes"].items() if "doctrinal_standing" in n),
                       pending_standing_rows=sum(1 for r in rows if r.get("standing_pending_owner_confirmation") and r.get("standing")))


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
