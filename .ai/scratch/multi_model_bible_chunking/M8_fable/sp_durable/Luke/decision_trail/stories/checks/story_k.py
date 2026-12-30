import sys; sys.path.insert(0, sys.argv[1]); from story_facts import *
n = 0
for i, e in D.items():
    for s in re.split(r"(?<=[.?!])\s+", e["story"]):
        m = re.search(r"\b(Sonnet|Fable) reader\b", s)
        if m and re.search(r"\b(said|named|noted|asked|found|thought|weighed|gave|pointed|argued|held|judged|because|since|on the ground)\b", s):
            w = {"Sonnet": "RS", "Fable": "RF"}[m[1]]; x = V[w][i]; n += 1; print(i, s[:300], "\n    <%s %s un %s> %s" % (w, x["closeness"], ",".join(near(w, i)), (x["strongest_rival"] + " // " + (x.get("note") or ""))[:360]))
print(n)
