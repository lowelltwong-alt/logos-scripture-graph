import json, re
d = json.load(open("signs.json", encoding="utf-8")); SV = d["signed"]; k = lambda s: tuple(map(int, s.split(":"))); fmt = lambda v: "%s{%s}" % (v, " ; ".join(SV.get(v, [])) or "NO SIGN")
A, B, C, D = [], [], [], []
for i, x in enumerate(d["sentences"]):
    s = re.sub(r"\s*\((?:EXTRACTED|MEASURED|INFERRED|REPORTED|ASSUMED)[^)]*\)", "", x["s"]); a, b = [tuple(map(int, q)) for q in (re.findall(r"\.(\d+)\.(\d+)", x["span"]) * 2)[:2]]; x["t"] = s; x["i"] = i
    isl = re.search(r"sign(?:ed)? (?:sites?|verses?|places?|stands?|at|on)|[Ss]igns?:|[Ss]igns? (?:sites?|stand|at|on)", s)
    no = [v for v in x["refs"] if v not in SV]
    if isl and no: A.append((x, no))
    if re.search(r"sign sites?|[Ss]igns?:|the one sign|only sign", s): 
        left = [v for v in SV if a <= k(v) <= b and v not in x["refs"]]
        if left: B.append((x, left))
    if re.search(r"\b(?:on|over|around|beside|before|upon|under|at|for) (?:the |a |an |his |her |its |their )?[\"“A-Za-zΑ-ωἀ-῾]", s) and re.search(r"sign|site", s): C.append(x)
print("A verse named beside a sign word, no sign there:", len(A), "| B list leaves out a signed verse of the span:", len(B), "| C on/at/for a word:", len(C))
for x, no in A: print("A", x["row"], x["field"][:8], "|", x["t"][:330], "|| none at", no)
json.dump([x["i"] for x in C], open("C.json", "w")); json.dump([[x["i"], l] for x, l in B], open("B.json", "w"))
