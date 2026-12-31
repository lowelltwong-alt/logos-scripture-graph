"""Every grade a story names, beside the grade of its row now and before. usage: grades.py ROWS_NOW ROWS_FIRST STORIES.json ..."""
import json, re, sys
L = lambda p: {json.loads(l)["decision_id"][-3:]: json.loads(l) for l in open(p, encoding="utf-8")}; N, F = L(sys.argv[1]), L(sys.argv[2]); n = bad = 0; odd = []
G = re.compile(r"\b(medium[- _]low|medium|high|low)\b(?!er|-)")
for p in sys.argv[3:]:
    for k, d in json.load(open(p, encoding="utf-8")).items():
        for f in ("reason", "story", "would_change_it", "still_open"):
            for s in re.split(r"(?<=[.!?]) (?=[A-Z])", d[f]):
                if not re.search(r"confidence|grade", s, re.I): 
                    if re.search(r"\b(medium|low)\b", s): odd.append((k, f, s[:160]))
                    continue
                for g in G.findall(s):
                    n += 1; g = re.sub("[- ]", "_", g)
                    if g != N[k]["confidence"]: bad += 1; print("LOOK", k, f, "says", g, "| now", N[k]["confidence"], "| first", F.get(k, {}).get("confidence"), "|", s[:230])
        st = d["still_open"]
        if N[k]["confidence"] != "high" and not re.search(N[k]["confidence"].replace("_", "[- ]"), st): print("NOT NAMED", k, N[k]["confidence"], "|", st[:200])
print(n, "grades named,", bad, "to look at;", len(odd), "other uses:", odd[:8])
