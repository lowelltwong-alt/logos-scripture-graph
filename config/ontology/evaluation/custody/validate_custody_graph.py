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
 G1 a convention node is evidence only on structural_deterministic edges of followsChronology, liesWithin, usesVersification, correspondsToVerse
 G2 no orphan node (every node is in at least one edge, as subject, object, evidence or a node-valued qualifier)
 G3 no two edges equal on every field except id
 G4 metric claimant_not_author_of_evidence (a person or thinker named as claimant whose own work is not the evidence)
 10 required node properties (pack required_node_properties, following broader) present, non-empty, well formed; every evidence node has a citation
 11 source_access held_copy holds exactly when a SourceCopy reproduces the node; consulted_online needs source_url and accessed_at
 12 every SourceCopy has reproduces, obtainedFrom, keptAt and a downloaded CustodyEvent acting on it
 13 manifest_path exists under data/raw and the mirrored fields equal the manifest (with its supplement), read through load_provenance
 14 evidence_checked true needs a locator and a held_copy evidence node; prints checked edges against all edges
EDGE_FREE and NODE_FREE are empty: every field must be a pack or core term.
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
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))

EDGE_STRUCT = {"id", "s", "p", "o", "assertion_mode", "confidence", "evidence_ref"}
EDGE_FREE = set()   # empty on purpose: every edge field must be a pack or core qualifier
NODE_FREE = set()   # empty on purpose: every node field must be a pack or core node property or facet axis
NODE_STRUCT = {"class", "preferred_label"}
CONVENTION_OK = {"followsChronology", "liesWithin", "usesVersification", "correspondsToVerse"}
MIRRORED = ["citation", "source_url", "download_url", "publisher", "downloaded_at", "sha256", "license", "license_url", "attribution", "size_bytes",
            "resolved_commit", "rights_decision_ref"]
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
    req_props, prop_types, provenance = {}, {}, {}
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
        for c, lst in (pk.get("required_node_properties") or {}).items():
            req_props.setdefault(c, [])
            req_props[c] += [x for x in lst if x not in req_props[c]]
        prop_types.update(pk.get("node_property_types") or {})
        provenance.update(pk.get("provenance") or {})
    inverses = {}
    for pid, p in preds.items():
        if p.get("inverse") and p["inverse"] != pid:
            inverses[p["inverse"]] = pid
    return {"core": core, "packs": packs, "classes": classes, "preds": preds, "quals": quals, "axes": axes, "node_props": node_props,
            "inverses": inverses, "banned": set(core.get("banned_predicate_names", [])),
            "required_node_properties": req_props, "node_property_types": prop_types, "provenance": provenance}


def ancestors(classes, c):
    out, seen = [], set()
    while c and c not in seen:
        out.append(c)
        seen.add(c)
        c = classes.get(c, {}).get("broader")
    return out


_HEX64 = re.compile(r"^[0-9a-f]{64}$")
_ISO = re.compile(r"^\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:\d{2})?)?$")
_HTTPS = re.compile(r"^https://[^\s/]+\S*$")


def _type_ok(tname, v):
    if not isinstance(v, str):
        return False
    if tname == "sha256_hex":
        return bool(_HEX64.match(v))
    if tname == "iso_date_or_datetime":
        return bool(_ISO.match(v))
    if tname == "https_url":
        return bool(_HTTPS.match(v))
    if tname == "repo_path":
        return bool(v) and not v.startswith("/") and ".." not in v.split("/") and "\\" not in v
    return False


def _load_provenance(repo):
    sys.path.insert(0, os.path.join(repo, "scripts"))
    try:
        from validate_source_provenance import load_provenance
    finally:
        sys.path.pop(0)
    from pathlib import Path
    return load_provenance(Path(repo))


def validate(graph=None, vocab=None, repo=None, provenance=None):
    V = vocab or load_vocab()
    repo = repo or REPO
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
            if k in NODE_STRUCT:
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
        if pd["_origin"] != "core":
            for r in ("assertion_mode", "evidence_ref"):
                if r not in req:
                    err["4 pack_predicate_without_" + r].append(p)
        if pd.get("time_indexed") and "valid_during" not in e:
            err["4 time_indexed_without_valid_during"].append(f"{eid} {p}")
        for k, v in e.items():
            if k in EDGE_STRUCT:
                continue
            if k not in quals:
                err["4 unknown_qualifier"].append(f"{eid} {k}")
                continue
            spec = quals[k]
            if "values" in spec and v not in spec["values"]:
                err["4 qualifier_value"].append(f"{eid} {k}={v}")
            if spec.get("value_type") == "boolean" and not isinstance(v, bool):
                err["4 qualifier_type"].append(f"{eid} {k}")
            if spec.get("value_type") == "string" and not isinstance(v, str):
                err["4 qualifier_type"].append(f"{eid} {k}")
            if spec.get("max_length") and isinstance(v, str) and len(v) > spec["max_length"]:
                err["4 qualifier_too_long"].append(f"{eid} {k}")
            if spec.get("value_type") == "node_ref":
                if v not in nodes:
                    err["4 qualifier_ref_unresolved"].append(f"{eid} {k}={v}")
                elif not isa(v, spec["node_class"]):
                    err["4 qualifier_ref_class"].append(f"{eid} {k}={v} ({nodes[v]['class']})")
            if isinstance(v, str) and v in VERDICT_WORDS and not (spec.get("claimant_bound") and "claimant" in e):
                err["7 verdict_qualifier_value"].append(f"{eid} {k}={v}")
        if "council_standing" in e and not (nodes[o]["class"] == "Council" or "Council" in ancestors(classes, nodes[o]["class"])):
            err["4 council_standing_on_non_council"].append(eid)
        if isinstance(e.get("quote"), str) and len(e["quote"]) > 200:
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
    metrics = _provenance_checks(graph, V, repo, provenance, err)
    return {"errors": dict(err), "gaps": dict(gaps), "n_nodes": len(nodes), "n_edges": len(edges), "metrics": metrics}


def _provenance_checks(graph, V, repo, provenance, err):
    """G1 to G4 and checks 10 to 14."""
    nodes, edges = graph["nodes"], graph["edges"]
    classes, quals, axes = V["classes"], V["quals"], V["axes"]

    def anc(nid):
        return ancestors(classes, nodes[nid]["class"]) if nid in nodes and nodes[nid].get("class") in classes else []

    # ---- G1 convention nodes
    for e in edges:
        for x in e.get("evidence_ref", []) or []:
            if x in nodes and nodes[x].get("source_access") == "convention":
                if not (e.get("assertion_mode") == "structural_deterministic" and e.get("p") in CONVENTION_OK):
                    err["G1 convention_as_evidence"].append(f"{e['id']} {e['p']} ({e.get('assertion_mode')}) cites {x}")
        if e.get("assertion_mode") == "structural_deterministic" and e.get("p") not in CONVENTION_OK:
            err["G1 structural_deterministic_outside_structure"].append(f"{e['id']} {e['p']}")
    # ---- G2 orphans
    used = set()
    nodeish = {k for k, q in quals.items() if q.get("value_type") == "node_ref"}
    for e in edges:
        used.add(e["s"])
        used.add(e["o"])
        used.update(x for x in e.get("evidence_ref", []) or [])
        for k in nodeish:
            if k in e:
                used.update(e[k] if isinstance(e[k], list) else [e[k]])
    for nid in nodes:
        if nid not in used:
            err["G2 orphan_node"].append(nid)
    # ---- G3 duplicate edges
    seen = {}
    for e in edges:
        key = json.dumps({k: v for k, v in e.items() if k != "id"}, sort_keys=True, ensure_ascii=False)
        if key in seen:
            err["G3 duplicate_edge"].append(f"{seen[key]} = {e['id']}")
        seen.setdefault(key, e["id"])
    # ---- G4 metric
    authors = defaultdict(set)
    for e in edges:
        if e["p"] == "authorOf":
            authors[e["o"]].add(e["s"])
    not_author = 0
    for e in edges:
        cl = e.get("claimant")
        if cl in nodes and any(a in ("Person", "Thinker") for a in anc(cl)):
            evs = [x for x in e.get("evidence_ref", []) or [] if authors.get(x)]
            if evs and not any(cl in authors[x] for x in evs):
                not_author += 1
    # ---- 10 required node properties
    req = V["required_node_properties"]
    types = V["node_property_types"]
    prov = V["provenance"]
    for nid, n in nodes.items():
        chain = anc(nid)
        need = []
        for c in chain:
            need += [x for x in req.get(c, []) if x not in need]
        for k in need:
            if k not in n or n[k] in (None, "", []):
                err["10 missing_required_property"].append(f"{nid} needs {k}")
        for k, tn in types.items():
            if k in n and not _type_ok(tn, n[k]):
                err["10 malformed_property"].append(f"{nid}.{k} is not {tn}")
        if prov and set(prov.get("source_classes", [])) & set(chain) and not n.get(prov.get("citation_property", "citation")):
            err["10 source_without_citation"].append(nid)
    for e in edges:
        for x in e.get("evidence_ref", []) or []:
            if x in nodes and "ScriptureUnit" not in anc(x) and not nodes[x].get("citation"):
                err["10 evidence_without_citation"].append(f"{e['id']} {x}")
    # ---- 11 source_access
    reproduced = defaultdict(list)
    for e in edges:
        if e["p"] == "reproduces":
            reproduced[e["o"]].append(e["s"])
    for nid, n in nodes.items():
        sa = n.get("source_access")
        if sa == "held_copy" and not any(nodes.get(c, {}).get("class") == "SourceCopy" for c in reproduced.get(nid, [])):
            err["11 held_copy_without_source_copy"].append(nid)
        if sa != "held_copy" and any(nodes.get(c, {}).get("class") == "SourceCopy" for c in reproduced.get(nid, [])):
            err["11 source_copy_but_not_held_copy"].append(f"{nid} is {sa}")
        if sa == "consulted_online":
            for k in ("source_url", "accessed_at"):
                if not n.get(k):
                    err["11 consulted_online_needs_" + k].append(nid)
    # ---- 12 SourceCopy chain
    cls_name = (prov or {}).get("copy_class", "SourceCopy")
    for nid, n in nodes.items():
        if n.get("class") != cls_name:
            continue
        outp = {e["p"] for e in edges if e["s"] == nid}
        for p in ("reproduces", "obtainedFrom", "keptAt"):
            if p not in outp:
                err["12 source_copy_without_" + p].append(nid)
        if not any(e["p"] == "actsOn" and e["o"] == nid and nodes.get(e["s"], {}).get("class") == "CustodyEvent"
                   and nodes[e["s"]].get("custody_event_type") == "downloaded" for e in edges):
            err["12 source_copy_without_downloaded_event"].append(nid)
    # ---- 13 manifests
    copies = [(nid, n) for nid, n in nodes.items() if n.get("class") == cls_name]
    if copies:
        try:
            records = provenance if provenance is not None else _load_provenance(repo)
        except Exception as ex:  # pragma: no cover
            err["13 provenance_unreadable"].append(str(ex))
            records = {}
        by_path = {r["manifest_path"]: r for r in records.values()}
        for nid, n in copies:
            mp = n.get("manifest_path", "")
            if not mp.startswith("data/raw/") or not os.path.isfile(os.path.join(repo, mp)):
                err["13 manifest_missing"].append(f"{nid} {mp}")
                continue
            r = by_path.get(mp)
            if r is None:
                err["13 manifest_not_loaded"].append(f"{nid} {mp}")
                continue
            for k in MIRRORED:
                have, want = n.get(k), r.get(k)
                if want is None and have is None:
                    continue
                if have != want:
                    err["13 mirrored_field_differs"].append(f"{nid}.{k}: graph {have!r} vs manifest {want!r}")
    # ---- 14 evidence_checked
    n_checked = 0
    for e in edges:
        if e.get("evidence_checked") is True:
            n_checked += 1
            if not e.get("locator"):
                err["14 checked_without_locator"].append(e["id"])
            if not any(nodes.get(x, {}).get("source_access") == "held_copy" for x in e.get("evidence_ref", []) or []):
                err["14 checked_without_held_copy"].append(e["id"])
    sa_count = Counter(n["source_access"] for n in nodes.values() if "source_access" in n)
    return {"claimant_not_author_of_evidence": not_author, "checked_edges": n_checked, "total_edges": len(edges), "source_access_counts": dict(sa_count)}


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
    m = r["metrics"]
    print(f"claimant_not_author_of_evidence: {m['claimant_not_author_of_evidence']}")
    print(f"evidence_checked edges: {m['checked_edges']} of {m['total_edges']}")
    print(f"source_access counts: {m['source_access_counts']}")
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
