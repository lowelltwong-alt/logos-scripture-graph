"""Helpers: every Greek string is sliced from a witness line or from the row itself; none is typed."""
import json, re, sys
sys.dont_write_bytecode = True
SP = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
OUT = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W5"
W = OUT + "/work"
sys.path.insert(0, SP + "/Rev/tools")
import rev_lib as R
wit = R.load_witnesses()
pm = R.load_pmarks()
rows = {}
for l in open(W + "/W5_rows.jsonl", encoding="utf-8"):
    o = json.loads(l); rows[o["decision_id"]] = o
words, lem = {}, {}
with open(SP + "/Rev/review/extracts/W5_word_study.v1.jsonl", encoding="utf-8") as f:
    next(f)
    for l in f:
        o = json.loads(l)
        (words if "id" in o else lem)[o.get("id", o.get("key"))] = o

def g(face, ref, a, b=None):
    """Words a..b (inclusive) of a witness verse, cut as one exact substring; trailing punctuation dropped."""
    txt = wit[face][R._k("Rev." + ref)]
    spans = [m.span() for m in re.finditer(r"\S+", txt)]
    b = a if b is None else b
    s = txt[spans[a][0]:spans[b][1]].rstrip(".,;\u00b7")
    assert s in txt
    return s

def rp(ref, a, b=None):
    return "%s (rp:Rev.%s)" % (g("rp", ref, a, b), ref)

def sbl(ref, a, b=None):
    return "%s (sbl:Rev.%s)" % (g("sbl", ref, a, b), ref)

def cut(rid, field, start, end=None, idx=None):
    """Exact text of a row field from the one occurrence of `start` through the first following `end`."""
    s = rows[rid][field] if idx is None else rows[rid][field][idx]
    assert s.count(start) == 1, (rid, field, start, s.count(start))
    i = s.index(start)
    if end is None:
        return start
    j = s.index(end, i + (0 if end in start else len(start)) if end not in start else i)
    return s[i:j + len(end)]

def claim(rid, field, start, end, toks, lay, verdict, fid=None, idx=None):
    """One layer_recheck record. toks: 'rp:8.7:13' ids; lay: list of (row, field)."""
    text = cut(rid, field, start, end, idx)
    ids = []
    for t in toks:
        face, ref, i = t.split(":")
        k = "%s:Rev.%s:%s" % (face, ref, i)
        assert k in words, k
        ids.append(k)
    lr = []
    for k, fld in lay:
        if k in lem:
            part = fld.split(".")[1]
            e = lem[k]["lexicon"][part][0]
            lr.append({"row": k, "field": fld, "tier": e["tier"], "src": e["src"], "link_key": e["key"]})
            assert e["key"] != "K_AS_LEMMA_UNNUMBERED"
        else:
            raise KeyError(k)
    for k in ids:
        d = words[k]["parse_code"]
        lr.insert(0 if not lr else len([x for x in lr if x["row"] in ids]), {"row": k, "field": "parse_code", "value": d["value"], "tier": d["tier"], "src": d["src"]})
    return {"claim": {"field": field, "text": text}, "tokens": ids, "layer_rows": lr, "verdict": verdict, "finding_id": fid}

def tw(ref, *idx):
    """Both faces of RP word indices, through the layer's measured twin."""
    out = []
    for i in idx:
        o = words["rp:Rev.%s:%d" % (ref, i)]
        out.append("rp:%s:%d" % (ref, i))
        t = (o.get("twin") or {}).get("value")
        if t:
            out.append(t.replace("sbl:Rev.", "sbl:"))
    return out
