#!/usr/bin/env python3
"""Validate the Logos ontology registry, legacy term map, scheme adapters and
competency questions (T990).

Checks that every term follows its word-class naming rule, that registered
predicates mirror config/governance/predicate_registry.yaml exactly, that domain
and range name known node classes, that facet axes mirror the
classification_assignment schema, that every legacy spelling maps to a real
term, that scholar scheme adapters cannot redefine or bypass the core, and that
every competency question names only registered or proposed terms.

Ontology packs (config/ontology/packs/*.pack.yaml) extend the core with a domain
vocabulary. Each pack is checked with the core's own term rules on a merged
registry, may not collide with or redefine the core, and must carry claimant and
time-index qualifiers on its risky predicates. Adapters, the legacy map and
nothing else resolve against core plus packs; the core competency file is held
to the core alone.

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
PACK_DIR = ONTOLOGY_DIR / "packs"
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
PACK_STATUSES = {"proposed", "reviewed", "retired"}
PACK_TERM_STATUSES = {"proposed", "deprecated"}
PACK_FORBIDDEN_KEYS = ("naming_rules", "banned_predicate_names", "grandfathered_names",
                       "layers", "identifiers", "facet_axes")
PACK_QUESTION_ID = re.compile(r"^[A-Z]{2,4}Q\d{2,3}$")
VERDICT_NAME = re.compile(r"(?i)(heretic|orthodox|heterodox|schismatic|ecumenical|canonical|"
                          r"istrue|proves|refutes|corrupts)")
VERDICT_VALUES = {"orthodox", "heterodox", "heretical", "schismatic", "ecumenical",
                  "canonical", "apocryphal", "authentic", "spurious", "corrupt"}
CLAIMANT_LANES = {"orthodox_creedal_theology", "apologetic_polemic"}
LICENCE_LANES = {1, 2, 3}
PROPERTY_TYPES = {"sha256_hex", "iso_date_or_datetime", "https_url", "repo_path"}
PACK_PROVENANCE_KEYS = ("copy_class", "source_classes", "citation_property", "access_axis")
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
UNPINNED = re.compile(r"(?i)unpinned|^\s*$|pin (a |an )?(commit|release|at)|set to the access date|v1\.0 or a commit")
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
    for f in ("url", "version", "licence", "citation"):
        if not src.get(f):
            rep.err(f"adapter {name}: source.{f} required")
    if "retrieved_at" not in src:
        rep.err(f"adapter {name}: source.retrieved_at required (an ISO date, or null)")
    elif src["retrieved_at"] is not None and not ISO_DATE_RE.match(str(src["retrieved_at"])):
        rep.err(f"adapter {name}: source.retrieved_at must be an ISO date or null")
    ver = ad.get("verification")
    if not isinstance(ver, dict) or not isinstance(ver.get("upstream_checked"), bool) \
            or "checked_at" not in ver or not ver.get("method"):
        rep.err(f"adapter {name}: verification needs upstream_checked (bool), checked_at and method")
        ver = {}
    if ver.get("upstream_checked") is True and not ver.get("checked_at"):
        rep.err(f"adapter {name}: upstream_checked true needs checked_at")
    if ver.get("upstream_checked") is True and (UNPINNED.search(str(src.get("version") or "")) or "unpinned" in str(src.get("version") or "").lower()):
        rep.err(f"adapter {name}: upstream_checked true needs a pinned source.version (not unpinned)")
    if ad.get("status") == "reviewed" or ad.get("imports_data") is True:
        if UNPINNED.search(str(src.get("version") or "")):
            rep.err(f"adapter {name}: a reviewed or data-importing adapter needs a pinned source.version")
        if not src.get("retrieved_at"):
            rep.err(f"adapter {name}: a reviewed or data-importing adapter needs source.retrieved_at")
        if not src.get("sha256"):
            rep.err(f"adapter {name}: a reviewed or data-importing adapter needs source.sha256")
        if ver.get("upstream_checked") is not True:
            rep.err(f"adapter {name}: a reviewed or data-importing adapter needs verification.upstream_checked true")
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
    if "licence_lane" in ad and ad["licence_lane"] not in LICENCE_LANES:
        rep.err(f"adapter {name}: licence_lane must be 1, 2 or 3")
    excluded: set[str] = set()
    for x in ad.get("excluded_fields") or []:
        et = str(x.get("external_term", "")) if isinstance(x, dict) else ""
        if not et:
            rep.err(f"adapter {name}: excluded_fields entry needs external_term")
            continue
        if not x.get("reason"):
            rep.err(f"adapter {name}: excluded field {et!r} needs a reason")
        if et in seen_terms:
            rep.err(f"adapter {name}: excluded field {et!r} is also mapped or unmapped")
        if et in excluded:
            rep.err(f"adapter {name}: excluded field {et!r} listed twice")
        excluded.add(et)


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


# ---------------------------------------------------------------------------
# Ontology packs
# ---------------------------------------------------------------------------

def load_packs(pack_dir: Path = PACK_DIR) -> list[tuple[str, dict]]:
    """Return (file name, pack) for each *.pack.yaml, sorted; names starting _ are skipped."""
    return [(p.name, load_yaml(p)) for p in sorted(pack_dir.glob("*.pack.yaml"))
            if not p.name.startswith("_")]


def core_node_properties(reg: dict) -> list[str]:
    """The core's node property names (they live under identifiers)."""
    return list((reg.get("identifiers") or {}).get("node_properties") or [])


def merged_registry(reg: dict, packs: list[dict]) -> dict:
    """The core with each pack's lists appended and qualifier dicts merged (inputs untouched).
    Node properties merge into identifiers.node_properties, where the core keeps them."""
    merged = dict(reg)
    for key in ("node_classes", "predicates", "entity_facet_axes", "disciplines"):
        merged[key] = list(reg.get(key) or [])
    merged["qualifiers"] = dict(reg.get("qualifiers") or {})
    props = core_node_properties(reg)
    for pack in packs:
        for key in ("node_classes", "predicates", "entity_facet_axes", "disciplines"):
            merged[key] += list(pack.get(key) or [])
        merged["qualifiers"].update(pack.get("qualifiers") or {})
        props += list(pack.get("node_properties") or [])
    merged["identifiers"] = {**(reg.get("identifiers") or {}), "node_properties": props}
    return merged


def effective_required_properties(merged: dict, cls: str, packs_required: dict[str, list[str]]) -> list[str]:
    """Properties a node of class `cls` must carry: its own list plus every broader class's."""
    broader = {c["id"]: c.get("broader") for c in merged.get("node_classes") or []}
    out: list[str] = []
    node, hops = cls, 0
    while node and hops <= len(broader):
        for prop in packs_required.get(node) or []:
            if prop not in out:
                out.append(prop)
        node, hops = broader.get(node), hops + 1
    return out


def _t450_lanes() -> set[str]:
    return {lane["lane_id"] for lane in load_yaml(T450).get("edge_family_lanes") or []}


def _squash(name: str) -> str:
    return name.lower().replace("_", "")


def _check_collisions(pack: dict, reg: dict, rep: Report, ns: str, seen: dict) -> None:
    """Pack IDs may not equal, nor nearly equal, a core ID or an ID in an earlier pack."""
    def err(msg: str) -> None:
        rep.err(f"pack {ns}: {msg}")

    reserved = {re.split(r"[^A-Za-z0-9_]", g.get("proposed_rename", ""))[0]
                for g in reg.get("grandfathered_names") or []} - {""}
    core_pred = {p["id"] for p in reg.get("predicates") or []}
    core_inv = {p["inverse"] for p in reg.get("predicates") or [] if p.get("inverse")}
    core_axes = ({a["id"] for a in reg.get("facet_axes") or []}
                 | {a["id"] for a in reg.get("entity_facet_axes") or []})
    kinds: dict[str, tuple[str, set[str]]] = {
        "class": ("class", {c["id"] for c in reg.get("node_classes") or []}),
        "predicate": ("predicate", core_pred | core_inv),
        "qualifier": ("qualifier", set(reg.get("qualifiers") or {})),
        "axis": ("facet axis", core_axes),
        "discipline": ("discipline", set(reg.get("disciplines") or [])),
        "property": ("node property", set(core_node_properties(reg))),
    }
    ids: dict[str, list[str]] = {k: [] for k in kinds}
    ids["class"] = [c.get("id", "") for c in pack.get("node_classes") or []]
    for p in pack.get("predicates") or []:
        ids["predicate"] += [x for x in (p.get("id"), p.get("inverse")) if x]
    ids["qualifier"] = list((pack.get("qualifiers") or {}).keys())
    ids["axis"] = [a.get("id", "") for a in pack.get("entity_facet_axes") or []]
    ids["discipline"] = list(pack.get("disciplines") or [])
    ids["property"] = list(pack.get("node_properties") or [])
    for kind, (label, core_ids) in kinds.items():
        earlier = seen.setdefault(kind, set())
        core_squashed = {_squash(c) for c in core_ids}
        earlier_squashed = {_squash(c) for c in earlier}
        own: set[str] = set()
        for ident in ids[kind]:
            if ident in core_ids:
                err(f"{label} {ident!r} collides with the core")
            elif ident in earlier:
                err(f"{label} {ident!r} collides with another pack")
            elif ident in own and kind != "predicate":
                err(f"{label} {ident!r} duplicate within pack")
            elif _squash(ident) in core_squashed:
                err(f"{label} {ident!r} nearly collides with a core term")
            elif _squash(ident) in earlier_squashed:
                err(f"{label} {ident!r} nearly collides with a term in another pack")
            if kind == "predicate" and ident in reserved:
                err(f"{label} {ident!r} is reserved for a core rename")
            own.add(ident)
        earlier |= own


def _check_broader_cycles(pack: dict, rep: Report, ns: str, merged: dict) -> None:
    broader = {c["id"]: c.get("broader") for c in merged.get("node_classes") or []}
    for cid in (c.get("id") for c in pack.get("node_classes") or []):
        node, hops = cid, 0
        while node in broader and broader[node] and hops <= len(broader):
            node, hops = broader[node], hops + 1
            if node == cid:
                rep.err(f"pack {ns}: class {cid} has a broader cycle")
                break


def validate_pack(pack: dict, reg: dict, rep: Report, name: str, namespaces: set[str],
                  seen: dict, packs: dict[str, dict] | None = None) -> None:
    """Validate one pack against the core. `seen` carries IDs from earlier packs;
    `packs` (namespace to pack) lets declared dependencies contribute terms."""
    rules = reg["naming_rules"]
    ns = str(pack.get("namespace", ""))
    label = f"pack {ns or name}"

    def err(msg: str) -> None:
        rep.err(f"{label}: {msg}")

    # Header
    if pack.get("object_type") != "logos_ontology_pack":
        err("object_type must be logos_ontology_pack")
    if pack.get("schema_version") != "logos_ontology_pack.v1":
        err("schema_version must be logos_ontology_pack.v1")
    if not _matches(rules["namespace"], ns):
        err(f"namespace {ns!r} must be lowercase")
    if ns in set(rules["namespace"].get("reserved") or []):
        err(f"namespace {ns!r} is reserved")
    if ns in namespaces:
        err(f"namespace {ns!r} already used")
    namespaces.add(ns)
    if ns != name.removesuffix(".pack.yaml"):
        err(f"namespace {ns!r} must equal the file stem of {name}")
    for f in ("title", "task_id"):
        if not pack.get(f):
            err(f"{f} required")
    if pack.get("status") not in PACK_STATUSES:
        err(f"bad status {pack.get('status')!r}")
    if pack.get("non_authorizing") is not True:
        err("non_authorizing must be true")
    auth = pack.get("authority") or {}
    for key in AUTHORITY_KEYS:
        if auth.get(key) is not False:
            err(f"authority.{key} must be false")
    if pack.get("extends") != "ontology_core.yaml":
        err("extends must be ontology_core.yaml")
    for key in PACK_FORBIDDEN_KEYS:
        if key in pack:
            err(f"a pack may not redefine the core ({key})")
    deps = pack.get("depends_on_packs") or []
    dep_packs: list[dict] = []
    for dep in deps:
        if packs is not None and dep not in packs:
            err(f"depends_on_packs names unknown pack {dep!r}")
        elif packs is not None:
            dep_packs.append(packs[dep])

    # Collisions with the core and other packs
    _check_collisions(pack, reg, rep, ns, seen)

    # Core rules on the merged registry (dependencies first, then this pack)
    merged = merged_registry(reg, dep_packs + [pack])
    sub = Report()
    validate_registry(merged, sub, predicate_registry=None, edge_types=None, axes=None,
                      t450_lanes=_t450_lanes())
    for e in sub.errors:
        err(e)
    _check_broader_cycles(pack, rep, ns, merged)

    # Pack-only rules
    idx = term_index(merged)
    qualifier_names = idx["qualifier"]
    for kind, items in (("class", pack.get("node_classes") or []), ("predicate", pack.get("predicates") or [])):
        for t in items:
            if t.get("status") not in PACK_TERM_STATUSES:
                err(f"{kind} {t.get('id')}: status must be proposed or deprecated, never {t.get('status')!r}")
            if "schema" in t:
                err(f"{kind} {t.get('id')}: a pack term may not name a schema")
    for qname, q in (pack.get("qualifiers") or {}).items():
        if q.get("status") not in PACK_TERM_STATUSES:
            err(f"qualifier {qname}: status must be proposed or deprecated")
    for cls in pack.get("node_classes") or []:
        broader = cls.get("broader")
        if broader and broader not in idx["node_class"]:
            err(f"class {cls.get('id')}: broader {broader!r} is not in the core, this pack or a declared dependency")
    for prop in pack.get("node_properties") or []:
        if not _matches(rules["facet_axis"], str(prop)):
            err(f"node property {prop!r}: must be snake_case")

    for p in pack.get("predicates") or []:
        pid = p.get("id", "")
        req = p.get("required_qualifiers")
        if not isinstance(req, list) or not req:
            err(f"predicate {pid}: required_qualifiers required")
            req = []
        for needed_q in ("assertion_mode", "evidence_ref"):
            if needed_q not in req:
                err(f"predicate {pid}: required_qualifiers must contain {needed_q}")
        for q in req:
            if q not in qualifier_names:
                err(f"predicate {pid}: required_qualifiers names unknown qualifier {q!r}")
        if p.get("risk") in {"high", "medium_to_high"} or p.get("lane") in CLAIMANT_LANES:
            if "claimant" not in req:
                err(f"predicate {pid}: claimant must be a required qualifier (risk {p.get('risk')}, lane {p.get('lane')})")
        if p.get("time_indexed") is True and "valid_during" not in req:
            err(f"predicate {pid}: time_indexed needs valid_during in required_qualifiers")
        for nm in (pid, p.get("inverse") or ""):
            if VERDICT_NAME.search(nm):
                err(f"predicate name {nm!r} states a verdict; name the act, not the judgement")
    for qname, q in (pack.get("qualifiers") or {}).items():
        for v in q.get("values") or []:
            if v in VERDICT_VALUES and q.get("claimant_bound") is not True:
                err(f"qualifier {qname}: value {v!r} is a verdict word; allowed only on a qualifier with claimant_bound: true")
    _check_provenance_keys(pack, merged, err)
    for ax in pack.get("entity_facet_axes") or []:
        for v in ax.get("values") or []:
            if v in VERDICT_VALUES:
                err(f"facet axis {ax.get('id')}: value {v!r} is a verdict word; use it only as a claimant-bound qualifier value")

    _validate_pack_questions(pack, reg, merged, rep, ns, seen)


def _check_provenance_keys(pack: dict, merged: dict, err) -> None:
    """required_node_properties, node_property_types and provenance (pack keys, all optional)."""
    classes = {c["id"] for c in merged.get("node_classes") or []}
    broader = {c["id"]: c.get("broader") for c in merged.get("node_classes") or []}
    props = set(core_node_properties(merged))
    axes: dict[str, set[str]] = {}
    for a in list(merged.get("facet_axes") or []) + list(merged.get("entity_facet_axes") or []):
        axes.setdefault(a.get("id", ""), set()).update(a.get("applies_to") or [])

    def lineage(cls: str) -> set[str]:
        out, node, hops = set(), cls, 0
        while node and hops <= len(broader):
            out.add(node)
            node, hops = broader.get(node), hops + 1
        return out

    required = pack.get("required_node_properties")
    if required is not None and not isinstance(required, dict):
        err("required_node_properties must map a class to a list of property names")
        required = {}
    required = required or {}
    for cls, names in required.items():
        if cls not in classes:
            err(f"required_node_properties: {cls!r} is not a node class")
        if not isinstance(names, list) or not names or len(names) != len(set(names)):
            err(f"required_node_properties.{cls}: must be a non-empty list without duplicates")
            continue
        for name in names:
            on_axis = name in axes and bool(axes[name] & lineage(cls))
            if name not in props and not on_axis:
                err(f"required_node_properties.{cls}: {name!r} is not a node property or a facet axis applying to {cls}")
    types = pack.get("node_property_types")
    if types is not None and not isinstance(types, dict):
        err("node_property_types must map a property name to a type name")
        types = {}
    for name, tname in (types or {}).items():
        if name not in props:
            err(f"node_property_types: {name!r} is not a node property")
        if tname not in PROPERTY_TYPES:
            err(f"node_property_types.{name}: unknown type {tname!r} (allowed: {', '.join(sorted(PROPERTY_TYPES))})")
    prov = pack.get("provenance")
    if prov is None:
        return
    if not isinstance(prov, dict) or any(k not in prov for k in PACK_PROVENANCE_KEYS):
        err(f"provenance needs {', '.join(PACK_PROVENANCE_KEYS)}")
        return
    if prov["copy_class"] not in classes:
        err(f"provenance.copy_class {prov['copy_class']!r} is not a node class")
    sources = prov["source_classes"]
    if not isinstance(sources, list) or not sources or len(sources) != len(set(sources)):
        err("provenance.source_classes must be a non-empty list without duplicates")
        sources = []
    cit = prov["citation_property"]
    if cit not in props:
        err(f"provenance.citation_property {cit!r} is not a node property")
    axis = prov["access_axis"]
    if axis not in axes:
        err(f"provenance.access_axis {axis!r} is not a facet axis")
    for cls in sources:
        if cls not in classes:
            err(f"provenance.source_classes: {cls!r} is not a node class")
            continue
        if cit not in effective_required_properties(merged, cls, required):
            err(f"provenance: source class {cls} must require {cit} in required_node_properties")
        if axis in axes and not (axes[axis] & lineage(cls)):
            err(f"provenance.access_axis {axis!r} does not apply to {cls}")


def _validate_pack_questions(pack: dict, reg: dict, merged: dict, rep: Report, ns: str, seen: dict) -> None:
    def err(msg: str) -> None:
        rep.err(f"pack {ns}: {msg}")

    idx = term_index(merged)
    known = idx["node_class"] | idx["predicate"] | idx["facet_axis"] | idx["qualifier"]
    disciplines = set(merged.get("disciplines") or [])
    if "questions" not in seen:
        seen["questions"] = {q["id"] for q in load_yaml(COMPETENCY).get("questions") or []}
    needed: set[str] = set()
    questions = pack.get("competency_questions") or []
    for q in questions:
        qid = str(q.get("id"))
        if not PACK_QUESTION_ID.match(qid):
            err(f"question {qid}: id must look like CUQ01")
        if qid.startswith("CQ"):
            err(f"question {qid}: ids starting CQ belong to the core")
        if qid in seen["questions"]:
            err(f"question {qid}: duplicate id")
        seen["questions"].add(qid)
        if q.get("discipline") not in disciplines:
            err(f"question {qid}: unknown discipline {q.get('discipline')!r}")
        if q.get("expect") not in {"answer", "keep_apart", "abstain"}:
            err(f"question {qid}: expect must be answer, keep_apart or abstain")
        if q.get("expect") in {"keep_apart", "abstain"} and not q.get("note"):
            err(f"question {qid}: keep_apart needs a note")
        for term in q.get("needs") or []:
            needed.add(term)
            if term not in known:
                err(f"question {qid}: needs unknown term {term!r}")
    if not any(q.get("expect") == "keep_apart" for q in questions):
        err("needs at least one keep_apart question")
    for kind, items in (("class", pack.get("node_classes") or []), ("predicate", pack.get("predicates") or [])):
        for t in items:
            if t.get("status") != "deprecated" and t.get("id") not in needed:
                err(f"{kind} {t.get('id')} is used by no competency question")


def validate_pack_dependencies(packs: dict[str, dict], rep: Report) -> None:
    """depends_on_packs must name existing packs and may not form a cycle."""
    for ns, pack in packs.items():
        for dep in pack.get("depends_on_packs") or []:
            if dep not in packs:
                rep.err(f"pack {ns}: depends_on_packs names unknown pack {dep!r}")
    for start in packs:
        stack, visited = list(packs[start].get("depends_on_packs") or []), set()
        while stack:
            node = stack.pop()
            if node == start:
                rep.err(f"pack {start}: depends_on_packs forms a cycle")
                break
            if node in visited or node not in packs:
                continue
            visited.add(node)
            stack += packs[node].get("depends_on_packs") or []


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
    namespaces: set[str] = set()
    seen: dict = {}
    loaded = load_packs()
    by_ns = {str(p.get("namespace")): p for _, p in loaded}
    validate_pack_dependencies(by_ns, rep)
    for fname, pack in loaded:
        validate_pack(pack, reg, rep, fname, namespaces, seen, by_ns)
    merged = merged_registry(reg, [p for _, p in loaded])
    validate_legacy_map(load_yaml(LEGACY_MAP), merged, rep)
    for path in sorted(ADAPTER_DIR.glob("*.adapter.yaml")):
        validate_adapter(load_yaml(path), merged, rep, path.name, namespaces)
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
    packs = load_packs()
    unverified = sum(1 for path in ADAPTER_DIR.glob("*.adapter.yaml")
                     if (load_yaml(path).get("verification") or {}).get("upstream_checked") is not True)
    print(f"Adapters not verified against upstream: {unverified} of {len(list(ADAPTER_DIR.glob('*.adapter.yaml')))}")
    print(f"Ontology registry OK: {len(idx['node_class'])} node classes, "
          f"{len(idx['predicate'])} predicates, {len(idx['facet_axis'])} facet axes, "
          f"{len(list(ADAPTER_DIR.glob('*.adapter.yaml')))} scheme adapters, "
          f"{len(packs)} packs")
    for fname, pack in packs:
        print(f"  pack {pack.get('namespace')} ({fname}): {len(pack.get('node_classes') or [])} classes, "
              f"{len(pack.get('predicates') or [])} predicates, "
              f"{len(pack.get('competency_questions') or [])} questions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
