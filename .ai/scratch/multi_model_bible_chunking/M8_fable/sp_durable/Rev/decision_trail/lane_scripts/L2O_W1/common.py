import json, os, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + r"\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W1"
WK = OUT + r"\work"
def tsv(n):
    return dict(l.split("\t", 1) for l in open(R + "\\" + n, encoding="utf-8", newline="").read().split("\n") if l.strip())
TX = {"rp": tsv("Rev_rp.txt"), "sbl": tsv("Rev_sbl.txt")}
ROWS = {r["decision_id"]: r for r in (json.loads(l) for l in open(WK + r"\W1_rows_copy.jsonl", encoding="utf-8"))}
_L = [json.loads(l) for l in open(R + r"\review\extracts\W1_word_study.v1.jsonl", encoding="utf-8").read().split("\n") if l]
W = {w["id"]: w for w in _L[1:] if "id" in w}
LM = {l["key"]: l for l in _L[1:] if "id" not in l}

def S(wit, v, a, b):
    """exact substring of Rev.<v> from whitespace token a to token b, trailing stops stripped"""
    line = TX[wit]["Rev." + v]
    toks = [(m.start(), m.end()) for m in re.finditer(r"\S+", line)]
    s = line[toks[a][0]:toks[b][1]].rstrip(" ,.;\u00b7\u2014")
    assert s and s in line
    return s
def val(row, field, idx=None):
    v = ROWS[row][field]
    return v if idx is None else v[idx]
def C(row, field, start, end, idx=None):
    """exact text of a row field from anchor start through anchor end"""
    t = val(row, field, idx)
    i = t.index(start); j = t.index(end, i) + len(end)
    return t[i:j]
def once(row, field, old):
    t = ROWS[row][field]
    assert isinstance(t, str) and t.count(old) == 1, (row, field, t.count(old), old)
    return old
def L(row, field, text, toks, verdict, fid=None, lemmas=(), idx=None, strongs=False):
    t = val(row, field, idx)
    assert text in t, (row, field, text)
    ids, lr = [], []
    for k in toks:
        pair = [k] if k.startswith("sbl:") else ["rp:Rev." + k]
        if pair[0].startswith("rp:"):
            tw = (W[pair[0]].get("twin") or {}).get("value")
            if tw: pair.append(tw)
        for p in pair:
            w = W[p]; ids.append(p)
            f = "parse_decoded" if w.get("parse_decoded") and w["parse_decoded"].get("value") else "parse_code"
            lr.append({"row": p, "field": f, "tier": w[f]["tier"], "src": w[f]["src"], "value": w["parse_code"]["value"]})
            if strongs:
                lr.append({"row": p, "field": "strongs", "tier": w["strongs"]["tier"], "src": w["strongs"]["src"], "value": ",".join(w["strongs"]["value"])})
    for k in lemmas:
        for src, e in LM[k]["lexicon"].items():
            if src in ("abbott_smith", "lsj") and e:
                e0 = e[0]
                assert e0["key"] != "K_AS_LEMMA_UNNUMBERED"
                lr.append({"row": k, "field": "lexicon." + src, "tier": e0["tier"], "src": e0["src"]})
    return {"claim": {"field": field, "text": text}, "tokens": ids, "layer_rows": lr, "verdict": verdict, "finding_id": fid}
def F(n, row, field, kind, tier, evidence, old=None, new=None, why=None):
    f = {"id": f"L2O-W1-{n:03d}", "row_id": row, "field": field, "kind": kind, "tier": tier, "evidence": evidence}
    if old is None:
        f["exact_correction"] = None; f["no_correction_reason"] = why
    else:
        if isinstance(old, str): once(row, field, old)
        else: assert old == ROWS[row][field]
        assert old != new
        f["exact_correction"] = {"field": field, "old": old, "new": new}
    return f
STEPS = ["1 splices", "2 witness differences", "3 numbering and standing clause", "4 seam in Greek from both sides", "5 marks in both directions", "6 versional face", "7 tiers on Greek claims", "8 layer re-check"]
def save(row, checks, recheck, findings, end_review):
    assert len(checks) == 8
    rec = {"row_id": row, "checks": [{"step": s, "result": t} for s, t in zip(STEPS, checks)], "layer_recheck": recheck, "findings": findings, "end_review": end_review}
    p = WK + r"\items.jsonl"
    done = [json.loads(l) for l in open(p, encoding="utf-8")] if os.path.exists(p) else []
    done = [d for d in done if d["row_id"] != row] + [rec]
    done.sort(key=lambda d: d["row_id"])
    with open(p, "w", encoding="utf-8", newline="\n") as h:
        for d in done: h.write(json.dumps(d, ensure_ascii=False) + "\n")
    ids = [f"W1-{i:03d}" for i in range(1, 8)]
    left = [i for i in ids if i not in {d["row_id"] for d in done}]
    with open(WK + r"\cursor.json", "w", encoding="utf-8", newline="\n") as h:
        h.write(json.dumps({"next": left[0] if left else "DONE", "saved": len(done)}) + "\n")
    print(row, "findings", [f["id"] for f in findings], "recheck", len(recheck), {v: sum(r["verdict"] == v for r in recheck) for v in ("HOLDS", "CONFLICTS", "UNAVAILABLE")})
def ER(row, toks, what):
    ids = []
    for k in toks:
        ids.append("rp:Rev." + k); ids.append(W["rp:Rev." + k]["twin"]["value"])
    def d(i):
        p = W[i]["parse_decoded"] if W[i].get("parse_decoded") and W[i]["parse_decoded"].get("value") else None
        pos = p["value"]["part_of_speech"] if p else "not decoded"
        return f"{i} {W[i]['parse_code']['value']} ({pos})"
    return {"rule": "parse_disagreement", "row_id": row, "tokens": ids, "layer_rows": ids, "what": "; ".join(f"{d('rp:Rev.'+k)} against {d(W['rp:Rev.'+k]['twin']['value'])}" for k in toks) + ". " + what}
