import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W3"
W = OUT + r"\work"
def load(f):
    d = {}
    for l in open(SP + "\\Rev\\" + f, encoding="utf-8", newline=""):
        l = l.rstrip("\r\n")
        if "\t" in l:
            a, b = l.split("\t", 1); d[a] = b
    return d
WIT = {"rp": load("Rev_rp.txt"), "sbl": load("Rev_sbl.txt")}
ROWS = [json.loads(l) for l in open(W + r"\W3_rows.jsonl", encoding="utf-8") if l.strip()]
R = {r["decision_id"]: r for r in ROWS}
LAY = [json.loads(l) for l in open(SP + r"\Rev\review\extracts\W3_word_study.v1.jsonl", encoding="utf-8")][1:]
WORD = {r["id"]: r for r in LAY if "id" in r}
LEM = {r["key"]: r for r in LAY if "key" in r}
def s(wit, cv, i, j=None):
    """exact slice of the witness verse from token i to token j, outer punctuation dropped"""
    t = WIT[wit]["Rev." + cv]; sp = [(m.start(), m.end()) for m in re.finditer(r"\S+", t)]
    j = i if j is None else j
    q = t[sp[i][0]:sp[j][1]].strip(" ,.;\u00b7")
    assert q in t
    return q
def c(wit, cv, i, j=None):
    """slice with its citation token, in the rows' own form"""
    return "%s (%s:Rev.%s)" % (s(wit, cv, i, j), wit, cv)
def f(rid, field, a, b):
    """substring of a string field from anchor a to the end of the next anchor b; a must be unique"""
    v = R[rid][field]; assert v.count(a) == 1, (rid, field, a, v.count(a))
    i = v.index(a); k = v.index(b, i) + len(b)
    return v[i:k]
def wr(i, field="parse_decoded"):
    x = WORD[i][field]
    return {"row": i, "field": field, "tier": x["tier"], "src": x.get("src", "UNAVAILABLE")}
def lx(key, lex):
    e = LEM[key]["lexicon"][lex][0]
    return {"row": key, "field": "lexicon.%s (%s)" % (lex, e["key"]), "tier": e["tier"], "src": e["src"]}
def rec(rid, field, text, toks, layer, verdict, fid=None):
    v = R[rid][field]
    assert (text in v) if isinstance(v, str) else (text in v), (rid, field, text[:60])
    for t in toks: assert t in WORD or t.startswith("rp:Rev.6.1") or t.startswith("sbl:Rev.6.1"), t
    return {"claim": {"field": field, "text": text}, "tokens": toks, "layer_rows": layer, "verdict": verdict, "finding_id": fid}
def fix(rid, field, old, new):
    v = R[rid][field]
    if isinstance(v, str): assert v.count(old) == 1, (rid, field, v.count(old), old[:80])
    else: assert v == old
    assert old != new
    return {"field": field, "old": old, "new": new}
def ch(step, result): return {"step": step, "result": result}
STEP = ["1 Splices", "2 Witness differences (§8 rule 10; C6)", "3 Numbering and the standing clause (§8 rules 1 and 11; C5, C10)",
        "4 The seam in Greek, from both sides", "5 Marks in both directions (§8 rule 9; C8)", "6 The versional face (§8 rules 10 and 13)",
        "7 Tiers on Greek claims (§8 rule 3; C9)", "8 Layer re-check (F-03)"]
