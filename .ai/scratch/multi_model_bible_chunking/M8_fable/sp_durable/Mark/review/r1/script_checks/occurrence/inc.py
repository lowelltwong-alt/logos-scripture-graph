"""Statements that list verses for a word when the word also stands elsewhere in Mark and the sentence gives no count and no 'only'."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); C = json.load(open(sys.argv[1], encoding="utf-8")); n = m = 0
for o in C:
    if o["k"] not in ("Strong's number", "measured, words only") or o["flags"] or not o.get("words"): continue
    q = re.sub(r"\s*\((INFERRED|EXTRACTED|MEASURED|REPORTED)[^)]*\)", "", o["s"]); W = o["words"]
    if o["how"] == "worked out": W = [w for w in W if w[1] <= 30]
    cited = set(re.findall(r"\d+:\d+", q.replace("Mark.", "").replace(".", ":") if "rp:" in q else q)); miss = []
    for x, a, b, c, d in W:
        rest = [v for v in b.split() if v.split("x")[0] not in cited]
        if rest: miss.append((x, a, len(rest), " ".join(rest)))
    if len(miss) < len(W) and o["how"] == "worked out": continue     # some word fits the list exactly
    if not miss: continue
    n += 1; print(o["row"], o["field"][:6], "|", q[:250], "|", " / ".join("%s RP%d also %s" % (x, a, r[:95]) for x, a, k, r in miss[:3]))
print(n)
