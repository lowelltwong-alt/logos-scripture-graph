#!/usr/bin/env python3
"""GENERATOR for a book's scholar record (close-gate item 20, OW-17). Book-agnostic.

Ported in FORM from the Daniel generator. Every book-specific name, path, digest, count, lens, file class and
licence sentence lives in the parameter file (--params); this script holds none. The document is a PURE FUNCTION
of the pinned inputs:

  * no clock, no randomness, sorted iteration;
  * every pinned input is opened by a named path under --book-root and its sha256 is checked against the
    constant the parameter file holds; every landed output is opened by the path the pinned manifest of landed
    outputs gives, and its sha256 is checked against the digest that manifest holds. No directory is scanned and
    nothing is tested for existence: a missing or changed file is a hard stop.
  * every sentence about the text is a landed or pinned file's own string, passed through clean() (a mechanical
    substitution table that the document prints in full); every other sentence is a template string registered
    by T() and printed in the document's last section.

Usage:
  python -B gen_scholar_record.py [--params FILE] [--book-root DIR] [--out-root DIR] [--check]
    --params     parameter file; default: book_params.v1.json beside this script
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
DEFAULT_PARAMS = HERE / "book_params.v1.json"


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


def dig(d, dotted):
    for k in dotted.split("."):
        if not isinstance(d, dict):
            return None
        d = d.get(k)
    return d


def load_params(path):
    b = Path(path).read_bytes()
    return json.loads(b.decode("utf-8")), sha(b)


class Inputs:
    """Everything read from disk, read once, digest-checked."""

    def __init__(self, P, root):
        self.P = P
        self.root = Path(root)
        self.raw = {}
        for rel in sorted(P["pinned"]):
            b = (self.root / rel).read_bytes()
            if sha(b) != P["pinned"][rel]:
                raise SystemExit("PINNED INPUT CHANGED: %s has sha256 %s, expected %s" % (rel, sha(b), P["pinned"][rel]))
            self.raw[rel] = b
        F = P["files"]
        for rel in [P["manifest_rel"], F["rows"], F["rows_manifest"], F["routed"], F["audit"], F["pmarks"], F["inventory"],
                    F["strategy"]] + list(F["witnesses"]) + [r for _n, r in P["ruling_rels"]]:
            if rel not in self.raw:
                raise SystemExit("an input the parameter file names is not pinned: %s" % rel)
        self.rows = [json.loads(l) for l in self.text(F["rows"]).splitlines() if l.strip()]
        self.rows_manifest = self.json(F["rows_manifest"])
        self.manifest = self.json(P["manifest_rel"])
        self.routed = [json.loads(l) for l in self.text(F["routed"]).splitlines() if l.strip()]
        self.audit = self.json(F["audit"])
        self.pmarks = self.json(F["pmarks"])
        self.inventory = self.json(F["inventory"])
        self.rulings = [(n, rel, self.json(rel)) for n, rel in P["ruling_rels"]]
        if P["numbering_anchor"] not in str(self.pmarks.get("numbering", "")):
            raise SystemExit("the section-mark layer no longer states the numbering this generator relies on")
        self.class_rules = [(re.compile(p), k) for p, k in P["class_rules"]]
        self.quoted_kinds = set(P["quoted_kinds"])
        self.outputs = []
        self.landed = {}
        prefix = P["manifest_prefix"]
        for o in sorted(self.manifest["outputs"], key=lambda x: x["path"]):
            path = o["path"].replace("\\", "/")
            name = path.rsplit("/", 1)[-1]
            e = {"path": path, "name": name, "sha256": o["sha256"], "rel": None, "kind": None, "status": None}
            if name.startswith("final_message"):
                e["kind"], e["status"] = "closing_message", "not opened: a closing message, outside this record's inputs"
            elif ":" in path:
                e["kind"], e["status"] = "outside_tree", "not opened: held outside the tree; named by its file name and listed digest only"
            else:
                if not path.startswith(prefix):
                    raise SystemExit("manifest path outside the book: %s" % path)
                rel = path[len(prefix):]
                b = (self.root / rel).read_bytes()
                if sha(b) != o["sha256"]:
                    raise SystemExit("LANDED OUTPUT CHANGED: %s has sha256 %s, manifest says %s" % (rel, sha(b), o["sha256"]))
                e["rel"] = rel
                e["kind"] = self.classify(rel)
                if e["kind"] in self.quoted_kinds:
                    self.landed[rel] = json.loads(b.decode("utf-8"))
                    e["status"] = "opened, digest verified, quoted"
                else:
                    e["status"] = "opened, digest verified, not quoted (%s)" % P["kind_note"][e["kind"]]
            self.outputs.append(e)
        for _n, rel, d in self.rulings:
            if rel in self.landed and self.landed[rel] != d:
                raise SystemExit("a ruling file differs between its pinned and landed reading: %s" % rel)
        self.unmatched = []
        for x in self.manifest.get("not_matching", []) or []:
            lp = str(x.get("listed_path", "")).replace("\\", "/")
            self.unmatched.append({"name": lp.rsplit("/", 1)[-1], "sha256": x.get("sha256"),
                                   "reason": " ".join(str(x.get("reason", "")).split()).replace("|", "/")})

    def classify(self, rel):
        for rx, kind in self.class_rules:
            if rx.fullmatch(rel):
                return kind
        raise SystemExit("UNCLASSIFIED LANDED OUTPUT: %s (the generator must not omit it silently)" % rel)

    def text(self, rel):
        return self.raw[rel].decode("utf-8")

    def json(self, rel):
        return json.loads(self.text(rel))

    def of_kind(self, kind):
        return [(e, self.landed[e["rel"]]) for e in self.outputs if e["kind"] == kind]


# ---------------------------------------------------------------- references

class Refs:
    def __init__(self, P):
        self.P = P
        self.rx = re.compile(P["span_regex"])
        self.book = P["display_book"]
        self.map = P.get("numbering_map") or []

    def parse(self, span):
        m = self.rx.fullmatch(span)
        if not m:
            raise SystemExit("unreadable span: %r" % span)
        return tuple(int(x) for x in m.groups())

    @staticmethod
    def fmt(c1, v1, c2, v2):
        if (c1, v1) == (c2, v2):
            return "%d:%d" % (c1, v1)
        if c1 == c2:
            return "%d:%d–%d" % (c1, v1, v2)
        return "%d:%d–%d:%d" % (c1, v1, c2, v2)

    def alt(self, c, v):
        for z in self.map:
            if z["chapter"] == c and z["from"] <= v <= z["to"]:
                return z["alt_chapter"], v + z["shift"]
        return c, v

    def short(self, span):
        return self.book + " " + self.fmt(*self.parse(span))

    def full(self, span):
        c1, v1, c2, v2 = self.parse(span)
        out = self.book + " " + self.fmt(c1, v1, c2, v2)
        m1, m2 = self.alt(c1, v1), self.alt(c2, v2)
        if m1 != (c1, v1) or m2 != (c2, v2):
            out += " (%s %s)" % (self.P.get("alt_numbering_name", "other numbering"), self.fmt(m1[0], m1[1], m2[0], m2[1]))
        return out


# ---------------------------------------------------------------- the substitution table

FIELD_NAMES = [
    ("boundary_evidence_refs", "the evidence list"),
    ("boundary_rationale", "the stated reason for the boundary"),
    ("strongest_rejected_alternative", "the strongest alternative considered"),
    ("observed_substrate_signals", "the observed signals"),
    ("strong_or_hebrew_tags_used", "the lexical tags"),
    ("literature_type_guess", "the literary type"),
    ("device_notes", "the formula notes"),
    ("unit_type", "the unit type"),
    ("writer_decision_id", "the entry number"),
    ("decision_id", "the entry number"),
    ("medium_low", "medium-low"),
]
TIER_WORDS = [("MEASURED", "counted"), ("EXTRACTED", "read from the source"), ("TRANSCRIBED", "copied"),
              ("REPORTED", "reported"), ("INFERRED", "interpretive"), ("ASSUMED", "assumed"),
              ("UNAVAILABLE", "unavailable"), ("NOT_TESTABLE", "not testable"), ("CONFIRM", "confirm"),
              ("RETURN", "return")]
PROCESS_NOUNS = [
    (r"\bcontrolling[- ]agent(?:'s)?\b", "adjudicator"),
    (r"\bboss[- ]audit(?:or)?\b", "audit"),
    (r"\bboss\b", "audit"),
    (r"\bend[- ]review\b", "final review"),
    (r"\bfix-?ups?\b", "revision"),
    (r"\borchestrator(?:'s)?\b", "editor"),
    (r"\bsub-?agents?\b", "reader"),
    (r"\bthe brief(?:'s)?\b", "the instructions"),
    (r"\bbriefs?\b", "instructions"),
    (r"\bpackets?\b", "report"),
    (r"\bvalidator suite\b|\bsuite runner\b", "automated checks"),
    (r"\bvalidators?\b", "automated check"),
    (r"\bledger\b", "log"),
    (r"\breceipts?\b", "start record"),
    (r"\bworklist\b", "list of work"),
    (r"\bFable\b", "the final reviewer"),
    (r"\bclaude-opus-[\d-]+\b|\bOpus\b|\bClaude\b", "the model"),
    (r"\bgrader[_ ]fallback\b", "a substitute model"),
    (r"\bsha256\b", "digest"),
    (r"\bregex\b", "search pattern"),
    (None, "checkpoint"),  # the gate pattern, taken from the parameter file
    (r"\bwriter(?:'s)?\b", "drafter"),
    (r"\bexecution e?(\d+)\b", r"pass \1"),
    (r"\bexecution\b", "pass"),
    (r"\battempts?\b", "pass"),
    (r"\bagent_id\b|\bagent ids?\b", "run identity"),
    (r"\bagents?\b", "reader"),
    (r"\bpeers\b", "reconciling readings"),
    (r"\bpeer\b", "reconciling reading"),
    (r"\bprimaries\b", "first readings"),
]


def _plural(word_s, word_p):
    def f(m):
        t = m.group(0)
        out = word_p if t.lower().endswith("s") else word_s
        return out.capitalize() if t[0].isupper() else out
    return f


class Cleaner:
    """clean() = scripture references for entry numbers, then the printed table of private terms."""

    def __init__(self, P, inp, refs):
        self.P = P
        self.refs = refs
        self.by_id = {}
        for r in inp.rows:
            self.by_id[r["decision_id"]] = r
            self.by_id[r["writer_decision_id"]] = r
        self.unknown_ids = Counter()
        self.id_rx = re.compile(r"\b" + P["id_regex"] + r"\b")
        self.list_rx = re.compile(r"\b" + P["id_list_regex"] + r"\b")
        self.keep = set(P["code_keep"])
        self.families = sorted(P["code_families"], key=lambda x: -len(x[0]))
        self.devices = []
        forms = inp.inventory.get("formulae", {})
        for k in sorted(forms, key=lambda s: (-len(s), s)):
            g = forms[k]
            gloss = g.get("gloss") if isinstance(g, dict) else None
            self.devices.append((k, "the formula “%s”" % " ".join(str(gloss).split()) if gloss else k.replace("_", " ")))
        self.table = self._build()

    def row_of(self, rid):
        return self.by_id.get(rid)

    def ids_in(self, v):
        """decision ids named in v, in order of first mention, expanding comma lists such as W8-001,002"""
        s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
        out = []
        for m in self.list_rx.finditer(s):
            for num in m.group(2).split(","):
                r = self.by_id.get(m.group(1) + "-" + num)
                if r is not None and r["decision_id"] not in out:
                    out.append(r["decision_id"])
        return out

    def _rid(self, m):
        r = self.by_id.get(m.group(0))
        if r is None:
            self.unknown_ids[m.group(0)] += 1
            return "an entry outside the final set"
        return self.refs.short(r["span"])

    def _code(self, m):
        t = m.group(0)
        if self.id_rx.fullmatch(t):
            return t
        parts = t.split("-")
        if all(p in self.keep or p.isdigit() for p in parts):
            return t
        ids = [x for x in self.id_rx.findall(t) if x in self.by_id]
        if ids:
            return "the adjudication on " + self.refs.short(self.by_id[ids[0]]["span"])
        numbered = dict(self.P.get("code_numbered", []))
        if len(parts) == 2 and parts[0] in numbered and parts[1].isdigit():
            return numbered[parts[0]] % parts[1]
        for fam, word in self.families:
            if parts[0] == fam:
                return word
        return "a numbered adjudication item"

    def _build(self):
        P = self.P
        t = []
        t.append((r"`", "", "(removed)"))
        t.append((r"\b[a-z0-9_]+_a\d+(?:#e\d+)?\b", "an earlier pass", "an earlier pass"))
        t.append((r"#e\d+\b", "", "(removed)"))
        t.append((r"\b[0-9a-f]{64}\b|\b[0-9a-f]{6,}\.\.\.[0-9a-f]{4,}\b", "(digest omitted)", "(digest omitted)"))
        t.append((r"(?:[A-Za-z]:)?(?:[\w.-]+[\\/])+(?=[\w.-]+\.(?:jsonl|json|py|md|txt)\b)", "", "(directory prefix removed)"))
        for pat, rep in P["file_names"]:
            t.append((r"\b" + pat, rep, rep))
        t.append((r"\b[\w.-]+\.(?:jsonl|json|py|md|txt)\b", "a working file", "a working file"))
        t.append((r"(?<![\w.])\.(?:jsonl|json|py|md)\b", "file-suffix", "file-suffix"))
        t.append((r"\b(" + P["id_regex"] + r")\.(?=[a-z_]+)", r"\1 ", "(the joining dot removed)"))
        t.append((r"\bM8[_ ]fable\b", "the project", "the project"))
        for pat, rep, desc in P.get("extra_subs", []):
            t.append((pat, rep, desc))
        for k, rep in self.devices:
            t.append((r"\b" + re.escape(k) + r"\b", rep, rep))
        for k, rep in FIELD_NAMES:
            t.append((r"\b" + re.escape(k) + r"\[(\d+)\]", rep + r", item \1 (counted from 0)", rep + ", item N (counted from 0)"))
            t.append((r"\b" + re.escape(k) + r"\b", rep, rep))
        for k, rep in TIER_WORDS:
            t.append((r"\b" + k + r"\b", rep, rep))
        t.append((r"\b[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]*)+", lambda m: m.group(0).replace("_", " "),
                  "the same words with spaces for underscores"))
        osis = re.escape(P["book"])
        t.append((r"\b[a-z]+:" + osis + r"\.(\d+)\.(\d+)", r"\1:\2", "chapter:verse (a witness's prefix removed)"))
        t.append((r"\b" + osis + r"\.(\d+)\.(\d+)", r"\1:\2", "chapter:verse"))
        t.append((r"\bW(\d{1,2})#(\d+)\b", r"revision note \1.\2", "revision note N.M"))
        t.append((r"(?<![\w-])(?:[A-Z][A-Z0-9]*-)+[A-Z0-9]+[a-z]?(?![\w])", self._code,
                  "the adjudication on <passage>, or the word the code's family stands for (" +
                  "; ".join("%s: %s" % (f, w) for f, w in P["code_families"]) + "), or a numbered adjudication item"))
        t.append((self.list_rx.pattern, lambda m: "; ".join(
            self.refs.short(self.by_id[m.group(1) + "-" + n]["span"]) if (m.group(1) + "-" + n) in self.by_id
            else "an entry outside the final set" for n in m.group(2).split(",")) if "," in m.group(2) else m.group(0),
            "a list of entry numbers, each replaced by its passage's scripture reference"))
        t.append((r"\b" + P["id_regex"] + r"\b", self._rid, "the passage's scripture reference"))
        t.append((r"\bW([1-%d])\b" % P["writer_part_max"], r"drafting part \1", "drafting part N"))
        t.append((r"\bW(\d{1,2})\b", r"revision set \1", "revision set N"))
        t.append((r"(?i)\bfix-?up[ -]?(\d+)\b", r"revision round \1", "revision round N"))
        t.append((r"(?i)\b(?:rr\d+|p13r7|p13)\b", "a later re-reading", "a later re-reading"))
        t.append((r"(?i)\btier(?:ed|ing)\b", "graded for evidence", "graded for evidence"))
        t.append((r"(?i)\btiers\b", "evidence grades", "evidence grades"))
        t.append((r"(?i)\btier\b", "evidence grade", "evidence grade"))
        t.append((r"(?i)\blaunch(?:es|ed)?\b", "start", "start"))
        t.append((r"(?i)\bsuite\b", "set of automated checks", "set of automated checks"))
        t.append((r"(?i)\bexecutions\b", "passes", "passes"))
        for pat, rep in PROCESS_NOUNS:
            if pat is None:
                t.append((P["gate_pattern"], rep, rep))
            else:
                t.append((r"(?i)" + pat, rep, rep.replace("\\1", "N")))
        t.append((r"(?i)\blanes\b", _plural("reading", "readings"), "readings"))
        t.append((r"(?i)\blane\b", _plural("reading", "readings"), "reading"))
        t.append((r"(?i)\brows\b", _plural("entry", "entries"), "entries"))
        t.append((r"(?i)\brow\b", _plural("entry", "entries"), "entry"))
        for k, rep in P["lane_names"]:
            t.append((r"\b" + k + r"\b", rep, rep))
        sc = P["stage_codes"]
        t.append((sc[0], sc[1], sc[2]))
        for pat, rep, desc in P["letter_codes"]:
            t.append((pat, rep, desc))
        t.append((r"\b[cg](\d{2})\b", r"group \1", "group N"))
        t.append((r"\be(\d{1,2})\b", r"pass \1", "pass N"))
        t.append((r"\b[A-Z]\d{1,2}(?:-[a-z])?\b", "a numbered rule", "a numbered rule"))
        t.append((r"\b(?:the|a|an) (the|an?) ", r"\1 ", "(a doubled article left by a substitution reduced to the second)"))
        return [(re.compile(p), r, d, p) for p, r, d in t]

    def clean(self, s):
        s = " ".join(str(s).split())
        for rx, rep, _d, _p in self.table:
            s = rx.sub(rep, s)
        return " ".join(s.split())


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


def sev_rank(P, s):
    return P["sev_rank"].get(s, 0) if isinstance(s, str) else 0


def collect(P, inp, cl):
    """All per-passage material, keyed by the entry's own number. Shared with the checker."""
    codes = [x["code"] for x in P["lenses"]]
    lens_rx = re.compile(P["lens_file_regex"])
    stage_rx = re.compile(P["checker_review_stage_regex"])
    C = {"first": defaultdict(dict), "audit": {}, "checker": defaultdict(list), "rulings": defaultdict(list),
         "class_rulings": [], "changes": Counter(), "open": defaultdict(list), "lens_files": [], "checker_files": []}
    for e, d in inp.of_kind("lens_reading"):
        m = lens_rx.fullmatch(e["rel"])
        code, cluster = m.group(1), int(m.group(2))
        if code not in codes:
            raise SystemExit("a lens the parameter file does not name: %s" % code)
        C["lens_files"].append((code, cluster, e, d))
        for it in d.get("items", []):
            r = cl.row_of(it.get("row_id"))
            if r is None:
                raise SystemExit("a blind reading names an entry outside the final set: %r" % it.get("row_id"))
            if code in C["first"][r["decision_id"]]:
                raise SystemExit("two findings by one lens on one entry: %s %s" % (code, r["decision_id"]))
            C["first"][r["decision_id"]][code] = it
    for it in inp.audit.get("rows", []):
        r = cl.row_of(it.get("row"))
        if r is None:
            raise SystemExit("the audit names an entry outside the final set: %r" % it.get("row"))
        C["audit"][r["decision_id"]] = it
    for e, d in inp.of_kind("checker_review"):
        stage = int(stage_rx.search(e["rel"]).group(1))
        C["checker_files"].append((stage, e, d))
        for f in d.get("new_findings", []) or []:
            for rid in cl.ids_in(f.get("row_or_artifact", "")):
                C["checker"][rid].append((stage, f))
    C["checker_files"].sort(key=lambda x: x[0])
    for n, _rel, d in inp.rulings:
        for ru in d.get("rulings", []):
            ids = cl.ids_in([ru.get("id", ""), ru.get("orders", [])])
            if 1 <= len(ids) <= 3:
                for rid in ids:
                    C["rulings"][rid].append((n, ru))
            else:
                C["class_rulings"].append((n, ru, len(ids)))
    for i, it in enumerate(inp.routed, 1):
        ids = cl.ids_in([it.get("id", ""), it.get("decision", ""), it.get("order", "")])
        if 1 <= len(ids) <= 3:
            for rid in ids:
                C["open"][rid].append(i)
    for e, d in inp.of_kind("change_log"):
        for ch in d.get("changes", []):
            for rid in cl.ids_in(ch.get("row", "")):
                C["changes"][rid] += 1
    return C


def severities_for(P, rid, C):
    out = [it.get("severity") for _c, it in sorted(C["first"].get(rid, {}).items())]
    for f in (C["audit"].get(rid) or {}).get("findings", []) or []:
        out.append(f.get("severity"))
    for _s, f in C["checker"].get(rid, []):
        out.append(f.get("severity"))
    return max([sev_rank(P, s) for s in out] or [0])


def lens_disagree(P, rid, C):
    f = C["first"].get(rid, {})
    vs = [(f.get(x["code"]) or {}).get("verdict", "no finding") for x in P["lenses"]]
    if len(set(vs)) > 1:
        return ["verdict"]
    ch = [f[x["code"]] for x in P["lenses"] if (f.get(x["code"]) or {}).get("verdict") == "challenge"]
    if len(ch) >= 2 and len({str(it.get("decision")) for it in ch}) > 1:
        return ["remedy"]
    return []


def is_dispute(P, rid, C):
    f = C["first"].get(rid, {})
    if any((f.get(x["code"]) or {}).get("verdict") != "support" for x in P["lenses"]):
        return True
    if lens_disagree(P, rid, C) or C["checker"].get(rid) or C["open"].get(rid):
        return True
    return bool((C["audit"].get(rid) or {}).get("findings"))


def build(P, root):
    inp = Inputs(P, root)
    refs = Refs(P)
    cl = Cleaner(P, inp, refs)
    C = collect(P, inp, cl)
    D = Doc()
    T, A = D.T, D.add
    BK = P["display_book"]
    SEVN = {int(k): v for k, v in P["sev_name"].items()}

    def q(s):
        c = cl.clean(s)
        if c:
            A("> " + c)
            A()

    def quote_all(label, v):
        ls = [x for x in leaves(v) if cl.clean(x)]
        if ls:
            A(label)
            A()
            for x in ls:
                q(x)

    rows = inp.rows
    order = {r["decision_id"]: i for i, r in enumerate(rows)}
    disputes = sorted([r for r in rows if is_dispute(P, r["decision_id"], C)],
                      key=lambda r: (-severities_for(P, r["decision_id"], C), order[r["decision_id"]]))
    quiet = [r for r in rows if not is_dispute(P, r["decision_id"], C)]
    kinds = Counter(e["kind"] for e in inp.outputs)
    lens_names = "; ".join("%s, through the lens of %s" % (x["name"], x["lens"]) for x in P["lenses"])

    A(T("# The division of %s into reading units: a record of what was disputed") % BK)
    A()
    A(T("This record is generated mechanically from the reports of the readers who examined a proposed division of %s into %d reading units. It is written for a reader of %s, not for a reader of the project that produced it: passages are named by chapter and verse, in the English numbering.") % (BK, len(rows), BK))
    A()
    A(T("Every quotation set off with a rule at the left is a reader's own sentence, altered only by the mechanical substitutions listed in full near the end. Every other sentence is the generator's own frame, and every such sentence is printed in the last section so that the frame can be inspected apart from the evidence."))
    A()
    A(T("This record makes no judgement of its own. It changes no unit, weighs no boundary and settles no dispute; it reports what the readers wrote. Its limits are stated in section 2 and are not small."))
    A()

    # ---- 1
    A(T("## 1. What made this book difficult"))
    A()
    A(T("The witnesses, as the formula inventory counts them:"))
    A()
    for label, path in P["difficulty_facts"]:
        A(T("- %s: %s") % (T(label), dig(inp.inventory, path)))
    A()
    A(T("The section-mark layer and the formula inventory describe the witnesses and their numbering in these words:"))
    A()
    for src, key in P["difficulty_quotes"]:
        v = dig({"pmarks": inp.pmarks, "inventory": inp.inventory}[src], key)
        if isinstance(v, str):
            q(v)
    A(T("The editions' paragraphing was evidence the division had to weigh. The section-mark layer records:"))
    A()
    for label, src, key in P["paragraph_counts"]:
        v = dig({"pmarks": inp.pmarks, "inventory": inp.inventory}[src], key)
        A(T("- %s: %d") % (T(label), len(v) if isinstance(v, (list, dict)) else 0))
    A()
    forms = inp.inventory.get("formulae", {})
    k1, k2 = P["formula_count_keys"]
    A(T("The book's recurring formulae, as the formula inventory counts them in the primary and the secondary Greek text (%d formulae):") % len(forms))
    A()
    for k in sorted(forms):
        g = forms[k]
        if isinstance(g, dict):
            A(T("- “%s”: %s and %s occurrences") % (cl.clean(g.get("gloss") or k), g.get(k1), g.get(k2)))
    A()
    conf = Counter(r.get("confidence") for r in rows)
    A(T("The division as it stands grades its own confidence as: %s. Its unit types are: %s.") % (
        "; ".join("%s, %d" % (cl.clean(k), conf[k]) for k in sorted(conf)),
        "; ".join("%s, %d" % (cl.clean(k), n) for k, n in sorted(Counter(r.get("unit_type") for r in rows).items()))))
    A()

    # ---- 2
    A(T("## 2. How the division was examined, and what that does and does not establish"))
    A()
    nlens = sum(len(d.get("items", [])) for _c, _k, _e, d in C["lens_files"])
    A(T("The draft of the division was examined by checker reviews (%d reports, %d findings of their own) and revised in rounds (%d revision logs opened here, with %d recorded changes; %d confirming check of a revision). The revised division was then read blind by %d readings, each through one lens: %s (%d reports, %d findings). An audit followed (%d report, with %d verdicts on entries). An adjudicator ruled between the stages and routed questions onward (%d sets of rulings, %d rulings in all).") % (
        len(C["checker_files"]), sum(len(d.get("new_findings", []) or []) for _s, _e, d in C["checker_files"]),
        kinds["change_log"], sum(len(d.get("changes", [])) for _e, d in inp.of_kind("change_log")), kinds["confirming_check"],
        len(P["lenses"]), lens_names, kinds["lens_reading"], nlens, 1, len(inp.audit.get("rows", [])),
        len(inp.rulings), sum(len(d.get("rulings", [])) for _n, _r, d in inp.rulings)))
    A()
    A(T("What this does not establish. Every reading at every stage was produced by one family of language model. Where two or three readings agree, that is one voice heard more than once, not independent witnesses, and agreement in this record must never be taken as confirmation. No human scholar has examined any unit. The readers worked from the witnesses named in section 8 and from nothing else that this record can show. The readers said as much themselves; their own statements of limit are collected in section 6."))
    A()
    A(T("Of the %d files the project lists as landed, %d were opened and quoted, %d were opened and checked but not quoted, and %d were not opened (%d closing messages and %d files held outside the tree). The same list names %d further files that it could not match to a durable file; they were not opened. Section 7 lists every one.") % (
        len(inp.outputs), sum(1 for e in inp.outputs if e["kind"] in inp.quoted_kinds),
        sum(1 for e in inp.outputs if e["rel"] and e["kind"] not in inp.quoted_kinds),
        kinds["closing_message"] + kinds["outside_tree"], kinds["closing_message"], kinds["outside_tree"], len(inp.unmatched)))
    A()
    A(T("The entries as they finally stand were revised after the blind readings and the audit by rounds whose logs are not among the files opened here. The list that accompanies the final entries says how they were joined, in these words:"))
    A()
    for k in P["rows_manifest_quotes"]:
        for x in leaves(dig(inp.rows_manifest, k)):
            q(x)

    # ---- 3
    A(T("## 3. The disputes"))
    A()
    A(T("A passage appears here if any blind reading challenged its entry, if the blind readings differed, if a checker review named it in a finding, if the audit recorded a finding on it, or if an open question names it. %d of the %d units appear. They are ordered by the highest severity any reader assigned, then by their place in the book. Severity is the readers' own grade; most challenges concern how an entry words or supports its boundary, not where the boundary falls.") % (len(disputes), len(rows)))
    A()
    A(T("The readers used two scales of severity. This record ranks them together, an alignment made by this generator and not by the readers: %s.") % "; ".join(
        "%s ranked as %s" % (", ".join(sorted(k for k in P["sev_rank"] if P["sev_rank"][k] == r)), SEVN[r]) for r in sorted(set(P["sev_rank"].values()), reverse=True)))
    A()
    sevc = Counter(SEVN[severities_for(P, r["decision_id"], C)] for r in disputes)
    A(T("By highest severity: %s.") % "; ".join("%s, %d" % (SEVN[k], sevc[SEVN[k]]) for k in sorted(SEVN, reverse=True) if sevc[SEVN[k]]))
    A()
    for r in disputes:
        rid = r["decision_id"]
        A(T("### %s — highest severity: %s") % (refs.full(r["span"]), SEVN[severities_for(P, rid, C)]))
        A()
        A(T("The unit as it stands: type %s; confidence %s.") % (cl.clean(r.get("unit_type")), cl.clean(r.get("confidence"))))
        A()
        quote_all(T("The stated reason for the boundary, as the entry now reads:"), r.get("boundary_rationale"))
        quote_all(T("The strongest alternative the entry considered and declined:"), r.get("strongest_rejected_alternative"))
        A(T("**Evidence on each side.**"))
        A()
        f = C["first"].get(rid, {})
        for lz in P["lenses"]:
            it = f.get(lz["code"])
            if it is None:
                A(T("%s left no finding on this passage.") % lz["name"])
                A()
                continue
            A(T("%s (%s): verdict %s; severity %s; its proposed course:") % (lz["name"], lz["lens"], it.get("verdict"), it.get("severity") or "none given"))
            A()
            if cl.clean(it.get("decision") or ""):
                q(it.get("decision"))
            else:
                A(T("(no course stated)"))
                A()
            quote_all(T("Its claim:"), it.get("claim"))
            quote_all(T("The two sides as it set them out:"), it.get("both_sides"))
            quote_all(T("The evidence it cited:"), it.get("evidence"))
            quote_all(T("The correction it suggested:"), it.get("suggested_fix"))
        dk = lens_disagree(P, rid, C)
        if dk:
            A(T("**The blind readings disagreed here** (%s).") % ", ".join(
                {"verdict": "their verdicts differ", "remedy": "more than one challenged and they proposed different courses"}[k] for k in dk))
        else:
            A(T("The blind readings did not disagree here."))
        A()
        A(T("**Resolution.**"))
        A()
        for n, ru in C["rulings"].get(rid, []):
            A(T("The adjudicator, in round %s, ruled (%s):") % (n, cl.clean(ru.get("ruling", ""))))
            A()
            for x in leaves([ru.get("decision"), ru.get("reason")]):
                q(x)
        for stage, fd in C["checker"].get(rid, []):
            A(T("Checker review %d recorded a finding (severity %s) on %s:") % (stage, fd.get("severity") or "none given", cl.clean(fd.get("row_or_artifact", ""))))
            A()
            for x in leaves([fd.get("claim"), fd.get("evidence"), fd.get("suggested_fix")]):
                q(x)
        a = C["audit"].get(rid)
        if a:
            A(T("The audit's verdict on the entry: %s.") % cl.clean(a.get("verdict", "")))
            A()
            quote_all(T("Its reason:"), a.get("why"))
            for fd in a.get("findings", []) or []:
                A(T("The audit recorded a finding (severity %s) on %s:") % (fd.get("severity"), cl.clean(fd.get("field", ""))))
                A()
                for x in leaves([fd.get("claim"), fd.get("evidence")]):
                    q(x)
        else:
            A(T("The audit gave no verdict on this entry."))
            A()
        for i in C["open"].get(rid, []):
            A(T("This passage is named in open question %d (section 6), which remains open.") % i)
            A()
        A(T("Recorded changes to this entry across the revision logs opened here: %d.") % C["changes"].get(rid, 0))
        A()
    A(T("### Passages on which no reader raised anything"))
    A()
    A(T("%d units were supported by every blind reading and drew no other finding: %s.") % (
        len(quiet), "; ".join(refs.full(r["span"]) for r in quiet) or "none"))
    A()

    # ---- 4
    A(T("## 4. What changed"))
    A()
    A(T("The revision logs record the following. Each item is one log; the counts are of its own change records, by the part of the entry changed. Each change is followed by the evidence its reviser gave."))
    A()
    clrx = re.compile(P["change_log_regex"])
    logs = []
    for e, d in inp.of_kind("change_log"):
        m = clrx.fullmatch(e["rel"])
        logs.append((int(m.group(2)), int(m.group(1)), e, d))
    for rnd, part, e, d in sorted(logs, key=lambda x: (x[0], x[1], x[2]["rel"])):
        ch = d.get("changes", []) or []
        byf = Counter(cl.clean(re.sub(r"\[\d+\]", "", str(c.get("field")))) for c in ch)
        notmade = [b for b in (d.get("blocked", []) or []) + (d.get("not_applied", []) or [])]
        A(T("- Revision round %d, drafting part %d: %d changes on %d passages (%s); %d ordered changes not made; %d claims found contradicted by the text.") % (
            rnd, part, len(ch), len({x for c in ch for x in cl.ids_in(c.get("row", ""))}),
            "; ".join("%s, %d" % (k, byf[k]) for k in sorted(byf)) or "none", len(notmade), len(d.get("contradicted", []) or [])))
        A()
        for c in ch:
            A(T("  On %s (%s), carrying out %s:") % (cl.clean(c.get("row", "")), cl.clean(c.get("field", "")), cl.clean(c.get("order", "")) or "an unnamed order"))
            A()
            for x in leaves(c.get("evidence")):
                q(x)
        for b in notmade:
            if isinstance(b, dict):
                A(T("  Not made, on %s (%s), for this reason:") % (cl.clean(b.get("row", "")), cl.clean(b.get("field", ""))))
                A()
                for x in leaves(b.get("why") or b.get("reason")):
                    q(x)
            else:
                A(T("  Not made:"))
                A()
                q(b)
        for b in d.get("contradicted", []) or []:
            if isinstance(b, dict):
                A(T("  Contradicted by the text, on %s (%s):") % (cl.clean(b.get("row", "")), cl.clean(b.get("field", ""))))
                A()
                for x in leaves([b.get("claim"), b.get("bytes")]):
                    q(x)
    for e, d in inp.of_kind("confirming_check"):
        A(T("A confirming check re-measured one revision against the witnesses. Its verdict was: %s. Its findings (%d):") % (cl.clean(d.get("verdict", "")), len(d.get("findings", []) or [])))
        A()
        for fd in d.get("findings", []) or []:
            A(T("- A finding (severity %s):") % (fd.get("severity") or "none given"))
            A()
            for x in leaves([fd.get("claim"), fd.get("evidence")]):
                q(x)
    A(T("%d further files named by the project's list were held outside the tree or could not be matched to a durable file, and were not opened; whatever they record is not reported here.") % (kinds["outside_tree"] + len(inp.unmatched)))
    A()

    # ---- 5
    A(T("## 5. The checker reviews, the adjudication and the audit"))
    A()
    for stage, e, d in C["checker_files"]:
        nf = d.get("new_findings", []) or []
        cs = d.get("conditions", []) or []
        cr = d.get("changes_required", []) or []
        A(T("- Checker review %d: its overall finding was %s; it tested %d conditions (%s), required %d changes and recorded %d findings of its own (%s).") % (
            stage, cl.clean(d.get("readiness") or d.get("verdict") or "none stated"), len(cs),
            "; ".join("%s, %d" % (cl.clean(k), n) for k, n in sorted(Counter(str(c.get("status") or c.get("verdict")) for c in cs if isinstance(c, dict)).items())) or "none",
            len(cr), len(nf), "; ".join("%s, %d" % (k, n) for k, n in sorted(Counter(str(x.get("severity")) for x in nf).items())) or "none"))
        A()
        for c in cs:
            if isinstance(c, dict) and str(c.get("status") or c.get("verdict")).lower() not in ("met", "pass"):
                A(T("  A condition it found %s:") % cl.clean(str(c.get("status") or c.get("verdict"))))
                A()
                for x in leaves([c.get("text"), c.get("evidence")]):
                    q(x)
        for c in cr:
            A(T("  A change it required (to go to %s):") % cl.clean(c.get("route", "")))
            A()
            for x in leaves(c.get("what")):
                q(x)
        for fd in nf:
            A(T("  A finding of its own (severity %s) on %s:") % (fd.get("severity") or "none given", cl.clean(fd.get("row_or_artifact", ""))))
            A()
            for x in leaves([fd.get("claim"), fd.get("evidence"), fd.get("suggested_fix")]):
                q(x)
    A(T("Adjudications that concern a class of entries or more than three passages, and so are not placed under a single passage in section 3 (%d):") % len(C["class_rulings"]))
    A()
    for n, ru, k in C["class_rulings"]:
        A(T("- Round %s, bearing on %d named passages (%s):") % (n, k, cl.clean(ru.get("ruling", ""))))
        A()
        for x in leaves(ru.get("decision")):
            q(x)
    d = inp.audit
    cv = Counter(c.get("verdict") for c in d.get("conditions", []))
    ov = d.get("overall", {})
    A(T("The audit tested %d conditions (%s) and gave a verdict on each of %d entries (%s). **Its overall verdict was: %s.** That verdict is reported here as it was given and is not softened. The list that accompanies the final entries, quoted in section 2, records that a later audit superseded this one on its conditions; that later audit is held outside the tree and was not opened here.") % (
        len(d.get("conditions", [])), "; ".join("%s, %d" % (cl.clean(k), cv[k]) for k in sorted(cv)),
        len(d.get("rows", [])), "; ".join("%s, %d" % (cl.clean(k), n) for k, n in sorted(Counter(x.get("verdict") for x in d.get("rows", [])).items())),
        cl.clean(ov.get("verdict", ""))))
    A()
    for c in d.get("conditions", []):
        if c.get("verdict") != "MET":
            A(T("A condition the audit could not settle (%s):") % cl.clean(c.get("verdict", "")))
            A()
            for x in leaves([c.get("how"), c.get("evidence")]):
                q(x)
    A(T("Matters the audit raised for decision (%d):") % len(d.get("escalations", []) or []))
    A()
    for x in d.get("escalations", []) or []:
        for y in leaves(x.get("item")):
            q(y)
    A(T("Places where the audit found something reported that should have been counted (%d):") % len(d.get("reported_where_measured", []) or []))
    A()
    for x in d.get("reported_where_measured", []) or []:
        for y in leaves(x.get("item")):
            q(y)

    # ---- 6
    A(T("## 6. What remains open"))
    A()
    A(T("%d questions are carried open. None is settled by anything in this record. Each awaits a final review that has not yet taken place; until it does, each stands exactly as written here.") % len(inp.routed))
    A()
    for i, it in enumerate(inp.routed, 1):
        A(T("### Open question %d") % i)
        A()
        A(T("How it was left (%s):") % cl.clean(it.get("ruling", "")))
        A()
        for x in leaves(it.get("decision")):
            q(x)
        quote_all(T("What was asked of the final review:"), it.get("order"))
        A(T("Status: open."))
        A()
    A(T("### Limits the readers stated themselves"))
    A()
    A(T("Each reader was required to say what it could not establish. Those statements follow, grouped by stage, each with the reader's own account of why it matters. Repeated statements are printed once."))
    A()
    seen = set()
    groups = [(T("**The checker reviews and the confirming check.**"), [d for _s, _e, d in C["checker_files"]] + [d for _e, d in inp.of_kind("confirming_check")]),
              (T("**The blind readings.**"), [d for _c, _k, _e, d in sorted(C["lens_files"], key=lambda x: (x[1], x[0]))]),
              (T("**The audit.**"), [{"unresolved_uncertainty": [u.get("item") for u in inp.audit.get("unresolved_uncertainty", []) or []]}]),
              (T("**The adjudicator.**"), [d for _n, _r, d in inp.rulings])]
    for name, ds in groups:
        A(name)
        A()
        for dd in ds:
            for u in dd.get("unresolved_uncertainty", []) or []:
                parts = [x for x in leaves(u) if cl.clean(x)]
                key = tuple(cl.clean(x) for x in parts)
                if not parts or key in seen:
                    continue
                seen.add(key)
                for x in parts:
                    A("> " + cl.clean(x))
                A()

    # ---- 7
    A(T("## 7. Provenance"))
    A()
    A(T("Every file the project lists as landed for %s, with the digest that list gives for it. A file marked as opened had its digest recomputed and matched before any word of it was used.") % BK)
    A()
    A("| record | kind | sha256 | use |")
    A("|---|---|---|---|")
    for e in inp.outputs:
        A("| %s | %s | %s | %s |" % (e["rel"] or e["name"], P["kind_label"][e["kind"]], e["sha256"], e["status"]))
    A()
    A(T("Files the same list names but could not match to a durable file, by file name and listed digest only; none was opened:"))
    A()
    A("| file name | sha256 | the list's reason |")
    A("|---|---|---|")
    for u in inp.unmatched:
        A("| %s | %s | %s |" % (u["name"], u["sha256"], u["reason"]))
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
        A("| %s | %s, %s |" % (refs.full(r["span"]), r["decision_id"], r["writer_decision_id"]))
    A()
    A(T("Key from the open questions of section 6 to the identifiers the project uses:"))
    A()
    A("| open question | identifier | raised at |")
    A("|---|---|---|")
    for i, it in enumerate(inp.routed, 1):
        A("| %d | %s | %s |" % (i, it.get("id"), " ".join(str(it.get("from")).split()).replace("|", "/")))
    A()

    # ---- 8
    L = P["licence"]
    A(T("## 8. Licence and attribution"))
    A()
    A(T(L["frame"]))
    A()
    lic = re.compile(L["search_regex"])
    hits = sum(len(lic.findall(inp.text(rel))) for rel in P["files"]["witnesses"])
    A(T(L["limit"]) % hits)
    A()
    srx = re.compile(L["strategy_line_regex"])
    for line in inp.text(P["files"]["strategy"]).splitlines():
        if srx.search(line) and line.strip():
            A("> " + " ".join(line.split()))
            A()
    for src, key in L["source_leaves"]:
        v = dig({"pmarks": inp.pmarks, "inventory": inp.inventory}[src], key)
        for x in leaves(v):
            if lic.search(x) or "attribution" in x.lower() or src == "inventory":
                A("> " + " ".join(x.split()))
                A()

    # ---- 9
    A(T("## 9. Private terms replaced"))
    A()
    A(T("The readers wrote for one another and used the project's private vocabulary. Before quotation, each of the following patterns was replaced as shown, in this order, and nothing else was altered. The patterns are printed as the generator holds them. %d entry numbers in the quoted sentences matched no entry in the final set and were rendered as “an entry outside the final set”.") % sum(cl.unknown_ids.values()))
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
    ctx = {"inp": inp, "cl": cl, "C": C, "refs": refs, "disputes": disputes, "quiet": quiet}
    return ("\n".join(D.lines).rstrip("\n") + "\n").encode("utf-8"), ctx


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--params", default=str(DEFAULT_PARAMS))
    ap.add_argument("--book-root", default=str(HERE.parent))
    ap.add_argument("--out-root", default=None)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    P, _psha = load_params(a.params)
    out_root = Path(a.out_root) if a.out_root else Path(a.book_root)
    doc, _ctx = build(P, a.book_root)
    target = out_root / "scholar_record" / P["doc_name"]
    if a.check:
        ok = target.read_bytes() == doc
        print("%s sha256 %s bytes %d: %s" % (P["doc_name"], sha(doc), len(doc), "IDENTICAL" if ok else "DIFFERS"))
        return 0 if ok else 1
    target.write_bytes(doc)
    print("%s sha256 %s bytes %d lines %d unknown_ids %d" % (P["doc_name"], sha(doc), len(doc), doc.count(b"\n"), sum(_ctx["cl"].unknown_ids.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
