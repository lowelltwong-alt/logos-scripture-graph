"""Sort the place claims. A = total or exclusive wording with Greek or a Strong's number whose dictionary-word places are not all named; B = total wording and neither Greek nor a number (needs a reader); the rest is not a total claim.
usage: pc_flag.py CLAIMS.json OUT.json"""
import json, re, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); f = lambda s: {tuple(map(int, x.split(":"))) for x in (s or "").split()}
NUM = r"(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|\d+)"
TOT = re.compile(r"\bonly\b|\bonce\b|\btwice\b|\bthrice\b|\b%s (?:times|uses|places|verses|occurrences|instances)\b|\bnowhere\b|\bno other\b|\bnot elsewhere\b|\belsewhere\b|\balone\b|\bfirst (?:use|time|occurrence|of)\b|\blast (?:use|time|occurrence|of)\b|\bnext (?:use|stands|occur)|\ball (?:its|the|%s)\b|\bevery (?:use|other|time|occurrence)\b|\bboth (?:uses|times|places)\b|\buse %s of\b|\bnever\b|\buntil\b|\bnot (?:used|found) again\b|\bother uses?\b|\bearlier uses?\b|\blater uses?\b|\balso (?:at|in|stands)\b" % (NUM, NUM, NUM), re.I)
WN = {w: str(i) for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen".split())}
A, B, n = [], [], 0; okn = 0
for e in d:
    if e["field"].startswith(("parent", "unit_type", "confidence")) and False: continue
    if not TOT.search(e["sentence"]): continue
    n += 1; R = f(e["refs"]) | {(c, v) for c, v in [tuple(map(int, x)) for x in re.findall(r"(\d+)\.(\d+)", e["span"])]}; N = {WN.get(x.lower(), x) for x in re.findall(r"\b(?:%s)\b" % NUM, e["sentence"], re.I)} | ({"1"} if re.search(r"\bonce\b", e["sentence"]) else set()) | ({"2"} if "twice" in e["sentence"] else set()); own = [int(x) for x in re.findall(r"\d+", e["span"])]; miss = []
    for q in e["runs"]:
        for k in ("rp", "sbl"):
            m = (f(q[k]["lemma"]) | f(q[k]["loose"])) - R
            if m and {str(len((q[k]["loose"] or "").split())), str(len((q[k]["lemma"] or "").split()))} & N: okn += 1; continue
            if m and len(q["greek"].split()) >= 1: miss.append([q["greek"][:60], k, " ".join("%d:%d" % v for v in sorted(m)) if len(m) < 25 else "%d more places" % len(m), "form " + q[k]["form"]])
    for g, v in e["G"].items():
        for k in ("rp", "sbl"):
            m = f(v[k]) - R
            if m and {str(len(v[k].split())), str(len(v["rp"].split()))} & N: okn += 1; continue
            if m: miss.append([g, k, " ".join("%d:%d" % x for x in sorted(m)) if len(m) < 25 else "%d more places" % len(m), "total %d" % len(v[k].split())])
    if e["runs"] or e["G"]:
        if miss: A.append({**{k: e[k] for k in ("row", "span", "field", "sentence", "refs")}, "not_named": miss})
    else: B.append({k: e[k] for k in ("row", "span", "field", "sentence", "refs")})
json.dump({"A": A, "B": B}, open(sys.argv[2], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print("counts that agree", okn, "total wording", n, "| A", len(A), "rows", len({x["row"] for x in A}), "| B", len(B), "rows", len({x["row"] for x in B}), "| chars A", sum(len(x["sentence"]) for x in A), "B", sum(len(x["sentence"]) for x in B))
