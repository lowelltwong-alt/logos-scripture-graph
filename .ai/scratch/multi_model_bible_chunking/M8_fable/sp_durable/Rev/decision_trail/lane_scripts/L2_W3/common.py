# -*- coding: utf-8 -*-
"""Shared loaders for the L2 W3 lane scripts (read-only on pinned inputs)."""
import json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W3"
WORK = os.path.join(OUT, "work")
sys.path.insert(0, os.path.join(SP, r"Rev\tools"))
import rev_lib
skel = getattr(rev_lib, "skeleton", None) or sys.modules["greek_lib"].skeleton
W = rev_lib.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
rows = [json.loads(l) for l in open(os.path.join(WORK, "W3_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
ROW = {r["decision_id"]: r for r in rows}
words = {}; lem = {}
with open(os.path.join(SP, r"Rev\review\extracts\W3_word_study.v1.jsonl"), encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0: continue
        o = json.loads(line)
        if "id" in o: words[o["id"]] = o
        else: lem[o["key"]] = o

def claim_text(row, field, a, b):
    v = ROW[row][field]
    cands = [v] if isinstance(v, str) else list(v)
    for s in cands:
        i = s.find(a)
        while i >= 0:
            if b is None: return s[i:i + len(a)]
            j = s.find(b, i + len(a))
            if j >= 0: return s[i:j + len(b)]
            i = s.find(a, i + 1)
    raise KeyError("claim text not found: %s %s %r" % (row, field, a))

def find_tok(spec):
    wit, ref, form = spec.split(" ", 2)
    c, v = ref.split(".")
    pre = "%s:Rev.%s.%s:" % (wit, c, v); k = skel(form).strip()
    hits = [w for i, w in words.items() if i.startswith(pre) and skel(w["token"]).strip() == k]
    hits.sort(key=lambda w: w["index"])
    if not hits: raise KeyError("token not found: " + spec)
    return hits[0]

def tbesg_gloss(key):
    L = lem.get(key)
    if not L: return None
    out = []
    for e in (L.get("lexicon") or {}).get("tbesg") or []:
        p = e.get("text", "").split("\t")
        out.append({"gloss": p[6] if len(p) > 6 else None, "tier": e.get("tier"), "src": e.get("src"), "key": e.get("key")})
    return out
