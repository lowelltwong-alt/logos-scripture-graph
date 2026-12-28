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
 14 evidence_checked true needs a locator, non-empty checked_quotes, one entry per held-copy evidence node and no other; every quote is re-read from the archive and its quote_sha256 recomputed (evidence_binding.py)
 15 keptAt subject is never a ManuscriptImage, Facsimile or SourceCopy (hostedBy or a storage property instead)
 16 a SourceCopy with copy_status held meets the pack's conditional_required_node_properties (a one_of group with files: every files entry has its own sha256)
 17 rights_class equals the most restrictive license_layers entry (unknown on any layer: unknown)
 18 canonical_claim and can_override_scripture are false wherever present
 19 doctrinal_standing only on predicates that allow it, with claimant, tradition_scope, evidence_ref, on a DoctrinalPosition; never a node property
 20 a project-record claimant never carries claim_role normative_position
 21 review_status and needs_review agree
 22 copyOf has no cycle; metric: SourceCopy nodes with license_verified false (a metric, not an error)
Guard checks (T990 baseline guard; every list comes from the pack's baseline block at run time):
 23 baseline_ref only on listed ids and classes; no forbidden key or phrase on a node or edge
 24 exactly the three DivinePerson nodes of the baseline; an edge touching one has a claimant and is never a model candidate
 25 doctrinal_standing: claimant, evidence and assertion mode of an allowed kind; never a model candidate
 26 a standing that needs a creedal claimant (the pack's list) has a claimant that passes the creedal test (derived from the graph)
 27 no scope borrowing: tradition_scope is the claimant's own tradition; a claimant failing the creedal test has no umbrella scope
 28 non-confessional scopes never with asserted_by_tradition, a standing qualifier or normative_position; claimant a named Thinker or Work
 29 no candidate edge carries a listed qualifier; condemns, receives, rejects and heldBy are never candidates
 29b condemns_mode: a condemns edge is asserted_by_source or reviewed_semantic
 30 heldBy to a Tradition cites a CreedalText, Decree or CanonList; classifiedAs on a doctrine, typology or canon_status axis has claimant and scope
 31 ScriptureUnit evidence or claimant resolves to one of the 66; a list of a non-creedal issuer lists Work or ExtraBiblicalSource nodes
 32 every Translation has a translatorOf edge, and a translatedFrom edge or a note
 33 an edge on a project-record or adapter-dataset source is never reviewed_semantic
 34 a ScriptureUnit or baseline creed node is a claimant only on structural_deterministic edges, or on an edge about itself whose predicate is in the pack's
    baseline.self_attestation_predicates with evidence_ref == [itself]; never on advocates, interprets, receives, rejects, counters, citesPassage; a normative_position
    edge never has a baseline claimant and is never a model candidate
 0 stage-0 shape gate (closed graph root, edge fields, duplicate ids) before every other check
 35 every FacetValue names a known axis and a value of that axis; no verdict word as a facet label
 36 identity: Book osis_ref unique and canonical id book.<osis>; Verse, Chapter and ScripturePassage osis_ref well formed, book in the 66, chapter and verse in the
    held verse index (data/canonical/scripture/passages); liesWithin parent matches the osis prefix
 37 an equivalence predicate (isSameEntityAs, identifiedWith) never touches a baseline divine person
 38 the baseline creed nodes match their pinned identity (recension, language, filioque, label, citation); the Latin Filioque text says filioque true
 39 acyclic predicates have no self loop and no cycle
 11b authorOf needs a claimant when the object has more than one author or is an ExtraBiblicalSource
 40 (round 2, D1) a claimant is bound to its row: subject, object, evidence or its author; an attribution_basis never binds by itself (own_writing: subject, evidence or author only;
    reported bases: only a claimant that is not a pending or confirmed creedal body); covers every normative_position edge and every edge of a pending or confirmed body
 41 (round 2, D3) an asserted edge without a claimant only on the pack's closed unclaimed_fact_predicates; memberOf with a Communion, Tradition or Party end needs a claimant
 4  (round 2) attribution_basis only on a predicate that declares it
 14 (round 2, D5) a checked edge cites only held copies, carries assertion_sha256 (sha256 of [s, p, o, claimant, locator]) and USFM quotes are verified inside their ref
 36 (round 2, D7) versification is the node's property (default eng), a scripture label starts with its book's label, Book labels are pinned (8), divine-person labels are reserved (24)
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
sys.path.insert(0, HERE)
try:
    import evidence_binding as eb
finally:
    sys.path.pop(0)
ROOT_KEYS_DEFAULT = ["nodes", "edges", "skipped", "gaps"]
EDGE_REQUIRED_KEYS = ("id", "s", "p", "o", "assertion_mode", "confidence", "evidence_ref")
NON_WEB_VERSIFICATION = {"bhs", "lxx", "mt", "heb", "vul", "vulg"}   # ids such as verse.lxx.Ps.21.17: verse numbers may exceed the English index
CANON66_FILE = os.path.join(REPO, "config", "canon", "canonical_66_books.yaml")

EDGE_STRUCT = {"id", "s", "p", "o", "assertion_mode", "confidence", "evidence_ref"}
EDGE_FREE = set()   # empty on purpose: every edge field must be a pack or core qualifier
NODE_FREE = set()   # empty on purpose: every node field must be a pack or core node property or facet axis
NODE_STRUCT = {"class", "preferred_label"}
CONVENTION_OK = {"followsChronology", "liesWithin", "usesVersification", "correspondsToVerse"}
MIRRORED = ["citation", "source_url", "download_url", "publisher", "downloaded_at", "sha256", "license", "license_url", "attribution", "size_bytes",
            "resolved_commit", "rights_decision_ref"]
VERDICT_WORDS = {"orthodox", "heterodox", "heretical", "heresy", "schismatic", "ecumenical", "canonical", "apocryphal", "authentic", "spurious",
                 "corrupt", "true_church", "schismatic_party"}
VERDICT_KEYS = {"doctrinal_standing", "orthodoxy_status", "heresy_status", "canonicity", "true_church", "schismatic_party", "orthodox", "heretical"}
NOT_A_CLAIMANT = {"project", "graph", "logos", "logos_graph", "this_graph", "model"}
OSIS66 = set("""Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah
Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev""".split())


def _y(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _canon66():
    """The 66 canonical book codes, from config/canon/canonical_66_books.yaml (the constant above is the fallback and is checked against it)."""
    try:
        codes = _y(CANON66_FILE)["canonical_66_books"]
        if len(codes) == 66 and len(set(codes)) == 66:
            return set(codes)
    except Exception:  # pragma: no cover
        pass
    return set(OSIS66)


_VERSE_INDEX = {}


def _web_bounds(repo):
    """Read the pinned WEB Classic archive into English chapter upper bounds."""
    import hashlib
    import io
    from pathlib import Path
    import re
    import zipfile

    # USFM book identifiers, paired explicitly with their OSIS identifiers.
    usfm = """GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV""".split()
    osis = """Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev""".split()
    if len(usfm) != 66 or len(osis) != 66 or set(osis) != OSIS66:
        return None
    book_codes = dict(zip(usfm, osis))
    archive = Path(repo) / "data/raw/bible/eng-web/usfm/eng-web_usfm.zip"
    try:
        data = archive.read_bytes()
        if hashlib.sha256(data).hexdigest() != "a745365f53ab95570e9c39a60a7d245ba10bbf6c863832006876b01ea8654f8e":
            return None
        result = {}
        marker = re.compile(r"\\(c|v)\s+(\d+)(?:-(\d+))?([a-z]?)\b")
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for member in z.infolist():
                if not member.filename.lower().endswith(".usfm"):
                    continue
                text = z.read(member).decode("utf-8-sig")
                ids = re.findall(r"(?m)^\\id\s+([A-Z0-9]+)\b", text)
                if len(ids) != 1:
                    return None
                book = book_codes.get(ids[0])
                if book is None:
                    continue  # The archive also contains non-canon and front matter.
                if book in result:
                    return None
                chapters = {}
                chapter = 0
                last = 0
                for match in marker.finditer(text):
                    kind, first, end, suffix = match.groups()
                    first = int(first)
                    end = int(end) if end else first
                    if first < 1 or end < first:
                        return None
                    if kind == "c":
                        if end != first or suffix or first != chapter + 1:
                            return None
                        if chapter and not last:
                            return None
                        chapter, last = first, 0
                        chapters[chapter] = 0
                    else:
                        if not chapter or first < last:
                            return None
                        last = end
                        chapters[chapter] = max(chapters[chapter], end)
                if not chapters or not all(chapters.values()):
                    return None
                result[book] = chapters
        return result if set(result) == OSIS66 else None
    except (OSError, ValueError, UnicodeError, zipfile.BadZipFile, RuntimeError):
        return None


def verse_index(repo=None, rel=None):
    """Use the generated WEB index, or the pinned raw archive on a fresh checkout."""
    root = repo or REPO
    path = os.path.join(root, rel or "data/canonical/scripture/passages/passages.jsonl")
    source = path if os.path.isfile(path) else os.path.join(root, "data/raw/bible/eng-web/usfm/eng-web_usfm.zip")
    try:
        st = os.stat(source)
    except OSError:
        return None
    archive = os.path.join(root, "data/raw/bible/eng-web/usfm/eng-web_usfm.zip")
    try:
        raw = os.stat(archive)
    except OSError:
        return None
    key = (source, st.st_size, st.st_mtime_ns, st.st_ctime_ns, raw.st_size, raw.st_mtime_ns, raw.st_ctime_ns)
    if key in _VERSE_INDEX:
        return _VERSE_INDEX[key]
    idx = None
    if os.path.isfile(path):
        idx = {}
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                b, c = r.get("book"), r.get("chapter")
                vs = r.get("verse_end") or r.get("verse_start")
                if b and isinstance(c, int) and isinstance(vs, int):
                    d = idx.setdefault(b, {})
                    d[c] = max(d.get(c, 0), vs)
    elif rel is None:
        idx = _web_bounds(root)
    if os.path.isfile(path) and idx != _web_bounds(root):
        return None
    if not idx or set(idx) != OSIS66 or sum(map(len, idx.values())) != 1189:
        return None
    _VERSE_INDEX[key] = idx
    return idx


_OSIS_VERSE = re.compile(r"^([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)$")
_OSIS_CHAPTER = re.compile(r"^([1-3]?[A-Za-z]+)\.(\d+)$")


def _osis_point_problem(ref, want, books, idx, bounded):
    """None when ref is a well formed Book.C.V (want 'verse') or Book.C (want 'chapter') in the 66 within the held index."""
    m = (_OSIS_VERSE if want == "verse" else _OSIS_CHAPTER).match(ref)
    if not m:
        return f"{ref!r} is not {'Book.C.V' if want == 'verse' else 'Book.C'}"
    book, ch = m.group(1), int(m.group(2))
    vs = int(m.group(3)) if want == "verse" else None
    if book not in books:
        return f"book {book!r} is not one of the 66"
    if ch < 1 or (vs is not None and vs < 1):
        return f"{ref!r} has a zero coordinate"
    if bounded and not idx:
        return f"{ref!r}: English verse index unavailable or incomplete"
    if bounded:
        chs = idx.get(book, {})
        if ch not in chs:
            return f"{book} has no chapter {ch} in the held verse index"
        if vs is not None and vs > chs[ch]:
            return f"{book} {ch} has {chs[ch]} verses in the held verse index, not {vs}"
    return None


def osis_problem(nid, node, books, idx):
    """Reason a Verse, Chapter or ScripturePassage osis_ref is not valid, or None. A ScripturePassage is Book.C.V-Book.C.V or Book.C.V-V."""
    ref, cls = node.get("osis_ref"), node.get("class")
    if not isinstance(ref, str) or not ref:
        return "osis_ref missing"
    # Round 2 (D7): the numbering comes from data (the node's versification property, default eng), never from a segment of the id. Only eng is
    # bounded by the held WEB verse index; any other numbering still needs a book in the 66 and positive integers.
    vers = node.get("versification", "eng")
    bounded = vers == "eng"
    seg = nid.split(".")
    if len(seg) > 1 and seg[1] in (NON_WEB_VERSIFICATION | {"eng"}) and seg[1] != vers:
        return f"id says {seg[1]} versification but the node says {vers!r}"
    if cls == "Verse":
        return _osis_point_problem(ref, "verse", books, idx, bounded)
    if cls == "Chapter":
        return _osis_point_problem(ref, "chapter", books, idx, bounded)
    if cls == "ScripturePassage":
        a, _, b = ref.partition("-")
        pa = _osis_point_problem(a, "verse", books, idx, bounded)
        if pa:
            return pa
        if b:
            if re.fullmatch(r"\d+", b):
                b = a.rsplit(".", 1)[0] + "." + b
            return _osis_point_problem(b, "verse", books, idx, bounded)
    return None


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
    class_axes = {a["id"]: a for a in core.get("facet_axes", [])}
    node_props = set(core["identifiers"]["node_properties"])
    req_props, prop_types, provenance = {}, {}, {}
    cond_req, prop_values, id_schemes = [], {}, None
    baseline = None
    for pk in packs:
        ns = pk.get("namespace", "pack")
        if pk.get("baseline") is not None:
            baseline = pk["baseline"]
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
        cond_req += pk.get("conditional_required_node_properties") or []
        prop_values.update(pk.get("node_property_values") or {})
        if pk.get("external_id_schemes") is not None:
            id_schemes = (id_schemes or []) + list(pk["external_id_schemes"])
        provenance.update(pk.get("provenance") or {})
    inverses = {}
    for pid, p in preds.items():
        if p.get("inverse") and p["inverse"] != pid:
            inverses[p["inverse"]] = pid
    return {"core": core, "packs": packs, "classes": classes, "preds": preds, "quals": quals, "axes": axes, "class_axes": class_axes, "node_props": node_props,
            "inverses": inverses, "banned": set(core.get("banned_predicate_names", [])),
            "required_node_properties": req_props, "node_property_types": prop_types, "provenance": provenance,
            "conditional_required": cond_req, "node_property_values": prop_values, "external_id_schemes": id_schemes,
            "baseline": baseline}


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
    if tname == "md5_hex":
        return bool(_MD5.match(v))
    if tname == "sha1_hex":
        return bool(_SHA1.match(v))
    if tname == "iso_date":
        return bool(_DATE.match(v))
    return False


_MD5 = re.compile(r"^[0-9a-f]{32}$")
_SHA1 = re.compile(r"^[0-9a-f]{40}$")
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FILE_KEYS = {"name", "size_bytes", "sha256", "expected_sha256", "md5", "sha1", "mtime", "download_url", "media_type", "source_page", "local_path"}
LAYER_KEYS = {"layer", "license", "license_url", "rights_class", "attribution"}
# most restrictive first; unknown on any layer makes the node unknown (RECONCILE 3.4)
RIGHTS_ORDER = ["blocked", "link_only", "permission_needed", "personal_use", "noncommercial", "open"]


def _prop_type_problem(tname, v, V):
    """None when v is a well formed value of the declared node-property type; otherwise a short reason."""
    if tname in ("sha256_hex", "iso_date_or_datetime", "https_url", "repo_path", "md5_hex", "sha1_hex", "iso_date"):
        return None if _type_ok(tname, v) else f"not {tname}"
    if tname == "boolean":
        return None if isinstance(v, bool) else "not boolean"
    if tname == "integer":
        return None if isinstance(v, int) and not isinstance(v, bool) else "not integer"
    if tname == "string_list":
        return None if isinstance(v, list) and v and all(isinstance(x, str) and x for x in v) else "not string_list"
    if tname == "id_map":
        schemes = V.get("external_id_schemes")
        if not isinstance(v, dict) or not v or not all(isinstance(x, str) and x for x in v.values()):
            return "not id_map"
        bad = [k for k in v if schemes is not None and k not in schemes]
        return f"scheme not in external_id_schemes: {bad}" if bad else None
    if tname == "file_list":
        if not isinstance(v, list) or not v or not all(isinstance(x, dict) and x.get("name") for x in v):
            return "not file_list"
        for x in v:
            if set(x) - FILE_KEYS:
                return f"file keys {sorted(set(x) - FILE_KEYS)}"
            for k, t in (("sha256", "sha256_hex"), ("expected_sha256", "sha256_hex"), ("md5", "md5_hex"), ("sha1", "sha1_hex"), ("download_url", "https_url")):
                if k in x and not _type_ok(t, x[k]):
                    return f"file {x['name']}.{k} not {t}"
            if "size_bytes" in x and not (isinstance(x["size_bytes"], int) and not isinstance(x["size_bytes"], bool)):
                return f"file {x['name']}.size_bytes not integer"
        return None
    if tname == "license_layer_list":
        if not isinstance(v, list) or not v or not all(isinstance(x, dict) for x in v):
            return "not license_layer_list"
        _npv = V.get("node_property_values") or {}
        layers = _npv.get("license_layers.layer") or _npv.get("license_layer")
        rcs = V["axes"].get("rights_class", {}).get("values")
        for x in v:
            if set(x) - LAYER_KEYS or not {"layer", "license", "rights_class"} <= set(x):
                return f"layer keys {sorted(x)}"
            if layers and x["layer"] not in layers:
                return f"layer {x['layer']} not in license_layer"
            if rcs and x["rights_class"] not in rcs:
                return f"layer rights_class {x['rights_class']}"
        return None
    return f"unknown type {tname}"


def _load_provenance(repo):
    sys.path.insert(0, os.path.join(repo, "scripts"))
    try:
        from validate_source_provenance import load_provenance
    finally:
        sys.path.pop(0)
    from pathlib import Path
    return load_provenance(Path(repo))


def shape_gate(graph, V):
    """Stage 0: the graph has a closed root and every node and edge is an object with its structural fields, so no later check can raise a KeyError.
    Returns a dict of errors (empty when the shape is sound)."""
    err = defaultdict(list)
    B = V.get("baseline") or {}
    allowed_root = set(B.get("graph_root_keys") or ROOT_KEYS_DEFAULT)
    if not isinstance(graph, dict):
        err["0 graph_not_an_object"].append(type(graph).__name__)
        return err
    forbidden = set(B.get("forbidden_keys") or [])
    for k in graph:
        if k not in allowed_root:
            err["0 root_key_not_allowed"].append(str(k))
        if k in forbidden:
            err["23 forbidden_key_on_root"].append(str(k))
    for k in ("nodes", "edges"):
        if k not in graph:
            err["0 root_key_missing"].append(k)
    if not isinstance(graph.get("nodes"), dict):
        err["0 nodes_not_an_object"].append(type(graph.get("nodes")).__name__)
    if not isinstance(graph.get("edges"), list):
        err["0 edges_not_a_list"].append(type(graph.get("edges")).__name__)
    for k in ("skipped", "gaps"):
        if k in graph and not isinstance(graph[k], list):
            err["0 root_value_not_a_list"].append(k)
    if err.get("0 nodes_not_an_object") or err.get("0 edges_not_a_list"):
        return err
    for nid, n in graph["nodes"].items():
        if not isinstance(n, dict) or not isinstance(n.get("class"), str):
            err["0 node_shape"].append(f"{nid}: needs an object with a string class")
    seen = set()
    for i, e in enumerate(graph["edges"]):
        if not isinstance(e, dict):
            err["0 edge_not_an_object"].append(f"#{i}")
            continue
        eid = e.get("id", f"#{i}")
        for k in EDGE_REQUIRED_KEYS:
            if k not in e or e[k] is None or e[k] == "" or e[k] == []:
                err["0 edge_missing_field"].append(f"{eid} {k}")
        for k in ("id", "s", "p", "o", "assertion_mode", "confidence"):
            if k in e and e[k] is not None and not isinstance(e[k], str):
                err["0 edge_field_type"].append(f"{eid} {k}")
        if isinstance(e.get("evidence_ref"), list) and not all(isinstance(x, str) for x in e["evidence_ref"]):
            err["0 edge_field_type"].append(f"{eid} evidence_ref")
        elif "evidence_ref" in e and not isinstance(e["evidence_ref"], (list, type(None))):
            err["0 edge_field_type"].append(f"{eid} evidence_ref")
        if "claimant" in e and e["claimant"] is not None and not isinstance(e["claimant"], str):
            err["0 edge_field_type"].append(f"{eid} claimant")
        if isinstance(e.get("id"), str):
            if e["id"] in seen:
                err["0 duplicate_edge_id"].append(e["id"])
            seen.add(e["id"])
    return err


def validate(graph=None, vocab=None, repo=None, provenance=None):
    V = vocab or load_vocab()
    repo = repo or REPO
    if graph is None:
        with open(GRAPH, encoding="utf-8") as f:
            graph = json.load(f)
    shape = shape_gate(graph, V)
    if shape:
        ng, ne = (graph.get("nodes"), graph.get("edges")) if isinstance(graph, dict) else (None, None)
        return {"errors": dict(shape), "gaps": {}, "n_nodes": len(ng) if isinstance(ng, dict) else 0, "n_edges": len(ne) if isinstance(ne, list) else 0,
                "metrics": {"claimant_not_author_of_evidence": 0, "checked_edges": 0, "total_edges": 0, "source_access_counts": {}, "copies": 0,
                            "copies_license_unverified": 0, "copies_by_status": {}, "pending_standing_rows": 0}, "pending_standing_rows": 0}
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
            if k == ((V.get("baseline") or {}).get("baseline_marker") or {}).get("property"):
                continue   # a declared baseline marker: check 23 decides whether this node may carry it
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
            if n.get("osis_ref") not in _canon66():
                err["8 book_outside_the_66"].append(nid)
        if "preferred_label" not in n:
            err["1 no_preferred_label"].append(nid)
    _node_identity_checks(nodes, V, repo, err)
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
            if r not in e or e[r] is None or e[r] == "" or e[r] == []:
                err["4 missing_required_qualifier"].append(f"{eid} {p} needs {r}")
        if pd["_origin"] != "core":
            for r in ("assertion_mode", "evidence_ref"):
                if r not in req:
                    err["4 pack_predicate_without_" + r].append(p)
        for dq in ((V.get("baseline") or {}).get("attribution_basis_rules") or {}).get("declared_on_predicates_only") or []:
            if dq in e and dq not in (pd.get("required_qualifiers") or []) and dq not in (pd.get("allowed_qualifiers") or []):
                err["4 qualifier_not_declared_on_predicate"].append(f"{eid} {p} carries {dq} but does not declare it")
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
            if spec.get("container") == "checked_quote_list":
                if not isinstance(v, list) or not v:
                    err["4 qualifier_type"].append(f"{eid} {k} must be a non-empty list")
                continue   # the entries are checked by 14
            if spec.get("value_type") == "string" and not isinstance(v, str):
                err["4 qualifier_type"].append(f"{eid} {k}")
            if spec.get("max_length") and isinstance(v, str) and len(v) > spec["max_length"]:
                err["4 qualifier_too_long"].append(f"{eid} {k}")
            if spec.get("value_type") == "node_ref":
                if v not in nodes:
                    err["4 qualifier_ref_unresolved"].append(f"{eid} {k}={v}")
                elif not isa(v, spec["node_class"]):
                    err["4 qualifier_ref_class"].append(f"{eid} {k}={v} ({nodes[v]['class']})")
            if isinstance(v, str) and v in VERDICT_WORDS and not (spec.get("claimant_bound") and e.get("claimant")):
                err["7 verdict_qualifier_value"].append(f"{eid} {k}={v}")
            if spec.get("claimant_bound") and not e.get("claimant"):
                err["4 claimant_bound_qualifier_without_claimant"].append(f"{eid} {k}")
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
    return {"errors": dict(err), "gaps": dict(gaps), "n_nodes": len(nodes), "n_edges": len(edges), "metrics": metrics,
            "pending_standing_rows": metrics["pending_standing_rows"]}


def _facet_value_of(nid, n):
    """The facet value a FacetValue node stands for: its value property, else the last segment of facet.<axis>.<value>."""
    if isinstance(n.get("value"), str):
        return n["value"]
    parts = nid.split(".")
    return parts[-1] if len(parts) >= 3 and parts[0] == "facet" else None


def _node_identity_checks(nodes, V, repo, err):
    """Checks 8 (unique Book), 35 (facet values belong to their axis) and 36 (coordinates of Verse, Chapter and ScripturePassage)."""
    classes, axes, class_axes = V["classes"], V["axes"], V.get("class_axes", {})
    books, idx = _canon66(), None
    per_osis = defaultdict(list)
    for nid, n in nodes.items():
        c = n["class"]
        if c not in classes:
            continue
        if c == "Book" and isinstance(n.get("osis_ref"), str):
            per_osis[n["osis_ref"]].append(nid)
            if n["osis_ref"] in books and nid != "book." + n["osis_ref"]:
                err["8 book_id_not_canonical"].append(f"{nid} (osis_ref {n['osis_ref']}; the canonical id is book.{n['osis_ref']})")
        if c == "FacetValue":
            axis = n.get("axis")
            if not isinstance(axis, str) or (axis not in axes and axis not in class_axes):
                err["35 facet_value_without_known_axis"].append(f"{nid} axis={axis!r}")
            else:
                val = _facet_value_of(nid, n)
                if axis in axes and "values" in axes[axis] and val not in axes[axis]["values"]:
                    err["35 facet_value_not_in_axis"].append(f"{nid}: {val!r} not in {axis}")
            for t in (n.get("preferred_label"), _facet_value_of(nid, n)):
                if isinstance(t, str) and t.strip().lower().replace(" ", "_") in VERDICT_WORDS:
                    err["7 verdict_facet_value"].append(f"{nid}: {t}")
        if c in ("Verse", "Chapter", "ScripturePassage"):
            if idx is None:
                idx = verse_index(repo) or False
            bad = osis_problem(nid, n, books, idx or None)
            if bad:
                err["36 osis_ref_invalid"].append(f"{nid}: {bad}")
    B = V.get("baseline") or {}
    labels = defaultdict(set)
    for nid, n in nodes.items():
        lab = n.get("preferred_label")
        if isinstance(lab, str):
            labels[lab.strip().casefold()].add(nid)
            if lab.strip().casefold().replace(" ", "_") in VERDICT_WORDS:
                err["7 verdict_label"].append(f"{nid}: {lab}")
    clash_classes = set(B.get("book_label_clash_classes") or ["Work", "ExtraBiblicalSource"])
    book_labels = B.get("book_labels") or {}
    for nid, n in nodes.items():
        if n.get("class") == "Book" and isinstance(n.get("preferred_label"), str):
            # only a Work-like node may not share a Book's label; a Person called John does not make the Gospel ambiguous
            clash = sorted(x for x in labels[n["preferred_label"].strip().casefold()]
                           if x != nid and nodes[x].get("class") in classes and set(ancestors(classes, nodes[x]["class"])) & clash_classes)
            if clash:
                err["8 book_label_shared_with_a_non_book"].append(f"{nid} {n['preferred_label']!r} is also the label of {clash}")
            want = book_labels.get(n.get("osis_ref"))
            if book_labels and n.get("osis_ref") in books and want is not None and n["preferred_label"] != want:
                err["8 book_label_not_the_canon_label"].append(f"{nid}: {n['preferred_label']!r}, the canon label is {want!r}")
    # reserved labels: Father, Son, Holy Spirit and "God the ..." belong to the three baseline divine persons only
    reserved = {x.casefold() for x in B.get("reserved_divine_labels") or []}
    divine = set(B.get("divine_persons") or [])
    for nid, n in nodes.items():
        lab = n.get("preferred_label")
        if isinstance(lab, str) and nid not in divine:
            low = re.sub(r"\s+", " ", lab.strip().casefold())
            if low in reserved:
                err["24 divine_person_label_reserved"].append(f"{nid}: {lab!r} is reserved for {sorted(divine)}")
    # a Verse, Chapter or ScripturePassage label starts with its book's label (or an alias, or the OSIS book code)
    aliases = B.get("book_label_aliases") or {}
    for nid, n in nodes.items():
        if n.get("class") in ("Verse", "Chapter", "ScripturePassage") and isinstance(n.get("osis_ref"), str) and isinstance(n.get("preferred_label"), str):
            code = n["osis_ref"].split(".")[0]
            if code in books and book_labels:
                ok = [book_labels.get(code, ""), code + "."] + list(aliases.get(code, []))
                lab = n["preferred_label"]
                if not any(x and lab.startswith(x) and (len(lab) == len(x) or not lab[len(x)].isalpha()) for x in ok):
                    err["36 scripture_label_not_its_book"].append(f"{nid}: {lab!r} does not start with {ok[:1]} or {code}.")
    for nid, n in nodes.items():
        if n.get("class") == "Verse" and "versification" in n and n["versification"] not in (B.get("versification_values") or [n["versification"]]):
            err["36 versification_unknown"].append(f"{nid}: {n['versification']!r}")
    for ref, ids in per_osis.items():
        if len(ids) > 1:
            err["8 book_osis_ref_not_unique"].append(f"{ref}: {sorted(ids)}")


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
            if k in n:
                bad = _prop_type_problem(tn, n[k], V)
                if bad:
                    err["10 malformed_property"].append(f"{nid}.{k}: {bad}")
        for k, allowed in (V.get("node_property_values") or {}).items():
            if k in n and isinstance(allowed, list) and n[k] not in allowed:
                err["10 property_value_not_allowed"].append(f"{nid}.{k}={n[k]}")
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

    def _held(c):
        n = nodes.get(c, {})
        return n.get("class") == "SourceCopy" and n.get("copy_status", "held") == "held"   # an upstream or planned copy is not in the project's hands
    for nid, n in nodes.items():
        sa = n.get("source_access")
        if sa == "held_copy" and not any(_held(c) for c in reproduced.get(nid, [])):
            err["11 held_copy_without_source_copy"].append(nid)
        if sa != "held_copy" and any(_held(c) for c in reproduced.get(nid, [])):
            err["11 source_copy_but_not_held_copy"].append(f"{nid} is {sa}")
        if sa == "consulted_online":
            for k in ("source_url", "accessed_at"):
                if not n.get(k):
                    err["11 consulted_online_needs_" + k].append(nid)
    # ---- 12 SourceCopy chain: every copy reproduces something or is a copy of a copy; a held copy also has a provider and a downloaded event;
    #      an upstream copy has a host. keptAt (physical custody) is never used for a copy.
    cls_name = (prov or {}).get("copy_class", "SourceCopy")
    for nid, n in nodes.items():
        if n.get("class") != cls_name:
            continue
        outp = {e["p"] for e in edges if e["s"] == nid}
        status = n.get("copy_status", "held")
        if not outp & {"reproduces", "copyOf"}:
            err["12 source_copy_without_reproduces_or_copyOf"].append(nid)
        if status == "held" and "obtainedFrom" not in outp:
            err["12 source_copy_without_obtainedFrom"].append(nid)
        if status in ("upstream", "planned", "link_only") and not outp & {"hostedBy", "obtainedFrom"}:
            err["12 copy_without_host_or_provider"].append(nid)
        if status == "held" and not any(e["p"] == "actsOn" and e["o"] == nid and nodes.get(e["s"], {}).get("class") == "CustodyEvent"
                                       and nodes[e["s"]].get("custody_event_type") == "downloaded" for e in edges):
            err["12 source_copy_without_downloaded_event"].append(nid)
    # ---- 13 manifests (only copies that name a manifest in this repository)
    copies = [(nid, n) for nid, n in nodes.items() if n.get("class") == cls_name and n.get("manifest_path") is not None]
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
    # ---- 14 evidence_checked: bound to the bytes of a held copy through checked_quotes (evidence_binding.py)
    n_checked = _check_14(edges, nodes, reproduced, repo, provenance, err, V["preds"])
    sa_count = Counter(n["source_access"] for n in nodes.values() if "source_access" in n)
    _reconcile_checks(graph, V, err, anc)
    stats = {"pending_standing_rows": 0}
    _guard_checks(graph, V, err, anc, stats)
    copies_all = [n for n in nodes.values() if n.get("class") == cls_name]
    return {"claimant_not_author_of_evidence": not_author, "checked_edges": n_checked, "total_edges": len(edges), "source_access_counts": dict(sa_count),
            "copies": len(copies_all), "copies_license_unverified": sum(1 for n in copies_all if n.get("license_verified") is False),
            "copies_by_status": dict(Counter(n.get("copy_status") for n in copies_all)),
            "pending_standing_rows": stats["pending_standing_rows"]}


def _check_14(edges, nodes, reproduced, repo, provenance, err, preds=None):
    """evidence_checked true needs a locator, non-empty checked_quotes with exactly one well formed entry per held-copy evidence node, every quote found in
    its archive member and its quote_sha256 equal to the digest of normalize(quote). A checked_quotes list without evidence_checked, or a free quote on a
    checked edge, is an error. Returns the number of checked edges."""
    n_checked, by_path, loaded = 0, {}, False

    def record_for(evid):
        nonlocal by_path, loaded
        recs = []
        for c in reproduced.get(evid, []):
            mp = nodes.get(c, {}).get("manifest_path")
            if nodes.get(c, {}).get("class") == "SourceCopy" and nodes[c].get("copy_status", "held") == "held" and mp:
                recs.append(mp)
        if not recs:
            return []
        if not loaded:
            loaded = True
            try:
                records = provenance if provenance is not None else _load_provenance(repo)
            except Exception as ex:  # pragma: no cover
                err["14 provenance_unreadable"].append(str(ex))
                records = {}
            by_path = {r["manifest_path"]: r for r in records.values()}
        return [by_path[m] for m in recs if m in by_path]

    def needs_claimant(pred):
        pd = (preds or {}).get(pred, {})
        if pd.get("_origin") == "core":
            return pd.get("risk") in ("high", "medium_to_high")
        return "claimant" in (pd.get("required_qualifiers") or [])
    authors_of = defaultdict(set)
    for e in edges:
        if e["p"] in ("authorOf", "issues") and e.get("assertion_mode") != "model_inferred_candidate":
            authors_of[e["o"]].add(e["s"])

    for e in edges:
        eid, cq, checked = e["id"], e.get("checked_quotes"), e.get("evidence_checked") is True
        if (cq is not None or "assertion_sha256" in e) and not checked:
            err["14 checked_quotes_without_evidence_checked"].append(eid)
        if not checked:
            continue
        n_checked += 1
        evs = e.get("evidence_ref") or []
        if not e.get("locator"):
            err["14 checked_without_locator"].append(eid)
        held = [x for x in evs if nodes.get(x, {}).get("source_access") == "held_copy"]
        if not held:
            err["14 checked_without_held_copy"].append(eid)
        for x in evs:
            if x not in held:
                err["14 checked_edge_cites_evidence_that_is_not_a_held_copy"].append(f"{eid} {x} (unrelated evidence may not ride along on a checked edge)")
        # Round 3 (M3): on a predicate that needs a claimant, a checked quotation is the claimant's own words: the claimant is the evidence itself or an
        # author or issuer of every evidence node (a Bible verse is never the proof that LDS or Bultmann advocates a position).
        if needs_claimant(e["p"]):
            cl = e.get("claimant")
            for x in evs:
                if not cl or not (cl == x or cl in authors_of.get(x, ())):
                    err["14 checked_claimant_not_the_evidence_or_its_author"].append(f"{eid} claimant {cl} is not {x} or its author or issuer")
        want = eb.assertion_digest(e["s"], e["p"], e["o"], e.get("claimant"), e.get("locator"))
        if e.get("assertion_sha256") != want:
            err["14 assertion_sha256_does_not_match_the_edge"].append(f"{eid}: {e.get('assertion_sha256')!r}")
        if "quote" in e:
            err["14 checked_edge_has_free_quote"].append(f"{eid}: use checked_quotes")
        if not isinstance(cq, list) or not cq:
            err["14 checked_without_checked_quotes"].append(eid)
            continue
        covered = set()
        for i, q in enumerate(cq):
            bad = eb.check_entry_shape(q)
            if bad:
                err["14 checked_quote_malformed"].append(f"{eid}[{i}]: {'; '.join(bad)}")
                continue
            ev = q["evidence"]
            if ev not in evs:
                err["14 checked_quote_evidence_not_in_evidence_ref"].append(f"{eid}[{i}] {ev}")
                continue
            if ev not in held:
                err["14 checked_quote_evidence_not_held_copy"].append(f"{eid}[{i}] {ev}")
                continue
            covered.add(ev)
            recs = record_for(ev)
            if not recs:
                err["14 checked_quote_no_provenance_record"].append(f"{eid}[{i}] {ev} (no held SourceCopy with a manifest reproduces it)")
            elif not any(eb.verify_quote(r, q["member"], q["quote"], repo, q.get("markup"), q.get("ref")) for r in recs):
                err["14 checked_quote_not_in_archive"].append(f"{eid}[{i}] {ev} {q['member']}: {q['quote'][:40]!r}")
        for ev in held:
            if ev not in covered:
                err["14 held_copy_evidence_without_checked_quote"].append(f"{eid} {ev}")
    return n_checked


def _reconcile_checks(graph, V, err, anc):
    """Checks 15 to 22 (T990 reconcile): host and holder, conditional requirements, rights layers, guards, standing, review state."""
    nodes, edges = graph["nodes"], graph["edges"]
    quals = V["quals"]
    # ---- 15 keptAt is physical custody: never a ManuscriptImage, Facsimile or SourceCopy
    for e in edges:
        if e["p"] == "keptAt" and e["s"] in nodes and set(anc(e["s"])) & {"ManuscriptImage", "Facsimile", "SourceCopy"}:
            err["15 keptAt_on_digital_object"].append(f"{e['id']} {e['s']} ({nodes[e['s']]['class']}); use hostedBy or a storage property")
    # ---- 16 a held SourceCopy meets every conditional requirement of the pack (a one_of group with files: every files entry has its own sha256)
    for rule in V.get("conditional_required") or []:
        axis, val = rule["when"]["axis"], rule["when"]["value"]
        for nid, n in nodes.items():
            if rule["class"] not in anc(nid) or n.get(axis) != val:
                continue
            for k in rule.get("require", []):
                have = n.get(k) not in (None, "", [])
                if not have:
                    err["16 conditional_requirement_missing"].append(f"{nid} ({axis}={val}) needs {k}")
            for group in rule.get("one_of", []) or []:
                if not any(n.get(k) not in (None, "", []) for k in group):
                    err["16 conditional_one_of_missing"].append(f"{nid} needs one of {group}")
                elif "files" in group and n.get("sha256") in (None, "") and isinstance(n.get("files"), list):
                    # the checksum comes from files[]: then every entry carries its own
                    for f in n["files"]:
                        if not (isinstance(f, dict) and f.get("sha256")):
                            err["16 files_entry_without_sha256"].append(f"{nid} file {f.get('name') if isinstance(f, dict) else f}")
    # ---- 17 rights_class equals the most restrictive layer; unknown on any layer makes it unknown
    for nid, n in nodes.items():
        lay = n.get("license_layers")
        if not isinstance(lay, list) or not lay or not all(isinstance(x, dict) for x in lay):
            continue
        rcs = [x.get("rights_class") for x in lay]
        want = "unknown" if "unknown" in rcs else next((r for r in RIGHTS_ORDER if r in rcs), None)
        if n.get("rights_class") != want:
            err["17 rights_class_not_most_restrictive_layer"].append(f"{nid}: node {n.get('rights_class')!r}, layers give {want!r}")
    # ---- 18 guards: canonical_claim and can_override_scripture are false wherever present (true is legal only on a ScriptureUnit)
    for nid, n in nodes.items():
        for k in ("canonical_claim", "can_override_scripture"):
            if k in n and (n[k] is not False) and not (n[k] is True and "ScriptureUnit" in anc(nid)):
                err["18 guard_not_false"].append(f"{nid}.{k}={n[k]!r}")
    # ---- 19 doctrinal_standing: only where the predicate allows it, with claimant, tradition_scope and evidence_ref, on a DoctrinalPosition
    for e in edges:
        if "doctrinal_standing" not in e:
            continue
        pd = V["preds"].get(e["p"], {})
        if "doctrinal_standing" not in (pd.get("allowed_qualifiers") or []):
            err["19 standing_on_wrong_predicate"].append(f"{e['id']} {e['p']}")
        for need in (pd.get("qualifier_requires") or {}).get("doctrinal_standing", ["claimant", "tradition_scope", "evidence_ref"]):
            if not e.get(need):
                err["19 standing_missing_" + need].append(e["id"])
        if e["o"] in nodes and "DoctrinalPosition" not in anc(e["o"]):
            err["19 standing_object_not_a_position"].append(f"{e['id']} -> {nodes[e['o']]['class']}")
    # ---- 20 a project-record claimant never carries claim_role normative_position
    for e in edges:
        if e.get("claim_role") == "normative_position":
            c = nodes.get(e.get("claimant"), {})
            if c.get("source_access") == "project_record":
                err["20 project_record_claims_normative_position"].append(f"{e['id']} claimant {e['claimant']}")
    # ---- 21 review_status and needs_review agree: needs_review exactly when unreviewed, review_pending or disputed
    open_states = {"unreviewed", "review_pending", "disputed"}
    for e in edges:
        if "review_status" in e and bool(e.get("needs_review")) != (e["review_status"] in open_states):
            err["21 review_status_disagrees_with_needs_review"].append(f"{e['id']} {e['review_status']} needs_review={e.get('needs_review')}")
    # ---- 22 copyOf is a chain: no cycle, and a copy is never a copy of itself
    nxt = {}
    for e in edges:
        if e["p"] == "copyOf":
            if e["s"] == e["o"]:
                err["22 copyOf_cycle"].append(e["id"])
            nxt.setdefault(e["s"], []).append(e["o"])
    for start in nxt:
        seen, stack = set(), [start]
        while stack:
            x = stack.pop()
            for y in nxt.get(x, []):
                if y == start:
                    err["22 copyOf_cycle"].append(start)
                    stack = []
                    break
                if y not in seen:
                    seen.add(y)
                    stack.append(y)


def creedal_receivers(nodes, edges, baseline, classes):
    """Subjects with a qualifying receives edge to a baseline creed node (positive reception_status, claimant the subject itself, evidence
    of the listed classes, review_status in the test's list, not a model candidate), and subjects with a rejects edge to a creed node.
    Returns (qualifying, rejecting). A qualifying edge is necessary but not sufficient: see creedal_bodies."""
    t, creeds = baseline["creedal_test"], set(baseline["creed"]["nodes"])
    dq = t.get("disqualifier") or {}
    statuses = t["review_status"] if isinstance(t["review_status"], list) else [t["review_status"]]
    good, bad = set(), set()

    def evidence_ok(e):
        evs = e.get("evidence_ref") or []
        return bool(evs) and all(x in nodes and set(ancestors(classes, nodes[x]["class"])) & set(t["evidence_class"]) for x in evs)
    for e in edges:
        if dq and e["p"] == dq["predicate"] and e["o"] in creeds:
            bad.add(e["s"])
        if (e["p"] == t["predicate"] and e["o"] in creeds and e.get("reception_status") in t["reception_status"] and e.get("claimant") == e["s"]
                and e.get("review_status") in statuses and e.get("assertion_mode") != "model_inferred_candidate" and evidence_ok(e)):
            good.add(e["s"])
    return good, bad


def creedal_bodies(nodes, edges, baseline, classes):
    """Bodies that pass the pack's creedal_test, derived from the graph (never a label) and not self-assertable: the body must be listed by
    the owner (owner_confirmed_bodies) or be a fixture pending the owner's decision (fixture_pending_bodies) AND have the qualifying receives
    edge (see creedal_receivers) AND no rejects edge to a baseline creed node. Any other subject with a qualifying edge is check 26
    creedal_reception_not_owner_listed."""
    t = baseline["creedal_test"]
    listed = set(t.get("owner_confirmed_bodies") or []) | set(t.get("fixture_pending_bodies") or [])
    good, bad = creedal_receivers(nodes, edges, baseline, classes)
    return (good - bad) & listed


def creedal_states(nodes, edges, baseline, classes):
    """Three creedal states for every body that passes the creedal test's edge (contract 3): 'confirmed' (in owner_confirmed_bodies),
    'pending_owner_confirmation' (in fixture_pending_bodies). Round 3 (M4): a fixture_pending_bodies member WITHOUT a qualifying edge is shown as
    'pending_evidence_gap' (still no credit). Any other subject is 'not_creedal' and is not in the result; use
    creedal_state(states, id). Only 'confirmed' is a creedal credential."""
    t = baseline["creedal_test"]
    confirmed, pending = set(t.get("owner_confirmed_bodies") or []), set(t.get("fixture_pending_bodies") or [])
    good, bad = creedal_receivers(nodes, edges, baseline, classes)
    ok = good - bad
    out = {b: "confirmed" for b in ok & confirmed}
    out.update({b: "pending_owner_confirmation" for b in (ok & pending) - confirmed})
    # Round 3 (M4): an owner-listed fixture body with no qualifying reception edge is a display state, never 'not_creedal'; it earns no credit.
    out.update({b: "pending_evidence_gap" for b in pending - confirmed - ok})
    return out


def creedal_state(states, body):
    return states.get(body, "not_creedal")


def scripture_ids(nodes):
    """Ids of the baseline Scripture: the one canonical Book node per one of the 66 codes (id book.<osis_ref>). A second Book node with the same
    osis_ref is never baseline Scripture (check 8)."""
    books = _canon66()
    return {k for k, n in nodes.items() if n.get("class") == "Book" and n.get("osis_ref") in books and k == "book." + n["osis_ref"]}


def _resolves_to_66(nid, nodes):
    """A ScriptureUnit resolves to one of the 66 when it is such a Book, or its osis_ref starts with one of the 66 ids."""
    n = nodes.get(nid, {})
    ref = n.get("osis_ref")
    return isinstance(ref, str) and ref.split(".")[0] in _canon66()


def _periods_overlap(nodes, a, b):
    """True when the two Period nodes overlap (or either interval is unknown, which cannot be tested)."""
    pa, pb = nodes.get(a, {}), nodes.get(b, {})
    try:
        return pa["not_before"] <= pb["not_after"] and pb["not_before"] <= pa["not_after"]
    except (KeyError, TypeError):
        return True


def _guard_checks(graph, V, err, anc, stats=None):
    """Checks 23 to 34, 11b and condemns_mode. All sets come from the pack's baseline block; a missing block is an error."""
    nodes, edges = graph["nodes"], graph["edges"]
    B = V.get("baseline")
    if not B:
        err["23 baseline_block_missing"].append("the pack has no baseline block")
        return
    classes = V["classes"]
    creeds = set(B["creed"]["nodes"])
    refs = set(B["decision_refs"])
    marker = B["baseline_marker"]
    forbidden = set(B["forbidden_keys"])
    computed_only = set(B.get("computed_only_keys") or [])
    phrases = [x.lower() for x in B["forbidden_phrases_in_labels_and_notes"]]
    # A phrase ending in ":" is a verdict prefix ("Orthodox: ..."): it matches only at the start of the text, so "Eastern Orthodox: ..." is not a verdict.
    # Round 2: a phrase is a whole phrase at a word start; it does not fire right after a negation word ("there is no scholarly consensus") or right
    # after a name word ("Eastern Orthodox teaching").
    negations = {x.lower() for x in B.get("phrase_negations") or ["no", "not", "without"]}
    name_prefixes = {x.lower() for x in B.get("phrase_name_prefixes") or []}
    neg_phrases = [x.lower() for x in B.get("phrase_negation_phrases") or ["not the", "deny any", "denies any"]]

    def _has_phrase(t):
        t = re.sub(r"\s+", " ", t.lower().strip())
        for ph in phrases:
            if ph.endswith(":"):
                if t.startswith(ph):
                    return True
                continue
            for m in re.finditer(r"(?<!\w)" + re.escape(ph) + r"(?!\w)", t):
                prev = re.findall(r"[\w'-]+", t[:m.start()])[-1:]
                if prev and (prev[0] in negations or prev[0] in name_prefixes):
                    continue
                if any(re.search(r"(?<!\w)" + re.escape(x) + r"\s*$", t[:m.start()]) for x in neg_phrases):   # round 3: "not the <phrase>", "denies any <phrase>"
                    continue
                return True
        return False
    std = B["standing"]
    sr = B["scope_rules"]
    bodies = creedal_bodies(nodes, edges, B, classes)
    scripture = scripture_ids(nodes)
    allowed_ids = set()
    for src in marker["allowed_node_ids_from"]:
        allowed_ids |= scripture if src == "scripture" else creeds
    # ---- 23 baseline marker and forbidden keys and phrases
    def strings(x):
        if isinstance(x, str):
            yield x
        elif isinstance(x, list):
            for y in x:
                yield from strings(y)
        elif isinstance(x, dict):
            for y in x.values():
                yield from strings(y)
    for nid, n in nodes.items():
        for k, v in n.items():
            if k == marker["property"]:
                if not (set(anc(nid)) & set(marker["allowed_on_classes"]) and nid in allowed_ids):
                    err["23 baseline_ref_on_unlisted_node"].append(f"{nid} ({n['class']})")
                if v not in refs:
                    err["23 baseline_ref_value_not_a_decision_ref"].append(f"{nid}: {v!r}")
            elif k in forbidden:
                err["23 forbidden_key_on_node"].append(f"{nid}.{k}")
            if k in computed_only:
                err["23 computed_key_stored_on_node"].append(f"{nid}.{k}")
        for t in strings({k: v for k, v in n.items() if k != "class"}):
            if _has_phrase(t):
                err["23 forbidden_phrase"].append(f"{nid}: {t[:80]}")
    for e in edges:
        for k in e:
            if k in forbidden or k == marker["property"]:
                err["23 forbidden_key_on_edge"].append(f"{e['id']}.{k}")
            if k in computed_only:
                err["23 computed_key_stored_on_edge"].append(f"{e['id']}.{k}")
        for t in strings({k: v for k, v in e.items() if k not in ("id",)}):
            if _has_phrase(t):
                err["23 forbidden_phrase"].append(f"{e['id']}: {t[:80]}")
    # ---- 24 the divine persons
    dps = [k for k, n in nodes.items() if n.get("class") == "DivinePerson"]
    if sorted(dps) != sorted(B["divine_persons"]):
        err["24 divine_persons_not_the_baseline_three"].append(f"graph has {sorted(dps)}, baseline lists {sorted(B['divine_persons'])}")
    for e in edges:
        if e["s"] in dps or e["o"] in dps:
            if not e.get("claimant"):
                err["24 divine_person_edge_without_claimant"].append(e["id"])
            if e.get("assertion_mode") == "model_inferred_candidate":
                err["24 divine_person_edge_is_a_candidate"].append(e["id"])
    # ---- 25 and 26 and 27 standing, creedal claimant, scope borrowing
    qualifying, _rejecting = creedal_receivers(nodes, edges, B, classes)
    ct = B["creedal_test"]
    listed = set(ct.get("owner_confirmed_bodies") or []) | set(ct.get("fixture_pending_bodies") or [])
    for who in sorted(qualifying - listed):
        err["26 creedal_reception_not_owner_listed"].append(f"{who} has a qualifying receives edge to a creed node but is not in owner_confirmed_bodies or fixture_pending_bodies ({ct.get('owner_confirmed_decision')})")
    # belongsToTradition counts toward a claimant's own scope only when ALL hold: its claimant is the Tradition (the object) or a creedal body, never the
    # subject itself; it is not a model candidate; no evidence is a project record or an adapter dataset; its subject is not an Edition, Work or SourceCopy
    # (such a node never confers or carries a confessional scope); and its valid_during overlaps the valid_during of the claim it would unlock.
    mem_pred = sr.get("membership_predicate", "belongsToTradition")
    ex_access = set(sr.get("membership_excluded_source_access") or [])
    ex_prefix = sr.get("membership_excluded_source_family_prefix")
    no_scope_classes = set(sr.get("no_confessional_scope_subject_classes") or [])
    memberships = defaultdict(list)
    for e in edges:
        if e["p"] != mem_pred or not e["o"].startswith("tradition.") or e["s"] not in nodes:
            continue
        c = e.get("claimant")
        if c is None or c == e["s"] or not (c == e["o"] or c in bodies):
            continue
        if e.get("assertion_mode") == "model_inferred_candidate":
            continue
        if any(nodes.get(x, {}).get("source_access") in ex_access or (ex_prefix and str(nodes.get(x, {}).get("source_family", "")).startswith(ex_prefix))
               for x in e.get("evidence_ref") or []):
            continue
        if set(anc(e["s"])) & no_scope_classes:
            continue
        if set(anc(e["s"])) & set(sr.get("membership_owner_or_reviewed_subject_classes") or []) and e["s"] not in listed and e.get("review_status") != "reviewed":
            continue   # D4: a Communion or Party joins a tradition only when the owner lists it or the membership itself was reviewed
        memberships[e["s"]].append((e["o"].split(".", 1)[1], e.get("valid_during")))
    authors_of = defaultdict(set)
    for e in edges:
        if e["p"] == "authorOf":
            authors_of[e["o"]].add(e["s"])

    def own_scopes(cl, vd, authors=True):
        out = {sc for sc, mvd in memberships.get(cl, []) if vd is None or mvd is None or _periods_overlap(nodes, vd, mvd)}
        if "Tradition" in anc(cl) and cl.startswith("tradition."):
            out.add(cl.split(".", 1)[1])
        if authors and "Work" in anc(cl):   # a Work speaks only for a tradition its author belongs to
            for au in authors_of.get(cl, ()):
                out |= own_scopes(au, vd, authors=False)
        return out
    states = creedal_states(nodes, edges, B, classes)
    stand_forbid = std.get("forbidden_values_by_predicate") or {}
    all_need = std.get("all_values_need_creedal_claimant", True)
    for e in edges:
        st = e.get("doctrinal_standing")
        cl = e.get("claimant")
        if st is not None:
            if cl not in nodes or not set(anc(cl)) & set(std["claimant_classes"]):
                err["25 standing_claimant_class"].append(f"{e['id']} {cl} ({nodes.get(cl, {}).get('class')})")
            if not e.get("evidence_ref") or not all(x in nodes and set(anc(x)) & set(std["evidence_classes"]) for x in e["evidence_ref"]):
                err["25 standing_evidence_class"].append(f"{e['id']} {e.get('evidence_ref')}")
            if e.get("assertion_mode") not in std["assertion_modes"]:
                err["25 standing_assertion_mode"].append(f"{e['id']} {e.get('assertion_mode')}")
            if e["s"] != cl:
                err["25 standing_subject_is_not_the_claimant"].append(f"{e['id']} subject {e['s']} claimant {cl}")
            if st in (stand_forbid.get(e["p"]) or []):
                err["25 standing_value_wrong_for_predicate"].append(f"{e['id']} {e['p']} carries {st}")
            pref = std.get("orthodox_value_prefix", "orthodox_")
            if isinstance(st, str) and st.startswith(pref) and e.get("review_status") != std.get("orthodox_requires_review_status", "reviewed"):
                err["25 orthodox_standing_not_reviewed"].append(f"{e['id']} {cl} gives {st} with review_status {e.get('review_status')!r}")
            if (all_need or st in std["claimant_must_pass_creedal_test_for"]) and cl not in bodies:
                err["26 standing_claimant_not_creedal"].append(f"{e['id']} {cl} gives {st} without passing the creedal test")
            elif creedal_state(states, cl) == "pending_owner_confirmation" and stats is not None:
                stats["pending_standing_rows"] += 1
            vd = nodes.get(e.get("valid_during"), {})
            nbs = [nodes[x]["not_before"] for x in e.get("evidence_ref") or [] if x in nodes and isinstance(nodes[x].get("not_before"), int)]
            if isinstance(vd.get("not_before"), int) and nbs and vd["not_before"] < min(nbs):
                err["25 standing_backdated"].append(f"{e['id']} valid from {vd['not_before']} but even its earliest evidence is not before {min(nbs)}")
        if cl in nodes and e.get("tradition_scope") is not None:
            ts = e["tradition_scope"]
            cc = set(anc(cl))
            if ts not in sr["non_confessional_scopes"]:
                own = own_scopes(cl, e.get("valid_during"))
                if sr.get("no_borrowing") and ts not in own:
                    err["27 scope_borrowed"].append(f"{e['id']} claimant {cl} uses scope {ts}; its own: {sorted(own) or 'none'}")
            if ts in sr["umbrella_scopes"] and cl not in bodies:
                err["27 umbrella_scope_without_creedal_claimant"].append(f"{e['id']} {cl} uses umbrella scope {ts} without passing the creedal test")
        # ---- 28 non-confessional scopes
        if e.get("tradition_scope") in sr["non_confessional_scopes"]:
            bad = []
            forbid = sr["non_confessional_forbid"]
            if "asserted_by_tradition" in forbid and e.get("assertion_mode") == "asserted_by_tradition":
                bad.append("asserted_by_tradition")
            for q in forbid:
                if "." not in q and q != "asserted_by_tradition" and q in e:
                    bad.append(q)
                elif q.startswith("claim_role.") and e.get("claim_role") == q.split(".", 1)[1]:
                    bad.append(q)
            if bad:
                err["28 non_confessional_scope_with_" + "_".join(sorted(set(b.replace('.', '_') for b in bad)))].append(e["id"])
            if not (cl in nodes and set(anc(cl)) & {"Thinker", "Work"}):
                err["28 non_confessional_claimant_not_a_thinker_or_work"].append(f"{e['id']} {cl}")
    # ---- 29 candidates and condemns_mode
    for e in edges:
        cand = e.get("assertion_mode") == "model_inferred_candidate"
        if cand:
            for q in B["candidate_edges_never_carry"]:
                if q in e:
                    err["29 candidate_carries_" + q].append(e["id"])
            if e["p"] in ("condemns", "receives", "rejects", "heldBy"):
                err["29 candidate_" + e["p"]].append(e["id"])
            if e.get("claim_role") in (B.get("candidate_forbidden_claim_roles") or []):
                err["29 candidate_claim_role_" + e["claim_role"]].append(e["id"])
        if e["p"] == "condemns" and e.get("assertion_mode") not in ("asserted_by_source", "reviewed_semantic"):
            err["29 condemns_mode"].append(f"{e['id']} {e.get('assertion_mode')}")
    # ---- 30 heldBy a Tradition, classifiedAs on doctrine, typology or canon_status
    for e in edges:
        if e["p"] == "heldBy" and "Tradition" in anc(e["o"]):
            if not any(x in nodes and set(anc(x)) & set(std["evidence_classes"]) for x in e.get("evidence_ref") or []):
                err["30 heldBy_tradition_without_confessional_evidence"].append(f"{e['id']} {e['s']} -> {e['o']}")
        if e["p"] == "classifiedAs":
            parts = e["o"].split(".")
            axis = nodes[e["o"]].get("axis") or (parts[1] if len(parts) > 2 and parts[0] == "facet" else "")
            if any(w in axis for w in ("doctrine", "typology", "canon_status")):
                for need in ("claimant", "tradition_scope"):
                    if not e.get(need):
                        err["30 classifiedAs_without_" + need].append(e["id"])
                if "canon_status" in axis and "Book" in anc(e["s"]):
                    err["30 canon_status_classification_on_a_book"].append(e["id"])
    # ---- 31 Scripture resolves to the 66
    for e in edges:
        for x in list(e.get("evidence_ref") or []) + ([e["claimant"]] if e.get("claimant") else []):
            if x in nodes and "ScriptureUnit" in anc(x) and not _resolves_to_66(x, nodes):
                err["31 scripture_unit_outside_the_66"].append(f"{e['id']} {x}")
    for nid, n in nodes.items():
        if "ScriptureUnit" in anc(nid) and n.get("class") not in ("Verse", "Chapter", "TextSpan", "ScripturePassage") and not _resolves_to_66(nid, nodes):
            err["31 scripture_unit_outside_the_66"].append(f"node {nid}")
    issuers = defaultdict(set)
    for e in edges:
        if e["p"] == "issues":
            issuers[e["o"]].add(e["s"])
    for e in edges:
        if e["p"] == "listsBook":
            who = issuers.get(e["s"], set())
            weak = not who or any(w not in bodies for w in who)
            if weak and "ScriptureUnit" in anc(e["o"]) and not _resolves_to_66(e["o"], nodes):
                err["31 non_creedal_list_makes_a_scripture_unit"].append(f"{e['id']} {e['s']} lists {e['o']}")
            if weak and "ScriptureUnit" in anc(e["o"]) and nodes[e["o"]].get("class") != "Book":
                err["31 non_creedal_list_makes_a_scripture_unit"].append(f"{e['id']} {e['s']} lists {e['o']}")
    # ---- 32 translations
    for nid, n in nodes.items():
        if n.get("class") == "Translation":
            if not any(e["p"] == "translatorOf" and e["o"] == nid for e in edges):
                err["32 translation_without_translator"].append(nid)
            if not any(e["p"] == "translatedFrom" and e["s"] == nid for e in edges) and not n.get("note"):
                err["32 translation_without_source_or_note"].append(nid)
    # ---- 33 project records and adapter datasets are never reviewed
    for e in edges:
        if e.get("assertion_mode") == "reviewed_semantic":
            for x in e.get("evidence_ref") or []:
                nx = nodes.get(x, {})
                if nx.get("source_access") == "project_record" or str(nx.get("source_family", "")).startswith("adapter"):
                    err["33 imported_edge_marked_reviewed"].append(f"{e['id']} cites {x}")
    # ---- 34 a ScriptureUnit or baseline creed node is a claimant only on structural_deterministic edges, or on an edge about itself with a predicate of the
    #      pack's self_attestation_predicates and evidence_ref == [itself]. Never on advocates, interprets, receives, rejects, counters, citesPassage.
    selfp = set(B.get("self_attestation_predicates") or [])
    never_p = set(B.get("baseline_claimant_forbidden_predicates") or [])
    for e in edges:
        c = e.get("claimant")
        if c in nodes and (c in creeds or "ScriptureUnit" in anc(c)):
            if e.get("assertion_mode") == "structural_deterministic" and e["p"] not in never_p:
                continue
            if e["s"] == c and e["p"] in selfp and e["p"] not in never_p and e.get("evidence_ref") == [c]:
                continue
            err["34 baseline_node_claimant_on_another_subjects_edge"].append(f"{e['id']} {e['s']} {e['p']} {e['o']} claimant {c}")
            if e["p"] in never_p:
                err["34 baseline_node_claimant_on_forbidden_predicate"].append(f"{e['id']} {e['p']}")
        if e.get("claim_role") == "normative_position" and B.get("normative_position_claimant_not_baseline", True):
            if not c:
                err["34 normative_position_without_claimant"].append(e["id"])
            elif c in nodes and (c in creeds or "ScriptureUnit" in anc(c)):
                err["34 normative_position_claimant_is_baseline"].append(f"{e['id']} {c}")
    # ---- 37 protected identity: an equivalence predicate never touches a baseline divine person
    for e in edges:
        if e["p"] in (B.get("protected_equivalence_predicates") or []) and (e["s"] in B["divine_persons"] or e["o"] in B["divine_persons"]):
            err["37 equivalence_touches_a_divine_person"].append(f"{e['id']} {e['s']} {e['p']} {e['o']}")
    # ---- 38 the baseline creed is the 381 Greek text without the Filioque, by pinned identity and not by label
    for cid, pin in ((B["creed"].get("pinned_identity")) or {}).items():
        n = nodes.get(cid)
        if n is None:
            err["38 pinned_creed_node_missing"].append(cid)
            continue
        for k, want in pin.items():
            if n.get(k) != want:
                err["38 creed_identity_differs"].append(f"{cid}.{k}: graph {n.get(k)!r}, pinned {want!r}")
    for cid in creeds:
        for k in B["creed"].get("forbidden_node_keys") or []:
            if cid in nodes and k in nodes[cid]:
                err["38 creed_node_carries_forbidden_key"].append(f"{cid}.{k}")
    for nid, n in nodes.items():   # round 3: a Book, Chapter, Verse or Passage carries no free note (a verdict or a changed text could hide there), like the creed
        if "ScriptureUnit" in anc(nid):
            for k in B.get("scripture_forbidden_node_keys") or ["note"]:
                if k in n:
                    err["38 scripture_unit_carries_forbidden_key"].append(f"{nid}.{k}")
    for cid in B["creed"].get("filioque_nodes") or []:
        if cid in nodes and nodes[cid].get("filioque") is not True:
            err["38 filioque_node_not_filioque"].append(cid)
    for cid in creeds:
        if cid in nodes and cid not in (B["creed"].get("pinned_identity") or {}):
            err["38 baseline_creed_without_pinned_identity"].append(cid)
    # ---- liesWithin: the parent's osis_ref is a prefix of the child's (36)
    for e in edges:
        if e["p"] == "liesWithin" and e["s"] in nodes and e["o"] in nodes:
            cs, co = nodes[e["s"]].get("osis_ref"), nodes[e["o"]].get("osis_ref")
            if isinstance(cs, str) and isinstance(co, str):
                head = cs.split("-")[0]
                if not (head == co or head.startswith(co + ".")):
                    err["36 liesWithin_parent_does_not_match_osis_prefix"].append(f"{e['id']} {cs} liesWithin {co}")
    # ---- 39 strict orders and derivations have no self loop and no cycle
    for pred in B.get("acyclic_predicates") or []:
        nxt = defaultdict(list)
        for e in edges:
            if e["p"] == pred:
                if e["s"] == e["o"]:
                    err["39 self_loop_on_" + pred].append(e["id"])
                else:
                    nxt[e["s"]].append(e["o"])
        state = {}
        def has_cycle(x):
            state[x] = 1
            for y in nxt.get(x, []):
                if state.get(y) == 1 or (y not in state and has_cycle(y)):
                    return True
            state[x] = 2
            return False
        for x in list(nxt):
            if x not in state and has_cycle(x):
                err["39 cycle_in_" + pred].append(x)
                break
    # ---- 40 a claimant is tied to its row (round 2, D1). A claimant is bound when it is the subject or object, the cited evidence or an author or issuer of
    #      it. attribution_basis does not bind by itself: own_writing binds only when the claimant is the subject, the evidence or an author or issuer of
    #      it (never merely the object); a reported basis (reported_by_ally, reported_by_opponent, later_attribution, conciliar_record) binds only when
    #      the claimant is NOT a pending or confirmed creedal body. The test covers every normative_position edge and every edge whose claimant is a
    #      pending or confirmed body.
    authors = defaultdict(set)
    for e in edges:
        if e["p"] in ("authorOf", "issues", "translatorOf", "editorOf"):
            authors[e["o"]].add(e["s"])
    rules = B.get("attribution_basis_rules") or {}
    own_bases, reported = set(rules.get("own_writing_bases") or ["own_writing"]), set(rules.get("reported_bases") or [])
    body_set = {b for b, st in creedal_states(nodes, edges, B, classes).items() if st in ("confirmed", "pending_owner_confirmation")}
    for e in edges:
        cl = e.get("claimant")
        if not cl or not (e.get("claim_role") == "normative_position" or cl in body_set):
            continue
        ev = set(e.get("evidence_ref") or [])
        tied = cl in ev or any(cl in authors.get(x, ()) for x in ev)
        basis = e.get("attribution_basis")
        if basis in own_bases:
            ok = cl == e["s"] or tied
        elif basis in reported:
            ok = (cl in (e["s"], e["o"]) or tied or cl not in body_set)
        else:
            ok = cl in (e["s"], e["o"]) or tied
        if not ok:
            err["40 normative_position_claimant_unbound" if e.get("claim_role") == "normative_position" else "40 body_claimant_unbound"].append(
                f"{e['id']} claimant {cl} on {e['s']} {e['p']} {e['o']} (attribution_basis {basis})")
    # ---- 41 an asserted edge without a claimant is allowed only for the pack's closed fact predicates (round 2, D3); memberOf with a Communion,
    #      Tradition or Party at an end names a body and needs a claimant
    facts = set(B.get("unclaimed_fact_predicates") or [])
    mr = B.get("membership_needs_claimant") or {}
    for e in edges:
        if e.get("claimant") or e.get("assertion_mode") in ("structural_deterministic", "model_inferred_candidate"):
            continue
        if e["p"] not in facts:
            err["41 unclaimed_edge_outside_the_fact_predicates"].append(f"{e['id']} {e['s']} {e['p']} {e['o']}")
        elif mr and e["p"] == mr.get("predicate") and (set(anc(e["s"])) | set(anc(e["o"]))) & set(mr.get("endpoint_classes") or []):
            err["41 membership_of_a_body_without_claimant"].append(e["id"])
    # ---- 42 round 3 (M1): no unclaimed edge has a baseline creed node as its object (the creed is never the object of an unattributed assertion), and
    #      an `issues` edge below high confidence needs a claimant (the attribution is somebody's report)
    for e in edges:
        if not e.get("claimant"):
            if e["o"] in creeds:
                err["42 unclaimed_edge_into_baseline_creed"].append(f"{e['id']} {e['s']} {e['p']} {e['o']}")
            if e["p"] == "issues" and e.get("confidence") != "high":
                err["42 issues_below_high_confidence_without_claimant"].append(f"{e['id']} {e['s']} issues {e['o']} ({e.get('confidence')})")
    # ---- 11b authorOf needs a claimant when contested or when the work is an ExtraBiblicalSource
    n_auth = Counter(e["o"] for e in edges if e["p"] == "authorOf")
    for e in edges:
        if e["p"] == "authorOf" and not e.get("claimant") and (n_auth[e["o"]] > 1 or "ExtraBiblicalSource" in anc(e["o"])):
            err["11 authorOf_without_claimant"].append(f"{e['id']} {e['s']} -> {e['o']}")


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
    print(f"pending_standing_rows: {r['pending_standing_rows']}")
    print(f"source_access counts: {m['source_access_counts']}")
    print(f"SourceCopy nodes: {m['copies']} {m['copies_by_status']}; license_verified false: {m['copies_license_unverified']}")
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
