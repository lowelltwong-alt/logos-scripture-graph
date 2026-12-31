"""Put, under each decision of a facts file, the earlier story and the points the record readers raised about it (second writing).
usage: inj_points.py FACTS.md STORIES.json OUT.md WORKLIST.json [WORKLIST...] (OUT create-only). Prints how many decisions carry points."""
import json, re, sys
md = open(sys.argv[1], encoding="utf-8").read(); ST = {k[-3:]: v for k, v in json.load(open(sys.argv[2], encoding="utf-8")).items()}
P = {}
for p in sys.argv[4:]:
    for o in json.load(open(p, encoding="utf-8")):
        if o["part"] == "story": P.setdefault(o["id"], []).append(o)
parts = re.split(r"(?m)^(?=## \d{3} \| )", md); out = [parts[0]]; n = 0
for b in parts[1:]:
    d = b[3:6]; s = ST[d]; add = ["", "**Earlier story (written before the record check; it is not a source: check it, do not copy it):**", ""]
    add += ["- reason: %s" % s["reason"], "- story: %s" % s["story"], "- would_change_it: %s" % s["would_change_it"], "- still_open: %s" % s["still_open"], ""]
    if P.get(d):
        n += 1; add += ["**Points the record readers raised about the earlier story (check each against the facts above; answer each in points.json):**", ""]
        for i, o in enumerate(P[d], 1):
            add.append("%d. The record reader says this %s: %s -- Its reason: %s (it cites: %s)" % (i, "is false" if o["kind"] == "false" else "is left out", o["text"].strip() or "(no sentence named)", o["why"].strip(), o["record"]))
        add.append("")
    out.append(b.rstrip("\n") + "\n" + "\n".join(add) + "\n")
open(sys.argv[3], "x", encoding="utf-8", newline="\n").write("".join(out)); print("decisions", len(parts) - 1, "with points", n, "points", sum(len(v) for k, v in P.items()))
