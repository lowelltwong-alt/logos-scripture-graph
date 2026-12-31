#!/usr/bin/env python3
"""GENERATOR for a book's scholar record (close-gate item 20). Book-agnostic: this script names no book.

Every book-specific name, path, digest, count and wording is in the parameter file (--params); a later book
supplies a new parameter file and changes nothing here. The document is a pure function of the parameter file and
the inputs it names:

  * no clock, no randomness, sorted iteration;
  * every pinned input is opened by the path the parameter file gives and its sha256 is checked against the digest
    held there; every landed output is opened by the path the pinned manifest gives and checked against the digest
    the manifest holds. No directory is scanned and nothing is tested for existence: a missing or changed file is a
    hard stop, and so is a landed output that no class rule of the parameter file recognises;
  * every sentence about the text is a file's own string passed through clean() (a mechanical substitution table
    which the document prints in full); every other sentence is an instance of a template string registered by T()
    and printed in the document's last section.

Usage:
  python -B gen_scholar_record.py [--params FILE] [--book-root DIR] [--out-root DIR] [--check]
    --params     default: book_params.v1.json beside this script
    --book-root  inputs; default: the parent of this script's directory
    --out-root   outputs (scholar_record/ under it); default: the parent of this script's directory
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


class Inputs:
    """Everything read from disk, read once, digest-checked."""

    def __init__(self, params, book_root):
        self.P = P = params
        self.root = Path(book_root)
        self.raw = {}
        for rel in sorted(P["pinned"]):
            b = (self.root / rel).read_bytes()
            if sha(b) != P["pinned"][rel]:
                raise SystemExit("PINNED INPUT CHANGED: %s has sha256 %s, expected %s" % (rel, sha(b), P["pinned"][rel]))
            self.raw[rel] = b
        pa = P["paths"]
        self.manifest = self.json(P["manifest_rel"])
        self.outputs, self.landed = [], {}
        listed = [(o["path"], o["sha256"], True) for o in self.manifest["outputs"]]
        for path, digest, _m in listed:
            if not path.startswith(P["manifest_prefix"]):
                raise SystemExit("manifest path outside the book: %s" % path)
        listed = [(p[len(P["manifest_prefix"]):], d, m) for p, d, m in listed]
        listed += [(rel, P["pinned"][rel], False) for rel in P["packets_pinned_but_not_in_the_manifest"]]
        for rel, digest, in_manifest in sorted(listed):
            kind = self.classify(rel)
            k = P["kinds"][kind]
            e = {"rel": rel, "sha256": digest, "kind": kind, "in_manifest": in_manifest, "quoted": k["quoted"]}
            if kind == "closing_message":
                e["status"] = k["note"]
            else:
                b = (self.root / rel).read_bytes()
                if sha(b) != digest:
                    raise SystemExit("LANDED OUTPUT CHANGED: %s has sha256 %s, listed as %s" % (rel, sha(b), digest))
                self.raw[rel] = b
                if k["quoted"] and rel.endswith(".json"):
                    self.landed[rel] = json.loads(b.decode("utf-8"))
                e["status"] = "opened, digest verified, quoted" if k["quoted"] else "opened, digest verified, not quoted: " + k["note"]
            self.outputs.append(e)
        self.rows = jsonl(self.text(pa["rows"]))
        self.rows_manifest = self.json(pa["rows_manifest"])
        self.routed = jsonl(self.text(pa["routed"]))
        self.marks = self.json(pa["marks"])
        self.inventory = self.json(pa["inventory"])
        self.audit = self.json(pa["audit"])
        # entry numbers -> passages, one map for each numbering that was in force
        self.maps = {}
        for name in sorted(P["numberings"]):
            m = {}
            for rel in P["numberings"][name]:
                if rel not in self.raw:
                    raise SystemExit("numbering file is neither pinned nor landed: %s" % rel)
                for r in jsonl(self.text(rel)):
                    m.setdefault(r["decision_id"], r)  # the first file listed wins where two name the same number
                    m.setdefault(r["writer_decision_id"], r)
            self.maps[name] = m

    def classify(self, rel):
        for pat, kind in self.P["class_rules"]:
            if re.fullmatch(pat, rel):
                return kind
        raise SystemExit("UNCLASSIFIED LANDED OUTPUT: %s (it must not be omitted silently)" % rel)

    def text(self, rel):
        return self.raw[rel].decode("utf-8")

    def json(self, rel):
        return json.loads(self.text(rel))

    def of_kind(self, kind):
        return [(e["rel"], self.landed[e["rel"]]) for e in self.outputs if e["kind"] == kind]

    def numbering_of(self, rel):
        for pat, name in self.P["numbering_of"]:
            if re.fullmatch(pat, rel):
                return name
        raise SystemExit("no numbering rule covers %s" % rel)


# ---------------------------------------------------------------- references

class Refs:
    def __init__(self, inp):
        self.name = inp.P["book"]["name"]
        self.rx = re.compile(inp.P["span_pattern"])

    def parse(self, span):
        m = self.rx.fullmatch(span)
        if not m:
            raise SystemExit("unreadable span: %r" % span)
        return tuple(int(x) for x in m.groups())

    def fmt(self, span):
        c1, v1, c2, v2 = self.parse(span) if isinstance(span, str) else span
        if (c1, v1) == (c2, v2):
            return "%d:%d" % (c1, v1)
        return "%d:%d–%d" % (c1, v1, v2) if c1 == c2 else "%d:%d–%d:%d" % (c1, v1, c2, v2)

    def full(self, span):
        return self.name + " " + self.fmt(span)

    def overlap(self, a, b):
        a, b = self.parse(a), self.parse(b)
        return a[:2] <= b[2:] and b[:2] <= a[2:]

    def union(self, spans):
        ps = [self.parse(s) for s in spans]
        return min(p[:2] for p in ps) + max(p[2:] for p in ps)


# ---------------------------------------------------------------- the substitution table

class Cleaner:
    """clean() = the parameter file's ordered table of patterns; a few entries are resolved from the book's files."""

    def __init__(self, inp, refs):
        self.inp, self.refs = inp, refs
        self.unknown = Counter()
        self.ctx = "final"
        self.finding_row = {}
        for _rel, d in inp.of_kind("lens"):
            for f in d["findings"]:
                self.finding_row[f["id"]] = f["row_id"]
        sec, part = defaultdict(list), defaultdict(list)
        for r in inp.rows:
            sec[r["parent_collection"].split(" ", 1)[0]].append(r["span"])
            part[r["writer_part"]].append(r["span"])
        self.sections = {k: refs.union(v) for k, v in sec.items()}
        self.parts = {k: refs.union(v) for k, v in part.items()}
        special = {"@row": self._row, "@finding": self._finding, "@section": self._section, "@part": self._part,
                   "@underscore": lambda m: m.group(0).replace("_", " "), "@keep": lambda m: m.group(0)}
        self.table = []  # (compiled, replacement, pattern text, shown text)
        for s in inp.P["substitutions"]:
            if s["replace"] == "@formulae":
                f = inp.inventory["formulae"]
                for k in sorted(f, key=lambda x: (-len(x), x)):
                    g = " ".join(str(f[k].get("gloss") or "").split())
                    rep = "the formula “%s”" % g if g and len(g) <= inp.P["gloss_max_chars"] else k.replace("_", " ")
                    rep_esc = rep.replace("\\", "\\\\")
                    self.table.append((re.compile(r"\b" + re.escape(k) + r"\b"), rep_esc, r"\b" + re.escape(k) + r"\b", rep))
                continue
            rep = special.get(s["replace"], s["replace"])
            self.table.append((re.compile(s["pattern"]), rep, s["pattern"], s["shown_as"]))
        self.cache = {}

    def _row(self, m):
        r = self.inp.maps[self.ctx].get(m.group(0))
        if r is None:
            self.unknown[(self.ctx, m.group(0))] += 1
            return "an entry outside the set"
        return self.refs.full(r["span"])

    def _finding(self, m):
        rid = self.finding_row.get(m.group(0))
        name = self.inp.P["readings"][m.group(1)]
        name = name[0].lower() + name[1:]
        if rid is None:
            self.unknown[("finding", m.group(0))] += 1
            return name + "'s finding"
        return "%s's finding on %s" % (name, self.refs.full(self.inp.maps["drafted"][rid]["span"]))

    def _section(self, m):
        sp = self.sections.get(m.group(0))
        return "the section " + self.refs.fmt(sp) if sp else m.group(0)

    def _part(self, m):
        sp = self.parts.get("W" + m.group(1))
        return "the stretch " + self.refs.fmt(sp) if sp else m.group(0)

    def clean(self, s, ctx="final"):
        key = (ctx, s)
        if key not in self.cache:
            self.ctx = ctx
            t = " ".join(str(s).split())
            for rx, rep, _p, _d in self.table:
                t = rx.sub(rep, t)
            self.cache[key] = " ".join(t.split())
        return self.cache[key]


# ---------------------------------------------------------------- collection

def collect(inp, refs):
    """All per-passage material, keyed by the final entry. A report written on an earlier division is attached to
    every final passage that its own passage overlaps."""
    P = inp.P
    C = {"of_drafted": defaultdict(list), "findings": defaultdict(list), "checked": defaultdict(dict), "rulings": defaultdict(list),
         "own": defaultdict(list), "orders": defaultdict(list), "corrections": defaultdict(list), "changes": defaultdict(list),
         "book_changes": defaultdict(list), "book_seams": defaultdict(list), "audit": {}, "own_unplaced": []}
    finals = [(r["decision_id"], r["span"]) for r in inp.rows]

    def to_final(span):
        return [rid for rid, s in finals if refs.overlap(s, span)]

    drafted = {}
    for rel in P["numberings"]["drafted"]:
        for r in jsonl(inp.text(rel)):
            drafted[r["decision_id"]] = r
    C["drafted"] = drafted
    for did in drafted:
        for rid in to_final(drafted[did]["span"]):
            C["of_drafted"][rid].append(did)
    C["by_id"] = {}
    for rel, d in inp.of_kind("lens"):
        lane = re.fullmatch(P["reading_pattern"], rel).group(1)
        for f in d["findings"]:
            C["findings"][f["row_id"]].append((lane, f, rel))
            C["by_id"][f["id"]] = (lane, f)
        for c in d["rows_checked"]:
            C["checked"][c["row_id"]][lane] = (c, rel)
    own_seen = {}
    for rel, d in sorted(inp.of_kind("ruling_part"), key=lambda x: (P["adjudication_rounds"][re.fullmatch(P["adjudication_pattern"], x[0]).group(1)], x[0])):
        rnd = P["adjudication_rounds"][re.fullmatch(P["adjudication_pattern"], rel).group(1)]
        m = inp.maps[inp.numbering_of(rel)]
        own_rows = defaultdict(set)
        for o in d["fixup_orders"]:
            for x in o["from_findings"]:
                own_rows[x].add(o["row_id"])
            for rid in to_final(m[o["row_id"]]["span"]):
                C["orders"][rid].append((rnd, o, rel))
        for c in d["corrections_in_order"]:
            if c["row_id"] not in m:
                raise SystemExit("correction names an unknown entry: %s %s" % (rel, c["row_id"]))
            for x in c["from_findings"]:
                own_rows[x].add(c["row_id"])
            for rid in to_final(m[c["row_id"]]["span"]):
                C["corrections"][rid].append((rnd, c, rel))
        what = {x["finding_id"]: x for x in d["for_fable_end_review"]}
        for r in d["rulings"]:
            if r["finding_id"] in C["by_id"]:
                C["rulings"][r["finding_id"]].append((rnd, r, rel))
            else:
                ids = set(own_rows.get(r["finding_id"], ()))
                if not ids:
                    words = re.sub(P["adjudicator_finding_pattern"], "", json.dumps([r["reason"], what.get(r["finding_id"])], ensure_ascii=False))
                    ids = {x for x in re.findall(P["row_id_pattern"], words) if x in m}
                placed = sorted({rid for x in ids for rid in to_final(m[x]["span"])})
                own_seen[(rel, r["finding_id"])] = placed
                for rid in placed:
                    C["own"][rid].append((rnd, r, what.get(r["finding_id"]), rel))
                if not placed:
                    C["own_unplaced"].append((rnd, r, what.get(r["finding_id"]), rel))
    C["own_seen"] = own_seen
    for rel, d in inp.of_kind("change_log"):
        m = inp.maps["revised"]
        for ch in d["changes"]:
            rid0 = re.match(P["row_id_pattern"], ch["row_id"]).group(0)
            r = (m.get(rid0) if ch["row_id"] == rid0 else None) or drafted[rid0]  # a qualified id names a drafted entry that was removed
            for rid in to_final(r["span"]):
                C["changes"][rid].append((ch, rel))
    for kind in ("ruling_book", "amendment"):
        for rel, d in inp.of_kind(kind):
            for ch in d.get("row_changes_requested", []) or []:
                C["book_changes"][ch["row_id"]].append((ch, d, rel))
            for s in d.get("seams_re_ruled", []) or []:
                (c1, v1), (c2, v2) = [tuple(int(x) for x in y.split(":")) for y in s["seam"].split("/")]
                for rid, sp in finals:
                    a = refs.parse(sp)
                    if a[:2] <= (c1, v1) <= a[2:] or a[:2] <= (c2, v2) <= a[2:]:
                        C["book_seams"][rid].append((s, rel))
    for a in inp.audit["rows"]:
        C["audit"][a["row"]] = a
    C["routed_by_source"] = {}
    for i, it in enumerate(inp.routed, 1):
        src = it.get("source") or {}
        C["routed_by_source"][(src.get("path"), src.get("source_id"))] = i
    return C


def unit_findings(rid, C):
    """(drafted id, lane, finding, rel) on every drafted passage this final passage overlaps, in drafted order"""
    return [(did, lane, f, rel) for did in C["of_drafted"][rid] for lane, f, rel in C["findings"].get(did, [])]


def rank_of(rid, C, P):
    return max([P["grades"][f["kind"]]["rank"] for _d, _l, f, _r in unit_findings(rid, C)] or [0])


def disagreements(rid, C, P):
    """how the two first readings differ on the drafted passages behind this final passage"""
    out = []
    lanes = sorted(P["readings"])
    for did in C["of_drafted"][rid]:
        by = {l: [f for l2, f, _r in C["findings"].get(did, []) if l2 == l] for l in lanes}
        top = [max([P["grades"][f["kind"]]["rank"] for f in by[l]] or [0]) for l in lanes]
        if top[0] != top[1] and "grade" not in out:
            out.append("grade")
        fields = [{f["field"] for f in by[l]} for l in lanes]
        if fields[0] != fields[1] and "place" not in out:
            out.append("place")
        fix = [{(f["exact_correction"]["field"], json.dumps([f["exact_correction"]["old"], f["exact_correction"]["new"]], ensure_ascii=False))
                for f in by[l] if f.get("exact_correction")} for l in lanes]
        same = {a for a, _x in fix[0]} & {b for b, _x in fix[1]}
        if any({x for a, x in fix[0] if a == s} != {x for b, x in fix[1] if b == s} for s in same) and "remedy" not in out:
            out.append("remedy")
    return [k for k in ("grade", "place", "remedy") if k in out]


def is_dispute(rid, C):
    return bool(unit_findings(rid, C) or C["own"].get(rid) or C["book_changes"].get(rid) or C["book_seams"].get(rid))


def target_split(inp):
    """scrutiny passages on which the first readings gave different answers about the reading plan's disposition"""
    t = defaultdict(dict)
    for rel, d in inp.of_kind("lens"):
        lane, part = re.fullmatch(inp.P["reading_pattern"], rel).groups()
        for a in d["target_answers"]:
            t[(part, a["target"])][lane] = (a, rel)
    adj = defaultdict(list)
    for rel, d in inp.of_kind("ruling_part"):
        for a in d["target_answers"]:
            adj[(re.fullmatch(inp.P["adjudication_pattern"], rel).group(2), a["target"])].append((a, rel))
    return t, adj


def verdict_text(d):
    v = d.get("verdict")
    if isinstance(v, dict):
        return "; ".join("%s %s" % (k, v[k]) for k in v)
    if v is None and isinstance(d.get("parts"), list):
        c = Counter(str(x.get("verdict")) for x in d["parts"])
        return "; ".join("%s on %d" % (k, c[k]) for k in sorted(c))
    return str(v)


def severity_of(x):
    return str(x.get("severity") or "").split(" ", 1)[0] or "no grade given"


def pair_line(T, cl, name, a, b):
    return T("- On %s, one check returned “%s” and the other “%s”.") % (name, cl.clean(verdict_text(a)), cl.clean(verdict_text(b)))


# ---------------------------------------------------------------- the document

class Doc:
    def __init__(self):
        self.lines, self.templates, self.seen = [], [], set()

    def T(self, s):
        if s not in self.seen:
            self.seen.add(s)
            self.templates.append(s)
        return s

    def add(self, s=""):
        self.lines.append(s)


def plan_lines(text, heads):
    """non-empty body lines of the named sections"""
    out, on = [], False
    for l in text.split("\n"):
        if l.startswith("## "):
            on = any(l.startswith(h + " ") for h in heads)
            continue
        if on and l.strip():
            out.append(l)
    return out


def show(v):
    return "nothing" if v is None else str(v)


def build(params, book_root):
    P = params
    inp = Inputs(P, book_root)
    refs = Refs(inp)
    cl = Cleaner(inp, refs)
    C = collect(inp, refs)
    D = Doc()
    T, A = D.T, D.add
    B = P["book"]["name"]
    rows = inp.rows
    rname = P["readings"]
    lanes = sorted(rname)

    def q(s, rel):
        A("> " + (cl.clean(s, inp.numbering_of(rel)) or "(nothing)"))

    def quote_all(label, v, rel):
        ls = list(leaves(v))
        if ls:
            A(label)
            A()
            for x in ls:
                q(x, rel)
                A()

    def change(old, new, rel):
        """an exact change: strings are quoted; of two lists only the members that differ are quoted; other values are named"""
        if isinstance(old, list) and isinstance(new, list):
            o, n = [x for x in old if x not in new], [x for x in new if x not in old]
            quote_all(T("from (members of a list):"), o, rel)
            quote_all(T("to (members of a list):"), n, rel)
            if not o and not n:
                A(T("(the members of the list are the same; only their order changes)"))
                A()
        elif isinstance(old, str) and isinstance(new, str):
            if old.strip():
                quote_all(T("from:"), old, rel)
            else:
                A(T("from an empty place"))
                A()
            if new.strip():
                quote_all(T("to:"), new, rel)
            else:
                A(T("to nothing (the words are removed)"))
                A()
        else:
            A(T("from %s to %s") % (cl.clean(show(old), inp.numbering_of(rel)), cl.clean(show(new), inp.numbering_of(rel))))
            A()

    order = {r["decision_id"]: i for i, r in enumerate(rows)}
    disputes = sorted([r for r in rows if is_dispute(r["decision_id"], C)], key=lambda r: (-rank_of(r["decision_id"], C, P), order[r["decision_id"]]))
    quiet = [r for r in rows if not is_dispute(r["decision_id"], C)]
    kinds = Counter(e["kind"] for e in inp.outputs)
    lens = inp.of_kind("lens")
    part_rulings = inp.of_kind("ruling_part")
    gname = {v["rank"]: v["name"] for v in P["grades"].values()}
    gname[0] = "none"
    open_items = [(i, it) for i, it in enumerate(inp.routed, 1) if it["status"] == P["expected"]["open_status"]]
    settled = [(i, it) for i, it in enumerate(inp.routed, 1) if it["status"] != P["expected"]["open_status"]]
    onum = {i: n for n, (i, _it) in enumerate(open_items, 1)}
    snum = {i: n for n, (i, _it) in enumerate(settled, 1)}

    A(T("# The division of %s into reading units: a record of what was disputed") % B)
    A()
    A(T("This record is generated mechanically from the reports of the readers who examined a proposed division of %s into reading units, %d as it now stands. It is written for a reader of %s, not for a reader of the project that produced it: passages are named by chapter and verse.") % (B, len(rows), B))
    A()
    A(T("Every line set off with a rule at the left is a sentence from one of those reports, or from a file the readers worked from, altered only by the mechanical substitutions listed in full in section 9. Every other sentence is the generator's own frame, and every such sentence is printed in section 10 so that the frame can be inspected apart from the evidence."))
    A()
    A(T("This record makes no judgement of its own. It changes no unit, weighs no boundary and settles no dispute; it reports what the readers wrote. Its limits are stated in section 2 and are not small."))
    A()

    # ---- 1
    A(T("## 1. What made this book difficult"))
    A()
    A(T("Before the book was divided, a reading plan named the places where a confident division was not to be expected. Its words:"))
    A()
    plan_rel = P["paths"]["plan"]
    for l in plan_lines(inp.text(plan_rel), P["plan_sections_quoted"]["difficulty"]):
        q(l, plan_rel)
        A()
    A(T("The plan also weighed several shapes for the whole book and said which it kept as the frame. Its words:"))
    A()
    for l in plan_lines(inp.text(plan_rel), P["plan_sections_quoted"]["shape"]):
        q(l, plan_rel)
        A()
    tot, wk = inp.inventory["totals"], P["witness_keys"]
    A(T("The witnesses do not agree everywhere, and a boundary argued from one can fail in the other. The formula inventory counts %s verses in the primary Greek text, %s in the secondary and %s in the English; the two Greek texts differ in wording in %s verses. The mark layer explains its counts in these words:") % (
        tot["verses"][wk["primary"]], tot["verses"][wk["secondary"]], tot["verses"][wk["english"]], tot[wk["differing"]]))
    A()
    for key, name in P["witness_notes"]:
        quote_all(T("On this point (%s):") % name.replace("_", " "), (inp.marks if key == "marks" else inp.inventory)[name], P["paths"][key])
    tl = inp.marks["tally"]
    A(T("Its tally: %s.") % "; ".join("%s, %s" % (k.replace("_", " "), tl[k]) for k in sorted(tl)))
    A()
    fam = {k: f for k, f in inp.inventory["formulae"].items() if not re.fullmatch(P["formula_exclude_pattern"], k)}
    A(T("Several disputes turn on whether a recurring formula opens a unit or merely continues one. The inventory counts these %d formulae (first the primary Greek text, then the secondary); %d further patterns it holds as controls from other books are not listed:") % (len(fam), len(inp.inventory["formulae"]) - len(fam)))
    A()
    for k in sorted(fam, key=lambda x: (fam[x].get("family") or "", x)):
        A(T("- %s: %s and %s") % (" ".join(str(fam[k].get("gloss") or k.replace("_", " ")).split()), fam[k].get("count_" + wk["primary"]), fam[k].get("count_" + wk["secondary"])))
    A()
    conf = Counter(r["confidence"] for r in rows)
    A(T("The division as it stands is not presented as certain. Its own grades of confidence are: %s. Its unit types are: %s.") % (
        "; ".join("%s, %d" % (cl.clean(k), conf[k]) for k in sorted(conf)),
        "; ".join("%s, %d" % (cl.clean(k), n) for k, n in sorted(Counter(r["unit_type"] for r in rows).items()))))
    A()

    # ---- 2
    A(T("## 2. How the division was examined, and what that does and does not establish"))
    A()
    nfind = sum(len(d["findings"]) for _r, d in lens)
    per = {l: sum(len(d["findings"]) for r, d in lens if re.fullmatch(P["reading_pattern"], r).group(1) == l) for l in lanes}
    cov = {l: {c["row_id"] for r, d in lens if re.fullmatch(P["reading_pattern"], r).group(1) == l for c in d["rows_checked"]} for l in lanes}
    A(T("The division was first drafted in %d passages. Two first readings then examined the draft, here called reading A and reading B, in %d reports. Reading A reports a check of %d of the %d drafted passages and raised %d findings; reading B reports a check of %d and raised %d.") % (
        len(C["drafted"]), len(lens), len(cov[lanes[0]]), len(C["drafted"]), per[lanes[0]], len(cov[lanes[1]]), per[lanes[1]]))
    A()
    ins = P["paths"]["instructions"]
    A(T("How the two readings were told to differ is stated in the instructions given to them:"))
    A()
    for l in inp.text(ins).split("\n"):
        if l.startswith(P["instruction_lines_quoted"]["readings"]):
            q(l, ins)
            A()
    rounds = Counter(P["adjudication_rounds"][re.fullmatch(P["adjudication_pattern"], r).group(1)] for r, _d in part_rulings)
    A(T("An adjudicator then ruled on every finding, stretch by stretch: %d reports in a first round and, where a stretch was sent back for revision, %d in a second, holding %d rulings in all. Other adjudications ruled on questions that recur through the book (%d report) and on the book as a whole (%d report), with %d amendments. The revisions made between the two rounds are in %d revision logs holding %d changes.") % (
        rounds[1], rounds[2], sum(len(d["rulings"]) for _r, d in part_rulings), kinds["ruling_class"], kinds["ruling_book"], kinds["amendment"],
        kinds["change_log"], sum(len(d["changes"]) for _r, d in inp.of_kind("change_log"))))
    A()
    models = lambda ds: sorted({d.get("model_ordered") or d.get("model") for d in ds} - {None})
    if any(not x.startswith(P["model_family_prefix"]) for d in inp.landed.values() for x in models([d])):
        raise SystemExit("a report names a model outside the family the parameter file states")
    by_lane = {l: models([d for r, d in lens if re.fullmatch(P["reading_pattern"], r).group(1) == l]) for l in lanes}
    adj_models = models([d for k in ("ruling_part", "ruling_class", "ruling_book", "amendment") for _r, d in inp.of_kind(k)])
    allm = sorted(set(by_lane[lanes[0]]) | set(by_lane[lanes[1]]) | set(adj_models))
    A(T("What this does not establish. Every first reading and every adjudication quoted here names a language model as its reader; %d model names appear in all, and they are listed in section 7. All carry the name of one provider's family of models. Where two readings agree, that is nearer to one voice heard twice than to two independent witnesses, and agreement in this record must never be taken as confirmation. No report names a human scholar as its reader.") % len(allm))
    A()
    if by_lane[lanes[1]] == adj_models:
        A(T("A further limit. Reading B and every adjudication name the same model, so when the adjudicator upholds reading B against reading A, the judge and one of the parties are the same voice."))
        A()
    A(T("Words used below in a fixed sense:"))
    A()
    A(T("- A seam is the point between two verses, written 1:7/1:8. An onset is the verse that opens a passage; a close is the verse that ends it."))
    A(T("- A section, or parent, is one of the %d larger stretches into which the reading plan divided the book; units were drafted inside them.") % len(cl.sections))
    A(T(P["witness_sentence"]))
    A(T("- The marks (counted by script), (read from the source), (copied), (reported), (inferred), (assumed) and (unavailable) are the readers' own statements of how they knew a thing, and are not equal in weight. A sentence marked inferred is a reader's judgement, not a fact of the text. Where a quoted sentence carries no mark, its reader gave none."))
    A(T("- Near and far, said of the two sides of a seam, were themselves the subject of a ruling; see section 5."))
    A()
    nq = sum(1 for e in inp.outputs if e["quoted"])
    extra = sum(1 for e in inp.outputs if not e["in_manifest"])
    A(T("Of the %d files behind this record (%d the project lists as landed, and %d reports that stand outside that list), %d are quoted, %d were opened and checked but not quoted, and %d were not opened. The list itself says that %d further files were once listed and cannot now be found. Section 7 names every one.") % (
        len(inp.outputs), len(inp.outputs) - extra, extra, nq, len(inp.outputs) - nq - kinds["closing_message"], kinds["closing_message"], len(inp.manifest.get("not_matching", []))))
    A()

    # ---- 3
    A(T("## 3. The disputes"))
    A()
    ng = {g: sum(1 for _l, f in C["by_id"].values() if f["kind"] == g) for g in P["grades"]}
    A(T("The readers graded each finding in one of two ways (%s). The higher grade is “%s”. The instructions defined them so:") % (
        "; ".join("%s, %d findings" % (P["grades"][g]["name"], ng[g]) for g in sorted(P["grades"], key=lambda x: -P["grades"][x]["rank"])), P["grades"][P["high_grade"]]["name"]))
    A()
    for l in inp.text(ins).split("\n"):
        if l.startswith(P["instruction_lines_quoted"]["grades"]):
            q(l, ins)
            A()
    A(T("A passage appears here if either first reading raised a finding on it, if the adjudicator raised one of its own, or if the adjudication of the whole book changed it or ruled on one of its seams. %d of the %d units appear. They are ordered by the highest grade a first reading assigned, then by their place in the book. Most findings concern how an entry words or supports its boundary, not where the boundary falls. A finding made on an earlier, different division is shown under every present unit its passage overlaps.") % (len(disputes), len(rows)))
    A()
    sevc = Counter(gname[rank_of(r["decision_id"], C, P)] for r in disputes)
    A(T("By highest grade: %s.") % "; ".join("%s, %d" % (gname[k], sevc[gname[k]]) for k in sorted(gname, reverse=True) if sevc[gname[k]]))
    A()
    why_dis = {"grade": "their highest grades differ", "place": "one raised a point on a part of the entry that the other passed over", "remedy": "both proposed to correct the same part of the entry, in different words"}
    rnd_name = {1: "first", 2: "second"}
    low = lambda l: rname[l][0].lower() + rname[l][1:]

    def ruling_block(rnd, r, rel):
        A(T("In the %s round the adjudicator's ruling was: %s. Its reason:") % (rnd_name[rnd], P["dispositions"][r["disposition"]]))
        A()
        q(r["reason"], rel)
        A()
        i = C["routed_by_source"].get((P["book"]["code"] + "/" + rel, r["finding_id"]))
        if i in onum:
            A(T("It is carried as open question %d in section 6.") % onum[i])
            A()
        elif i in snum:
            A(T("It was carried forward and later settled; see settled question %d in section 6.") % snum[i])
            A()

    for r in disputes:
        rid = r["decision_id"]
        rows_rel = P["paths"]["rows"]
        fs = unit_findings(rid, C)
        A(T("### %s — highest grade: %s") % (refs.full(r["span"]), gname[rank_of(rid, C, P)]))
        A()
        A(T("The unit as it stands: type %s; confidence %s; in the section %s.") % (cl.clean(r["unit_type"]), cl.clean(r["confidence"]), cl.clean(r["parent_collection"].split("(", 1)[-1].rstrip(")"))))
        A()
        dspans = [C["drafted"][d]["span"] for d in C["of_drafted"][rid]]
        if dspans != [r["span"]]:
            A(T("The draft divided this stretch differently: %s.") % "; ".join(refs.fmt(s) for s in dspans))
            A()
        quote_all(T("The stated reason for the boundary, as the entry now reads:"), r["boundary_rationale"], rows_rel)
        quote_all(T("The strongest alternative the entry considered and declined:"), r["strongest_rejected_alternative"], rows_rel)
        A(T("**Evidence on each side.**"))
        A()
        for lane in lanes:
            mine = [(d, f, rel) for d, l, f, rel in fs if l == lane]
            if mine:
                A(T("%s raised %d (%s).") % (rname[lane], len(mine), "; ".join("%s, %d" % (P["grades"][g]["name"], sum(1 for _d, f, _r in mine if f["kind"] == g)) for g in sorted(P["grades"], key=lambda x: -P["grades"][x]["rank"]) if any(f["kind"] == g for _d, f, _r in mine))))
                A()
            else:
                A(T("%s raised nothing on this passage. What it reported after checking it:") % rname[lane])
                A()
                for did in C["of_drafted"][rid]:
                    got = C["checked"].get(did, {}).get(lane)
                    if got is None:
                        A(T("It left no report on %s.") % refs.fmt(C["drafted"][did]["span"]))
                        A()
                    else:
                        for s in got[0]["checks"]:
                            q(s["result"], got[1])
                            A()
            for did, f, rel in mine:
                A(T("%s, on %s (%s): a %s about %s. Its evidence:") % (rname[lane], refs.fmt(C["drafted"][did]["span"]), cl.clean(f["field"]), P["grades"][f["kind"]]["name"], P["grade_of_matter"][f["tier"]]))
                A()
                for x in leaves(f["evidence"]):
                    q(x, rel)
                    A()
                ec = f.get("exact_correction")
                if ec:
                    A(T("It proposed to change %s:") % cl.clean(ec["field"]))
                    A()
                    change(ec["old"], ec["new"], rel)
                else:
                    quote_all(T("It proposed no exact correction, for this reason:"), f.get("no_correction_reason"), rel)
        dk = disagreements(rid, C, P)
        if dk:
            A(T("**The first readings differed here** (%s).") % "; ".join(why_dis[k] for k in dk))
        elif fs:
            A(T("The first readings raised findings of the same grade on the same parts of the entry here."))
        else:
            A(T("Neither first reading raised anything here; the points below were raised later."))
        A()
        A(T("**Resolution.**"))
        A()
        for did, lane, f, _rel in fs:
            A(T("On %s's %s about %s, at %s:") % (low(lane), P["grades"][f["kind"]]["name"], cl.clean(f["field"]), refs.fmt(C["drafted"][did]["span"])))
            A()
            for rnd, ru, rel in C["rulings"].get(f["id"], []):
                ruling_block(rnd, ru, rel)
        for rnd, ru, what, rel in C["own"].get(rid, []):
            A(T("A point the adjudicator raised for itself:"))
            A()
            if what:
                quote_all(T("What it found:"), what["what"], rel)
            ruling_block(rnd, ru, rel)
        for rnd, o, rel in C["orders"].get(rid, []):
            A(T("The adjudicator ordered a revision of %s:") % "; ".join(cl.clean(x) for x in o["fields"]))
            A()
            q(o["order"], rel)
            A()
        for rnd, c, rel in C["corrections"].get(rid, []):
            A(T("In the %s round the adjudicator ordered a correction to %s:") % (rnd_name[rnd], cl.clean(c["field"])))
            A()
            if c["field"] in P["bookkeeping_fields"]:
                A(T("(a change of running number only)"))
                A()
            else:
                change(c["old"], c["new"], rel)
            quote_all(T("Its reason for the correction:"), c["reason"], rel)
        ch = C["changes"].get(rid, [])
        if ch:
            byf = Counter(cl.clean(c["field"]) for c, _r in ch)
            A(T("The revision log records %d changes here (%s).") % (len(ch), "; ".join("%s, %d" % (k, byf[k]) for k in sorted(byf))))
            A()
            for c, rel in ch:
                quote_all(T("On %s it rests the change on this:") % cl.clean(c["field"]), c["evidence"], rel)
        for c, d, rel in C["book_changes"].get(rid, []):
            A(T("The adjudication of the whole book later changed %s, at %s:") % (cl.clean(c["field"]), c["verse"]))
            A()
            change(c["old"], c["new"], rel)
        for s, rel in C["book_seams"].get(rid, []):
            A(T("The adjudication of the whole book ruled on the seam %s:") % s["seam"])
            A()
            q(s["ruling"], rel)
            A()
        a = C["audit"].get(rid)
        if a:
            A(T("The audit's verdict on the entry: %s. Its reason:") % cl.clean(a["verdict"].lower()))
            A()
            q(a["why"], P["paths"]["audit"])
            A()
    A(T("### Passages on which nothing was raised"))
    A()
    A(T("%d units drew no finding from either first reading, none from the adjudicator, and no change from the adjudication of the whole book: %s.") % (len(quiet), "; ".join(refs.full(r["span"]) for r in quiet) or "none"))
    A()
    if C["own_unplaced"]:
        A(T("### Points the adjudicator raised that name no single passage"))
        A()
        for rnd, ru, what, rel in C["own_unplaced"]:
            if what:
                quote_all(T("What it found:"), what["what"], rel)
            ruling_block(rnd, ru, rel)

    # ---- 4
    A(T("## 4. What changed"))
    A()
    dsp = [d["span"] for d in C["drafted"].values()]
    fsp = [r["span"] for r in rows]
    gone, new = [s for s in dsp if s not in fsp], [s for s in fsp if s not in dsp]
    A(T("Comparing the drafted entries with the present ones, %d of %d drafted passages keep their extent. These do not stand as drafted: %s. These stand in their place: %s.") % (
        len(dsp) - len(gone), len(dsp), "; ".join(refs.fmt(s) for s in gone) or "none", "; ".join(refs.fmt(s) for s in new) or "none"))
    A()
    ds = {d["span"]: d for d in C["drafted"].values()}
    for field, label in (("confidence", "grade of confidence"), ("unit_type", "unit type")):
        ls = [(r, ds[r["span"]]) for r in rows if r["span"] in ds and ds[r["span"]][field] != r[field]]
        A(T("Among the passages whose extent did not change, the %s changed in %d: %s.") % (label, len(ls), "; ".join("%s, from %s to %s" % (refs.fmt(r["span"]), cl.clean(o[field]), cl.clean(r[field])) for r, o in ls) or "none"))
        A()
    last = {fid: v[-1][1]["disposition"] for fid, v in C["rulings"].items()}
    A(T("How the first readings' findings ended, taking the last ruling on each:"))
    A()
    for lane in lanes:
        for g in sorted(P["grades"], key=lambda x: -P["grades"][x]["rank"]):
            c = Counter(last[i] for i, (l, f) in C["by_id"].items() if l == lane and f["kind"] == g)
            A(T("- %s, %s: %s.") % (rname[lane], P["grades"][g]["name"], "; ".join("%s, %d" % (P["dispositions"][k], c[k]) for k in sorted(c)) or "none"))
    A()
    A(T("In the stretches that were revised and ruled on twice, a finding dismissed in the second round may have been met by the revision rather than judged wrong; the reasons in section 3 say which."))
    A()
    for rel, d in inp.of_kind("change_log"):
        byf = Counter(cl.clean(c["field"]) for c in d["changes"])
        A(T("- The revision of the stretch %s: %d changes (%s); %d points it said it could not carry out as ordered.") % (
            refs.fmt(cl.parts[d["part"]]), len(d["changes"]), "; ".join("%s, %d" % (k, byf[k]) for k in sorted(byf)), len(d["blocked"])))
        for b in d["blocked"]:
            A()
            quote_all(T("What it could not carry out, and why:"), [b["order"], b["why"]], rel)
    A()
    mp = inp.audit["measured_per_part"]
    A(T("Further changes were made by applying the rulings on recurring questions through the book. The files that record them are not among the landed reports this record could open. The audit gives their number only:"))
    A()
    for k in sorted(mp):
        A(T("- In the stretch %s: %s.") % (refs.fmt(cl.parts[k]), "; ".join("%s, %d" % (n.replace("fixup", "revision").replace("_", " "), mp[k][n]) for n in sorted(mp[k]))))
    A()

    # ---- 5
    A(T("## 5. Disputes that concern more than one passage"))
    A()
    A(T("### Passages the reading plan marked for scrutiny"))
    A()
    ts, adj = target_split(inp)
    split = sorted(k for k in ts if len({ts[k][l][0]["follows_disposition"] for l in ts[k]}) > 1 or len(ts[k]) < len(lanes))
    A(T("The reading plan named places for special scrutiny, and each first reading was asked whether the draft followed the plan there. Of %d such answers-in-pairs, the two readings differed on %d.") % (len(ts), len(split)))
    A()
    for part, tgt in split:
        A(T("**The first readings differed on whether the draft follows the plan at %s**, in the stretch %s.") % (cl.clean(tgt), refs.fmt(cl.parts[part])))
        A()
        for l in lanes:
            if l in ts[(part, tgt)]:
                a, rel = ts[(part, tgt)][l]
                A(T("%s answered %s, on this evidence:") % (rname[l], "yes" if a["follows_disposition"] else "no"))
                A()
                for x in leaves(a["evidence"]):
                    q(x, rel)
                    A()
        for a, rel in adj.get((part, tgt), []):
            A(T("The adjudicator answered %s, on this evidence:") % ("yes" if a["follows_disposition"] else "no"))
            A()
            for x in leaves(a["evidence"]):
                q(x, rel)
                A()
    A(T("### Questions that recur through the book"))
    A()
    for rel, d in inp.of_kind("ruling_class"):
        if [c["class_id"] for c in d["class_rulings"]] != P["recurring_question_order"]:
            raise SystemExit("the recurring questions are not in the order the substitution table numbers them by")
        for n, c in enumerate(d["class_rulings"], 1):
            quote_all(T("Recurring question %d:") % n, c["question"], rel)
            quote_all(T("The ruling:"), c["ruling"], rel)
            quote_all(T("The rule it laid down:"), c["rule_text"], rel)
            quote_all(T("The evidence it gave:"), c["evidence"], rel)
    A(T("### Amendments to those rulings and to the ruling on the whole book"))
    A()
    for rel, d in inp.of_kind("amendment"):
        A(T("An amendment by the adjudicator:"))
        A()
        for k in ("question", "principle", "rule_text", "ruling", "reason"):
            for x in leaves(d.get(k)):
                q(x, rel)
                A()
        for fa in d.get("families", []) or []:
            quote_all(T("On one family of sentences:"), [fa.get("ruling"), fa.get("reason")], rel)
        if d.get("n3_prose"):
            quote_all(T("On the words near and far in the entries as they stand:"), [d["n3_prose"].get("ruling"), d["n3_prose"].get("reason")], rel)
    A(T("### The book as a whole"))
    A()
    for rel, d in inp.of_kind("ruling_book"):
        for n, a in enumerate(d["answers"], 1):
            quote_all(T("Whole-book question %d:") % n, a["question"], rel)
            quote_all(T("The ruling:"), a["ruling"], rel)
            quote_all(T("Its reason:"), a["reason"], rel)
            quote_all(T("The evidence it gave:"), a["evidence"], rel)
    A(T("### Claims the adjudicator tested and found false"))
    A()
    A(T("The adjudicator listed claims it tested. These are the ones it marked as refuted, with how each was tested:"))
    A()
    for k in ("ruling_part", "ruling_class", "ruling_book", "amendment"):
        for rel, d in inp.of_kind(k):
            for v in d.get("verification", []) or []:
                if v["result"] == "refuted":
                    quote_all(T("- Refuted:"), [v["claim"], v["how"]], rel)
    A(T("### The check of the reading plan"))
    A()
    for rel, d in inp.of_kind("plan_check"):
        fixes = [y for x in d["defects"] if x.get("exact_correction") for y in (x["exact_correction"] if isinstance(x["exact_correction"], list) else [x["exact_correction"]])]
        olds = [y["find"] for y in fixes if y["file"].endswith(".md")]
        A(T("One check of a candidate of the reading plan gave the verdict “%s” and %d defects. Of the %d exact wordings it asked to have changed in the plan, %d no longer stand in the plan as used.") % (cl.clean(d["verdict"]), len(d["defects"]), len(olds), sum(1 for o in olds if o not in inp.text(plan_rel))))
        A()
        for x in d["defects"]:
            quote_all(T("Defect found:"), [x["finding"], x["evidence"]], rel)
        quote_all(T("What that check said it could not verify:"), d["what_i_could_not_verify"], rel)
    nm = inp.manifest.get("not_matching", [])
    if nm:
        A(T("%d outputs of a second check of the same candidate are listed but cannot be found, so its findings cannot be shown. What the list still says of it is a report at second hand:") % len(nm))
        A()
        for x in sorted({y["receipt_outcome"] for y in nm}):
            q(x, P["manifest_rel"])
            A()
    A(T("### The checks of the lexical layer and of the working tools"))
    A()
    A(T("These checks concern the files and programs the readers used, not the division itself. Each is named with its verdict. Findings graded as blocking, and findings given no grade, are quoted; lesser ones are only counted."))
    A()
    for kind in ("lexical_check", "tool_check"):
        for rel, d in inp.of_kind(kind):
            ds_ = d.get("defects") or []
            c = Counter(severity_of(x) for x in ds_)
            A(T("- A check of %s: verdict “%s”; findings: %s.") % (P["check_names"][rel], cl.clean(verdict_text(d)), "; ".join("%s, %d" % (k, c[k]) for k in sorted(c)) or "none"))
            A()
            for x in ds_:
                if severity_of(x).startswith(P["high_severity_prefix"]) or not x.get("severity"):
                    quote_all(T("Finding (%s):") % severity_of(x), x.get("what") or x.get("finding"), rel)
            if not ds_ or kind == "lexical_check":
                quote_all(T("What that check said it did not check, or sent on:"), [d.get("for_fable_end_review"), d.get("what_i_did_not_check"), d.get("what_i_could_not_verify")], rel)
            elif not any(severity_of(x).startswith(P["high_severity_prefix"]) or not x.get("severity") for x in ds_):
                quote_all(T("Its lesser findings, quoted since it had no other:"), [x.get("what") or x.get("finding") for x in ds_], rel)
    A(T("Most of these checks were made in pairs. The pairs whose verdicts differed:"))
    A()
    for name, a, b in P["check_pairs"]:
        if verdict_text(inp.landed[a]) != verdict_text(inp.landed[b]):
            A(pair_line(T, cl, name, inp.landed[a], inp.landed[b]))
    A()
    A(T("### The audit"))
    A()
    au, ar = inp.audit, P["paths"]["audit"]
    A(T("The audit's overall verdict was “%s”, with %d of %d conditions met and %d of %d entries confirmed. What that audit was, and what its verdict means, it says itself:") % (
        cl.clean(au["verdict"].lower()), au["overall"]["met"], au["overall"]["conditions"], au["overall"]["rows_confirm"], au["overall"]["rows"]))
    A()
    for k in ("record_kind", "role", "tier", "verdict_note"):
        q(au[k], ar)
        A()
    A(T("It is therefore not a further reading of the text, and its agreement adds no evidence to the rulings it copies."))
    A()
    quote_all(T("What the audit left uncertain:"), au["unresolved_uncertainty"], ar)
    quote_all(T("The list that accompanies the final entries says of their standing:"), inp.rows_manifest["holds"], P["paths"]["rows_manifest"])

    # ---- 6
    A(T("## 6. What remains open"))
    A()
    A(T("%d questions are carried open. None is settled by anything in this record. Each awaits a final review that has not yet taken place; until it does, each stands exactly as written here.") % len(open_items))
    A()

    def routed_ctx(it):
        src = (it.get("source") or {}).get("path") or ""
        pre = P["book"]["code"] + "/"
        return src[len(pre):] if src.startswith(pre) else src

    for i, it in open_items:
        A(T("### Open question %d") % onum[i])
        A()
        q(it["what"], routed_ctx(it))
        A()
        if it["why"] is None:
            A(T("It was sent on without a stated reason."))
            A()
        else:
            quote_all(T("Why it matters:") if isinstance(it["why"], str) else T("What was measured on it:"), it["why"], routed_ctx(it))
        if it.get("earlier"):
            quote_all(T("An earlier form of the same question:"), it["earlier"]["what"], it["earlier"]["path"].split("/", 1)[-1])
        k = [e["kind"] for e in inp.outputs if e["rel"] == routed_ctx(it)]
        A(T("Raised in: %s.") % (P["kinds"][k[0]]["label"] if k else "the project's working files, outside the reports quoted here"))
        A()
        A(T("Status: open."))
        A()
    A(T("### Questions once carried open and since settled"))
    A()
    A(T("%d further questions were carried forward and then settled by a later ruling. They are shown so that the count can be followed; they are not open.") % len(settled))
    A()
    for i, it in settled:
        A(T("Settled question %d:") % snum[i])
        A()
        q(it["what"], routed_ctx(it))
        A()
        for k in ("later_ruling", "settled_by"):
            v = it.get(k)
            if v and v.get("reason"):
                quote_all(T("How it was settled, by the adjudicator's later ruling:"), v["reason"], v["path"].split("/", 1)[-1])
            elif v:
                n = [a["question_id"] for a in inp.landed[v["path"].split("/", 1)[-1]]["answers"]].index(v["question_id"]) + 1
                A(T("It was settled by the ruling on whole-book question %d, given in section 5.") % n)
                A()
    A(T("### Limits the readers stated themselves"))
    A()
    A(T("Each reader was required to say what it could not establish. Those statements follow, grouped by stage, each with the reader's own account of why it matters. Repeated statements are printed once."))
    A()
    seen = set()
    for kind, name in (("lens", T("**First readings.**")), ("ruling_part", T("**The adjudicator, stretch by stretch.**")), ("ruling_class", T("**The adjudicator, on recurring questions.**")),
                       ("amendment", T("**The adjudicator, in amendments.**")), ("ruling_book", T("**The adjudicator, on the whole book.**"))):
        A(name)
        A()
        for rel, d in inp.of_kind(kind):
            for u in (d.get("unresolved_uncertainty") or []) + (d.get("not_measured") or []):
                parts = [cl.clean(x, inp.numbering_of(rel)) for x in leaves(u)]
                if parts and tuple(parts) not in seen:
                    seen.add(tuple(parts))
                    for x in leaves(u):
                        q(x, rel)
                    A()

    # ---- 7
    A(T("## 7. Provenance"))
    A()
    A(T("Every file the project lists as landed for this book, and every report quoted here that stands outside that list, with the digest held for it. A file marked as opened had its digest recomputed and matched before any word of it was used."))
    A()
    A("| record | kind | in the list of landed files | sha256 | use |")
    A("|---|---|---|---|---|")
    for e in inp.outputs:
        A("| %s | %s | %s | %s | %s |" % (e["rel"], P["kinds"][e["kind"]]["label"], "yes" if e["in_manifest"] else "no", e["sha256"], e["status"]))
    A()
    A(T("Files that the list names but that cannot be found with the digest recorded for them:"))
    A()
    A("| record | sha256 | reason given |")
    A("|---|---|---|")
    for x in nm:
        A("| %s | %s | %s |" % (x["listed_path"], x["sha256"], x["reason"]))
    A()
    A(T("Pinned inputs, with the digest the parameter file holds and the generator verifies for each:"))
    A()
    A("| record | sha256 |")
    A("|---|---|")
    for rel in sorted(P["pinned"]):
        A("| %s | %s |" % (rel, P["pinned"][rel]))
    A()
    A(T("The readers, by the model each report names:"))
    A()
    A("| reading | model named in its reports |")
    A("|---|---|")
    for l in lanes:
        A("| %s | %s |" % (rname[l], ", ".join(by_lane[l])))
    A("| the adjudicator | %s |" % ", ".join(adj_models))
    A()
    A(T("Key from the passages of section 3 to the entry numbers the reports use:"))
    A()
    A("| passage | present entry | drafted entries it overlaps |")
    A("|---|---|---|")
    for r in rows:
        A("| %s | %s | %s |" % (refs.full(r["span"]), r["decision_id"], ", ".join(C["of_drafted"][r["decision_id"]])))
    A()
    A(T("Key from the findings of section 3 to the identifiers the reports use, with the disposition in each round:"))
    A()
    A("| finding | passage as drafted | grade | dispositions |")
    A("|---|---|---|---|")
    for fid in sorted(C["by_id"]):
        _l, f = C["by_id"][fid]
        A("| %s | %s | %s | %s |" % (fid, refs.fmt(C["drafted"][f["row_id"]]["span"]), f["kind"], "; ".join("%s (%s)" % (r["disposition"], rnd_name[n]) for n, r, _x in C["rulings"].get(fid, []))))
    A()
    A(T("Key from the questions of section 6 to the identifiers the project uses:"))
    A()
    A("| question | identifier | status | source |")
    A("|---|---|---|---|")
    for i, it in enumerate(inp.routed, 1):
        A("| %s | %s | %s | %s |" % ("open %d" % onum[i] if i in onum else "settled %d" % snum[i], it["id"], it["status"], (it.get("source") or {}).get("path")))
    A()

    # ---- 8
    A(T("## 8. Licence and attribution"))
    A()
    lic = P["licence"]
    for text, rel, must in lic["terms"]:
        if must not in inp.text(rel):
            raise SystemExit("licence term not found in the book's own file %s: %r" % (rel, must))
        A(T(text))
        A()
    A(T("Quotations of any of the witnesses above carry these terms with them. This record makes no claim on any of the texts beyond quotation for the purpose of showing what was argued from them."))
    A()
    lrx = re.compile(r"(?i)licen[cs]e|public domain|creative commons|\bCC BY\b|copyright")
    A(T("A search of the %d text files for the words licence, public domain, Creative Commons, CC BY and copyright found %d occurrences.") % (len(lic["silent_files"]), sum(len(lrx.findall(inp.text(x))) for x in lic["silent_files"])))
    A()
    for x in lic["limits"]:
        A(T(x))
        A()
    A(T("What the book's own files say about their sources:"))
    A()
    for rel, path in lic["quote_json"]:
        v = inp.json(rel)
        for k in path:
            v = v[k]
        q(v, rel)
        A()
    for rel, sub in lic["quote_lines"]:
        for l in inp.text(rel).split("\n"):
            if sub in l:
                q(l, rel)
                A()

    # ---- 9
    A(T("## 9. Private terms replaced"))
    A()
    A(T("The readers wrote for one another and used the project's private vocabulary. Before quotation, each of the following patterns was replaced as shown, in this order, and nothing else was altered except runs of white space. Entry numbers were turned into passages through the numbering in force when the report was written (the draft, the revision or the present division). %d entry numbers or findings in the quoted sentences could not be resolved and were rendered as “an entry outside the set”.") % sum(cl.unknown.values()))
    A()
    A("| pattern | replaced with |")
    A("|---|---|")
    for _rx, _rep, pat, shown in cl.table:
        A("| `%s` | %s |" % (pat.replace("|", "\\|"), shown.replace("|", "\\|")))
    A()

    # ---- 10
    A(T("## 10. The apparatus's own words"))
    A()
    A(T("Every sentence in this record that is not a quotation was assembled from one of the following strings. A mark such as %d or %s stands where a count or a value from the reports was inserted."))
    A()
    for s in D.templates:
        A("- " + s.replace("\n", " "))
    A()
    doc = ("\n".join(D.lines).rstrip("\n") + "\n").encode("utf-8")
    return doc, {"inp": inp, "cl": cl, "C": C, "refs": refs, "disputes": disputes, "quiet": quiet, "onum": onum, "snum": snum}


def load_params(path):
    b = Path(path).read_bytes()
    return json.loads(b.decode("utf-8")), sha(b)


def arguments(extra_help):
    ap = argparse.ArgumentParser(description=extra_help)
    ap.add_argument("--params", default=str(HERE / "book_params.v1.json"))
    ap.add_argument("--book-root", default=str(HERE.parent))
    ap.add_argument("--out-root", default=str(HERE.parent))
    ap.add_argument("--check", action="store_true")
    return ap.parse_args()


def main():
    a = arguments("scholar record generator")
    params, _h = load_params(a.params)
    doc, _ctx = build(params, a.book_root)
    name = params["book"]["doc_name"]
    target = Path(a.out_root) / "scholar_record" / name
    if a.check:
        ok = target.read_bytes() == doc
        print("%s sha256 %s bytes %d: %s" % (name, sha(doc), len(doc), "IDENTICAL" if ok else "DIFFERS"))
        return 0 if ok else 1
    target.write_bytes(doc)
    print("%s sha256 %s bytes %d lines %d" % (name, sha(doc), len(doc), doc.count(b"\n")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
