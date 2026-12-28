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

The legacy map covers whole vocabularies from earlier work: each entry maps a
legacy term to a canonical term (kind: predicate, node_class, qualifier,
qualifier_value, facet_axis, facet_value or node_property) or to `none` with a
disposition. `--crosswalk <qualifier-or-axis>` prints one canonical value set
against the legacy values of each source.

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
RECONCILIATION = ONTOLOGY_DIR / "PRIOR_WORK_RECONCILIATION.yaml"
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
LEGACY_KINDS = {"predicate", "node_class", "qualifier", "qualifier_value", "facet_axis", "facet_value", "node_property"}
LEGACY_MATCHES = {"exact", "close", "split", "none"}
LEGACY_LABELS = {"field", "verb", "node_type", "enum_value", "record_type", "tag"}
LEGACY_DISPOSITIONS = {"out_of_scope", "stays_in_source_repo", "core_gap_deferred", "claimant_edge_only",
                       "verdict_name", "derived_view", "owner_decision", "superseded"}
ARTIFACT_ID = re.compile(r"^PW\d{2}$")
DECISION_ID = re.compile(r"^OD-\d+$")
STANDING_QUALIFIER = "doctrinal_standing"
STANDING_PREDICATES = {"receives", "rejects"}
STANDING_REQUIRES = {"claimant", "tradition_scope", "evidence_ref"}
CONDEMNS_DOMAIN = {"Council", "Decree"}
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
BASELINE_REQUIRED_PACKS = {"custody"}
BASELINE_BAD_CLAIMANT_CLASSES = {"Thinker", "Person", "Work", "Party"}
CREED_NODE_ID = re.compile(r"^creed\.[a-z0-9_]+$")
# B10: an adapter mapping to one of these (or to a predicate in an orthodox_creedal_theology lane)
# must be needs_review or carry requires_claimant: true.
CREEDAL_ADAPTER_PREDICATES = {"belongsToTradition", "heldBy", "receives", "rejects", "advocates", "interprets"}
CREEDAL_ADAPTER_LANE = "orthodox_creedal_theology"
# B11: legacy terms containing one of these words never carry a canonical value.
LEGACY_NO_CANONICAL_WORDS = ("default", "profile", "ordering", "weighting")
STANDING_MEASURE_PHRASE = "measured against the baseline creed"
LICENCE_LANES = {1, 2, 3}
PROPERTY_TYPES = {"sha256_hex", "iso_date_or_datetime", "https_url", "repo_path", "md5_hex", "sha1_hex",
                  "boolean", "integer", "iso_date", "string_list", "file_list", "license_layer_list", "id_map"}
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


def axis_values(reg: dict) -> dict[str, set[str] | None]:
    """Facet axis id -> its enumerated values, or None when the registry lists none
    (core classification axes keep their values in a schema)."""
    out: dict[str, set[str] | None] = {a["id"]: None for a in reg.get("facet_axes") or []}
    qualifiers = reg.get("qualifiers") or {}
    for a in reg.get("entity_facet_axes") or []:
        if a.get("values_from_qualifier"):
            vals = set((qualifiers.get(a["values_from_qualifier"]) or {}).get("values") or [])
        else:
            vals = set(a.get("values") or [])
        out[a["id"]] = vals
    return out


def term_index(reg: dict) -> dict[str, Any]:
    return {
        "node_class": {c["id"] for c in reg.get("node_classes") or []},
        "predicate": {p["id"] for p in reg.get("predicates") or []},
        "facet_axis": {a["id"] for a in reg.get("facet_axes") or []} | {a["id"] for a in reg.get("entity_facet_axes") or []},
        "qualifier": set((reg.get("qualifiers") or {}).keys()),
        "node_property": set(core_node_properties(reg)),
        "axis_values": axis_values(reg),
    }


def reconciliation_ids(path: Path | None = None) -> tuple[set[str], set[str]] | None:
    """(artifact ids, owner decision ids) from the reconciliation record, or None if it does not exist yet."""
    path = RECONCILIATION if path is None else path
    if not path.is_file():
        return None
    rec = load_yaml(path) or {}
    return ({str(a.get("id")) for a in rec.get("artifacts") or []},
            {str(d.get("id")) for d in rec.get("owner_decisions") or []})


def resolve_legacy_target(kind: str, canon: Any, idx: dict, *, qualifier: Any = None, axis: Any = None,
                          qualifiers: dict | None = None, deprecated: set[str] | None = None) -> str | None:
    """Return an error fragment if `canon` is not a `kind` term in the registry, else None."""
    if kind == "qualifier_value":
        q = (qualifiers or {}).get(qualifier)
        if q is None or canon not in (q.get("values") or []):
            return f"{canon!r} is not a value of qualifier {qualifier!r}"
        return None
    if kind == "facet_value":
        if axis not in idx["facet_axis"]:
            return f"{canon!r}: {axis!r} is not a facet axis in the registry"
        vals = idx["axis_values"].get(axis)
        if vals is not None and canon not in vals:
            return f"{canon!r} is not a value of facet axis {axis!r}"
        return None
    if canon not in idx[kind]:
        return f"{canon!r} is not a {kind} in the registry"
    if kind == "predicate" and canon in (deprecated or set()):
        return f"{canon!r} is deprecated"
    return None


def STANDING_VALUES_OF(qualifiers: dict) -> set[str]:
    return set((qualifiers.get(STANDING_QUALIFIER) or {}).get("values") or [])


def validate_legacy_map(lm: dict, reg: dict, rep: Report, *, reconciliation: tuple[set[str], set[str]] | None = None) -> None:
    """Check the legacy map. Handles both formats: the old one (kind, canonical, match, note) and
    the new one (adds kind values, match none with disposition, targets, direction, do_not_export,
    decision_ref, legacy_kind, axis, source artifact ids and vocabularies). `reconciliation` is
    (artifact ids, decision ids) from the reconciliation record, or None when there is none."""
    idx = term_index(reg)
    sources = {s["id"] for s in lm.get("sources") or []}
    seen: set[tuple[str, str, str, str]] = set()
    qualifiers = reg.get("qualifiers") or {}
    deprecated = {p["id"] for p in reg.get("predicates") or [] if p.get("status") == "deprecated"}
    if lm.get("non_authorizing") is not True:
        rep.err("legacy map: non_authorizing must be true")
    for s in lm.get("sources") or []:
        art = s.get("artifact")
        if not isinstance(art, str) or not ARTIFACT_ID.match(art):
            rep.err(f"legacy map: source {s.get('id')!r} needs artifact: PWnn")
        elif reconciliation is not None and art not in reconciliation[0]:
            rep.err(f"legacy map: source {s.get('id')!r} names artifact {art!r} missing from the reconciliation record")
    for t in lm.get("terms") or []:
        legacy = t.get("legacy")
        key = (str(legacy), str(t.get("source")), str(t.get("qualifier", "")), str(t.get("axis", "")))
        if key in seen:
            rep.err(f"legacy map: duplicate entry {key}")
        seen.add(key)
        if t.get("source") not in sources:
            rep.err(f"legacy map: {legacy!r} names unknown source {t.get('source')!r}")
        kind = t.get("kind")
        match = t.get("match")
        if match not in LEGACY_MATCHES:
            rep.err(f"legacy map: {legacy!r} bad match {match!r}")
        if kind not in LEGACY_KINDS and not (match == "none" and kind is None):
            rep.err(f"legacy map: {legacy!r} bad kind {kind!r}")
            continue
        if t.get("legacy_kind") is not None and t["legacy_kind"] not in LEGACY_LABELS:
            rep.err(f"legacy map: {legacy!r} bad legacy_kind {t['legacy_kind']!r}")
        if t.get("decision_ref") is not None:
            ref = str(t["decision_ref"])
            if not DECISION_ID.match(ref) or (reconciliation is not None and ref not in reconciliation[1]):
                rep.err(f"legacy map: {legacy!r} decision_ref {ref!r} is not a known owner decision")
        if "do_not_export" in t and not isinstance(t["do_not_export"], bool):
            rep.err(f"legacy map: {legacy!r} do_not_export must be true or false")
        if "direction" in t and (t["direction"] != "inverse" or kind != "predicate"):
            rep.err(f"legacy map: {legacy!r} direction must be 'inverse' and only on a predicate")
        lowered = str(legacy).lower()
        if any(w in lowered for w in LEGACY_NO_CANONICAL_WORDS) and t.get("canonical") is not None:
            rep.err(f"legacy map: {legacy!r} contains default, profile, ordering or weighting: "
                    f"its canonical must be null (B11); a user-interface setting never maps into the graph")
        mapped_values = [t.get("canonical")] + [
            (x.get("id") if isinstance(x, dict) else x) for x in (t.get("targets") or [])]
        if t.get("qualifier") == STANDING_QUALIFIER and kind == "qualifier_value" \
                and any(x in STANDING_VALUES_OF(qualifiers) for x in mapped_values if x):
            if t.get("decision_ref") != "OD-1":
                rep.err(f"legacy map: {legacy!r} maps to a doctrinal_standing value and needs decision_ref OD-1 (B12)")
            if STANDING_MEASURE_PHRASE not in str(t.get("note") or ""):
                rep.err(f"legacy map: {legacy!r} maps to a doctrinal_standing value: its note must say "
                        f"'{STANDING_MEASURE_PHRASE}' (B12)")
        if match == "none":
            if t.get("canonical") is not None:
                rep.err(f"legacy map: {legacy!r} match none needs canonical null")
            if t.get("disposition") not in LEGACY_DISPOSITIONS:
                rep.err(f"legacy map: {legacy!r} match none needs a disposition ({', '.join(sorted(LEGACY_DISPOSITIONS))})")
            if not t.get("note"):
                rep.err(f"legacy map: {legacy!r} needs a note for a none match")
            if t.get("targets"):
                rep.err(f"legacy map: {legacy!r} match none cannot have targets")
            continue
        if "disposition" in t:
            rep.err(f"legacy map: {legacy!r} disposition is only for match none")
        canon = t.get("canonical")
        problem = resolve_legacy_target(kind, canon, idx, qualifier=t.get("qualifier"), axis=t.get("axis"),
                                        qualifiers=qualifiers, deprecated=deprecated)
        if problem:
            rep.err(f"legacy map: {legacy!r} -> {problem}")
        targets = t.get("targets")
        if targets is not None:
            if match != "split" or not isinstance(targets, list) or len(targets) < 2:
                rep.err(f"legacy map: {legacy!r} targets need match split and at least two entries")
                targets = []
            for n, tg in enumerate(targets):
                tkind, tid, tq, tax = (kind, tg, t.get("qualifier"), t.get("axis"))
                if isinstance(tg, dict):
                    tkind, tid, tq, tax = tg.get("kind"), tg.get("id"), tg.get("qualifier"), tg.get("axis")
                    if tkind not in LEGACY_KINDS:
                        rep.err(f"legacy map: {legacy!r} target {tid!r} bad kind {tkind!r}")
                        continue
                tproblem = resolve_legacy_target(tkind, tid, idx, qualifier=tq, axis=tax,
                                                 qualifiers=qualifiers, deprecated=deprecated)
                if tproblem:
                    rep.err(f"legacy map: {legacy!r} target {tproblem}")
                if n == 0 and tid != canon:
                    rep.err(f"legacy map: {legacy!r} canonical must be the first target")
        if match in {"close", "split"} and not t.get("note"):
            rep.err(f"legacy map: {legacy!r} needs a note for a {match} match")
    terms_by_source: dict[str, set[str]] = {}
    for t in lm.get("terms") or []:
        terms_by_source.setdefault(str(t.get("source")), set()).add(str(t.get("legacy")))
    vocab_ids: set[str] = set()
    for voc in lm.get("vocabularies") or []:
        vid = voc.get("id")
        if vid in vocab_ids:
            rep.err(f"legacy map: duplicate vocabulary {vid!r}")
        vocab_ids.add(vid)
        if voc.get("source") not in sources:
            rep.err(f"legacy map: vocabulary {vid!r} names unknown source {voc.get('source')!r}")
        if not voc.get("field"):
            rep.err(f"legacy map: vocabulary {vid!r} needs a field")
        values = voc.get("values")
        if not isinstance(values, list) or not values or len(values) != len({str(x) for x in values}):
            rep.err(f"legacy map: vocabulary {vid!r} needs a non-empty list of unique values")
            continue
        for val in values:
            if str(val) not in terms_by_source.get(str(voc.get("source")), set()):
                rep.err(f"legacy map: vocabulary {vid!r} value {val!r} has no term entry for source {voc.get('source')!r}")


def crosswalk(lm: dict, reg: dict, name: str) -> list[tuple[str, dict[str, list[str]]]]:
    """For a qualifier or facet axis `name`: (canonical value, {source: [legacy values]}) rows, in
    the registry's value order, then any canonical values the map lists that the registry does not,
    then unmapped (match none) legacy values under '(none: <disposition>)'."""
    qualifiers = reg.get("qualifiers") or {}
    vals = axis_values(reg).get(name)
    if vals is None and name in qualifiers:
        order = list((qualifiers[name] or {}).get("values") or [])
    else:
        ax = next((a for a in reg.get("entity_facet_axes") or [] if a.get("id") == name), None)
        order = list((ax or {}).get("values") or []) if ax and not ax.get("values_from_qualifier") else \
            list((qualifiers.get((ax or {}).get("values_from_qualifier")) or {}).get("values") or [])
    rows: dict[str, dict[str, list[str]]] = {v: {} for v in order}
    for t in lm.get("terms") or []:
        if not ((t.get("kind") == "qualifier_value" and t.get("qualifier") == name)
                or (t.get("kind") == "facet_value" and t.get("axis") == name)
                or (t.get("match") == "none" and name in (t.get("qualifier"), t.get("axis")))):
            continue
        keys = [f"(none: {t.get('disposition')})"] if t.get("match") == "none" else \
            [t["canonical"]] + [x if isinstance(x, str) else x.get("id") for x in (t.get("targets") or [])[1:]]
        for key in keys:
            rows.setdefault(key, {}).setdefault(str(t.get("source")), []).append(str(t.get("legacy")))
    return list(rows.items())


def format_crosswalk(name: str, rows: list[tuple[str, dict[str, list[str]]]]) -> str:
    sources = sorted({src for _, per in rows for src in per})
    lines = [f"Crosswalk for {name}: canonical value against legacy values by source",
             "| " + " | ".join([name] + sources) + " |",
             "|" + "---|" * (len(sources) + 1)]
    for canon, per in rows:
        lines.append("| " + " | ".join([canon] + [", ".join(per.get(src, [])) for src in sources]) + " |")
    return "\n".join(lines)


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
    lane_predicates = {p["id"] for p in reg.get("predicates") or [] if p.get("lane") == CREEDAL_ADAPTER_LANE}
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
        if kind == "predicate" and (core in CREEDAL_ADAPTER_PREDICATES or core in lane_predicates):
            if m.get("mapping_status") != "needs_review" and m.get("requires_claimant") is not True:
                rep.err(f"adapter {name}: {et!r} maps to {core!r}, a creedal-standing predicate: it needs "
                        f"mapping_status needs_review or requires_claimant: true")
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
    _check_pack_properties(pack, merged, err)
    _check_standing_and_condemns(pack, merged, err)
    _check_baseline(pack, merged, err, ns)
    for ax in pack.get("entity_facet_axes") or []:
        for v in ax.get("values") or []:
            if v in VERDICT_VALUES:
                err(f"facet axis {ax.get('id')}: value {v!r} is a verdict word; use it only as a claimant-bound qualifier value")

    _validate_pack_questions(pack, reg, merged, rep, ns, seen)


def _lineage(merged: dict, cls: str) -> set[str]:
    broader = {c["id"]: c.get("broader") for c in merged.get("node_classes") or []}
    out, node, hops = set(), cls, 0
    while node and hops <= len(broader):
        out.add(node)
        node, hops = broader.get(node), hops + 1
    return out


def _check_pack_properties(pack: dict, merged: dict, err) -> None:
    """node_property_values, conditional_required_node_properties and external_id_schemes (pack keys, all optional)."""
    classes = {c["id"] for c in merged.get("node_classes") or []}
    props = set(core_node_properties(merged))
    axes_vals = axis_values(merged)
    axes_apply: dict[str, set[str]] = {}
    for a in list(merged.get("facet_axes") or []) + list(merged.get("entity_facet_axes") or []):
        axes_apply.setdefault(a.get("id", ""), set()).update(a.get("applies_to") or [])
    snake = re.compile(r"^[a-z][a-z0-9]*(_[a-z0-9]+)*$")

    values = pack.get("node_property_values")
    if values is not None and not isinstance(values, dict):
        err("node_property_values must map a property name to a list of values")
        values = {}
    for name, vals in (values or {}).items():
        base = str(name).split(".", 1)[0]
        if base not in props:
            err(f"node_property_values: {name!r} is not a node property (use <property> or <property>.<field>)")
        if not isinstance(vals, list) or not vals or len(vals) != len(set(vals)):
            err(f"node_property_values.{name}: values must be a non-empty list without duplicates")
            continue
        for v in vals:
            if not snake.match(str(v)):
                err(f"node_property_values.{name}: value {v!r} must be snake_case")

    schemes = pack.get("external_id_schemes")
    if schemes is not None:
        if not isinstance(schemes, list) or not schemes or len(schemes) != len(set(schemes)):
            err("external_id_schemes must be a non-empty list without duplicates")
            schemes = []
        if "external_ids" not in props:
            err("external_id_schemes needs the external_ids node property")
        for sch in schemes:
            if not snake.match(str(sch)):
                err(f"external_id_schemes: {sch!r} must be snake_case")

    cond = pack.get("conditional_required_node_properties")
    if cond is not None and not isinstance(cond, list):
        err("conditional_required_node_properties must be a list")
        cond = []
    for n, rule in enumerate(cond or []):
        where = f"conditional_required_node_properties[{n}]"
        if not isinstance(rule, dict):
            err(f"{where}: must be a mapping")
            continue
        cls = rule.get("class")
        if cls not in classes:
            err(f"{where}: class {cls!r} is not a node class")
            continue
        when = rule.get("when") or {}
        axis, val = when.get("axis"), when.get("value")
        if axis not in axes_vals:
            err(f"{where}: when.axis {axis!r} is not a facet axis")
        elif not (axes_apply.get(axis, set()) & _lineage(merged, cls)):
            err(f"{where}: when.axis {axis!r} does not apply to {cls}")
        elif axes_vals[axis] is not None and val not in axes_vals[axis]:
            err(f"{where}: when.value {val!r} is not a value of {axis}")
        need = rule.get("require") or []
        one_of = rule.get("one_of") or []
        if not need and not one_of:
            err(f"{where}: needs require or one_of")
        if not isinstance(need, list) or len(need) != len(set(need)):
            err(f"{where}: require must be a list without duplicates")
            need = []
        groups = [need] + [g for g in one_of if isinstance(g, list)]
        if any(not isinstance(g, list) or not g for g in one_of):
            err(f"{where}: one_of must be a list of non-empty lists")
        for name in [n2 for g in groups for n2 in g]:
            on_axis = name in axes_apply and bool(axes_apply[name] & _lineage(merged, cls))
            if name not in props and not on_axis:
                err(f"{where}: {name!r} is not a node property or a facet axis applying to {cls}")


def _check_standing_and_condemns(pack: dict, merged: dict, err) -> None:
    """OD-1 and OD-2 rules. doctrinal_standing is a claimant-bound qualifier allowed only on
    receives and rejects with claimant, tradition_scope and evidence_ref; it is never a node
    property, facet axis or facet value. condemns belongs to a Council or Decree, is never exported
    as a genealogy edge, and an Agent issues the Decree."""
    standing = (merged.get("qualifiers") or {}).get(STANDING_QUALIFIER)
    standing_values = set((standing or {}).get("values") or [])
    if STANDING_QUALIFIER in (pack.get("qualifiers") or {}) and standing.get("claimant_bound") is not True:
        err(f"qualifier {STANDING_QUALIFIER}: must be claimant_bound: true")
    if STANDING_QUALIFIER in set(pack.get("node_properties") or []):
        err(f"{STANDING_QUALIFIER} may not be a node property; it is a qualifier on receives or rejects")
    for ax in pack.get("entity_facet_axes") or []:
        if ax.get("id") == STANDING_QUALIFIER or ax.get("values_from_qualifier") == STANDING_QUALIFIER:
            err(f"{STANDING_QUALIFIER} may not be a facet axis; a node never carries a standing label")
        if standing_values and standing_values & set(ax.get("values") or []):
            err(f"facet axis {ax.get('id')}: {STANDING_QUALIFIER} values are never facet values")
    for name, vals in (pack.get("node_property_values") or {}).items():
        if standing_values and standing_values & set(vals if isinstance(vals, list) else []):
            err(f"node_property_values.{name}: {STANDING_QUALIFIER} values are never node property values")
    qnames = set((merged.get("qualifiers") or {}).keys())
    for pred in pack.get("predicates") or []:
        pid = pred.get("id")
        carried = [q for q in (pred.get("required_qualifiers") or []) + (pred.get("allowed_qualifiers") or [])]
        for q in pred.get("allowed_qualifiers") or []:
            if q not in qnames:
                err(f"predicate {pid}: allowed_qualifiers names unknown qualifier {q!r}")
        if STANDING_QUALIFIER in carried:
            if pid not in STANDING_PREDICATES:
                err(f"predicate {pid}: {STANDING_QUALIFIER} is allowed only on receives and rejects")
            needs = (pred.get("qualifier_requires") or {}).get(STANDING_QUALIFIER) or []
            if not STANDING_REQUIRES <= set(needs):
                err(f"predicate {pid}: qualifier_requires.{STANDING_QUALIFIER} must include "
                    f"{', '.join(sorted(STANDING_REQUIRES))}")
            if "claimant" not in (pred.get("required_qualifiers") or []):
                err(f"predicate {pid}: {STANDING_QUALIFIER} needs claimant as a required qualifier")
            if "DoctrinalPosition" not in (pred.get("range") or []):
                err(f"predicate {pid}: {STANDING_QUALIFIER} needs DoctrinalPosition in the range")
    by_id = {p.get("id"): p for p in merged.get("predicates") or []}
    cond = next((p for p in pack.get("predicates") or [] if p.get("id") == "condemns"), None)
    if cond is not None:
        extra = set(cond.get("domain") or []) - CONDEMNS_DOMAIN
        if extra:
            err(f"predicate condemns: domain must be Council or Decree only (found {sorted(extra)}); an authority issues a Decree")
        if cond.get("do_not_export") is not True:
            err("predicate condemns: do_not_export must be true (never exported as a genealogy edge verb)")
        rule = str(cond.get("decision_rule") or "")
        if "asserted_by_source" not in rule or "reviewed_semantic" not in rule or "model" not in rule:
            err("predicate condemns: decision_rule must limit assertion_mode to asserted_by_source or reviewed_semantic, never a model candidate")
        issues = by_id.get("issues") or {}
        if "Agent" not in (issues.get("domain") or []) or "Decree" not in (issues.get("range") or []):
            err("predicate issues: must cover Agent -> Decree so an authority's act has an issuer")


def _check_baseline(pack: dict, merged: dict, err, ns: str = "") -> None:
    """The baseline guard (T990, owner-gated). Scripture (the 66 books) and the Nicene creed text are
    the only fixed points. B0 block complete; B1 no forbidden key in node properties, qualifiers,
    facet axes, facet values or pack keys; B2 standing claimant classes; B7 candidate-edge qualifiers
    known. B10 to B12 live in the adapter and legacy checks."""
    block = pack.get("baseline")
    if block is None:
        if ns in BASELINE_REQUIRED_PACKS:
            err("baseline block missing (B0)")
        return
    if not isinstance(block, dict):
        err("baseline must be a mapping (B0)")
        return
    if block.get("owner_gated") is not True:
        err("baseline.owner_gated must be true (B0)")
    refs = block.get("decision_refs")
    if not isinstance(refs, list) or not refs or any(not str(r or "").strip() for r in refs):
        err("baseline.decision_refs must be a non-empty list of non-empty references (B0)")
    for d in block.get("pending_decisions") or []:
        if not DECISION_ID.match(str(d)):
            err(f"baseline.pending_decisions: {d!r} is not an OD-n id (B0)")
    ct = block.get("creedal_test") or {}
    for key in ("owner_confirmed_bodies", "fixture_pending_bodies"):
        if not isinstance(ct.get(key), list):
            err(f"baseline.creedal_test.{key} must be a list (B0)")
    if not DECISION_ID.match(str(ct.get("owner_confirmed_decision"))) or str(ct.get("owner_confirmed_decision")) not in [str(d) for d in block.get("pending_decisions") or []]:
        err("baseline.creedal_test.owner_confirmed_decision must be an OD-n id listed in pending_decisions (B0)")
    if not isinstance(ct.get("review_status"), list) or not ct.get("review_status"):
        err("baseline.creedal_test.review_status must be a non-empty list (B0)")
    creed = (block.get("creed") or {}).get("nodes")
    if not isinstance(creed, list) or not creed or any(not CREED_NODE_ID.match(str(n)) for n in creed):
        err("baseline.creed.nodes must list declared creed node ids (creed.<name>) (B0)")
    for where, val in (("creedal_test.object_in", (block.get("creedal_test") or {}).get("object_in")),
                       ("creedal_test.disqualifier.object_in",
                        ((block.get("creedal_test") or {}).get("disqualifier") or {}).get("object_in")),
                       ("standing.values_measured_against", (block.get("standing") or {}).get("values_measured_against"))):
        if val != "creed.nodes":
            err(f"baseline.{where} must be creed.nodes, the declared creed (B0)")
    scripture = block.get("scripture") or {}
    if scripture.get("book_count") != 66:
        err(f"baseline.scripture.book_count must be 66, found {scripture.get('book_count')!r} (B0)")
    if scripture.get("deuterocanon") != "per_tradition_via_CanonList":
        err("baseline.scripture.deuterocanon must be per_tradition_via_CanonList; deuterocanon is never baseline (B0)")
    ref = scripture.get("canon_profile_ref")
    if not ref or not (ROOT / str(ref)).is_file():
        err(f"baseline.scripture.canon_profile_ref {ref!r} must be an existing repo file (B0)")
    persons = block.get("divine_persons")
    if not isinstance(persons, list) or len(persons) != 3 or len(set(persons)) != 3:
        err("baseline.divine_persons must be a closed list of exactly three ids (B0)")
    classes = {c["id"] for c in merged.get("node_classes") or []}
    for cls in (block.get("baseline_marker") or {}).get("allowed_on_classes") or []:
        if cls not in classes:
            err(f"baseline.baseline_marker.allowed_on_classes: unknown class {cls!r} (B0)")

    # B1: forbidden keys
    forbidden = {str(k) for k in block.get("forbidden_keys") or []}
    if not forbidden:
        err("baseline.forbidden_keys must be a non-empty list (B1)")
    hits: list[str] = []
    for k in pack:
        if k != "baseline" and k in forbidden:
            hits.append(f"pack key {k!r}")
    for prop in pack.get("node_properties") or []:
        if prop in forbidden:
            hits.append(f"node property {prop!r}")
    for qname in (pack.get("qualifiers") or {}):
        if qname in forbidden:
            hits.append(f"qualifier {qname!r}")
    for ax in pack.get("entity_facet_axes") or []:
        if ax.get("id") in forbidden:
            hits.append(f"facet axis {ax.get('id')!r}")
        for val in ax.get("values") or []:
            if val in forbidden:
                hits.append(f"facet value {val!r} on axis {ax.get('id')!r}")
    for h in hits:
        err(f"baseline.forbidden_keys: {h} (B1)")

    # B2: who may give a standing
    claimant_classes = set((block.get("standing") or {}).get("claimant_classes") or [])
    if not claimant_classes:
        err("baseline.standing.claimant_classes must be non-empty (B2)")
    domain: set[str] = set()
    for p in merged.get("predicates") or []:
        if p.get("id") in STANDING_PREDICATES:
            domain |= set(p.get("domain") or [])
    if claimant_classes - domain:
        err(f"baseline.standing.claimant_classes {sorted(claimant_classes - domain)} are not in the domain of receives or rejects (B2)")
    if claimant_classes & BASELINE_BAD_CLAIMANT_CLASSES:
        err(f"baseline.standing.claimant_classes may not contain {sorted(claimant_classes & BASELINE_BAD_CLAIMANT_CLASSES)}: "
            "an individual or a single work cannot confer standing (B2)")

    # B7: candidate edges never carry these qualifiers
    qnames = set((merged.get("qualifiers") or {}).keys())
    never = block.get("candidate_edges_never_carry")
    if not isinstance(never, list) or not never:
        err("baseline.candidate_edges_never_carry must be a non-empty list (B7)")
    for q in never or []:
        if q not in qnames:
            err(f"baseline.candidate_edges_never_carry names unknown qualifier {q!r} (B7)")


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
    known = idx["node_class"] | idx["predicate"] | idx["facet_axis"] | idx["qualifier"] | idx["node_property"]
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
    validate_legacy_map(load_yaml(LEGACY_MAP), merged, rep, reconciliation=reconciliation_ids())
    for path in sorted(ADAPTER_DIR.glob("*.adapter.yaml")):
        validate_adapter(load_yaml(path), merged, rep, path.name, namespaces)
    validate_competency(load_yaml(COMPETENCY), reg, rep)
    return rep.errors


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--crosswalk", metavar="QUALIFIER_OR_AXIS",
                    help="print a qualifier or facet axis against the legacy values of each source")
    args = ap.parse_args(argv)
    if args.crosswalk:
        reg = load_yaml(REGISTRY)
        merged = merged_registry(reg, [p for _, p in load_packs()])
        name = args.crosswalk
        if name not in term_index(merged)["facet_axis"] and name not in term_index(merged)["qualifier"]:
            print(f"FAIL: {name!r} is not a qualifier or facet axis", file=sys.stderr)
            return 1
        print(format_crosswalk(name, crosswalk(load_yaml(LEGACY_MAP), merged, name)))
        return 0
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
