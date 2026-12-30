import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); C = json.load(open(sys.argv[1], encoding="utf-8")); inc = open(sys.argv[2], encoding="utf-8").read(); w = sys.argv[3]
strip = lambda s: re.sub(r"\s*\((INFERRED|EXTRACTED|MEASURED|REPORTED)[^)]*\)", "", s)
for o in C:
    if o.get("how") is None or o["flags"]: continue
    q = strip(o["s"]); W = sorted(o["words"], key=lambda x: x[1]); tag = " / ".join("%s %d[%s]" % (x, a, b[:42]) for x, a, b, c, d in W[:2])
    if w == "refs" and o["k"] == "evidence ref": print(o["row"], q[:88], "|", tag[:90])
    if w == "meas" and o["k"] in ("measured, words only", "Strong's number") and q[:120] not in inc: print(o["row"], o["field"][:5], "|", q[:235], "|", tag[:110] if o["how"] != "number" else "")
    if w == "oth" and o["k"] in ("only/once wording", "other with a verse") and re.search(r"(?i)\b(word|verb|noun|name|phrase|formula|adverb|pronoun|stem|refrain|participle|question|clause|same|again|return|recur|repeat|only|alone|never|no other|nowhere)", q): print(o["row"], o["field"][:5], "|", q[:215], "|", tag[:60])
