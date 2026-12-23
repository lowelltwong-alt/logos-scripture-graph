#!/usr/bin/env python3
"""Validate the T990 prior-work reconciliation record against the legacy term map and the ontology.

Reads config/ontology/PRIOR_WORK_RECONCILIATION.yaml. Checks that every artifact in the inventory (count read from inventory_ref, PW01-PW34) is present
and unique, and that no decided OD keeps decision_pending, that every artifact has a valid disposition and was examined, that mapped or adopted
work points at a legacy source with terms or at a real core or pack term, that out_of_scope and
superseded rows say why, that every legacy-map source names an artifact and every artifact's
legacy_sources exist, that every conflict and gap carries a resolution, that every decision_ref
names an owner decision, every OD id used by a pack's baseline block exists in owner_decisions, and that every core_gap_deferred legacy row is listed in core_gaps_deferred.
Non-authorizing: it reads files and reports; it never edits data.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import validate_ontology_core as v  # noqa: E402

DISPOSITIONS = {"adopted", "partly_adopted", "mapped", "out_of_scope", "superseded", "owner_decision"}
NEEDS_TERMS = {"adopted", "partly_adopted", "mapped"}
NEEDS_REASON = {"out_of_scope", "superseded"}
EXAMINED = {"full", "partial"}


def known_terms(merged: dict) -> set[str]:
    """Every term name a record may cite: classes, predicates, axes, qualifiers, node properties."""
    idx = v.term_index(merged)
    names: set[str] = set()
    for key in ("node_class", "predicate", "facet_axis", "qualifier", "node_property"):
        names |= set(idx[key])
    return names


def _refs(row: dict) -> list[str]:
    ref = row.get("decision_ref")
    return [str(x) for x in (ref if isinstance(ref, list) else [ref])] if ref else []


def _pending_refs(row: dict) -> list[str]:
    ref = row.get("decision_pending")
    return [str(x) for x in (ref if isinstance(ref, list) else [ref])] if ref else []


OD_IN_TEXT = re.compile(r"OD-\d+")


def baseline_decision_ids(pack: dict) -> set[str]:
    """Every OD id a pack's baseline block uses: pending_decisions, pending_owner_decision keys, and
    any OD-n named in the block's text."""
    block = pack.get("baseline") or {}
    ids = {str(d) for d in block.get("pending_decisions") or []}
    ids |= {str(k) for k in ((block.get("creed") or {}).get("pending_owner_decision") or {})}
    ids |= set(OD_IN_TEXT.findall(json.dumps(block, default=str)))
    return ids


def validate_record(rec: dict, lm: dict, merged: dict, rep: Any, packs: list[dict] | None = None) -> None:
    err = rep.err
    arts = rec.get("artifacts") or []
    ids = [str(a.get("id")) for a in arts]
    if len(ids) != len(set(ids)):
        err("reconciliation: duplicate artifact ids")
    # The expected set comes from the record's own inventory_ref count (e.g. "(34 artifacts, PW01-PW34)").
    m = re.search(r"\((\d+) artifacts", str(rec.get("inventory_ref") or ""))
    if not m:
        err("reconciliation: inventory_ref must state the artifact count, e.g. '(34 artifacts, PW01-PW34)'")
        expected_n = 0
    else:
        expected_n = int(m.group(1))
    if expected_n and len(arts) != expected_n:
        err(f"reconciliation: inventory_ref says {expected_n} artifacts, found {len(arts)}")
    for n in range(1, expected_n + 1):
        if f"PW{n:02d}" not in ids:
            err(f"reconciliation: PW{n:02d} is missing")
    for i in ids:
        mm = re.fullmatch(r"PW(\d+)", i)
        if not mm or not 1 <= int(mm.group(1)) <= expected_n:
            err(f"reconciliation: artifact id {i!r} is outside the inventory PW01-PW{expected_n:02d}")
    decisions = {str(d.get("id")) for d in rec.get("owner_decisions") or []}
    for d in rec.get("owner_decisions") or []:
        if d.get("status") == "decided" and "decision_pending" in d:
            err(f"reconciliation: {d.get('id')} is decided but still carries decision_pending")
    for coll in ("artifacts", "conflicts", "gaps"):
        decided = {str(d.get("id")) for d in rec.get("owner_decisions") or [] if d.get("status") == "decided"}
        for row in rec.get(coll) or []:
            for ref in _pending_refs(row):
                if ref in decided:
                    err(f"reconciliation: {row.get('id')} has stale decision_pending {ref} (decided)")
    for pack in packs or []:
        for od in sorted(baseline_decision_ids(pack)):
            if od not in decisions:
                err(f"reconciliation: pack {pack.get('namespace')} baseline uses {od}, which is not in owner_decisions")
    sources = {str(s.get("id")): str(s.get("artifact")) for s in lm.get("sources") or []}
    terms = known_terms(merged)
    terms_by_source: dict[str, int] = {}
    for t in lm.get("terms") or []:
        terms_by_source[str(t.get("source"))] = terms_by_source.get(str(t.get("source")), 0) + 1
    for a in arts:
        aid = a.get("id")
        disp = a.get("disposition")
        if disp not in DISPOSITIONS:
            err(f"reconciliation: {aid} bad disposition {disp!r}")
        if a.get("examined") not in EXAMINED:
            err(f"reconciliation: {aid} examined must be full or partial (not_examined is not allowed)")
        if not a.get("paths"):
            err(f"reconciliation: {aid} needs paths")
        legacy = [str(x) for x in a.get("legacy_sources") or []]
        for s in legacy:
            if s not in sources:
                err(f"reconciliation: {aid} legacy source {s!r} is not in the legacy map")
            elif sources[s] != aid:
                err(f"reconciliation: {aid} lists legacy source {s!r}, but the map assigns it to {sources[s]}")
        pack = [str(x) for x in a.get("pack_terms") or []]
        for term in pack:
            if term not in terms:
                err(f"reconciliation: {aid} pack term {term!r} is not in the core or a pack")
        if disp in NEEDS_TERMS and not (any(terms_by_source.get(s, 0) >= 1 for s in legacy) or any(t in terms for t in pack)):
            err(f"reconciliation: {aid} is {disp} but has no legacy source with a term and no resolving pack term")
        if disp in NEEDS_REASON and not a.get("reason"):
            err(f"reconciliation: {aid} is {disp} and needs a reason")
        for item in a.get("items") or []:
            if item.get("disposition") not in DISPOSITIONS or item.get("examined") not in EXAMINED:
                err(f"reconciliation: {aid} item {item.get('id')!r} needs a valid disposition and examined")
            if item.get("disposition") in NEEDS_REASON and not item.get("reason"):
                err(f"reconciliation: {aid} item {item.get('id')!r} needs a reason")
        for ref in _refs(a):
            if ref not in decisions:
                err(f"reconciliation: {aid} decision_ref {ref!r} is not an owner decision")
    for sid, art in sources.items():
        if art not in ids:
            err(f"reconciliation: legacy source {sid!r} names {art!r}, which is not in the record")
    for kind in ("conflicts", "gaps"):
        prefix = "C" if kind == "conflicts" else "G"
        have = {str(r.get("id")): r for r in rec.get(kind) or []}
        for n in range(1, (17 if prefix == "C" else 11) + 1):
            row = have.get(f"{prefix}{n}")
            if row is None or not row.get("resolution"):
                err(f"reconciliation: {prefix}{n} is missing or has no resolution")
        for row in have.values():
            for ref in _refs(row):
                if ref not in decisions:
                    err(f"reconciliation: {row.get('id')} decision_ref {ref!r} is not an owner decision")
            for art in row.get("refs") or []:
                if art not in ids:
                    err(f"reconciliation: {row.get('id')} refs unknown artifact {art!r}")
    listed = {str(x) for x in rec.get("core_gaps_deferred") or []}
    for t in lm.get("terms") or []:
        if t.get("disposition") == "core_gap_deferred" and str(t["legacy"]) not in listed and f"{t['source']}:{t['legacy']}" not in listed:
            err(f"reconciliation: legacy row {t['legacy']!r} ({t['source']}) is core_gap_deferred but not in core_gaps_deferred")
    for t in lm.get("terms") or []:
        if t.get("decision_ref") and str(t["decision_ref"]) not in decisions:
            err(f"reconciliation: legacy row {t['legacy']!r} decision_ref {t['decision_ref']!r} is not an owner decision")


def validate_all(record_path: Path = v.RECONCILIATION) -> list[str]:
    rep = v.Report()
    if not record_path.is_file():
        return [f"reconciliation: {record_path} does not exist"]
    reg = v.load_yaml(v.REGISTRY)
    packs = [p for _, p in v.load_packs()]
    merged = v.merged_registry(reg, packs)
    validate_record(v.load_yaml(record_path), v.load_yaml(v.LEGACY_MAP), merged, rep, packs=packs)
    return rep.errors


def main() -> int:
    errors = validate_all()
    for e in errors:
        print(f"FAIL: {e}")
    if errors:
        return 1
    rec = v.load_yaml(v.RECONCILIATION)
    print(f"Prior-work reconciliation OK: {len(rec['artifacts'])} artifacts, {len(rec['conflicts'])} conflicts, "
          f"{len(rec['gaps'])} gaps, {len(rec['core_gaps_deferred'])} core gaps deferred")
    return 0


if __name__ == "__main__":
    sys.exit(main())
