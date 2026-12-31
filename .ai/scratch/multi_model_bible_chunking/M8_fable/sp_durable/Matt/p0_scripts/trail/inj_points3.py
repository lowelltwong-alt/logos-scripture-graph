"""Put, under each decision of a facts file, the story as it stands and the thin grades of the record reader (third writing: the row whole).
usage: inj_points3.py FACTS.md STORIES.json OUT.md WORKLIST.json (OUT create-only)"""
import json, re, sys
md = open(sys.argv[1], encoding="utf-8").read(); ST = {k[-3:]: v for k, v in json.load(open(sys.argv[2], encoding="utf-8")).items()}; P = {}
for o in json.load(open(sys.argv[4], encoding="utf-8")): P.setdefault(o["id"], []).append(o)
parts = re.split(r"(?m)^(?=## \d{3} \| )", md); out = [parts[0]]; n = 0
for b in parts[1:]:
    d = b[3:6]; s = ST[d]; add = ["", "**Story as it stands (written before N carried the row whole; it is not a source: check it against N and the facts above):**", ""]
    add += ["- reason: %s" % s["reason"], "- story: %s" % s["story"], "- would_change_it: %s" % s["would_change_it"], "- still_open: %s" % s["still_open"], ""]
    add += ["**Its sources, field by field, in sentence order:** %s" % json.dumps(s["sources"], ensure_ascii=False), ""]
    if P.get(d):
        n += 1; add += ["**Points the record readers raised about the reason (check each against the facts above; answer each in points.json):**", ""]
        for i, o in enumerate(P[d], 1): add.append("%d. The record reader says this is left out: the reason is thin -- Its reason: %s (it cites: %s)" % (i, o["why"].strip(), o["record"]))
        add.append("")
    out.append(b.rstrip("\n") + "\n" + "\n".join(add) + "\n")
open(sys.argv[3], "x", encoding="utf-8", newline="\n").write("".join(out)); print("decisions", len(parts) - 1, "with points", n, "points", sum(len(v) for v in P.values()))
