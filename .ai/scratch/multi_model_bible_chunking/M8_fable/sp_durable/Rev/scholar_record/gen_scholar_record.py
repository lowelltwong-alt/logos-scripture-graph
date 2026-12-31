#!/usr/bin/env python3
"""GENERATOR for a book's scholar record (close-gate item 20, OW-17). Book-agnostic.

Ported in FORM from the Daniel generator. Every book-specific name, path, digest, count, label and substitution
lives in the parameter file (--params); this script holds none. The document is a PURE FUNCTION of the inputs:

  * no clock, no randomness, sorted iteration;
  * every pinned input is opened by a named path under --book-root and its sha256 is checked against the
    parameter file; every landed output is opened by the path the pinned manifest of landed outputs gives,
    and its sha256 is checked against the digest that manifest holds. No directory is scanned and nothing is
    tested for existence: a missing or changed file is a hard stop.
  * every sentence about the text is a landed or pinned file's own string, passed through clean() (a
    mechanical substitution table that the document prints in full); every other sentence is a template
    string registered by T() and printed in the document's last section.
  * an entry number inside a report is resolved to a passage through the list of entries that report itself
    names (its rows file), because a revision may renumber the entries of a part.

Usage:
  python -B gen_scholar_record.py [--params FILE] [--book-root DIR] [--out-root DIR] [--check]
    --params     the book's parameter file; default: book_params.v1.json beside this script
    --book-root  inputs; default: the parent of this script's directory
    --out-root   outputs; default: the same as --book-root
    --check      write nothing; rebuild and compare with the document on disk (exit 1 on a difference)
"""
import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def sha(b):
    return hashlib.sha256(b).hexdigest()


def leaves(v):
    """every non-empty string at any depth, in order"""
    if isinstance(v, str):
        if v.strip():
            yield v
    elif isinstance(v, dict):
        for k in v:
            yield from leaves(v[k])
    elif isinstance(v, list):
        for x in v:
            yield from leaves(x)


def jsonl(text):
    return [json.loads(l) for l in text.splitlines() if l.strip()]


class NS:
    """A list of entries as one report names it: entry number -> span."""

    def __init__(self, name, rows):
        self.name = name
        self.map = {}
        for r in rows:
            self.map[r["decision_id"]] = r["span"]
            self.map.setdefault(r.get("writer_decision_id"), r["span"])
        self.map.pop(None, None)


class Inputs:
    """Everything read from disk, read once, digest-checked."""

    def __init__(self, params_path, book_root):
        self.params_path = Path(params_path)
        self.params_bytes = self.params_path.read_bytes()
        P = self.P = json.loads(self.params_bytes.decode("utf-8"))
        self.root = Path(book_root)
        self.raw = {}
        for rel in sorted(P["pinned"]):
            b = (self.root / rel).read_bytes()
            if sha(b) != P["pinned"][rel]:
                raise SystemExit("PINNED INPUT CHANGED: %s has sha256 %s, expected %s" % (rel, sha(b), P["pinned"][rel]))
            self.raw[rel] = b
        I = P["inputs"]
        self.rows = jsonl(self.text(I["rows"]))
        self.rows_manifest = self.json(I["rows_manifest"])
        self.routed = jsonl(self.text(I["routed"]))
        self.audit = self.json(I["audit"])
        self.pmarks = self.json(I["pmarks"])
        self.inventory = self.json(I["inventory"])
        self.manifest = self.json(P["manifest_rel"])
        if len(self.rows) != P["expected"]["rows"]:
            raise SystemExit("the final entries number %d, the parameter file says %d" % (len(self.rows), P["expected"]["rows"]))
        self.final = NS("final", self.rows)
        self.outputs, self.landed, self.entries_files = [], {}, {}
        self.duplicate_paths = 0
        seen = set()
        for o in sorted(self.manifest["outputs"], key=lambda x: (x["path"], x["sha256"])):
            path = o["path"].replace("\\", "/")
            if path in seen:
                self.duplicate_paths += 1
                continue
            seen.add(path)
            if not path.startswith(P["manifest_prefix"]):
                raise SystemExit("manifest path outside the book: %s" % path)
            rel = path[len(P["manifest_prefix"]):]
            kind = classify(P, rel)
            e = {"path": path, "rel": rel, "name": rel.rsplit("/", 1)[-1], "sha256": o["sha256"], "bytes": o.get("bytes"),
                 "lane": o.get("lane"), "kind": kind, "status": None}
            if kind == "closing_message":
                e["status"] = "not opened: a closing message, outside this record's inputs"
            elif kind == "preparation":
                e["status"] = "not opened: a preparatory, tooling or checking output that does not review the division; named by its listed digest only"
            else:
                b = (self.root / rel).read_bytes()
                if sha(b) != o["sha256"]:
                    raise SystemExit("LANDED OUTPUT CHANGED: %s has sha256 %s, manifest says %s" % (rel, sha(b), o["sha256"]))
                if rel in P["pinned"] and P["pinned"][rel] != o["sha256"]:
                    raise SystemExit("the manifest and the parameter file pin %s differently" % rel)
                if kind in ("draft_entries", "revised_entries"):
                    self.entries_files[rel] = jsonl(b.decode("utf-8"))
                    e["status"] = "opened, digest verified, used to name passages; not quoted"
                else:
                    self.landed[rel] = json.loads(b.decode("utf-8"))
                    e["status"] = "opened, digest verified, quoted"
            self.outputs.append(e)
        self.extra = [(rel, self.json(rel)) for rel in P["extra_rulings"]]
        self.questions = [(rel, self.json(rel)) for rel in P["question_files"]]
        self.followups = [(rel, self.json(rel)) for rel in P["followup_files"]]
        self.wording = [(rel, self.json(rel)) for rel in P["wording_files"]]
        self.reports = dict(self.landed)
        for rel, d in self.extra + self.questions + self.followups + self.wording:
            self.reports[rel] = d
        # ---- the book's own bytes must still say what the parameter file maps
        ex = P["expected"]
        counts = {"primary": sum(1 for l in self.text(I["primary"]).splitlines() if l.strip()),
                  "secondary": sum(1 for l in self.text(I["secondary"]).splitlines() if l.strip())}
        tot = self.inventory["totals"]["verses"]
        for face, key in sorted(P["inventory_totals"].items()):
            if tot.get(key) != ex["verses"][key]:
                raise SystemExit("the formula inventory counts %s verses for %s; the parameter file says %s" % (tot.get(key), key, ex["verses"][key]))
            if face in counts and counts[face] != ex["verses"][key]:
                raise SystemExit("the %s witness file holds %d verse lines; the parameter file says %d" % (face, counts[face], ex["verses"][key]))
        if self.inventory["totals"].get("chapters") != ex["chapters"]:
            raise SystemExit("chapter count differs from the parameter file")
        zones = self.inventory.get("numbering", {}).get("zones", [])
        for nn in P["numbering_notes"]:
            if not any(z.get("ref") == nn["verse"] and z.get("kind") == nn["zone_kind"] and nn["partner"] in json.dumps(z) for z in zones):
                raise SystemExit("the formula inventory no longer states the numbering zone at %s" % nn["verse"])
        for rel, needle in P["licence"]["must_contain"]:
            if needle not in self.text(rel):
                raise SystemExit("the book's file %s no longer states %r" % (rel, needle))

    def text(self, rel):
        return self.raw[rel].decode("utf-8")

    def json(self, rel):
        return json.loads(self.text(rel))

    def of_kind(self, kind):
        return [(e["rel"], self.landed[e["rel"]]) for e in self.outputs if e["kind"] == kind]

    # ---- namespaces
    def ns_for_paths(self, paths, name):
        rows, missing = [], []
        for p in paths:
            rel = p.replace("\\", "/")
            if rel.startswith(self.P["packet_prefix"]):
                rel = rel[len(self.P["packet_prefix"]):]
            if rel in self.entries_files:
                rows += self.entries_files[rel]
            elif rel == self.P["inputs"]["rows"]:
                rows += self.rows
            else:
                missing.append(p)
        if not rows:
            return self.final, missing
        return NS(name, rows), missing

    def ns_of(self, rel, d):
        if isinstance(d.get("rows_file"), dict):
            return self.ns_for_paths([d["rows_file"]["path"]], rel)[0]
        if isinstance(d.get("rows_files"), list):
            return self.ns_for_paths([x["path"] for x in d["rows_files"]], rel)[0]
        m = re.search(self.P["change_log_part_regex"], rel)
        if m:
            pre = self.P["change_log_entries_prefix"].format(part=m.group(1))
            hits = sorted(r for r in self.entries_files if r.startswith(pre))
            if hits:
                return NS(rel, self.entries_files[hits[-1]])
        return self.final


def classify(P, rel):
    for pat, kind in P["classes"]:
        if re.fullmatch(pat, rel):
            return kind
    return P["default_class"]


# ---------------------------------------------------------------- references

def parse_span(P, span):
    o = re.escape(P["osis"])
    m = re.fullmatch(r"%s\.(\d+)\.(\d+)-%s\.(\d+)\.(\d+)" % (o, o), span)
    if not m:
        raise SystemExit("unreadable span: %r" % span)
    return tuple(int(x) for x in m.groups())


def fmt_range(c1, v1, c2, v2):
    if (c1, v1) == (c2, v2):
        return "%d:%d" % (c1, v1)
    if c1 == c2:
        return "%d:%d–%d" % (c1, v1, v2)
    return "%d:%d–%d:%d" % (c1, v1, c2, v2)


def short_ref(P, span):
    return P["book_name"] + " " + fmt_range(*parse_span(P, span))


def full_ref(P, span, T=None):
    c1, v1, c2, v2 = parse_span(P, span)
    out = P["book_name"] + " " + fmt_range(c1, v1, c2, v2)
    for nn in P["numbering_notes"]:
        c, v = (int(x) for x in nn["verse"].split(".")[1:])
        if (c1, v1) <= (c, v) <= (c2, v2):
            out += T(nn["note"]) if T else nn["note"]
    return out


def place(inp, span):
    """the final entries whose extent overlaps a span"""
    a1, b1, a2, b2 = parse_span(inp.P, span)
    out = []
    for r in inp.rows:
        c1, v1, c2, v2 = parse_span(inp.P, r["span"])
        if (c1, v1) <= (a2, b2) and (c2, v2) >= (a1, b1):
            out.append(r["decision_id"])
    return out


def place_id(inp, ns, rid):
    span = ns.map.get(rid)
    return place(inp, span) if span else []


def place_change(inp, d, ch):
    """A revision-log change is placed by the change itself, never through a rows namespace (boss ruling
    rev_merged_close_boss_mb2_a1, DF-1): by its own span; else by the span of the entry of the log's id_map whose landed_id or
    landed_ids holds the change's row_id (the logs key each change by the row's id before the revision). [] if neither places it."""
    if ch.get("span"):
        return place(inp, ch["span"])
    for e in d.get("id_map", []) or []:
        if ch.get("row_id") in (e.get("landed_ids") or [e.get("landed_id")]) and e.get("span"):
            return place(inp, e["span"])
    return []


# ---------------------------------------------------------------- the substitution table

def _plural(word_s, word_p):
    def f(m):
        t = m.group(0)
        out = word_p if t.lower().endswith("s") and not t.lower().endswith("lens") else word_s
        return out.capitalize() if t[0].isupper() else out
    return f


class Cleaner:
    """clean(s, ns) = the printed table of private terms, with entry numbers read through the report's own list."""

    def __init__(self, inp):
        self.inp = inp
        P = self.P = inp.P
        self.unknown_ids = Counter()
        self.routed_index = {it.get("id"): i for i, it in enumerate(inp.routed, 1)}
        self.ns = inp.final
        self.cache = {}
        self.table = self._build()
        # An entry id after the words "landed id" or "landed ids" names a row of the rows a revision log took as input (found by
        # the log's rows_file_sha256), and is read through those rows, never through the quoting report's list (boss ruling
        # rev_merged_close_boss_mb2_a1, DF-2). Every other entry id is read as before.
        by_sha = {e["sha256"]: e["rel"] for e in inp.outputs if e["rel"] in inp.entries_files}
        self.landed_map = {}
        for _rel, d in inp.of_kind("change_log"):
            src = by_sha.get(d.get("rows_file_sha256"))
            if src:
                self.landed_map.update(NS(src, inp.entries_files[src]).map)
        e_rx = P["entry_id_regex"]
        self.landed_rx = re.compile(r"(\blanded[ _]ids?\b\W*)((?:%s)(?:(?:\s*,\s*(?:and\s+)?|\s+and\s+)(?:%s))*)" % (e_rx, e_rx))

    def _landed(self, m):
        return m.group(1) + re.sub(self.P["entry_id_regex"], lambda k: short_ref(self.P, self.landed_map[k.group(0)])
                                   if k.group(0) in self.landed_map else k.group(0), m.group(2))

    def _entry(self, m):
        span = self.ns.map.get(m.group(0))
        if span is None:
            self.unknown_ids[m.group(0)] += 1
            return "an entry outside the list its report names"
        return short_ref(self.P, span)

    def _finding(self, m):
        lane, part, half, n = m.groups()
        label = self.P["lanes"].get(lane, lane)
        if part:
            return "finding %s of %s on drafting part %s" % (n, label, part)
        return "finding %s of %s, half %s" % (n, label, half)

    def _routed(self, m):
        i = self.routed_index.get(m.group(0))
        return ("open question %d" % i) if i else "a question on the final review's list"

    def _witness(self, m):
        g = m.groups()
        ed = self.P["witness_prefixes"][g[0]]
        if len(g) == 4:
            return "%s:%s, word %s (%s)" % (g[1], g[2], g[3], ed)
        return "%s:%s (%s)" % (g[1], g[2], ed)

    def _build(self):
        P = self.P
        o = re.escape(P["osis"])
        wp = "|".join(sorted(P["witness_prefixes"], key=lambda s: (-len(s), s)))
        t = []
        for pat, rep, desc in P["subs"]:
            if pat == "@WITNESS_TOKEN":
                t.append((r"\b(%s):%s\.(\d+)\.(\d+):(\d+)\b" % (wp, o), self._witness, desc))
            elif pat == "@WITNESS_VERSE":
                t.append((r"\b(%s):%s\.(\d+)\.(\d+)\b" % (wp, o), self._witness, desc))
            elif pat == "@FINDING_ID":
                t.append((P["finding_id_regex"], self._finding, desc))
            elif pat == "@ROUTED_ID":
                t.append((P["routed_id_regex"], self._routed, desc))
            elif pat == "@ENTRY_ID":
                t.append((P["entry_id_regex"], self._entry, desc))
            elif pat == "@FIELD_NAMES":
                for k, r in P["field_names"]:
                    t.append((r"\b" + re.escape(k) + r"\[(\d+)\]", r + r", item \1 (counted from 0)", r + ", item N (counted from 0)"))
                    t.append((r"\b" + re.escape(k) + r"\b", r, r))
            elif rep == "@UNDERSCORE":
                t.append((pat, lambda m: m.group(0).replace("_", " "), desc))
            elif rep.startswith("@PLURAL:"):
                _a, s1, s2 = rep.split(":")
                t.append((pat, _plural(s1, s2), desc))
            else:
                t.append((pat, rep, desc))
        return [(re.compile(p), r, d, p) for p, r, d in t]

    def clean(self, s, ns=None):
        ns = ns or self.inp.final
        key = (str(s), ns.name)
        if key in self.cache:
            return self.cache[key]
        self.ns = ns
        x = " ".join(str(s).split())
        if self.landed_map:
            x = self.landed_rx.sub(self._landed, x)
        for rx, rep, _d, _p in self.table:
            x = rx.sub(rep, x)
        x = " ".join(x.split())
        self.cache[key] = x
        return x


# ---------------------------------------------------------------- the document

class Doc:
    def __init__(self):
        self.lines = []
        self.templates = []
        self.seen = set()

    def T(self, s):
        if s not in self.seen:
            self.seen.add(s)
            self.templates.append(s)
        return s

    def add(self, s=""):
        self.lines.append(s)


def ruling_label(P, T, rel):
    for pat, lab in P["ruling_labels"]:
        m = re.fullmatch(pat, rel)
        if m:
            return T(lab) % m.group(1) if "%s" in lab else T(lab)
    return T("a report of the project")


def lens_of(P, rel):
    m = re.search(P["reading_lane_regex"], rel)
    return (m.group(1), m.group(2)) if m else (None, None)


def fbase(f):
    return re.sub(r"\[\d+\]", "", str(f))


def collect(inp, cl):
    """All per-passage material, keyed by the final entry's own number. Shared with the checker."""
    P = inp.P
    rank = P["grade_rank"]
    C = {"findings": defaultdict(list), "by_fid": {}, "rulings_on": defaultdict(list), "orders": defaultdict(list),
         "corrections": defaultdict(list), "layer": defaultdict(list), "carried": defaultdict(list),
         "boundary": defaultdict(list), "qcorr": defaultdict(list), "qopen": defaultdict(list), "audit": {},
         "changes": Counter(), "reviewed": defaultdict(set), "grade": defaultdict(dict), "ns": {},
         "unplaced": []}
    for rel, d in inp.of_kind("reading"):
        lane, part = lens_of(P, rel)
        ns = inp.ns_of(rel, d)
        C["ns"][rel] = ns
        for rid in d.get("rows_reviewed", []) or []:
            C["reviewed"][lane].update(place_id(inp, ns, rid))
        for f in d.get("findings", []) or []:
            rids = place_id(inp, ns, f.get("row_id"))
            if not rids:
                C["unplaced"].append((rel, f.get("id")))
            C["by_fid"][f.get("id")] = (lane, part, f, rel, ns, rids)
            for rid in rids:
                C["findings"][rid].append((lane, part, f, rel, ns))
                key = (lane, fbase(f.get("field")))
                C["grade"][rid][key] = max(C["grade"][rid].get(key, 0), rank.get(f.get(P["grade_field"]), 0))
    rulings = inp.of_kind("ruling") + inp.extra
    for rel, d in rulings:
        ns = inp.ns_of(rel, d)
        C["ns"][rel] = ns
        for lst in ("rulings", "dismissed", "for_fable_end_review"):
            for it in d.get(lst, []) or []:
                C["rulings_on"][it.get("finding_id")].append((rel, lst, it, ns))
        for it in d.get("fixup_orders", []) or []:
            for rid in place_id(inp, ns, it.get("row_id")):
                C["orders"][rid].append((rel, it, ns))
        for it in d.get("corrections_in_order", []) or []:
            for rid in place_id(inp, ns, it.get("row_id")):
                C["corrections"][rid].append((rel, it, ns))
        for it in d.get("layer_rulings", []) or []:
            for rid in place_id(inp, ns, it.get("row_id")):
                C["layer"][rid].append((rel, it, ns))
        for it in d.get("end_review", []) or []:
            for rid in place_id(inp, ns, it.get("row_id")):
                C["carried"][rid].append((rel, it, ns))
        for it in d.get("boundary_rulings", []) or []:
            done = []
            for x in it.get("rows", []) or []:
                for rid in place_id(inp, ns, x):
                    if rid not in done:
                        done.append(rid)
                        C["boundary"][rid].append((rel, it, ns))
    for rel, d in inp.questions:
        ns = inp.ns_of(rel, d)
        C["ns"][rel] = ns
        for it in d.get("corrections_on_draft", []) or []:
            for rid in place_id(inp, ns, it.get("row_id")):
                C["qcorr"][rid].append((rel, it, ns))
        for it in d.get("for_end_review", []) or []:
            for rid in place_id(inp, ns, it.get("row_id")):
                C["qopen"][rid].append((rel, it, ns))
    for rel, d in inp.of_kind("change_log"):
        ns = inp.ns_of(rel, d)
        C["ns"][rel] = ns
        for ch in d.get("changes", []) or []:
            pl = place_change(inp, d, ch)
            if not pl:
                C["unplaced"].append((rel, ch.get("row_id")))
                raise SystemExit("REFUSED: a change of %s (row %s) is placed on no entry, by its own span or by the log's id_map" % (rel, ch.get("row_id")))
            for rid in pl:
                C["changes"][rid] += 1
    for it in inp.audit.get("rows", []) or []:
        for rid in place_id(inp, inp.final, it.get("row")):
            C["audit"][rid] = it
    C["open"], C["open_unplaced"] = defaultdict(list), []
    for i, it in enumerate(inp.routed, 1):
        span = verses_span(inp.P, it.get("verses"))
        rids = place(inp, span) if span else []
        for rid in rids:
            C["open"][rid].append(i)
        if not rids:
            C["open_unplaced"].append(i)
    return C


def verses_span(P, verses):
    """'6:9-6:11', '12:18', '19:4/19:5' or '1:1-3' as a span; None when the item names no verses this can read"""
    m = re.fullmatch(r"(\d+):(\d+)(?:\s*[-/–]\s*(?:(\d+):)?(\d+))?", str(verses or "").strip())
    if not m:
        return None
    c1, v1 = m.group(1), m.group(2)
    c2, v2 = (m.group(3) or c1), (m.group(4) or v1)
    return "%s.%s.%s-%s.%s.%s" % (P["osis"], c1, v1, P["osis"], c2, v2)


def row_grade(C, rid):
    return max(list(C["grade"].get(rid, {}).values()) or [0])


def pair_disagreements(inp, C, rid):
    """(label, field, a, b, grade_a, grade_b) wherever one of a pair found something on a part of the entry the
    other did not, or graded it differently; both must have read the entry."""
    out = []
    g = C["grade"].get(rid, {})
    for a, b, label in inp.P["lane_pairs"]:
        if rid not in C["reviewed"][a] or rid not in C["reviewed"][b]:
            continue
        fields = sorted({f for (l, f) in g if l in (a, b)})
        for fld in fields:
            ga, gb = g.get((a, fld), 0), g.get((b, fld), 0)
            if ga != gb:
                out.append((label, fld, a, b, ga, gb))
    return out


def pair_line(inp, cl, T, d):
    label, fld, a, b, ga, gb = d
    P = inp.P
    return T("- %s, on %s: %s found %s; %s found %s.") % (
        label[0].upper() + label[1:], cl.clean(fld), P["lanes"][a], P["grade_phrase"][str(ga)], P["lanes"][b], P["grade_phrase"][str(gb)])


def is_dispute(C, rid):
    return any(C[k].get(rid) for k in ("findings", "layer", "boundary", "orders", "corrections", "carried", "qcorr", "qopen", "open"))


def build(params_path, book_root):
    inp = Inputs(params_path, book_root)
    P = inp.P
    cl = Cleaner(inp)
    C = collect(inp, cl)
    D = Doc()
    T, A = D.T, D.add

    def q(s, ns=None):
        x = cl.clean(s, ns)
        if x:
            A("> " + x)
            A()

    def quote_all(label, v, ns=None):
        ls = [x for x in leaves(v) if cl.clean(x, ns)]
        if ls:
            A(label)
            A()
            for x in ls:
                q(x, ns)

    rows = inp.rows
    order = {r["decision_id"]: i for i, r in enumerate(rows)}
    gname = lambda n: P["grade_name"][str(n)]
    disputes = sorted([r for r in rows if is_dispute(C, r["decision_id"])],
                      key=lambda r: (-row_grade(C, r["decision_id"]), order[r["decision_id"]]))
    quiet = [r for r in rows if not is_dispute(C, r["decision_id"])]
    kinds = Counter(e["kind"] for e in inp.outputs)
    readings = inp.of_kind("reading")
    all_findings = [f for _r, d in readings for f in d.get("findings", []) or []]
    rulings = inp.of_kind("ruling") + inp.extra
    lab = lambda rel: ruling_label(P, T, rel)

    A(T(P["text"]["title"]))
    A()
    A(T("This record is generated mechanically from the reports of the readers who examined a proposed division of the book of %s into %d reading units. It is written for a reader of %s, not for a reader of the project that produced it: passages are named by chapter and verse in the %s.") % (
        P["book_name"], len(rows), P["book_name"], P["numbering_face"]))
    A()
    A(T("Every quotation set off with a rule at the left is a reader's own sentence, altered only by the mechanical substitutions listed in full near the end. Every other sentence is the generator's own frame, and every such sentence is printed in the last section so that the frame can be inspected apart from the evidence."))
    A()
    A(T("This record makes no judgement of its own. It changes no unit, weighs no boundary and settles no dispute; it reports what the readers wrote. Its limits are stated in section 2 and are not small."))
    A()

    # ---- 1
    A(T("## 1. What made this book difficult"))
    A()
    A(T(P["text"]["languages"]))
    A()
    quote_all(T("The witnesses as the book's formula inventory names them:"), inp.inventory.get("witness"))
    tot = inp.inventory["totals"]["verses"]
    it_ = P["inventory_totals"]
    A(T("The primary witness holds %s verses, the secondary %s and the English text %s, in %s chapters. The formula inventory counts %s verses on which the primary and secondary witnesses differ.") % (
        tot.get(it_["primary"]), tot.get(it_["secondary"]), tot.get(it_["english"]), inp.inventory["totals"].get("chapters"),
        inp.inventory["totals"].get(P["inventory_differing"])))
    A()
    A(T("The witnesses do not number every verse alike. The paragraph-mark layer states the relation in these words:"))
    A()
    for k in P["pmarks_note_keys"]:
        if isinstance(inp.pmarks.get(k), str):
            q(inp.pmarks[k])
    pc = {k: len(inp.pmarks.get(v) or []) for k, v in P["pmarks_counts"].items()}
    A(T("The primary witness marks %d paragraph openings at the start of a verse and %d inside a verse; the English text marks %d and %d. The division had to decide how much weight such marks bear. The paragraph-mark layer says:") % (
        pc["primary_starts"], pc["primary_midverse"], pc["english_starts"], pc["english_midverse"]))
    A()
    for k in P["pmarks_mark_notes"]:
        if isinstance(inp.pmarks.get(k), str):
            q(inp.pmarks[k])
    A(T("The book is built of recurring formulae and numbered series, and many of the disputes below turn on whether a formula opens a unit or continues one. The formula inventory records these formulae, with their counts in the primary and secondary witnesses:"))
    A()
    ck = P["formula_count_keys"]
    for k in sorted(inp.inventory.get("formulae", {})):
        g = inp.inventory["formulae"][k]
        if isinstance(g, dict):
            A(T("- “%s”: %s and %s") % (cl.clean(g.get("gloss") or k), g.get(ck[0]), g.get(ck[1])))
    A()
    conf = Counter(r.get("confidence") for r in rows)
    A(T("The division as it stands is not confident. Its own grades of confidence are: %s. Its unit types are: %s.") % (
        "; ".join("%s, %d" % (cl.clean(k), conf[k]) for k in sorted(conf)),
        "; ".join("%s, %d" % (cl.clean(k), n) for k, n in sorted(Counter(r.get("unit_type") for r in rows).items()))))
    A()

    # ---- 2
    A(T("## 2. How the division was examined, and what that does and does not establish"))
    A()
    parts = sorted({p for _r, d in readings for p in [lens_of(P, _r)[1]] if p and p.startswith("W")}, key=lambda s: int(s[1:]))
    paired = [l for pr in P["lane_pairs"] for l in pr[:2]]
    fk = Counter(f.get(P["grade_field"]) for f in all_findings)
    A(T("The book was drafted in %d parts. Each part was read by %d readers, each blind to the others (%s). Their reports, with those of the readers who read across the parts, number %d and hold %d findings, which the readers graded themselves: %s.") % (
        len(parts), len(paired), ", ".join(P["lanes"][l] for l in paired), len(readings), len(all_findings),
        "; ".join("%s, %d" % (gname(P["grade_rank"].get(k, 0)), fk[k]) for k in sorted(fk))))
    A()
    A(T("A finding names the part of the entry it concerns and what kind of fault it alleges. The readers' own instructions define the kinds: %s.") % "; ".join(
        "%s" % v for _k, v in sorted(P["aspect_desc"].items())))
    A()
    disp = Counter(it.get("disposition") for _r, d in rulings for it in d.get("rulings", []) or [])
    A(T("An adjudicator then ruled on the findings of each part (%d reports, %d rulings): %s. Parts returned for revision were re-drafted (%d revision logs, %d recorded changes) and adjudicated again. Some parts already ruled were re-adjudicated, and those rulings tested %d boundaries on the case for and against.") % (
        len(rulings), sum(disp.values()), "; ".join("%s, %d" % (P["disposition_label"].get(k, cl.clean(k)), n) for k, n in sorted(disp.items())),
        kinds["change_log"], sum(len(d.get("changes", []) or []) for _r, d in inp.of_kind("change_log")),
        sum(len(d.get("boundary_rulings", []) or []) for _r, d in rulings)))
    A()
    A(T("Questions that bear on the whole book were put to a separate reader (%d sets, %d answers, %d follow-up reports), and a whole-book review of wording set %d classes of rule. An audit then tested %d conditions and gave a verdict on each of %d entries.") % (
        len(inp.questions), sum(len(d.get("answers", []) or []) for _r, d in inp.questions), len(inp.followups),
        sum(len(d.get("classes", []) or []) for _r, d in inp.wording), len(inp.audit.get("conditions", [])), len(inp.audit.get("rows", []))))
    A()
    A(T("What this does not establish. Every reading at every stage was produced by language models of one provider's family. The paired readings ran on two different models of that family, so where they agree that is corroboration within one family, never independent confirmation from outside it. No human scholar has examined any unit. The readers worked from the witnesses named in section 8 and from the project's own derived layers (paragraph marks, a formula inventory and a word-by-word parsing); nothing beyond them is claimed. Their own statements of limit are collected in section 6."))
    A()
    A(T("Of the %d files the project lists as landed, %d were opened and quoted, %d were opened to name passages but not quoted, and %d were not opened (%d closing messages and %d preparatory, tooling or checking outputs that do not review the division). Section 7 lists every one, and also names the %d further reports this record reads by their own fixed digests.") % (
        len(inp.outputs), len(inp.landed), len(inp.entries_files), kinds["closing_message"] + kinds["preparation"],
        kinds["closing_message"], kinds["preparation"], len(inp.extra) + len(inp.questions) + len(inp.followups) + len(inp.wording)))
    A()

    # ---- 3
    A(T("## 3. The disputes"))
    A()
    A(T("A passage appears here if any reader recorded a finding on its entry, or if a ruling, a revision order, a tested boundary or a question left open names it. %d of the %d units appear. They are ordered by the highest grade any reader gave, then by their place in the book. The grade is the readers' own: a defect where the text or the binding plan shows the entry wrong, a concern where the entry may stand but carries a risk.") % (len(disputes), len(rows)))
    A()
    sevc = Counter(gname(row_grade(C, r["decision_id"])) for r in disputes)
    A(T("By highest grade: %s.") % "; ".join("%s, %d" % (k, sevc[k]) for k in sorted(sevc)))
    A()
    for r in disputes:
        rid = r["decision_id"]
        A(T("### %s — highest grade any reader gave: %s") % (full_ref(P, r["span"], T), gname(row_grade(C, rid))))
        A()
        A(T("The unit as it stands: type %s; confidence %s.") % (cl.clean(r.get("unit_type")), cl.clean(r.get("confidence"))))
        A()
        quote_all(T("The stated reason for the boundary, as the entry now reads:"), r.get("boundary_rationale"))
        quote_all(T("The strongest alternative the entry considered and declined:"), r.get("strongest_rejected_alternative"))
        A(T("**Evidence on each side.**"))
        A()
        fs = sorted(C["findings"].get(rid, []), key=lambda x: (P["lane_order"].index(x[0]), str(x[2].get("id"))))
        if not fs:
            A(T("No reader recorded a finding on this entry."))
            A()
        for lane, part, f, rel, ns in fs:
            span_then = ns.map.get(f.get("row_id"))
            A(T("%s recorded %s (%s) on %s of the entry then covering %s:") % (
                P["lanes"][lane][0].upper() + P["lanes"][lane][1:], P["grade_phrase"][str(P["grade_rank"].get(f.get(P["grade_field"]), 0))],
                P["aspect_desc"].get(f.get(P["aspect_field"]), cl.clean(f.get(P["aspect_field"]))), cl.clean(f.get("field"), ns),
                fmt_range(*parse_span(P, span_then))))
            A()
            for x in leaves(f.get("evidence")):
                q(x, ns)
            ec = f.get("exact_correction")
            if isinstance(ec, dict) and (ec.get("old") or ec.get("new")):
                quote_all(T("The words it would replace:"), ec.get("old"), ns)
                quote_all(T("The words it proposed instead:"), ec.get("new"), ns)
            quote_all(T("Why it proposed no correction:"), f.get("no_correction_reason"), ns)
            rs = C["rulings_on"].get(f.get("id"), [])
            if not rs:
                oq = [i for i, it in enumerate(inp.routed, 1) if it.get("finding") == f.get("id")]
                # a whole-book question report that names the finding in a tested place's note ruled on it there (boss ruling
                # rev_merged_close_boss_mb2_a1, DF-3); the no-ruling sentence stands only where no report names it
                named = [(qrel, qd, n["note"]) for qrel, qd in inp.questions for an in (qd.get("answers", []) or []) if isinstance(an, dict)
                         for n in (an.get("places_tested", []) or []) if isinstance(n, dict) and isinstance(n.get("note"), str)
                         and re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(str(f.get("id"))), n["note"])]
                for qrel, qd, note in named:
                    A(T("%s, in its answer to a question, ruled on this finding in this note:") % (lab(qrel)[0].upper() + lab(qrel)[1:]))
                    A()
                    q(note, inp.ns_of(qrel, qd))
                if named and oq:
                    A(T("It is carried as open question %s.") % ", ".join(str(i) for i in oq))
                    A()
                if not named:
                    A(T("No ruling on this finding stands in the reports this record reads.") + (T(" It is carried as open question %s.") % ", ".join(str(i) for i in oq) if oq else ""))
                    A()
            main_reason = {}
            for rrel, lst, it, rns in rs:
                if lst == "rulings":
                    main_reason[rrel] = it.get("reason")
                    A(T("%s %s, for this reason:") % (lab(rrel)[0].upper() + lab(rrel)[1:], P["disposition_label"].get(it.get("disposition"), cl.clean(it.get("disposition")))))
                    A()
                    q(it.get("reason", ""), rns)
            for rrel, lst, it, rns in rs:
                if lst == "dismissed" and it.get("reason") != main_reason.get(rrel):
                    A(T("%s gave this reason for dismissing it:") % (lab(rrel)[0].upper() + lab(rrel)[1:]))
                    A()
                    q(it.get("reason", ""), rns)
                elif lst == "for_fable_end_review":
                    A(T("%s left this open for the final review:") % (lab(rrel)[0].upper() + lab(rrel)[1:]))
                    A()
                    for x in leaves([it.get("what"), it.get("why")]):
                        q(x, rns)
        dis = pair_disagreements(inp, C, rid)
        if dis:
            A(T("**Where the paired readings disagreed.** One of a pair found something on a part of this entry that the other did not, or graded it differently:"))
            A()
            for d in dis:
                A(pair_line(inp, cl, T, d))
            A()
        else:
            A(T("The paired readings did not disagree on any part of this entry."))
            A()
        A(T("**Resolution.**"))
        A()
        for rrel, it, ns in C["boundary"].get(rid, []):
            A(T("%s tested the boundary at %s and decided that it %s, with confidence %s.") % (
                lab(rrel)[0].upper() + lab(rrel)[1:], cl.clean(it.get("boundary", ""), ns), cl.clean(it.get("decision", ""), ns), cl.clean(it.get("confidence", ""), ns)))
            A()
            quote_all(T("The case for the boundary as drawn:"), it.get("case_for"), ns)
            quote_all(T("The case against it:"), it.get("case_against"), ns)
            quote_all(T("Why it decided so:"), it.get("why"), ns)
            quote_all(T("What would change the decision:"), it.get("would_change_it"), ns)
        for rrel, it, ns in C["orders"].get(rid, []):
            A(T("%s ordered a revision of %s:") % (lab(rrel)[0].upper() + lab(rrel)[1:], cl.clean(", ".join(str(x) for x in it.get("fields", []) or []), ns)))
            A()
            for x in leaves([it.get("order"), it.get("fact")]):
                q(x, ns)
        for rrel, it, ns in C["corrections"].get(rid, []):
            A(T("%s ordered a correction to %s:") % (lab(rrel)[0].upper() + lab(rrel)[1:], cl.clean(it.get("field", ""), ns)))
            A()
            quote_all(T("The words it replaced:"), it.get("old"), ns)
            quote_all(T("The words it put in their place:"), it.get("new"), ns)
            quote_all(T("Its reason:"), it.get("reason"), ns)
        for rrel, it, ns in C["layer"].get(rid, []):
            A(T("%s ruled on a claim tested against the word-by-word parsing (%s; raised by %s): %s.") % (
                lab(rrel)[0].upper() + lab(rrel)[1:], cl.clean(it.get("what", ""), ns), cl.clean(it.get("lane", ""), ns),
                P["disposition_label"].get(it.get("ruling"), cl.clean(it.get("ruling", ""), ns))))
            A()
            for x in leaves([it.get("claim"), it.get("reason")]):
                q(x, ns)
        for rrel, it, ns in C["carried"].get(rid, []):
            A(T("%s carried to the final review a point of the word-by-word parsing:") % (lab(rrel)[0].upper() + lab(rrel)[1:]))
            A()
            q(it.get("what", ""), ns)
        for rrel, it, ns in C["qcorr"].get(rid, []):
            A(T("%s, answering question %s, ordered a correction to %s:") % (lab(rrel)[0].upper() + lab(rrel)[1:], cl.clean(it.get("question", ""), ns), cl.clean(it.get("field", ""), ns)))
            A()
            quote_all(T("The words it replaced:"), it.get("old"), ns)
            quote_all(T("The words it put in their place:"), it.get("new"), ns)
            quote_all(T("Its reason:"), it.get("reason"), ns)
        for rrel, it, ns in C["qopen"].get(rid, []):
            A(T("%s left this open for the final review (question %s):") % (lab(rrel)[0].upper() + lab(rrel)[1:], cl.clean(it.get("question", ""), ns)))
            A()
            for x in leaves([it.get("what"), it.get("why")]):
                q(x, ns)
        au = C["audit"].get(rid)
        if au:
            A(T("The audit's verdict on the entry: %s, resting on %s.") % (cl.clean(au.get("verdict", "")), lab(str(au.get("ruling", ""))[len(P["packet_prefix"]):])))
            A()
        if C["open"].get(rid):
            A(T("Open questions of section 6 whose verses touch this passage: %s.") % ", ".join(str(i) for i in C["open"][rid]))
            A()
        A(T("Recorded changes to this entry in the revision logs: %d.") % C["changes"].get(rid, 0))
        A()
    A(T("### Passages on which no reader raised anything"))
    A()
    A(T("%d units drew no finding, ruling or tested boundary, and no open question that this record can place names them: %s.") % (len(quiet), "; ".join(full_ref(P, r["span"], T) for r in quiet) or T("none")))
    A()

    # ---- 4
    A(T("## 4. What changed"))
    A()
    A(T("The rulings ordered these corrections and revisions, each counted from the ruling's own lists:"))
    A()
    for rel, d in rulings:
        A(T("- %s: verdict %s; %d rulings, %d corrections in order, %d revision orders, %d boundaries tested.") % (
            lab(rel)[0].upper() + lab(rel)[1:], cl.clean(d.get("verdict", "")), len(d.get("rulings", []) or []), len(d.get("corrections_in_order", []) or []),
            len(d.get("fixup_orders", []) or []), len(d.get("boundary_rulings", []) or [])))
    A()
    A(T("The revision logs record the following. Each line is one log; the counts are of its own change records, by the part of the entry changed."))
    A()
    for rel, d in inp.of_kind("change_log"):
        ns = C["ns"][rel]
        ch = d.get("changes", []) or []
        byf = Counter(cl.clean(fbase(c.get("field")), ns) for c in ch)
        A(T("- The revision of drafting part %s: %d changes on %d passages (%s); %d ordered changes not made.") % (
            cl.clean(d.get("part", ""), ns).replace("drafting part ", ""), len(ch), len({x for c in ch for x in place_change(inp, d, c)}),
            "; ".join("%s, %d" % (k, byf[k]) for k in sorted(byf)) or T("none"), len(d.get("blocked", []) or [])))
        A()
        quote_all(T("Its notes:"), d.get("notes"), ns)
        for b in d.get("blocked", []) or []:
            quote_all(T("An ordered change it did not make, and why:"), b, ns)
    A(T("How the final entries were formed from the reviewed ones is stated by the list that accompanies them, in these words:"))
    A()
    for k in ("change_rule", "holds"):
        for x in leaves(inp.rows_manifest.get(k)):
            q(x)

    # ---- 5
    A(T("## 5. The whole-book readings, questions and audit"))
    A()
    for rel, d in readings:
        lane, part = lens_of(P, rel)
        if part and not part.startswith("W"):
            A(T("%s, half %s, read %d entries across the part boundaries and recorded %d findings.") % (
                P["lanes"][lane][0].upper() + P["lanes"][lane][1:], part, len(d.get("rows_reviewed", []) or []), len(d.get("findings", []) or [])))
            A()
    ndis = Counter()
    for r in rows:
        for d in pair_disagreements(inp, C, r["decision_id"]):
            ndis[d[0]] += 1
    A(T("Across the book the paired readings disagreed %d times on a part of an entry (%s). Each disagreement is listed under its passage in section 3, and every finding involved is quoted there with the ruling on it.") % (
        sum(ndis.values()), "; ".join("%s, %d" % (k, ndis[k]) for k in sorted(ndis)) or T("none")))
    A()
    lw = Counter((it.get("what"), it.get("ruling")) for _r, d in rulings for it in d.get("layer_rulings", []) or [])
    A(T("The adjudicators also ruled on %d claims tested against the word-by-word parsing, where a reader found the parsing at odds with an entry or the two language readings disagreed: %s.") % (
        sum(lw.values()), "; ".join("%s, %s, %d" % (cl.clean(a), P["disposition_label"].get(b, cl.clean(b)), n) for (a, b), n in sorted(lw.items()))))
    A()
    for rel, d in inp.questions:
        A(T("**%s.**") % (lab(rel)[0].upper() + lab(rel)[1:]))
        A()
        quote_all(T("Its summary:"), d.get("summary"))
        for a in d.get("answers", []) or []:
            A(T("Question %s.") % cl.clean(a.get("question", "")))
            A()
            quote_all(T("What the statements changed:"), a.get("what_the_statements_changed"))
            quote_all(T("The case for:"), a.get("case_for"))
            quote_all(T("The case against:"), a.get("case_against"))
            quote_all(T("The ruling:"), a.get("ruling"))
            quote_all(T("The general rule it set:"), a.get("general_rule"))
            quote_all(T("What would change it:"), a.get("what_would_change_it"))
    for rel, d in inp.followups:
        A(T("A follow-up report on the whole-book questions:"))
        A()
        quote_all(T("Its summary:"), d.get("summary"))
        quote_all(T("The rule as it finally stated it:"), [d[k] for k in sorted(d) if k.endswith("_rule_final")])
    for rel, d in inp.wording:
        A(T("**%s.**") % (lab(rel)[0].upper() + lab(rel)[1:]))
        A()
        quote_all(T("Its summary:"), d.get("summary"))
        for c in d.get("classes", []) or []:
            A(T("Wording class %s: %d rewrites ordered, %d wordings kept.") % (cl.clean(c.get("class", "")), len(c.get("rewrite", []) or []), len(c.get("keep", []) or [])))
            A()
            for x in leaves([c.get("rule"), c.get("why"), c.get("what_would_change_it")]):
                q(x)
    au = inp.audit
    ov = au.get("overall", {})
    A(T("The audit tested %s conditions, of which %s were met and %d not met, and gave %s of %s entries the verdict confirm and %s the verdict return. Its overall verdict was: %s. Its own statement of what that verdict means and rests on:") % (
        ov.get("conditions"), ov.get("met"), len(ov.get("not_met", []) or []), ov.get("rows_confirm"), ov.get("rows"), ov.get("rows_return"), cl.clean(au.get("verdict", ""))))
    A()
    for x in leaves([au.get("verdict_note"), au.get("tier")]):
        q(x)
    for c in au.get("conditions", []) or []:
        A(T("A condition the audit tested (verdict %s):") % cl.clean(c.get("verdict", "")))
        A()
        for x in leaves([c.get("asks"), c.get("how"), c.get("answer")]):
            q(x)
    A(T("The list that accompanies the final entries states the audit's standing in these words:"))
    A()
    for x in leaves(inp.rows_manifest.get("basis", {}).get("tier")):
        q(x)

    # ---- 6
    A(T("## 6. What remains open"))
    A()
    A(T("%d questions are carried open. None is settled by anything in this record. Each awaits a final review that has not yet taken place; until it does, each stands exactly as written here.") % len(inp.routed))
    A()
    A(T("%d of them name verses in a form this record cannot place on a passage; those are listed only here, not under a passage in section 3.") % len(C["open_unplaced"]))
    A()
    for i, it in enumerate(inp.routed, 1):
        src = (it.get("source") or {}).get("path") or ""
        srel = src[len(P["packet_prefix"]):] if src.startswith(P["packet_prefix"]) else src
        ns = C["ns"].get(srel) or (inp.ns_of(srel, inp.reports[srel]) if srel in inp.reports else inp.final)
        A(T("### Open question %d") % i)
        A()
        A(T("Where it stands: %s. Raised in %s.") % (cl.clean(it.get("verses", ""), ns) or T("no verses named"), lab(srel) if srel in inp.reports or srel.startswith("review/") else cl.clean(it.get("from", ""), ns)))
        A()
        for x in leaves([it.get("what"), it.get("why")]):
            q(x, ns)
        quote_all(T("What would settle it:"), it.get("what_would_settle_it"), ns)
        quote_all(T("A later answer was given, and the question was still left open:"), it.get("later_answer"), ns)
        A(T("Status: %s.") % cl.clean(it.get("status", "")))
        A()
    A(T("### Limits the readers stated themselves"))
    A()
    A(T("Each reader was required to say what it could not establish. Those statements follow, grouped by stage, each with the reader's own account of why it matters. Repeated statements are printed once."))
    A()
    seen = set()
    groups = [(T("**The readings of each part and across the parts.**"), [(r, d) for r, d in readings]),
              (T("**The adjudications.**"), [(r, d) for r, d in rulings]),
              (T("**The revision logs.**"), [(r, d) for r, d in inp.of_kind("change_log")]),
              (T("**The whole-book questions, follow-ups and wording review.**"), list(inp.questions) + list(inp.followups) + list(inp.wording)),
              (T("**The audit.**"), [(P["inputs"]["audit"], inp.audit)])]
    for name, ds in groups:
        A(name)
        A()
        for rel, d in ds:
            ns = C["ns"].get(rel) or inp.final
            for u in d.get("unresolved_uncertainty", []) or []:
                parts_ = [x for x in leaves(u) if cl.clean(x, ns)]
                key = tuple(cl.clean(x, ns) for x in parts_)
                if not parts_ or key in seen:
                    continue
                seen.add(key)
                for x in parts_:
                    q(x, ns)

    # ---- 7
    A(T("## 7. Provenance"))
    A()
    A(T("Every file the project lists as landed for this book, with the digest that list gives for it. A file marked as opened had its digest recomputed and matched before any word of it was used."))
    A()
    A("| record | kind | sha256 | use |")
    A("|---|---|---|---|")
    for e in inp.outputs:
        A("| %s | %s | %s | %s |" % (e["rel"], e["kind"].replace("_", " "), e["sha256"], e["status"]))
    A()
    A(T("Pinned inputs, with the digest the parameter file holds and this generator verifies for each:"))
    A()
    A("| record | sha256 |")
    A("|---|---|")
    for rel in sorted(P["pinned"]):
        A("| %s | %s |" % (rel, P["pinned"][rel]))
    A()
    A(T("Key from the passages of section 3 to the entry numbers the reports use:"))
    A()
    A("| passage | entry numbers |")
    A("|---|---|")
    for r in rows:
        A("| %s | %s, %s |" % (full_ref(P, r["span"]), r["decision_id"], r["writer_decision_id"]))
    A()
    A(T("Key from the open questions of section 6 to the identifiers the project uses:"))
    A()
    A("| open question | identifier | raised at |")
    A("|---|---|---|")
    for i, it in enumerate(inp.routed, 1):
        A("| %d | %s | %s |" % (i, it.get("id"), " ".join(str(it.get("from")).split()).replace("|", "/")))
    A()

    # ---- 8
    A(T("## 8. Licence and attribution"))
    A()
    A(T("The book's own files state the terms of its witnesses. The paragraph-mark layer records each Greek witness's role and licence in these words:"))
    A()
    for k in P["licence"]["pmarks_source_keys"]:
        s = inp.pmarks.get("sources", {}).get(k, {})
        for kk in ("role", "licence"):
            if isinstance(s.get(kk), str):
                A("> " + " ".join(s[kk].split()))
                A()
    A(T("The formula inventory states the attribution that travels with any quotation:"))
    A()
    for x in leaves(inp.inventory.get(P["licence"]["inventory_key"])):
        A("> " + " ".join(x.split()))
        A()
    A(T("The reading plan for the book carries the same lines:"))
    A()
    for line in inp.text(P["inputs"]["strategy"]).splitlines():
        if P["licence"]["strategy_line_marker"] in line:
            A("> " + " ".join(line.split()))
            A()
    term = P["licence"]["english_term_searched"]
    hits = sum(inp.text(rel).lower().count(term) for rel in P["licence"]["search_files"])
    A(T("A limit on this section. For the Greek witnesses the terms above are the book's own. For the English text the book's own files name the version and say that its attribution travels with any quotation, but state no licence term for the English text: a search of %d of the book's files for the words “%s” found %d occurrences. The request under which this record was built describes the English version as being in the public domain; that statement is not found in the book's own files, and the English terms should be confirmed against the version's own distribution before this record is published. Quotations of any witness above carry these terms with them, and this record makes no claim on any text beyond quotation for the purpose of showing what was argued from it.") % (
        len(P["licence"]["search_files"]), term, hits))
    A()

    # ---- 9
    A(T("## 9. Private terms replaced"))
    A()
    A(T("The readers wrote for one another and used the project's private vocabulary. Before quotation, each of the following patterns was replaced as shown, in this order, and nothing else was altered. The patterns are printed as the generator holds them. An entry number is read through the list of entries the quoting report itself names, because a revision renumbered the entries of some parts. %d entry numbers in the quoted sentences matched no entry in their report's list and were rendered as “an entry outside the list its report names”.") % sum(cl.unknown_ids.values()))
    A()
    A("| pattern | replaced with |")
    A("|---|---|")
    for _rx, _rep, desc, pat in cl.table:
        A("| `%s` | %s |" % (pat.replace("|", "\\|"), desc.replace("|", "\\|")))
    A()

    # ---- 10
    A(T("## 10. The apparatus's own words"))
    A()
    A(T("Every sentence in this record that is not a quotation was assembled from one of the following strings. A mark such as %d or %s stands where a count or a value from the reports was inserted."))
    A()
    for s in D.templates:
        A("- " + s.replace("\n", " "))
    A()
    return ("\n".join(D.lines).rstrip("\n") + "\n").encode("utf-8"), {"inp": inp, "cl": cl, "C": C, "disputes": disputes, "quiet": quiet}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--params", default=str(HERE / "book_params.v1.json"))
    ap.add_argument("--book-root", default=str(HERE.parent))
    ap.add_argument("--out-root", default=None)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    out_root = Path(a.out_root) if a.out_root else Path(a.book_root)
    doc, ctx = build(a.params, a.book_root)
    name = ctx["inp"].P["doc_name"]
    target = out_root / "scholar_record" / name
    if a.check:
        ok = target.read_bytes() == doc
        print("%s sha256 %s bytes %d: %s" % (name, sha(doc), len(doc), "IDENTICAL" if ok else "DIFFERS"))
        return 0 if ok else 1
    target.write_bytes(doc)
    print("%s sha256 %s bytes %d lines %d" % (name, sha(doc), len(doc), doc.count(b"\n")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
