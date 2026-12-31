"""Claims whose number or whose 'only' fits the exact form and not every form of the same dictionary words. usage: pc_form.py CLAIMS.json"""
import json, re, sys
exec(open("pc_flag.py", encoding="utf-8").read().split("d = json.load")[0].split('"""', 2)[2]) if False else None
d = json.load(open(sys.argv[1], encoding="utf-8")); f = lambda s: (s or "").split()
NW = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen".split())}
NUM = "|".join(list(NW) + [r"\d+"]); C = re.compile(r"\b(%s) (?:times|uses|places|verses|occurrences|instances)\b|\b(once|twice)\b|\b(only|nowhere else|no other|alone|those two|those 2)\b" % NUM, re.I)
n = 0
for e in d:
    t = re.sub(r"\((?:MEASURED|EXTRACTED|INFERRED|REPORTED|ASSUMED)[^)]*\)", "", e["sentence"]); m = C.findall(t)
    if not m: continue
    for q in e["runs"]:
        for k in ("rp", "sbl"):
            a, b = f(q[k]["form"]), sorted(set(f(q[k]["lemma"])) | set(f(q[k]["loose"])), key=lambda v: tuple(map(int, v.split(":"))))
            if len(set(a)) == len(b) or not a: continue
            cnt = {NW.get(x[0].lower(), int(x[0]) if x[0].isdigit() else None) for x in m if x[0]} | {{"once": 1, "twice": 2}[x[1].lower()] for x in m if x[1]}
            if len(a) in cnt or any(x[2] for x in m):
                n += 1; print("%s %s | %s | [%s %s] form %s | all forms %s" % (e["row"][-3:], e["field"][:12], " ".join(re.sub(r"\b(rp|sbl|web):Matt\.", "", t).split())[:330], k, q["greek"][:40], " ".join(a[:12]), " ".join(b[:14]) + (" ..(%d)" % len(b) if len(b) > 14 else "")))
print(n)
