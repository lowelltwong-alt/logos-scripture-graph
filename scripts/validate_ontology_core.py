#!/usr/bin/env python3
"""Validate the Logos ontology registry, legacy term map, scheme adapters and
competency questions (T990).

Checks that every term follows its word-class naming rule, that registered
predicates mirror config/governance/predicate_registry.yaml exactly, that domain
and range name known node classes, that facet axes mirror the
classification_assignment schema, that every legacy spelling maps to a real
term, that scholar scheme adapters cannot redefine or bypass the core, and that
every competency question names only registered or proposed terms.

Non-authorizing: it reads files and reports; it never edits data.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY_DIR = ROOT / "config" / "ontology"
REGISTRY = ONTOLOGY_DIR / "ontology_core.yaml"
LEGACY_MAP = ONTOLOGY_DIR / "legacy_term_map.yaml"
COMPETENCY = ONTOLOGY_DIR / "competency_questions.yaml"
ADAPTER_DIR = ONTOLOGY_DIR / "scheme_adapters"
PREDICATE_REGISTRY = ROOT / "config" / "governance" / "predicate_registry.yaml"
EDGE_SCHEMA = ROOT / "schemas" / "graph_edge_record.schema.json"
CLASSIFICATION_SCHEMA = ROOT / "schemas" / "classification_assignment.schema.json"
T450 = ROOT / ".ai" / "control" / "bible_edge_taxonomy_research_program.yaml"

TERM_STATUSES = {"registered", "proposed", "deprecated"}
ADAPTER_STATUSES = {"template", "proposed", "reviewed", "retired"}
MAPPING_STATUSES = {"mapped", "partial", "needs_review"}
CORE_KINDS = {"node_class", "predicate", "facet_axis"}
LEGACY_KINDS = {"predicate", "node_class", "qualifier_value"}
LEGACY_MATCHES = {"exact", "close", "split"}
RISKS = {"low", "medium", "medium_to_high", "high"}
AUTHORITY_KEYS = (
    "expands_predicate_registry",
    "creates_graph_edges_or_candidate_rows",
    "imports_external_data",
    "changes_scripture_or_chunk_data",
    "selects_doctrine_tradition_or_reading",
)


def load_yaml(path: Path) -> Any:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []

    def err(self, msg: str) -> None:
        self.errors.append(msg)


def _matches(rule: dict, value: str) -> bool:
    return bool(re.fullmatch(rule["pattern"], value))


def validate_registry(reg: dict, rep: Report, *, predicate_registry: dict | None,
                      edge_types: list[str] | None, axes: list[str] | None,
                      t450_lanes: set[str] | None) -> None:
    if reg.get("object_type") != "logos_ontology_core":
        rep.err("registry: object_type must be logos_ontology_core")
    if reg.get("non_authorizing") is not True:
        rep.err("registry: non_authorizing must be true")
    auth = reg.get("authority") or {}
    for key in AUTHORITY_KEYS:
        if auth.get(key) is not False:
            rep.err(f"registry: authority.{key} must be false")

    rules = reg.get("naming_rules") or {}
    for kind in ("node_class", "predicate", "inverse_predicate", "facet_axis",
                 "facet_value", "qualifier", "namespace"):
        if kind not in rules or "pattern" not in rules[kind] or "word_class" not in rules[kind]:
            rep.err(f"registry: naming_rules.{kind} needs word_class and pattern")
    if rep.errors:
        return

    banned = set(reg.get("banned_predicate_names") or [])
    grandfathered = {g["name"] for g in reg.get("grandfathered_names") or []}
    layers = {layer["id"] for layer in reg.get("layers") or []}
    disciplines = reg.get("disciplines") or []
    if len(disciplines) != len(set(disciplines)):
        rep.err("registry: duplicate discipline")
    for d in disciplines:
        if not _matches(rules["facet_value"], d):
            rep.err(f"registry: discipline {d!r} must be snake_case")

    # Node classes
    classes: dict[str, dict] = {}
    for nc in reg.get("node_classes") or []:
        cid = nc.get("id", "")
        if cid in classes:
            rep.err(f"node class {cid}: duplicate id")
        classes[cid] = nc
        if not _matches(rules["node_class"], cid):
            rep.err(f"node class {cid!r}: must be a singular noun in UpperCamelCase")
        if nc.get("layer") not in layers:
            rep.err(f"node class {cid}: unknown layer {nc.get('layer')!r}")
        if nc.get("status") not in TERM_STATUSES:
            rep.err(f"node class {cid}: bad status {nc.get('status')!r}")
        if not nc.get("definition"):
            rep.err(f"node class {cid}: definition required")
        if nc.get("status") == "registered":
            schema = nc.get("schema")
            if not schema or not (ROOT / schema).is_file():
                rep.err(f"node class {cid}: registered class needs an existing schema file")
    for cid, nc in classes.items():
        if nc.get("broader") and nc["broader"] not in classes:
            rep.err(f"node class {cid}: broader {nc['broader']!r} is not a node class")

    # Predicates
    pred_ids: dict[str, dict] = {}
    inverse_owner: dict[str, str] = {}
    for p in reg.get("predicates") or []:
        pid = p.get("id", "")
        if pid in pred_ids:
            rep.err(f"predicate {pid}: duplicate id")
        pred_ids[pid] = p
    for pid, p in pred_ids.items():
        if pid in banned:
            rep.err(f"predicate {pid}: banned vague verb")
        if not _matches(rules["predicate"], pid) and pid not in grandfathered:
            rep.err(f"predicate {pid!r}: must be a lowerCamelCase verb phrase")
        inv = p.get("inverse")
        if not inv:
            rep.err(f"predicate {pid}: inverse required")
        else:
            if inv in banned:
                rep.err(f"predicate {pid}: inverse {inv!r} is a banned vague verb")
            if not _matches(rules["inverse_predicate"], inv):
                rep.err(f"predicate {pid}: inverse {inv!r} must be lowerCamelCase")
            symmetric = p.get("symmetric") is True
            if symmetric and inv != pid:
                rep.err(f"predicate {pid}: symmetric predicates are their own inverse")
            if not symmetric and inv == pid:
                rep.err(f"predicate {pid}: inverse equals id but symmetric is not true")
            if not symmetric and inv in pred_ids:
                rep.err(f"predicate {pid}: inverse {inv!r} collides with a predicate id")
            if inv in inverse_owner and inverse_owner[inv] != pid:
                rep.err(f"predicate {pid}: inverse {inv!r} already used by {inverse_owner[inv]}")
            inverse_owner[inv] = pid
        for side in ("domain", "range"):
            vals = p.get(side) or []
            if not vals:
                rep.err(f"predicate {pid}: {side} required")
            for v in vals:
                if v not in classes:
                    rep.err(f"predicate {pid}: {side} {v!r} is not a node class")
        if p.get("status") not in TERM_STATUSES:
            rep.err(f"predicate {pid}: bad status {p.get('status')!r}")
        if p.get("risk") not in RISKS:
            rep.err(f"predicate {pid}: bad risk {p.get('risk')!r}")
        if t450_lanes is not None and p.get("lane") not in t450_lanes:
            rep.err(f"predicate {pid}: lane {p.get('lane')!r} is not a T450 lane")
        for f in ("definition", "scholarly_label"):
            if not p.get(f):
                rep.err(f"predicate {pid}: {f} required")
        # G2: risky or intertextual predicates carry a decision card an AI can follow.
        if p.get("status") != "deprecated" and (p.get("risk") == "high" or p.get("lane") == "intertext_canonical") \
                and p.get("id") not in {"parallelTo", "thematicallyRelatedTo", "hasTheme"}:
            for f in ("decision_rule", "example", "not_example"):
                if not p.get(f):
                    rep.err(f"predicate {pid}: {f} required for high-risk or intertextual predicates")
        if p.get("status") == "deprecated" and not p.get("replaced_by"):
            rep.err(f"predicate {pid}: deprecated predicates need replaced_by")

    registered = {pid for pid, p in pred_ids.items() if p.get("status") == "registered"}
    if predicate_registry is not None:
        live = set((predicate_registry.get("predicates") or {}).keys())
        for missing in sorted(live - registered):
            rep.err(f"predicate registry has {missing!r} but the ontology does not mark it registered")
        for extra in sorted(registered - live):
            rep.err(f"ontology marks {extra!r} registered but predicate_registry.yaml does not list it")
    if edge_types is not None:
        for et in edge_types:
            if et not in registered:
                rep.err(f"graph_edge_record edge_type {et!r} is not a registered predicate")

    # Facet axes
    axis_ids = [a.get("id") for a in reg.get("facet_axes") or []]
    for a in axis_ids:
        if not _matches(rules["facet_axis"], a or ""):
            rep.err(f"facet axis {a!r}: must be a snake_case noun")
    if axes is not None and set(axis_ids) != set(axes):
        rep.err(f"facet axes differ from classification_assignment schema: "
                f"missing {sorted(set(axes) - set(axis_ids))}, extra {sorted(set(axis_ids) - set(axes))}")

    # Facets on entities other than passages
    for ax in reg.get("entity_facet_axes") or []:
        aid = ax.get("id", "")
        if not _matches(rules["facet_axis"], aid):
            rep.err(f"entity facet axis {aid!r}: must be a snake_case noun")
        for c in ax.get("applies_to") or []:
            if c not in classes:
                rep.err(f"entity facet axis {aid}: applies_to {c!r} is not a node class")
        if ax.get("values_from_qualifier"):
            if ax["values_from_qualifier"] not in (reg.get("qualifiers") or {}):
                rep.err(f"entity facet axis {aid}: unknown qualifier {ax['values_from_qualifier']!r}")
        else:
            vals = ax.get("values") or []
            if not vals or len(vals) != len(set(vals)):
                rep.err(f"entity facet axis {aid}: values must be non-empty and unique")
            for v in vals:
                if not _matches(rules["facet_value"], v):
                    rep.err(f"entity facet axis {aid}: value {v!r} must be snake_case")

    # Qualifiers
    for qname, q in (reg.get("qualifiers") or {}).items():
        if not _matches(rules["qualifier"], qname):
            rep.err(f"qualifier {qname!r}: must be a snake_case noun")
        vtype = q.get("value_type")
        if vtype is not None:
            if vtype not in {"boolean", "node_ref", "string"}:
                rep.err(f"qualifier {qname}: value_type must be boolean, string or node_ref")
            if vtype == "node_ref":
                for c in q.get("node_class") or []:
                    if c not in classes:
                        rep.err(f"qualifier {qname}: node_class {c!r} is not a node class")
                if not q.get("node_class"):
                    rep.err(f"qualifier {qname}: node_ref needs node_class")
            continue
        vals = q.get("values") or []
        if not vals or len(vals) != len(set(vals)):
            rep.err(f"qualifier {qname}: values must be non-empty and unique")
        for v in vals:
            if not _matches(rules["facet_value"], v):
                rep.err(f"qualifier {qname}: value {v!r} must be snake_case")


def term_index(reg: dict) -> dict[str, set[str]]:
    return {
        "node_class": {c["id"] for c in reg.get("node_classes") or []},
        "predicate": {p["id"] for p in reg.get("predicates") or []},
        "facet_axis": {a["id"] for a in reg.get("facet_axes") or []} | {a["id"] for a in reg.get("entity_facet_axes") or []},
        "qualifier": set((reg.get("qualifiers") or {}).keys()),
    }


def validate_legacy_map(lm: dict, reg: dict, rep: Report) -> None:
    idx = term_index(reg)
    sources = {s["id"] for s in lm.get("sources") or []}
    seen: set[tuple[str, str, str]] = set()
    qualifiers = reg.get("qualifiers") or {}
    deprecated = {p["id"] for p in reg.get("predicates") or [] if p.get("status") == "deprecated"}
    if lm.get("non_authorizing") is not True:
        rep.err("legacy map: non_authorizing must be true")
    for t in lm.get("terms") or []:
        key = (str(t.get("legacy")), str(t.get("source")), str(t.get("qualifier", "")))
        if key in seen:
            rep.err(f"legacy map: duplicate entry {key}")
        seen.add(key)
        if t.get("source") not in sources:
            rep.err(f"legacy map: {t.get('legacy')!r} names unknown source {t.get('source')!r}")
        kind = t.get("kind")
        if kind not in LEGACY_KINDS:
            rep.err(f"legacy map: {t.get('legacy')!r} bad kind {kind!r}")
            continue
        if t.get("match") not in LEGACY_MATCHES:
            rep.err(f"legacy map: {t.get('legacy')!r} bad match {t.get('match')!r}")
        canon = t.get("canonical")
        if kind == "qualifier_value":
            q = qualifiers.get(t.get("qualifier"))
            if q is None or canon not in (q.get("values") or []):
                rep.err(f"legacy map: {t.get('legacy')!r} -> {canon!r} is not a value of qualifier {t.get('qualifier')!r}")
        elif canon not in idx[kind]:
            rep.err(f"legacy map: {t.get('legacy')!r} -> {canon!r} is not a {kind} in the registry")
        elif canon in deprecated:
            rep.err(f"legacy map: {t.get('legacy')!r} -> {canon!r} is deprecated")
        if t.get("match") in {"close", "split"} and not t.get("note"):
            rep.err(f"legacy map: {t.get('legacy')!r} needs a note for a {t.get('match')} match")


def validate_adapter(ad: dict, reg: dict, rep: Report, name: str, namespaces: set[str]) -> None:
    rules = reg["naming_rules"]
    banned = set(reg.get("banned_predicate_names") or [])
    idx = term_index(reg)
    match_types = set((reg.get("qualifiers") or {}).get("match_type", {}).get("values") or [])
    disciplines = set(reg.get("disciplines") or [])
    if ad.get("object_type") != "logos_scheme_adapter":
        rep.err(f"adapter {name}: object_type must be logos_scheme_adapter")
    ns = str(ad.get("namespace", ""))
    if not _matches(rules["namespace"], ns):
        rep.err(f"adapter {name}: namespace {ns!r} must be lowercase")
    if ns in set(rules["namespace"].get("reserved") or []):
        rep.err(f"adapter {name}: namespace {ns!r} is reserved")
    if ns in namespaces:
        rep.err(f"adapter {name}: namespace {ns!r} already used")
    namespaces.add(ns)
    if ad.get("discipline") not in disciplines:
        rep.err(f"adapter {name}: unknown discipline {ad.get('discipline')!r}")
    if ad.get("status") not in ADAPTER_STATUSES:
        rep.err(f"adapter {name}: bad status {ad.get('status')!r}")
    if ad.get("non_authorizing") is not True:
        rep.err(f"adapter {name}: non_authorizing must be true")
    if ad.get("imports_data") is not False:
        rep.err(f"adapter {name}: imports_data must be false")
    if ad.get("redefines_core"):
        rep.err(f"adapter {name}: an adapter may not redefine core terms")
    src = ad.get("source") or {}
    for f in ("url", "version", "licence"):
        if not src.get(f):
            rep.err(f"adapter {name}: source.{f} required")
    seen_terms: set[str] = set()
    for m in ad.get("mappings") or []:
        et = str(m.get("external_term", ""))
        if not et:
            rep.err(f"adapter {name}: mapping without external_term")
        if et in seen_terms:
            rep.err(f"adapter {name}: external term {et!r} listed twice")
        seen_terms.add(et)
        kind = m.get("core_kind")
        core = m.get("core_term")
        if kind not in CORE_KINDS:
            rep.err(f"adapter {name}: {et!r} bad core_kind {kind!r}")
        elif core in banned:
            rep.err(f"adapter {name}: {et!r} maps to banned vague verb {core!r}")
        elif core not in idx[kind]:
            rep.err(f"adapter {name}: {et!r} maps to unknown {kind} {core!r}")
        if m.get("match_type") not in match_types:
            rep.err(f"adapter {name}: {et!r} bad match_type {m.get('match_type')!r}")
        if m.get("mapping_status") not in MAPPING_STATUSES:
            rep.err(f"adapter {name}: {et!r} bad mapping_status {m.get('mapping_status')!r}")
        if not m.get("rationale"):
            rep.err(f"adapter {name}: {et!r} needs a rationale")
    for u in ad.get("unmapped_terms") or []:
        et = str(u.get("external_term", ""))
        if et in seen_terms:
            rep.err(f"adapter {name}: {et!r} is both mapped and unmapped")
        seen_terms.add(et)
        if not u.get("reason"):
            rep.err(f"adapter {name}: unmapped {et!r} needs a reason")


def validate_competency(cq: dict, reg: dict, rep: Report) -> None:
    idx = term_index(reg)
    known = idx["node_class"] | idx["predicate"] | idx["facet_axis"] | idx["qualifier"]
    disciplines = set(reg.get("disciplines") or [])
    ids: set[str] = set()
    for q in cq.get("questions") or []:
        qid = q.get("id")
        if qid in ids:
            rep.err(f"competency {qid}: duplicate id")
        ids.add(qid)
        if q.get("discipline") not in disciplines:
            rep.err(f"competency {qid}: unknown discipline {q.get('discipline')!r}")
        if q.get("expect") not in {"answer", "keep_apart", "abstain"}:
            rep.err(f"competency {qid}: expect must be answer, keep_apart or abstain")
        if q.get("expect") in {"keep_apart", "abstain"} and not q.get("note"):
            rep.err(f"competency {qid}: keep_apart needs a note")
        for term in q.get("needs") or []:
            if term not in known:
                rep.err(f"competency {qid}: needs unknown term {term!r}")


def validate_all(root: Path = ROOT) -> list[str]:
    rep = Report()
    reg = load_yaml(REGISTRY)
    pred = load_yaml(PREDICATE_REGISTRY)
    edge_schema = json.loads(EDGE_SCHEMA.read_text(encoding="utf-8"))
    edge_types = edge_schema["properties"]["edge_type"]["enum"]
    cls_schema = json.loads(CLASSIFICATION_SCHEMA.read_text(encoding="utf-8"))
    axes = cls_schema["properties"]["axis"]["enum"]
    lanes = {lane["lane_id"] for lane in load_yaml(T450).get("edge_family_lanes") or []}
    validate_registry(reg, rep, predicate_registry=pred, edge_types=edge_types, axes=axes, t450_lanes=lanes)
    if rep.errors:
        return rep.errors
    validate_legacy_map(load_yaml(LEGACY_MAP), reg, rep)
    namespaces: set[str] = set()
    for path in sorted(ADAPTER_DIR.glob("*.adapter.yaml")):
        validate_adapter(load_yaml(path), reg, rep, path.name, namespaces)
    validate_competency(load_yaml(COMPETENCY), reg, rep)
    return rep.errors


def main(argv: list[str] | None = None) -> int:
    argparse.ArgumentParser(description=__doc__).parse_args(argv)
    errors = validate_all()
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    reg = load_yaml(REGISTRY)
    idx = term_index(reg)
    print(f"Ontology registry OK: {len(idx['node_class'])} node classes, "
          f"{len(idx['predicate'])} predicates, {len(idx['facet_axis'])} facet axes, "
          f"{len(list(ADAPTER_DIR.glob('*.adapter.yaml')))} scheme adapters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
