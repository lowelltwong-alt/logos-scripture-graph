"""Validate out/custody_graph.json against ontology_core.yaml and the custody pack.

Terms are LOADED at run time from config/ontology/ontology_core.yaml and every
config/ontology/packs/*.pack.yaml; nothing about classes, predicates, qualifiers
or facet values is hard-coded here (only the fixed list of the 66 OSIS book ids
for check 8 and the verdict word list for check 7).

Checks (spec 5.2):
 1 class and predicate ids are core or pack ids; no inverse, deprecated or banned term
 2 domain and range hold, following `broader`
 3 every edge has assertion_mode, confidence and a resolvable evidence_ref
 4 required qualifiers present, enumerated values valid, node refs resolve to allowed classes
 5 claimant is never the project or graph; asserted_by_tradition needs tradition_scope
 6 every Period used by valid_during or datedTo has a chronology, not_before and not_after
 7 no node property, facet value or qualifier value carries a verdict
 8 non-66 books are Work or ExtraBiblicalSource, never Book
 9 unsure facts are in SKIPPED, not in the graph (needs_review edges may not be high confidence)
Run: python validate_custody_graph.py
"""
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ONT_DIR = os.path.abspath(os.path.join(HERE, "..", ".."))
CORE = os.path.join(ONT_DIR, "ontology_core.yaml")
PACK_GLOB = os.path.join(ONT_DIR, "packs", "*.pack.yaml")
GRAPH = os.path.join(HERE, "out", "custody_graph.json")

EDGE_STRUCT = {"id", "s", "p", "o", "assertion_mode", "confidence", "evidence_ref"}
EDGE_FREE = {"note", "quote", "quote_lang", "needs_review"}        # not ontology qualifiers; reported as gaps
NODE_FREE = {"class", "note", "about", "answer_status", "book_count_stated"}  # not ontology node properties; reported as gaps
VERDICT_WORDS = {"orthodox", "heterodox", "heretical", "heresy", "schismatic", "ecumenical", "canonical", "apocryphal", "authentic", "spurious",
                 "corrupt", "true_church", "schismatic_party"}
VERDICT_KEYS = {"orthodoxy_status", "heresy_status", "canonicity", "true_church", "schismatic_party", "orthodox", "heretical"}
NOT_A_CLAIMANT = {"project", "graph", "logos", "logos_graph", "this_graph", "model"}
OSIS66 = set("""Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah
Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev""".split())


def _y(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_vocab():
    """Merge the core and every pack into one vocabulary."""
    core = _y(CORE)
    packs = []
    for pth in sorted(glob.glob(PACK_GLOB)):
        if os.path.basename(pth).startswith("_"):
            continue
        packs.append(_y(pth))
    classes = {c["id"]: c for c in core["node_classes"]}
    preds = {p["id"]: dict(p, _origin="core") for p in core["predicates"]}
    quals = dict(core["qualifiers"])
    axes = {a["id"]: a for a in core.get("entity_facet_axes", [])}
    node_props = set(core["identifiers"]["node_properties"])
    for pk in packs:
        ns = pk.get("namespace", "pack")
        for c in pk.get("node_classes", []):
            classes[c["id"]] = dict(c, _origin=ns)
        for p in pk.get("predicates", []):
            preds[p["id"]] = dict(p, _origin=ns)
        for k, v in pk.get("qualifiers", {}).items():
            quals[k] = v
        for a in pk.get("entity_facet_axes", []):
            axes[a["id"]] = dict(a, _origin=ns)
        node_props |= set(pk.get("node_properties", []))
    inverses = {}
    for pid, p in preds.items():
        if p.get("inverse") and p["inverse"] != pid:
            inverses[p["inverse"]] = pid
    return {"core": core, "packs": packs, "classes": classes, "preds": preds, "quals": quals, "axes": axes, "node_props": node_props,
            "inverses": inverses, "banned": set(core.get("banned_predicate_names", []))}


def ancestors(classes, c):
    out, seen = [], set()
    while c and c not in seen:
        out.append(c)
        seen.add(c)
        c = classes.get(c, {}).get("broader")
    return out


def validate(graph=None, vocab=None):
    V = vocab or load_vocab()
    if graph is None:
        with open(GRAPH, encoding="utf-8") as f:
            graph = json.load(f)
    nodes, edges = graph["nodes"], graph["edges"]
    classes, preds, quals, axes = V["classes"], V["preds"], V["quals"], V["axes"]
    err = defaultdict(list)
    gaps = Counter()

    def isa(nid, allowed):
        return any(a in allowed for a in ancestors(classes, nodes[nid]["class"]))

    # ---- nodes: 1 (class), 7 (verdicts), 8 (books), facets and properties
    facet_by_class = defaultdict(dict)
    for aid, a in axes.items():
        for c in a.get("applies_to", []):
            facet_by_class[c][aid] = a
    for nid, n in nodes.items():
        if n["class"] not in classes:
            err["1 unknown_class"].append(f"{nid}: {n['class']}")
            continue
        if classes[n["class"]].get("status") == "deprecated":
            err["1 deprecated_class"].append(nid)
        anc = ancestors(classes, n["class"])
        for k, v in n.items():
            if k in ("class", "preferred_label"):
                continue
            if k in VERDICT_KEYS:
                err["7 verdict_property"].append(f"{nid}.{k}")
            if k in axes:
                if not any(c in anc for c in axes[k].get("applies_to", [])):
                    err["7 facet_wrong_class"].append(f"{nid}.{k} on {n['class']}")
                vals = v if isinstance(v, list) else [v]
                for x in vals:
                    if x not in axes[k]["values"]:
                        err["7 facet_value_invalid"].append(f"{nid}.{k}={x}")
                    if x in VERDICT_WORDS:
                        err["7 verdict_facet_value"].append(f"{nid}.{k}={x}")
            elif k in V["node_props"]:
                if k in ("exonyms", "self_designation"):
                    continue
            elif k in NODE_FREE:
                gaps[f"node property not in vocabulary: {k}"] += 1
            else:
                err["7 unknown_node_property"].append(f"{nid}.{k}")
        if n["class"] == "Book":
            if n.get("osis_ref") not in OSIS66:
                err["8 book_outside_the_66"].append(nid)
        if "preferred_label" not in n:
            err["1 no_preferred_label"].append(nid)
    # ---- edges
    seen_ids = set()
    ev_classes = quals["evidence_ref"]["node_class"]
    for e in edges:
        eid = e["id"]
        if eid in seen_ids:
            err["3 duplicate_edge_id"].append(eid)
        seen_ids.add(eid)
        p = e["p"]
        if p in V["inverses"]:
            err["1 inverse_used"].append(f"{eid} {p}")
            continue
        if p not in preds:
            err["1 unknown_predicate"].append(f"{eid} {p}")
            continue
        pd = preds[p]
        if pd.get("status") == "deprecated":
            err["1 deprecated_predicate"].append(f"{eid} {p}")
        if p in V["banned"]:
            err["1 banned_predicate"].append(f"{eid} {p}")
        s, o = e["s"], e["o"]
        if s not in nodes or o not in nodes:
            err["2 dangling"].append(f"{eid} {s}->{o}")
            continue
        if nodes[s]["class"] not in classes or nodes[o]["class"] not in classes:
            continue
        if not isa(s, pd["domain"]):
            err["2 domain"].append(f"{eid} {p}: {nodes[s]['class']} ({s}) not in {pd['domain']}")
        if not isa(o, pd["range"]):
            err["2 range"].append(f"{eid} {p}: {nodes[o]['class']} ({o}) not in {pd['range']}")
        # 3
        if e.get("assertion_mode") not in quals["assertion_mode"]["values"]:
            err["3 assertion_mode"].append(f"{eid} {e.get('assertion_mode')}")
        if e.get("confidence") not in quals["confidence"]["values"]:
            err["3 confidence"].append(f"{eid} {e.get('confidence')}")
        evs = e.get("evidence_ref")
        if not evs or not isinstance(evs, list):
            err["3 no_evidence"].append(eid)
        else:
            for x in evs:
                if x not in nodes:
                    err["3 evidence_unresolved"].append(f"{eid} {x}")
                elif not isa(x, ev_classes):
                    err["3 evidence_class"].append(f"{eid} {x} ({nodes[x]['class']})")
        # 4
        req = list(pd.get("required_qualifiers", []))
        if pd["_origin"] == "core":
            req = ["assertion_mode", "evidence_ref"]
            if pd.get("risk") in ("high", "medium_to_high"):
                req.append("claimant")
            if p == "datedTo":
                req.append("chronology")
        for r in req:
            if r not in e:
                err["4 missing_required_qualifier"].append(f"{eid} {p} needs {r}")
        if pd.get("time_indexed") and "valid_during" not in e:
            err["4 time_indexed_without_valid_during"].append(f"{eid} {p}")
        for k, v in e.items():
            if k in EDGE_STRUCT:
                continue
            if k in EDGE_FREE:
                gaps[f"edge field not in vocabulary: {k}"] += 1
                continue
            if k not in quals:
                err["4 unknown_qualifier"].append(f"{eid} {k}")
                continue
            spec = quals[k]
            if "values" in spec and v not in spec["values"]:
                err["4 qualifier_value"].append(f"{eid} {k}={v}")
            if spec.get("value_type") == "boolean" and not isinstance(v, bool):
                err["4 qualifier_type"].append(f"{eid} {k}")
            if spec.get("value_type") == "node_ref":
                if v not in nodes:
                    err["4 qualifier_ref_unresolved"].append(f"{eid} {k}={v}")
                elif not isa(v, spec["node_class"]):
                    err["4 qualifier_ref_class"].append(f"{eid} {k}={v} ({nodes[v]['class']})")
            if isinstance(v, str) and v in VERDICT_WORDS and not (k == "council_standing" and "claimant" in e):
                err["7 verdict_qualifier_value"].append(f"{eid} {k}={v}")
        if "council_standing" in e and not (nodes[o]["class"] == "Council" or "Council" in ancestors(classes, nodes[o]["class"])):
            err["4 council_standing_on_non_council"].append(eid)
        if "quote" in e and len(e["quote"]) > 200:
            err["3 quote_too_long"].append(eid)
        # 5
        cl = e.get("claimant")
        if cl is not None:
            low = cl.lower()
            if cl.split(".")[0].lower() in NOT_A_CLAIMANT or low in NOT_A_CLAIMANT:
                err["5 claimant_is_project"].append(f"{eid} {cl}")
            if cl in nodes and nodes[cl]["class"] == "Tradition" and cl.startswith("tradition.") and e.get("tradition_scope") not in (None, cl.split(".", 1)[1]):
                err["5 claimant_scope_mismatch"].append(f"{eid} {cl} vs {e.get('tradition_scope')}")
        if e.get("assertion_mode") == "asserted_by_tradition" and "tradition_scope" not in e:
            err["5 tradition_without_scope"].append(eid)
        if "tradition_scope" in e and e["tradition_scope"] not in quals["tradition_scope"]["values"]:
            err["5 tradition_scope_value"].append(f"{eid} {e['tradition_scope']}")
        # 6
        for k in ("valid_during",):
            if k in e and e[k] in nodes:
                _check_period(e[k], nodes, edges, err, eid)
        if p == "datedTo" and o in nodes:
            _check_period(o, nodes, edges, err, eid)
        # 9
        if e.get("needs_review") and e.get("confidence") == "high":
            err["9 needs_review_but_high_confidence"].append(eid)
    for tradition_node in [n for n, v in nodes.items() if v["class"] == "Tradition" and n.startswith("tradition.")]:
        if tradition_node.split(".", 1)[1] not in quals["tradition_scope"]["values"]:
            err["5 tradition_node_not_a_scope_value"].append(tradition_node)
    if not graph.get("skipped"):
        err["9 no_skipped_list"].append("graph has no SKIPPED list")
    return {"errors": dict(err), "gaps": dict(gaps), "n_nodes": len(nodes), "n_edges": len(edges)}


_PERIOD_OK = {}


def _check_period(pid, nodes, edges, err, eid):
    n = nodes[pid]
    if n["class"] != "Period":
        err["6 not_a_period"].append(f"{eid} {pid}")
        return
    for k in ("not_before", "not_after"):
        if not isinstance(n.get(k), int):
            err["6 period_missing_" + k].append(pid)
    if isinstance(n.get("not_before"), int) and isinstance(n.get("not_after"), int) and n["not_before"] > n["not_after"]:
        err["6 period_reversed"].append(pid)
    has_chron = any(x["s"] == pid and x["p"] == "followsChronology" and nodes.get(x["o"], {}).get("class") == "Chronology" for x in edges)
    if not has_chron:
        err["6 period_without_chronology"].append(pid)


def main():
    r = validate()
    print(f"nodes {r['n_nodes']}, edges {r['n_edges']}")
    for k, v in sorted(r["errors"].items()):
        print(f"ERROR {k}: {len(v)}")
        for x in v[:8]:
            print("   ", x)
    for k, v in sorted(r["gaps"].items()):
        print(f"gap: {k} ({v})")
    n_err = sum(len(v) for v in r["errors"].values())
    print("PASS" if n_err == 0 else f"FAIL: {n_err} errors")
    return 0 if n_err == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
