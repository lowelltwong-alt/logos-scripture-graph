"""Generate W5_rows.jsonl (Romans 8:18-9:29) for rom_writer_W5_a1#e1. Every Greek string is sliced by token index
from Rom_rp.txt / Rom_sbl.txt through rom_lib; English WEB quotations are asserted against the WEB text."""
import json
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools")
import rom_lib as RL  # noqa: E402

WIT = RL.load_witnesses()
TRAIL = ",·;.·:"


def _slice(wit, c, v, i, j):
    text = WIT[wit][(c, v)]
    toks = list(re.finditer(r"\S+", text))
    s = text[toks[i].start():toks[j - 1].end()]
    s = s.rstrip(TRAIL)
    assert s in text
    return s


def R(c, v, i, j):
    return '"%s" (rp:Rom.%d.%d)' % (_slice("rp", c, v, i, j), c, v)


def S(c, v, i, j):
    return '"%s" (sbl:Rom.%d.%d)' % (_slice("sbl", c, v, i, j), c, v)


_DT = ["{A}t {v} SBLGNT reads {s} where RP reads {r}",
       "{F}or {v} the SBLGNT text gives {s} against RP {r}",
       "{R}P prints {r} at {v}, SBLGNT {s}",
       "{I}n {v} the secondary witness has {s} and the primary {r}",
       "{S}BLGNT's {s} answers RP's {r} at {v}",
       "{W}here RP has {r} at {v}, SBLGNT has {s}"]
_dk = [0]


def D(cap, s, r):
    v = re.search(r"sbl:Rom\.(\d+)\.(\d+)", s).groups()
    t = _DT[_dk[0] % len(_DT)]
    _dk[0] += 1
    lead = re.match(r"\{(.)\}", t).group(1)
    t = (lead if cap else lead.lower()) + t[3:]
    return t.format(v="%s:%s" % v, s=s, r=r)


def E(c, v, phrase):
    assert RL.web_quote_found(phrase, [WIT["web"][(c, v)]]), (c, v, phrase)
    return '"' + phrase + '"'


ATTR = ("Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary")
PART = "W5"
ATT = "rom_writer_W5_a1"

rows = []


def row(span, parent, unit, conf, frontier, ltg, rat, refs, sra, sig, notes):
    n = len(rows) + 1
    rows.append({
        "decision_id": "%s-%03d" % (PART, n), "book": "Rom", "model_id": "M8_fable", "chunk_index_in_book": n,
        "span": span, "boundary_rationale": rat, "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": sra, "literature_type_guess": ltg, "confidence": conf,
        "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
        "frontier_flag_considered": frontier, "non_authorizing": True, "review_status": "pending",
        "parent_collection": parent, "unit_type": unit, "writer_part": PART,
        "writer_decision_id": "%s-%d" % (PART, n), "writer_attempt_id": ATT,
        "observed_substrate_signals": sig, "device_notes": notes + " " + ATTR, "language": "G"})


P17 = "P17 (Present suffering and coming glory)"
P18 = "P18 (Who is against us)"
P19 = "P19 (Paul's grief for his kin)"
P20 = "P20 (The word of God has not failed)"

exec(open(__file__.replace("gen_w5.py", "rows_w5.py"), encoding="utf-8").read())

TIERS = "MEASURED|EXTRACTED|INFERRED|ASSUMED|UNAVAILABLE|REPORTED"
_rx = re.compile(r"\((%s)([,;:]) ([^()\"]*)\)" % TIERS)


def _fix(o):
    if isinstance(o, str):
        o = _rx.sub(lambda m: "(%s) (%s)" % (m.group(3), m.group(1)), o)
        return re.sub(r"\([^()]*; [^()]*\)", lambda m: m.group(0).replace("; ", ", "), o)
    if isinstance(o, list):
        return [_fix(x) for x in o]
    return o


rows = [{k: (_fix(v) if k not in ("span", "parent_collection") else v) for k, v in r.items()} for r in rows]

out = sys.argv[1]
with open(out, "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("wrote", len(rows), "rows to", out)
