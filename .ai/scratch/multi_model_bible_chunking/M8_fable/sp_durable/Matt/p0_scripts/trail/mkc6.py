"""Corrections v6 = v5 + three rephrasings of a ten-word run that stood in six stories (form rule: more than three is red). Old sentences are taken from the merged file by position. usage: mkc6.py V5 MERGED OUT"""
import json, re, sys
C = json.load(open(sys.argv[1], encoding="utf-8")); M = {k[-3:]: v for k, v in json.load(open(sys.argv[2], encoding="utf-8")).items()}; SPL = lambda s: [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]
new = {("140", 3): "The Sonnet reader, having read the passage, let the boundary stand, called it close and named the longer passage a real alternative, noting that the break rests on the verdict of the hearers at 21:41 and the turn to Scripture at 21:42.",
       ("169", 2): "The writer weighed a cut at 25:25/25:26, where the master begins to speak; the Sonnet reader, once it had read the passage, called the boundary close, kept it and set that cut aside, because the answer of the master echoes the accusation and so the exchange belongs with its verdict.",
       ("179", 3): "When it had read the passage, the Sonnet reader judged the boundary close and kept it, on the paragraph marks of the Byzantine Greek text and WEB at 26:30, the change of place, and the vow that looks beyond the meal."}
for (d, i), s in new.items():
    old = SPL(M[d]["story"])[i]; assert "kept the boundary as close" in old, old
    C["corrections"].append({"decision": d, "field": "story", "old": old, "new": s, "sources": M[d]["sources"]["story"][i]})
C["why"] = C.get("why", "") + " Version 6: three rephrasings so that one ten-word run stands in no more than three stories."
json.dump(C, open(sys.argv[3], "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(len(C["corrections"]))
