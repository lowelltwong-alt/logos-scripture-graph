import json, re, sys, unicodedata
from pathlib import Path
B = Path(sys.argv[1]) / "Matt"; W = {"rp": [], "sbl": []}
for l in (B / "lexical/matt_words.v1.jsonl").open(encoding="utf-8"):
    w = json.loads(l); W[w["witness"]].append((":".join(w["ref"].split(".")[1:]), w["token"], set(w["lexeme_keys"] or w["strongs"]["value"] or ()), (w.get("parse_code") or {}).get("value")))
def at(k, v): return " ".join(x[1] for x in W[k] if x[0] == v)
def lem(g): return {k: " ".join("%s(%s)" % (x[0], x[3]) for x in W[k] if g in x[2]) for k in W}
for v in ("1:22", "8:14", "9:23", "20:29", "19:2", "12:15", "18:21", "15:12", "26:50", "24:31", "27:11", "26:64"): print(v, "RP:", at("rp", v)[:150], "| SBL:", at("sbl", v)[:110])
for g in ("G2083", "G5028", "G1074"): print(g, lem(g))
def pair(a, b):
    for k in W: print(a, b, k, " ".join(x[0] for x, y in zip(W[k], W[k][1:]) if a in x[2] and b in y[2]))
pair("G5456", "G3173"); pair("G5119", "G4334")
P = json.load(open(B / "pmarks_Matt.json", encoding="utf-8")); print({k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in P.items()})
rp = (B / "Matt_rp.txt").read_text(encoding="utf-8").splitlines(); sb = (B / "Matt_sbl.txt").read_text(encoding="utf-8").splitlines()
for T, n in ((rp, "rp"), (sb, "sbl")): print(n, [l[:130] for l in T if re.search(r"\b26[.:]50\b", l)])
print("pilcrow lines 14:", [l[:22] for l in rp if re.search(r"\b14[.:](2[2-9]|3[0-6])\b", l) and "¶" in l])
