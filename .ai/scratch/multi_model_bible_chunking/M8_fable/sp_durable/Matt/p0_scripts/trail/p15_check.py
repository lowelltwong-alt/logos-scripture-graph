"""P15 check: removing each ' (filed at V, P)' note from the new escalations gives the old text exactly; each note's verse lies outside the passage and its place word is right.
usage: p15_check.py OLD.json NEW.json ROWS.jsonl"""
import json, re, sys
A = {e["decision_id"]: e for e in json.load(open(sys.argv[1], encoding="utf-8"))["entries"]}; B = {e["decision_id"]: e for e in json.load(open(sys.argv[2], encoding="utf-8"))["entries"]}
R = [json.loads(l) for l in open(sys.argv[3], encoding="utf-8").read().split("\n") if l.strip()]; seq = [r["decision_id"] for r in R]
k = lambda v: tuple(int(x) for x in v.split(":"))  # noqa: E731
sp = {r["decision_id"]: [x.replace("Matt.", "").replace(".", ":", 1).replace(".", "") for x in r["span"].split("-")] for r in R}
NOTE = re.compile(r" \(filed at (\d+:\d+), (just before|before|just after|after) this passage\)"); n_ent = n_note = bad = 0; places = {}
for d in A:
    a, b = A[d]["escalation"], B[d]["escalation"]
    if a == b: continue
    n_ent += 1; notes = NOTE.findall(b); n_note += len(notes)
    if NOTE.sub("", b) != a: bad += 1; print("TEXT DIFFERS", d)
    s0, s1 = (k(x) for x in sp[d])
    for v, p in notes:
        places[p] = places.get(p, 0) + 1
        if s0 <= k(v) <= s1: bad += 1; print("INSIDE", d, v)
        if (p.endswith("before") and k(v) >= s0) or (p.endswith("after") and k(v) <= s1): bad += 1; print("SIDE", d, v, p)
print(json.dumps({"entries_changed": n_ent, "notes": n_note, "places": places, "bad": bad}))
