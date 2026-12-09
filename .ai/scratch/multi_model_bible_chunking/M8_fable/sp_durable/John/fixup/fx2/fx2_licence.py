#!/usr/bin/env python3
"""John FIXUP-2 licence map: the one table of what each part's author may change, read by build_fixup2.py (the
brief) and land_fixup2.py (the diff gate; GATE-E2 s2_conditions (a): "Every FIXUP-2 change lies inside its order's
exact spans or named fields").

Ported 2026-11-17 from fx1/fx1_licence.py. Derived from john_controlling_rulings_r2_a1#e1 (installed as
review/john_controlling_agent_rulings_r2_e1.v1.json) and the hand-classified TF-5 coverage report
(review/cwo_john_tf5_sweep_report.v1.json, receipts line 37). Every row_defect prose hit licenses the WHOLE SENTENCE
that holds it (S2-02: "Change only that phrase and the sentence it ends"); overlapping sentences in one field are
merged into one span. Kinds, most to least permissive:
  spans       text outside the quoted spans stays byte-identical (CWO-JOHN-04/05/06 hits, CTL-03 deletions)
  spans_tags  as spans, except tier tags may also be added outside the spans (CTL-05 rows that also carry arm-d hits)
  tags        prose outside tier tags is unchanged (CTL-05: tier tags may be added)
  refs_elem   same list length; only the listed element indexes may change, each keeping its citation and its
              [ROLE] token prefix byte-identical (CWO-JOHN-05b hits inside boundary_evidence_refs, W9 only)
  elem_remove the listed elements may be removed; nothing else changes or is added (CTL-03)
  flag_true   the value stays or becomes true (CTL-04, W9-005 frontier_flag_considered only)
"""
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BK = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\John")
RULINGS = BK / "review/john_controlling_agent_rulings_r2_e1.v1.json"
RULINGS_SHA = "ef4c081f8c42"  # prefix, checked against the full digest the builder pins
REPORT = BK / "review/cwo_john_tf5_sweep_report.v1.json"
REPORT_SHA = "d33c65196624014b83e25f4f2c61d07ea68fbd6586c50addf58e08e8e8cef469"
PINNED = BK / "fixup/draft_rows_fixup1_applied.jsonl"
PINNED_SHA = "5fd13617982e7c496313a684004479efde9e8879564f7132ef14a88242ca3cc7"
PARTS = ("W1", "W2", "W3", "W4", "W5", "W6", "W7", "W9")
ALL_PARTS = ("W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9")
BR, SRA, DN = "boundary_rationale", "strongest_rejected_alternative", "device_notes"
BER, OSS, FFC = "boundary_evidence_refs", "observed_substrate_signals", "frontier_flag_considered"
PROSE = (BR, SRA, DN, "literature_type_guess")
RANK = {"spans_tags": 7, "spans": 6, "tags": 3, "refs_elem": 2, "elem_remove": 2, "flag_true": 1}
TIERS = "MEASURED|EXTRACTED|INFERRED|REPORTED|TRANSCRIBED|ASSUMED|UNAVAILABLE"
TAG_GROUP = re.compile(r"[(\[]\s*(?:%s)\b[^)\]]*[)\]]" % TIERS)
TIER_WORD = re.compile(r"\b(?:%s)\b" % TIERS)
ABBR = re.compile(r"(?:\b(?:cf|Cf|e\.g|i\.e|v|vv|ch|chs|ff|viz|etc)\.)$")
SENT_END = re.compile(r"[.!?][\"”’')\]]*(?=\s|$)")
CTL05 = ("W2-004", "W2-005", "W2-006", "W2-009")
CTL03_ELEMS = {"W6-008": ["cor_eucharisto@11:41"], "W6-010": ["cor_ouk_oidate@11:49"], "W6-015": ["cor_idou@12:15"]}
ORDER_OF = {"CWO-JOHN-04": "S2-02/CWO-JOHN-04", "CWO-JOHN-05a": "S2-03/CWO-JOHN-05 arm a",
            "CWO-JOHN-05b": "S2-03/CWO-JOHN-05 arm b", "CWO-JOHN-05c": "S2-03/CWO-JOHN-05 arm c",
            "CWO-JOHN-05d": "S2-03/CWO-JOHN-05 arm d", "CWO-JOHN-05cor": "CTL-03", "CWO-JOHN-06": "S2-04/CWO-JOHN-06"}


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rows():
    if _sha(PINNED) != PINNED_SHA:
        raise SystemExit("REFUSED: the pinned FIXUP-1 applied rows moved")
    out = {}
    for line in PINNED.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            out[r["decision_id"][-6:]] = r
    return out


def report():
    if _sha(REPORT) != REPORT_SHA:
        raise SystemExit("REFUSED: the TF-5 coverage report moved")
    return json.loads(REPORT.read_text(encoding="utf-8"))


def _sentence(t, a, b):
    """(start, end) of the sentence(s) of t holding [a, b)."""
    s = 0
    for m in SENT_END.finditer(t):
        if m.end() > a:
            break
        if not ABBR.search(t[:m.start() + 1]):
            s = m.end()
    while s < len(t) and t[s].isspace():
        s += 1
    e = len(t)
    for m in SENT_END.finditer(t, max(b - 1, 0)):
        if m.start() >= b - 1 and not ABBR.search(t[:m.start() + 1]):
            e = m.end()
            break
    return s, e


def _locate(t, h):
    anchor = h.get("context") or h.get("text") or ""
    if t.count(anchor) != 1:
        raise SystemExit("REFUSED: %s %s anchor occurs %d times" % (h["row"], h["field"], t.count(anchor)))
    i = t.index(anchor)
    j = anchor.find(h["match"])
    if j < 0 or anchor.count(h["match"]) != 1:
        raise SystemExit("REFUSED: %s %s match not once in its anchor" % (h["row"], h["field"]))
    return i + j, i + j + len(h["match"])


def _spans():
    """{(row, field): [span, ...]} sentence spans from every row_defect prose hit, merged per field."""
    R, rep = rows(), report()
    iv = {}
    for cid, hs in rep["orders"].items():
        for h in hs:
            if h["disposition"] != "row_defect" or h["field"] not in PROSE:
                continue
            t = R[h["row"]][h["field"]]
            iv.setdefault((h["row"], h["field"]), []).append(_sentence(t, *_locate(t, h)))
    out = {}
    for k, v in iv.items():
        t = R[k[0]][k[1]]
        v.sort()
        merged = [list(v[0])]
        for s, e in v[1:]:
            if s <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], e)
            else:
                merged.append([s, e])
        sp = [t[s:e] for s, e in merged]
        for x in sp:
            if t.count(x) != 1:
                raise SystemExit("REFUSED: span not unique in %s.%s: %r" % (k[0], k[1], x[:80]))
        out[k] = sp
    return out


SPANS = _spans()


def _elem_index(field):
    m = re.fullmatch(r"(\w+)\[(\d+)\]", field)
    return (m.group(1), int(m.group(2))) if m else (field, None)


def licence():
    """{(row6, field): {"kind": k, "orders": [ids], ...}} for every licensed pair."""
    out = {}

    def add(row, field, kind, order, **extra):
        e = out.setdefault((row, field), {"kind": kind, "orders": []})
        if RANK[kind] > RANK[e["kind"]]:
            e["kind"] = kind
        if order not in e["orders"]:
            e["orders"].append(order)
        for k, v in extra.items():
            e.setdefault(k, [])
            e[k] += [x for x in v if x not in e[k]]

    rep = report()
    for cid, hs in rep["orders"].items():
        for h in hs:
            if h["disposition"] != "row_defect":
                continue
            f, idx = _elem_index(h["field"])
            if f in PROSE:
                add(h["row"], f, "spans", ORDER_OF[cid])
            elif f == BER and cid == "CWO-JOHN-05b":
                add(h["row"], f, "refs_elem", ORDER_OF[cid], indexes=[idx])
            elif f == OSS and cid == "CWO-JOHN-05cor":
                add(h["row"], f, "elem_remove", "CTL-03", remove=CTL03_ELEMS[h["row"]])
            else:
                raise SystemExit("REFUSED: %s row_defect %s.%s has no ruled licence" % (cid, h["row"], h["field"]))
    for row in CTL05:
        for f in (BR, SRA):
            e = out.get((row, f))
            if e and e["kind"] == "spans":
                e["kind"] = "spans_tags"
                e["orders"].append("CTL-05")
            elif e is None:
                add(row, f, "tags", "CTL-05")
            else:
                raise SystemExit("REFUSED: CTL-05 %s.%s meets kind %s" % (row, f, e["kind"]))
    add("W9-005", FFC, "flag_true", "CTL-04")
    for row, el in CTL03_ELEMS.items():
        e = out.get((row, OSS))
        if not e or sorted(e.get("remove", [])) != sorted(el):
            raise SystemExit("REFUSED: CTL-03 element licence for %s does not match the ruling" % row)
    return out


def part_licence(part):
    return {k: v for k, v in sorted(licence().items()) if k[0].startswith(part + "-")}


def _strip_tags(s):
    s = TAG_GROUP.sub(" ", s or "")
    s = TIER_WORD.sub("<T>", s)
    s = re.sub(r"\s+", " ", s)
    return re.sub(r" ([.,;:)\]])", r"\1", s).strip()


def _spans_ok(old, new, spans):
    segs = [re.escape(x) for x in re.split("|".join(re.escape(s) for s in spans), old)]
    if len(segs) != len(spans) + 1:
        return "the pinned text no longer holds each quoted span once"
    return None if re.fullmatch("(.*?)".join(segs), new, re.S) else "text outside the quoted spans changed"


def _prefix(el):
    i = el.find("]")
    return el[:i + 1] if i >= 0 else None


def check(kind, old, new, spans=None, entry=None):
    """None when new is within the licence, else a short reason."""
    entry = entry or {}
    if old == new:
        return None
    if kind == "flag_true":
        return None if new is True else "flag %r -> %r (only true is licensed)" % (old, new)
    if kind == "elem_remove":
        if not isinstance(new, list):
            return "not a list"
        rm = entry.get("remove", [])
        dropped = [x for x in old if x in rm and x not in new]
        if new != [x for x in old if x not in dropped]:
            return "an element other than the licensed removals changed, moved or was added"
        return None
    if kind == "refs_elem":
        if not isinstance(new, list) or len(new) != len(old):
            return "refs list length changed"
        idx = set(entry.get("indexes", []))
        for i, (a, b) in enumerate(zip(old, new)):
            if a == b:
                continue
            if i not in idx:
                return "refs element %d changed outside the licence" % i
            if not isinstance(b, str) or _prefix(a) is None or not b.startswith(_prefix(a)):
                return "refs element %d lost its citation and [ROLE] prefix" % i
        return None
    if kind == "spans":
        return _spans_ok(old, new, spans)
    if kind == "spans_tags":
        if not _spans_ok(old, new, spans):
            return None
        why = _spans_ok(_strip_tags(old), _strip_tags(new), [_strip_tags(s) for s in spans])
        return None if why is None else why + " (after setting tier tags aside)"
    if kind == "tags":
        return None if _strip_tags(old) == _strip_tags(new) else "prose outside the tier tags changed"
    return "unknown kind %s" % kind
