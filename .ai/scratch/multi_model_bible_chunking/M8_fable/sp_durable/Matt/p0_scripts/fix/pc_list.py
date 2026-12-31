"""Sentences that list places of a quoted phrase or numbered word without a total word, where the same dictionary words stand at more places. usage: pc_list.py CLAIMS.json FLAG.json"""
import json, re, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); fl = json.load(open(sys.argv[2], encoding="utf-8")); seen = {(e["row"], e["sentence"]) for k in fl for e in fl[k]}
V = re.compile(r"\b(stands?|standing|recurs?|found|returns?|appears?|occurs?|comes|is|are|used|uses|runs|repeat\w*|heard|same)\b[^.;]{0,60}\b(at|in) (\d+:\d+)[^.;]*(,| and) (\d+:\d+)", re.I); n = 0
f = lambda s: set((s or "").split())
for e in d:
    if (e["row"], e["sentence"]) in seen or not V.search(e["sentence"]): continue
    R = f(e["refs"]); o = []
    for q in e["runs"]:
        a = (f(q["rp"]["lemma"]) | f(q["rp"]["loose"])) - R
        if a and len(a) <= 8 and len(q["greek"].split()) > 1: o.append("%s +%s" % (q["greek"][:40], " ".join(sorted(a))))
    for g, v in e["G"].items():
        a = f(v["rp"]) - R
        if a and len(a) <= 5: o.append("%s +%s" % (g, " ".join(sorted(a))))
    if o: n += 1; t = re.sub(r"\((?:MEASURED|EXTRACTED|INFERRED|REPORTED|ASSUMED)[^)]*\)|\b(rp|sbl|web):Matt\.", "", e["sentence"]); print("%s %s | %s | %s" % (e["row"][-3:], e["field"][:8], " ".join(t.split())[:300], "; ".join(o)[:200]))
print(n)
