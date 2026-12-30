import sys; sys.path.insert(0, sys.argv[1]); from story_facts import *
tr = json.load(open("Luke/decision_trail/trial/disputes.trial6.json", encoding="utf-8")); EN = {x["decision_id"][-3:]: x for x in tr["entries"]}; miss = []
for i in D:
    for w, n in (("RS", "Sonnet"), ("RF", "Fable")):
        t = " ".join(p["view"] for p in EN[i]["positions"] if p["who"].startswith(n))
        for u in near(w, i):
            if u not in t: miss.append((i, w, u))
print("doubts the entry itself doesn't tell:", miss)
out = []
for i, e in D.items():
    r = R[i]; c = r["confidence"]
    if c == "high": continue
    s = [x for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes") for x in re.split(r"(?<=[.])\s+(?=[A-Z])", r[f]) if re.search(r"\b(confidence|graded?|medium)\b", x)]
    out.append("%s %s-%s %s | ROW: %s | OPEN: %s | SENT: %s" % (i, *E[i][:1], E[i][-1], c, " / ".join(re.sub(r" ?\((?:INFERRED|EXTRACTED|RP|WEB|SBLGNT)\)|(?:rp|web|sbl):Luke\.", "", x) for x in s) or "-", e["still_open"], ",".join(q["id"] for q in Q[i])))
open(sys.argv[1] + "/story_conf.txt", "w", encoding="utf-8").write("\n".join(out)); print(len(out), sum(map(len, out)), sum("ROW: -" in x for x in out))
