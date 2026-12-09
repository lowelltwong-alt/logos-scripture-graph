#!/usr/bin/env python3
"""John FIXUP-3 licence map: the one table of what each part's author may change, read by build_fixup3.py (the
brief) and land_fixup3.py (the diff gate; r3 gate.s2_conditions: "Every FIXUP-3 change lies inside an exact span
ordered in this ruling, and every byte outside those spans is unchanged, proven by the TF-8 field digests").

Written 2026-11-17 (TF-8) after fx2/fx2_licence.py, whose helpers (_sentence, _locate, _strip_tags, _spans_ok, check)
are carried verbatim. Derived from john_controlling_rulings_r3_a1#e1 (installed as
review/john_controlling_agent_rulings_r3_e1.v1.json) and the hand-classified TF-7 coverage report v2
(review/cwo_john_tf7_sweep_report.v2.json, receipts line 67), whose fixup3_spans_by_part gives every CWO-JOHN-07
span instance (S3-02) and every CWO-JOHN-08 hit (S3-03, S3-04 for W6-012 arm h, D-1 for W8-018) as offsets into the
pinned rows.
Span reading (orchestrator, INFERRED, stated in the brief and checked by S4): a CWO-JOHN-07 instance or a CWO-JOHN-08
hit licenses the WHOLE SENTENCE that holds it, as S2-02 did for FIXUP-2. S3-02 names its spans as sentences, and the
S3-03 remedy ("tag only the changed claim"; a '[MEASURED: X_PAIRS lists v]' tag becomes the tier of the text claim)
cannot be met inside the bare token. The hand-quoted spans of S3-01, S3-04 and S3-09 license exactly the quoted words.
Overlapping spans in one field merge. Kinds, most to least permissive:
  spans_tags  as spans, except tier tags may also be added outside the spans (S3-07 fields that also carry a span)
  spans       text outside the spans stays byte-identical
  retag       only S3-01's quoted phrase changes, and only EXTRACTED -> INFERRED inside it
  tags        prose outside tier tags is unchanged (S3-07: tier tags may be added)
TF-8: field_digest(v) is the sha256 of json.dumps(v, ensure_ascii=False) in UTF-8, for any field type.
"""
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BK = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\John")
RULINGS = BK / "review/john_controlling_agent_rulings_r3_e1.v1.json"
RULINGS_SHA = "2fe08a21fb0002e6b34f359f287bf248df8113827e19f6219a74e9b2275c6fe2"
REPORT = BK / "review/cwo_john_tf7_sweep_report.v2.json"
REPORT_SHA = "a02e1bca97e02e547932a06253b1d8b3541b55169fedf249a0d7d913ae7013d3"
PINNED = BK / "fixup/draft_rows_fixup2_applied.jsonl"
PINNED_SHA = "9a4dcd728f3dfdeedd78ec6db45608e89e89a19b0e048ea8ade4f534cdae23a4"
PARTS = ("W2", "W4", "W5", "W6", "W7", "W8")
ALL_PARTS = ("W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9")
BR, SRA, DN = "boundary_rationale", "strongest_rejected_alternative", "device_notes"
BER, OSS, FFC = "boundary_evidence_refs", "observed_substrate_signals", "frontier_flag_considered"
PROSE = (BR, SRA, DN, "literature_type_guess")
RANK = {"spans_tags": 7, "spans": 6, "retag": 4, "tags": 3}
TIERS = "MEASURED|EXTRACTED|INFERRED|REPORTED|TRANSCRIBED|ASSUMED|UNAVAILABLE"
TAG_GROUP = re.compile(r"[(\[]\s*(?:%s)\b[^)\]]*[)\]]" % TIERS)
TIER_WORD = re.compile(r"\b(?:%s)\b" % TIERS)
ABBR = re.compile(r"(?:\b(?:cf|Cf|e\.g|i\.e|v|vv|ch|chs|ff|viz|etc)\.)$")
SENT_END = re.compile(r"[.!?][\"”’')\]]*(?=\s|$)")
# Hand-quoted spans, verbatim from the r3 orders (exact_spans); each must occur once in its field.
RETAG = {("W4-001", BR): "does not open a unit of its own [EXTRACTED]",
         ("W4-014", BR): "rather than opening a fresh scene [EXTRACTED]",
         ("W4-016", BR): "rests on the change of addressee without a formula [EXTRACTED]",
         ("W4-019", BR): "within the same dispute [EXTRACTED]",
         ("W6-022", SRA): "the proclamation is kept inside its parent (EXTRACTED)"}
QUOTED = {("W6-012", BR): ("S3-04", "its festival word is on the calendar no-onset list and is texture here (EXTRACTED; "
                                    "a feast mention that begins nothing on its own)"),
          ("W7-005", DN): ("S3-09", "names the Judean hearers of the earlier temple disputes in their own scene")}
TAG_ONLY = [("W2-001", BR), ("W2-003", BR), ("W2-010", BR), ("W2-012", BR), ("W2-019", BR), ("W2-013", BR),
            ("W2-013", DN), ("W2-016", BR), ("W2-016", DN)]


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def field_digest(v):
    return hashlib.sha256(json.dumps(v, ensure_ascii=False).encode("utf-8")).hexdigest()


def rows():
    if _sha(PINNED) != PINNED_SHA:
        raise SystemExit("REFUSED: the pinned FIXUP-2 applied rows moved")
    out = {}
    for line in PINNED.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            out[r["decision_id"][-6:]] = r
    return out


def report():
    if _sha(REPORT) != REPORT_SHA:
        raise SystemExit("REFUSED: the TF-7 coverage report v2 moved")
    return json.loads(REPORT.read_text(encoding="utf-8"))


def rulings():
    if _sha(RULINGS) != RULINGS_SHA:
        raise SystemExit("REFUSED: the round-3 rulings moved")
    return json.loads(RULINGS.read_text(encoding="utf-8"))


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


def _order_of(s):
    o = s["order"]
    if s["row"] == "W8-018":
        return "S3-03 decision + CWO-JOHN-08 remedy (D-1: W8-018 absent from the author_fixup:W8 row list)"
    return o.split(" (")[0] if o.startswith("S3-02") else o


def _intervals():
    """{(row, field): [(s, e, order), ...]} before merging, from the report spans and the hand-quoted spans."""
    R, rep = rows(), report()
    iv = {}
    for part, sps in rep["fixup3_spans_by_part"].items():
        if part not in PARTS:
            raise SystemExit("REFUSED: report span for part %s outside FIXUP-3" % part)
        for s in sps:
            t = R[s["row"]][s["field"]]
            if s["field"] not in PROSE:
                raise SystemExit("REFUSED: span outside the prose fields: %s.%s" % (s["row"], s["field"]))
            if "match" in s:
                if t[s["start"]:s["end"]] != s["match"]:
                    raise SystemExit("REFUSED: %s.%s offset %d does not hold %r" % (s["row"], s["field"], s["start"],
                                                                                     s["match"]))
                if s["order"].startswith("S3-04"):
                    # S3-03: "W6-012's arm-h span is cured under S3-04": the quoted S3-04 words govern, not a sentence
                    q = QUOTED.get((s["row"], s["field"]), ("", ""))[1]
                    i = t.find(q) if q else -1
                    if i < 0 or not (i <= s["start"] and s["end"] <= i + len(q)):
                        raise SystemExit("REFUSED: S3-04 hit %s.%s lies outside the S3-04 quoted span" % (s["row"],
                                                                                                         s["field"]))
                    continue
                a, b = s["start"], s["end"]
            else:
                if not t[s["start"]:].startswith("(rp:John."):
                    raise SystemExit("REFUSED: %s.%s 07 span does not open at an (rp:) citation" % (s["row"], s["field"]))
                a, b = s["start"], s["start"] + 1
            x, y = _sentence(t, a, b)
            iv.setdefault((s["row"], s["field"]), []).append((x, y, _order_of(s)))
    for k, (oid, q) in QUOTED.items():
        t = R[k[0]][k[1]]
        if t.count(q) != 1:
            raise SystemExit("REFUSED: %s quoted span occurs %d times in %s.%s" % (oid, t.count(q), *k))
        i = t.index(q)
        iv.setdefault(k, []).append((i, i + len(q), oid))
    for k, q in RETAG.items():
        t = R[k[0]][k[1]]
        if t.count(q) != 1:
            raise SystemExit("REFUSED: S3-01 phrase occurs %d times in %s.%s" % (t.count(q), *k))
        i = t.index(q)
        iv.setdefault(k, []).append((i, i + len(q), "S3-01"))
    return iv


def _merge(v):
    v = sorted(v)
    out = [[v[0][0], v[0][1], [v[0][2]]]]
    for s, e, o in v[1:]:
        if s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
            if o not in out[-1][2]:
                out[-1][2].append(o)
        else:
            out.append([s, e, [o]])
    return out


def _build():
    R = rows()
    spans, lic = {}, {}
    for k, v in sorted(_intervals().items()):
        t = R[k[0]][k[1]]
        m = _merge(v)
        sp = [t[s:e] for s, e, _ in m]
        for x in sp:
            if t.count(x) != 1:
                raise SystemExit("REFUSED: span not unique in %s.%s: %r" % (k[0], k[1], x[:80]))
        spans[k] = sp
        orders = []
        for _, _, os_ in m:
            orders += [o for o in os_ if o not in orders]
        only_retag = len(m) == 1 and m[0][2] == ["S3-01"]
        lic[k] = {"kind": "retag" if only_retag else "spans", "orders": orders,
                  "span_orders": [os_ for _, _, os_ in m]}
    for k in TAG_ONLY:
        e = lic.get(k)
        if e is None:
            lic[k] = {"kind": "tags", "orders": ["S3-07"], "span_orders": []}
        elif e["kind"] == "spans":
            e["kind"] = "spans_tags"
            e["orders"].append("S3-07")
        else:
            raise SystemExit("REFUSED: S3-07 %s.%s meets kind %s" % (k[0], k[1], e["kind"]))
    for k, e in lic.items():
        if not k[0][:2] in PARTS:
            raise SystemExit("REFUSED: licensed pair %s.%s outside the FIXUP-3 parts" % k)
    return spans, lic


SPANS, _LIC = _build()


def licence():
    """{(row6, field): {"kind": k, "orders": [ids], "span_orders": [[ids] per span]}} for every licensed pair."""
    return {k: dict(v, orders=list(v["orders"]), span_orders=[list(x) for x in v["span_orders"]])
            for k, v in _LIC.items()}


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


def check(kind, old, new, spans=None, entry=None):
    """None when new is within the licence, else a short reason."""
    if old == new:
        return None
    if not isinstance(new, str):
        return "a prose field became %s" % type(new).__name__
    if kind == "retag":
        q = spans[0]
        if q.count("EXTRACTED") != 1:
            return "the S3-01 phrase does not hold EXTRACTED once"
        return None if new == old.replace(q, q.replace("EXTRACTED", "INFERRED")) else \
            "S3-01 licenses only EXTRACTED -> INFERRED inside its phrase"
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


if __name__ == "__main__":
    from collections import Counter
    lic = licence()
    print(json.dumps({"pairs": len(lic), "kinds": dict(Counter(v["kind"] for v in lic.values())),
                      "per_part": dict(Counter(k[0][:2] for k in lic)),
                      "spans": sum(len(v) for v in SPANS.values())}, ensure_ascii=False))
