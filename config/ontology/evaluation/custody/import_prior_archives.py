"""Importer for the prior archives' fixtures (T990 reconcile, section 7).

Reads the four copied fixtures in fixtures/prior_archives/ (no network, never the
original paths) and turns each field into a node property, a facet value or an
edge qualifier through config/ontology/legacy_term_map.yaml.

How a field finds its home
1. The legacy map: an entry whose `source` is the fixture's source id and whose
   `legacy` is the field path (dotted, list indexes dropped), or its last segment.
2. If the map has no entry for that source yet, FALLBACK_HOMES (the field homes
   listed in RECONCILE.md 3.3) is used and the field is reported as `from: fallback`.
3. A field with neither is `unhoused`; the test "every field has a home" fails on it.
   A field the map files under `none` is housed (the disposition says why it stays out).

`apply()` writes node properties into per-role dicts; relational fields (edges,
node classes, splits) come back as `relations` for the builder to place.
Run: python import_prior_archives.py   (prints the field report)
"""
import csv
import json
import os
import re
from pathlib import Path

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
FIX = os.path.join(HERE, "fixtures", "prior_archives")
MAP = os.path.join(REPO, "config", "ontology", "legacy_term_map.yaml")

FIXTURE_FILES = {
    "trust_archive_manifest": "trust_manifest.westcott_hort.json",
    "manuscript_photo_catalog": "catalog.sinaiticus_lake.json",
    "boundary_provenance_yaml": "irenaeus_anf01.PROVENANCE.yaml",
    "church_fathers_manifest": "church_fathers.nas_manifest.anf01.tsv",
}


# ---------------------------------------------------------------- loading
def load_fixture(source):
    """Return (wrapper, record) for a fixture. The header comment is dropped."""
    path = os.path.join(FIX, FIXTURE_FILES[source])
    if path.endswith(".json"):
        d = json.load(open(path, encoding="utf-8"))
        header = d.pop("_fixture_header")
        items = d.pop("items")
        assert len(items) == 1
        return {"_header": header, **d}, items[0]
    if path.endswith(".yaml"):
        text = open(path, encoding="utf-8").read()
        header = text.splitlines()[0]
        return {"_header": header}, yaml.safe_load(text)
    lines = open(path, encoding="utf-8").read().splitlines()
    header = lines[0]
    rows = list(csv.DictReader([x for x in lines[1:] if x], delimiter="\t"))
    assert len(rows) == 1
    return {"_header": header}, rows[0]


def field_paths(obj, prefix=""):
    """Dotted paths of every leaf field (a list of records contributes its members' leaves; list indexes dropped).
    Containers are not fields: their members carry the entries."""
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = f"{prefix}.{k}" if prefix else k
            sub = field_paths(v, p) if isinstance(v, (dict, list)) else []
            out += sub if sub else [p]
    elif isinstance(obj, list):
        for x in obj:
            out += field_paths(x, prefix)
    return list(dict.fromkeys(out))


def source_fields(source):
    # the wrapper keys of the fixture file (schema, generated, task, note) belong to the manifest file, not to the record; they are not fields here
    _wrapper, rec = load_fixture(source)
    return field_paths(rec)


# ---------------------------------------------------------------- the homes
# (kind, canonical, role, disposition-or-note). role: work, edition, scan, copy, edge (placed by the
# builder), none (kept out). A canonical of None is a field with no home in the vocabulary.
def H(kind, canonical, role, note=""):
    return {"kind": kind, "canonical": canonical, "role": role, "note": note}


S_TRUST = {
    "wrapper.schema": H("none", None, "none", "stays_in_source_repo"),
    "wrapper.generated": H("none", None, "none", "stays_in_source_repo"),
    "wrapper.task": H("none", None, "none", "stays_in_source_repo"),
    "wrapper.note": H("none", None, "none", "stays_in_source_repo"),
    "id": H("none", None, "none", "stays_in_source_repo"),
    "name": H("node_property", "preferred_label", "work"),
    "category": H("none", None, "none", "derived_view of graph.evidence_role"),
    "area": H("none", None, "none", "derived_view of graph.evidence_role"),
    "tier": H("split", "importance_tier", "work", "importance_tier + rights_class"),
    "importance": H("node_property", "importance_tier", "work"),
    "licence": H("node_property", "license", "scan"),
    "licence_class": H("facet_value", "rights_class", "scan"),
    "licence_verified": H("node_property", "license_verified", "scan"),
    "approx_size": H("none", None, "none", "out_of_scope: an estimate; files carry exact size_bytes"),
    "size_bytes_estimate": H("none", None, "none", "out_of_scope: an estimate; files carry exact size_bytes"),
    "landing_url": H("node_property", "source_url", "scan"),
    "fetch": H("none", None, "none", "container"),
    "fetch.kind": H("node_property", "fetch_kind", "copy"),
    "fetch.identifiers": H("node_property", "external_ids", "scan"),
    "fetch.glob": H("node_property", "fetch_glob", "copy"),
    "nas_path": H("node_property", "nas_path", "copy"),
    "notes": H("qualifier", "note", "edge"),
    "graph": H("none", None, "none", "container"),
    "graph.node_class": H("node_class", "Work", "work"),
    "graph.edition_node_class": H("node_class", "Edition", "edition"),
    "graph.evidence_role": H("facet_value", "evidence_role", "work"),
    "graph.priority": H("node_property", "acquisition_priority", "work"),
    "graph.date_block": H("none", None, "none", "container"),
    "graph.date_block.date_label": H("node_property", "date_label", "work"),
    "graph.date_block.date_precision": H("node_property", "date_precision", "work"),
    "graph.event": H("node_property", None, "none", "NO HOME: textual_criticism_method tag"),
    "custody": H("none", None, "none", "container"),
    "custody.citation": H("node_property", "citation", "scan"),
    "custody.catalogued": H("split", "catalogued_at", "copy", "catalogued_at + catalogued_by"),
    "custody.approved_by_owner": H("node_property", "approved_by_owner_at", "copy"),
    "custody.obtained_from": H("predicate", "obtainedFrom", "edge"),
    "custody.metadata_snapshot": H("split", "metadata_snapshot_url", "copy", "metadata_snapshot_url + metadata_read_at"),
    "custody.how_to_verify": H("node_property", "how_to_verify", "copy"),
    "custody.scans": H("none", None, "none", "container"),
    "custody.scans.archive_org_identifier": H("node_property", "external_ids", "scan"),
    "custody.scans.landing_url": H("node_property", "source_url", "scan"),
    "custody.scans.title_at_source": H("node_property", "title_at_source", "scan"),
    "custody.scans.creator_at_source": H("node_property", "creator_at_source", "scan"),
    "custody.scans.publisher": H("node_property", "publisher", "scan"),
    "custody.scans.publication_date": H("node_property", "publication_date", "scan"),
    "custody.scans.volume": H("node_property", "volume", "scan"),
    "custody.scans.physical_copy_held_by": H("node_property", "physical_copy_held_by", "scan"),
    "custody.scans.digitised_by": H("node_property", "digitised_by", "scan"),
    "custody.scans.scanning_centre": H("node_property", "scanning_centre", "scan"),
    "custody.scans.scan_date": H("node_property", "scan_date", "scan"),
    "custody.scans.library_call_number": H("node_property", "library_call_number", "scan"),
    "custody.scans.rights_statement_at_source": H("node_property", "rights_statement_at_source", "scan"),
    "custody.scans.expected_files": H("node_property", "files", "scan"),
    "custody.scans.expected_files.name": H("node_property", "files", "scan", "files[].name"),
    "custody.scans.expected_files.size": H("node_property", "files", "scan", "files[].size_bytes"),
    "custody.scans.expected_files.md5": H("node_property", "files", "scan", "files[].md5"),
    "custody.scans.expected_files.sha1": H("node_property", "files", "scan", "files[].sha1"),
    "custody.scans.expected_files.mtime": H("node_property", "files", "scan", "files[].mtime"),
    "custody.scans.expected_files.download_url": H("node_property", "files", "scan", "files[].download_url"),
}

S_PHOTO = {
    "wrapper.schema": H("none", None, "none", "stays_in_source_repo"),
    "wrapper.task_id": H("none", None, "none", "stays_in_source_repo"),
    "wrapper.updated": H("none", None, "none", "stays_in_source_repo"),
    "wrapper.note": H("none", None, "none", "stays_in_source_repo"),
    "id": H("none", None, "none", "stays_in_source_repo"),
    "title": H("node_property", "preferred_label", "facsimile"),
    "group": H("node_property", "collection_group", "facsimile"),
    "priority": H("node_property", "acquisition_priority", "facsimile"),
    "rights_class": H("facet_value", "rights_class", "facsimile"),
    "holder": H("split", "holder_note", "facsimile", "keptAt + hostedBy + shelfmark + holder_note"),
    "why": H("qualifier", "note", "edge"),
    "terms_url": H("node_property", "license_url", "facsimile"),
    "terms_note": H("node_property", "terms_note", "facsimile"),
    "nas_subdir": H("node_property", "nas_path", "facsimile"),
    "fetch": H("none", None, "none", "container"),
    "fetch.kind": H("node_property", "fetch_kind", "facsimile"),
    "fetch.identifiers": H("node_property", "external_ids", "facsimile"),
}

S_BOUNDARY = {
    "wrapper.": None,
    "object_type": H("none", None, "none", "stays_in_source_repo"),
    "source_id": H("node_property", "external_ids", "held"),
    "task_id": H("none", None, "none", "stays_in_source_repo"),
    "work": H("predicate", "reproduces", "edge", "target Work"),
    "edition": H("predicate", "reproduces", "edge", "target Edition"),
    "translation": H("predicate", "reproduces", "edge", "target Translation"),
    "copy_source": H("predicate", "copyOf", "edge", "chain"),
    "copy_licence": H("node_property", "license_layers", "held"),
    "format": H("node_property", "file_format", "held"),
    "fetched_on": H("node_property", "downloaded_at", "held"),
    "fetched_by": H("node_property", "fetched_by", "held"),
    "signed_off_record": H("node_property", "rights_decision_ref", "held"),
    "warning": H("qualifier", "note", "edge"),
    "canonical_claim": H("node_property", "canonical_claim", "held"),
    "can_override_scripture": H("node_property", "can_override_scripture", "held"),
    "files": H("node_property", "files", "held"),
    "files.file": H("node_property", "files", "held", "files[].name"),
    "files.wikisource_page": H("node_property", "files", "held", "files[].source_page"),
    "files.fetch_url": H("node_property", "files", "held", "files[].download_url"),
    "files.bytes": H("node_property", "files", "held", "files[].size_bytes"),
    "files.sha256": H("node_property", "files", "held", "files[].sha256"),
}
del S_BOUNDARY["wrapper."]

S_FATHERS = {
    "id": H("node_property", None, "none", "NO HOME: no external_id scheme for the church-fathers manifest id"),
    "tier": H("node_property", "importance_tier", "copy"),
    "topic": H("node_property", "topic_tags", "copy"),
    "author": H("predicate", "authorOf", "edge"),
    "work": H("node_class", "Work", "edge"),
    "edition_or_translation": H("predicate", "reproduces", "edge"),
    "rights_call_needed": H("node_property", "terms_note", "copy", "forces license_verified false"),
    "nas_folder": H("node_property", "nas_path", "copy"),
    "url": H("node_property", "download_url", "copy"),
}

FALLBACK_HOMES = {
    "trust_archive_manifest": S_TRUST,
    "manuscript_photo_catalog": S_PHOTO,
    "boundary_provenance_yaml": S_BOUNDARY,
    "church_fathers_manifest": S_FATHERS,
}


# ---------------------------------------------------------------- the legacy map
def load_map(path=MAP):
    d = yaml.safe_load(open(path, encoding="utf-8"))
    by = {}
    for t in d.get("terms", []):
        by.setdefault(t["source"], {}).setdefault(t["legacy"], []).append(t)
    return d, by


def _map_keys(path):
    segs = path.split(".")
    keys = [path]
    if len(segs) >= 2:
        keys.append(f"{segs[-2]}[].{segs[-1]}")   # a member of a list of records wins over a same-named top-level field
    keys.append(segs[-1])
    keys.append(path.replace("custody.scans.", "").replace("custody.", ""))
    return list(dict.fromkeys(keys))


def lookup(source, path, mp=None):
    """The home of one field path. When the legacy map has entries for this source the map decides whether the field is housed
    (and gives its canonical term, match and disposition); the importer's own handling (role, how to place it) comes from FALLBACK_HOMES.
    When the map has nothing for the source, the fallback table (RECONCILE 3.3) houses it, reported as `from: fallback`. None = unhoused."""
    d, by = mp if mp is not None else load_map()
    fb = FALLBACK_HOMES[source].get(path)
    if source in by:
        rows = by[source]
        for key in _map_keys(path):
            if key in rows:
                t = rows[key][0]
                h = dict(fb) if fb else H(t.get("kind") or "none", t.get("canonical"), "none", t.get("note", ""))
                if t.get("match") == "none":
                    h = dict(h, role="none")
                return dict(h, **{"from": "map", "match": t.get("match"), "disposition": t.get("disposition"), "map_canonical": t.get("canonical"),
                                  "map_kind": t.get("kind"), "targets": t.get("targets"), "map_key": key})
        return None
    if fb is not None and (fb["canonical"] is not None or fb["kind"] == "none"):
        return dict(fb, **{"from": "fallback", "match": None, "disposition": None, "map_canonical": None, "map_kind": None, "targets": None, "map_key": None})
    return None


def field_report(source, mp=None):
    """{path: home or None} for every field of the fixture."""
    mp = mp or load_map()
    return {p: lookup(source, p, mp) for p in source_fields(source)}


def source_in_map(source, mp=None):
    return source in (mp or load_map())[1]


# ---------------------------------------------------------------- conversions
def convert(prop, value):
    """One field value to the type the pack declares for the property."""
    if prop == "scan_date":
        s = str(value)
        return f"{s[0:4]}-{s[4:6]}-{s[6:8]}" if re.fullmatch(r"\d{14}", s) else s
    if prop == "topic_tags":
        return [x.strip() for x in str(value).split(",") if x.strip()]
    if prop == "acquisition_priority":
        return int(value)
    if prop == "sha256":
        return str(value).removeprefix("sha256:")
    return value


def convert_files(rows, source):
    out = []
    for r in rows:
        f = {}
        for k, v in r.items():
            if source == "trust_archive_manifest":
                f[{"size": "size_bytes"}.get(k, k)] = int(v) if k == "size" else v
            else:
                nk = {"file": "name", "wikisource_page": "source_page", "fetch_url": "download_url", "bytes": "size_bytes"}.get(k, k)
                f[nk] = v
        out.append(f)
    return out


# ---------------------------------------------------------------- refusal of quarantined work
QUARANTINE = "quarantine_unreviewed"
STATUS_KEYS = {"status", "source_status", "trust_level", "review_status", "boundary_status"}


class QuarantinedWork(ValueError):
    """A work whose source status is quarantine_unreviewed. The legacy map sends that status to review_status unreviewed and drops the quarantine
    (a handling rule of the boundary repository), so the importer must never admit such a work at all."""


def refuse_quarantined(rec, wrapper=None):
    """Raise QuarantinedWork when the record, or its wrapper, carries source status quarantine_unreviewed on any status-like field."""
    def walk(obj, path):
        if isinstance(obj, dict):
            for k, v in obj.items():
                yield from walk(v, f"{path}.{k}" if path else k)
        elif isinstance(obj, list):
            for x in obj:
                yield from walk(x, path)
        elif isinstance(obj, str) and obj.strip() == QUARANTINE and path.split(".")[-1] in STATUS_KEYS:
            yield path
    hits = list(walk(rec, "")) + list(walk(wrapper or {}, ""))
    if hits:
        raise QuarantinedWork(f"refusing to import a work whose source status is {QUARANTINE} ({', '.join(hits)})")


# ---------------------------------------------------------------- the importer
def apply(source, mp=None):
    """Run one fixture through the map. Returns
    {roles: {role: {prop: value}}, facets: {role: {axis: value}}, relations: [...], unhoused: [...], rec, wrapper}."""
    mp = mp or load_map()
    wrapper, rec = load_fixture(source)
    refuse_quarantined(rec, wrapper)
    roles, facets, relations, unhoused = {}, {}, [], []
    rep = field_report(source, mp)
    for p, h in rep.items():
        if h is None:
            unhoused.append(p)
    # leaf values, with list items flattened for files
    def leaves(obj, prefix=""):
        if isinstance(obj, dict):
            for k, v in obj.items():
                yield from leaves(v, f"{prefix}.{k}" if prefix else k)
        elif isinstance(obj, list) and obj and isinstance(obj[0], dict):
            yield prefix, obj
            for x in obj:
                yield from leaves(x, prefix)
        else:
            yield prefix, obj

    for p, v in leaves(rec):
        h = rep.get(p)
        if h is None and isinstance(v, list) and v and isinstance(v[0], dict):
            h = rep.get(f"{p}.{next(iter(v[0]))}")      # a list of records takes the home of its members (files)
        if h is None or v in (None, "") or h["role"] == "none":
            continue
        if h["role"] == "edge" or h["kind"] in ("split", "node_class", "predicate", "qualifier"):
            relations.append((p, h, v))
            continue
        if h["canonical"] is None:
            continue
        role = h["role"]
        if h["kind"] == "facet_value":
            facets.setdefault(role, {})[h["canonical"]] = v
        elif h["kind"] == "node_property":
            c = h["canonical"]
            if c == "files":
                if isinstance(v, list):
                    roles.setdefault(role, {})["files"] = convert_files(v, source)
            elif c == "external_ids":
                relations.append((p, h, v))
            elif c == "license_layers":
                relations.append((p, h, v))
            elif not isinstance(v, (list, dict)) or c == "topic_tags":
                roles.setdefault(role, {})[c] = convert(c, v)
    return {"roles": roles, "facets": facets, "relations": relations, "unhoused": unhoused, "rec": rec, "wrapper": wrapper, "report": rep}


def summary(mp=None):
    mp = mp or load_map()
    out = {}
    for s in FIXTURE_FILES:
        rep = field_report(s, mp)
        out[s] = {"fields": len(rep), "from_map": sum(1 for h in rep.values() if h and h["from"] == "map"),
                  "from_fallback": sum(1 for h in rep.values() if h and h["from"] == "fallback"),
                  "unhoused": [p for p, h in rep.items() if h is None],
                  "no_home_in_vocabulary": [p for p, h in rep.items() if h and h["canonical"] is None and h["kind"] != "none"]}
    return out


if __name__ == "__main__":
    for s, r in summary().items():
        print(s, json.dumps(r, indent=1))


def disagreements(source, mp=None):
    """Fields whose importer handling names a different canonical term than the legacy map (a map entry's canonical or any split target)."""
    out = []
    for p, h in field_report(source, mp or load_map()).items():
        if not h or h["from"] != "map" or h["role"] == "none" or not h["canonical"]:
            continue
        ok = {h["map_canonical"]}
        for t in h.get("targets") or []:
            ok.add(t["id"] if isinstance(t, dict) else t)
        if h["canonical"] not in ok and h["canonical"] != "files" and h["kind"] not in ("facet_value", "node_class", "qualifier"):
            out.append((p, h["canonical"], sorted(x for x in ok if x)))
    return out
