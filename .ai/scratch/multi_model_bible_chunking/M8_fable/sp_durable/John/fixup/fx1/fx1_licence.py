#!/usr/bin/env python3
"""John FIXUP-1 licence map: the one table of what each part's author may change, read by build_fixup1.py (the
brief) and land_fixup1.py (the diff gate, S1-ROUTING: "refuse any change outside its named rows and fields").

Derived from john_controlling_rulings_r1_a1#e1 (installed as review/john_controlling_agent_rulings_r1_e1.v1.json)
exact_spans and the baseline CWO coverage report's row_defect pairs. Kinds, most to least permissive:
  free        any rewording (still logged, still judged by the suite and the sweep)
  spans       text outside the ruling's quoted spans stays byte-identical (CTL-01, CTL-02, S1-08 W5-012 SRA)
  tags_insert prose outside tier tags is unchanged except ONE contiguous insertion (S1-15 + S1-07 on W4-017)
  tags        prose outside tier tags is unchanged (tier tags may be added, removed or retagged)
  refs_add    the pinned list survives in order as a subsequence; only new elements are added (S1-05, S1-06)
  conf_medium confidence stays or becomes 'medium' (S1-09, S1-10: regrade or name the signal)
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BK = HERE.parents[1]
RULINGS = BK / "review/john_controlling_agent_rulings_r1_e1.v1.json"
RULINGS_SHA = "bd6f7e27d12b"  # prefix, checked by the builder against the full digest it pins
REPORT = BK / "review/cwo_john_baseline_report.v1.json"
WORKLIST = HERE / "refs_worklist_pinned_draft.v1.json"
PINNED = BK / "writer/draft_rows_combined.jsonl"
PINNED_SHA = "6ac79882d151e4f997cca29f898837bf08d15081c5387e50f7fc370b29e644b0"
PARTS = ("W8", "W4", "W5", "W6", "W7", "W3", "W2")
BR, SRA, DN = "boundary_rationale", "strongest_rejected_alternative", "device_notes"
BER, CONF = "boundary_evidence_refs", "confidence"
RANK = {"free": 6, "spans": 5, "tags_insert": 4, "tags": 3, "refs_add": 2, "conf_medium": 1}
TIERS = "MEASURED|EXTRACTED|INFERRED|REPORTED|TRANSCRIBED|ASSUMED|UNAVAILABLE"
TAG_GROUP = re.compile(r"[(\[]\s*(?:%s)\b[^)\]]*[)\]]" % TIERS)
TIER_WORD = re.compile(r"\b(?:%s)\b" % TIERS)

SPANS = {
    ("W3-006", SRA): ["the pilcrow at 5:30 and the move to the testimony theme tipped the decision."],
    ("W2-014", BR): ["An RP pilcrow at 4:27 marks the return of the disciples."],
    ("W2-017", BR): ["beyond it a temporal phrase and an RP pilcrow at 4:43 open the journey."],
    ("W6-001", BR): ["(MEASURED in the staged mark inventory)", "(EXTRACTED, device inventory)"],
    ("W6-001", DN): ["(EXTRACTED from the staged mark inventory)"],
    ("W6-002", BR): ["(EXTRACTED, device inventory meta_touto)", "as C1 asks"],
    ("W6-012", BR): ["as C1 asks"],
    ("W5-012", SRA): ["Boundary rival: none stronger on either edge."],
}


def _r(part, nums):
    return ["%s-%03d" % (part, n) for n in nums]


def licence():
    """{(row6, field): {"kind": k, "orders": [ids]}} for every licensed pair."""
    out = {}

    def add(row, field, kind, order):
        e = out.setdefault((row, field), {"kind": kind, "orders": []})
        if RANK[kind] > RANK[e["kind"]]:
            e["kind"] = kind
        if order not in e["orders"]:
            e["orders"].append(order)

    w8_rw = list(range(1, 8)) + list(range(13, 19))
    for row in _r("W8", w8_rw):
        add(row, BR, "free", "S1-01")
        add(row, SRA, "free", "S1-01")
    for row in _r("W8", range(1, 19)):
        add(row, BR, "tags", "S1-02")
    for row in _r("W8", (5, 13, 14, 15)):
        add(row, BR, "free", "S1-09")
        add(row, CONF, "conf_medium", "S1-09")
    for row in _r("W4", range(1, 20)):
        for f in (BR, SRA, DN):
            add(row, f, "tags", "S1-07")
    add("W4-017", BR, "tags_insert", "S1-15")
    for row in _r("W5", (1, 9, 10, 12)):
        add(row, BR, "free", "S1-08")
    add("W5-002", BR, "free", "S1-08")
    add("W5-002", DN, "free", "S1-08")
    add("W5-003", DN, "free", "S1-08")
    add("W5-007", SRA, "free", "S1-08")
    add("W7-014", BR, "free", "S1-10")
    add("W7-014", CONF, "conf_medium", "S1-10")
    for (row, f), _ in SPANS.items():
        order = {"W3": "CTL-01", "W2": "CTL-01", "W6": "CTL-02", "W5": "S1-08"}[row[:2]]
        add(row, f, "spans", "CWO-JOHN-03 (added to the W6 order)" if row == "W6-012" else order)
    rep = json.loads(REPORT.read_text(encoding="utf-8"))
    for cid, o in rep["orders"].items():
        for h in o["hits"]:
            if h["disposition"] != "row_defect":
                continue
            row, f = h["row"][-6:], h["field"].split("[")[0]
            if cid == "CWO-JOHN-02":
                add(row, f, "tags", cid)
            elif (row, f) not in out:
                raise SystemExit("REFUSED: %s row_defect %s.%s has no ruled licence" % (cid, row, f))
            else:
                out[(row, f)]["orders"].append(cid) if cid not in out[(row, f)]["orders"] else None
    for e in worklist():
        add(e["row"], BER, "refs_add", "S1-05" if e["row"].startswith("W5") else "S1-06")
    return out


def worklist():
    return json.loads(WORKLIST.read_text(encoding="utf-8"))["entries"]


def part_licence(part):
    return {k: v for k, v in sorted(licence().items()) if k[0].startswith(part + "-")}


def _strip_tags(s):
    s = TAG_GROUP.sub(" ", s or "")
    s = TIER_WORD.sub("<T>", s)
    s = re.sub(r"\s+", " ", s)
    return re.sub(r" ([.,;:)\]])", r"\1", s).strip()


def check(kind, old, new, spans=None):
    """None when new is within the licence, else a short reason."""
    if old == new:
        return None
    if kind == "free":
        return None if isinstance(new, type(old)) else "type changed"
    if kind == "conf_medium":
        return None if new in (old, "medium") else "confidence %r -> %r (only 'medium' is licensed)" % (old, new)
    if kind == "refs_add":
        if not isinstance(new, list):
            return "not a list"
        it = iter(new)
        if not all(any(x == y for y in it) for x in old):
            return "a pinned refs element was removed, changed or reordered"
        return None
    if kind == "spans":
        segs = [re.escape(x) for x in re.split("|".join(re.escape(s) for s in spans), old)]
        if len(segs) != len(spans) + 1:
            return "the pinned text no longer holds each quoted span once"
        return None if re.fullmatch("(.*?)".join(segs), new, re.S) else "text outside the quoted spans changed"
    a, b = _strip_tags(old), _strip_tags(new)
    if kind == "tags":
        return None if a == b else "prose outside the tier tags changed"
    if kind == "tags_insert":
        if a == b:
            return None
        i = 0
        while i < min(len(a), len(b)) and a[i] == b[i]:
            i += 1
        j = 0
        while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]:
            j += 1
        return None if i + j >= len(a) else "more than one contiguous insertion outside the tier tags"
    return "unknown kind %s" % kind
