"""Corrections v7 = v6 + two rephrasings of ten-word runs that stood in four stories each. usage: mkc7.py V6 MERGED OUT"""
import json, re, sys
C = json.load(open(sys.argv[1], encoding="utf-8")); M = {k[-3:]: v for k, v in json.load(open(sys.argv[2], encoding="utf-8")).items()}; SPL = lambda s: [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]
new = {("173", 2, "each unsure of a break after 26:2"): "Before it saw our passages, each reader cut after 25:46 and read 26:1-26:5 together, and neither reader was sure of a break after 26:2: both marked it unsure.",
       ("113", 2, "the Fable reader was unsure at 17:18/17:19"): "In their own first divisions both readers did that, drawing 17:14-17:21 as one passage; the Fable reader marked 17:18/17:19 unsure, and the Sonnet reader 17:21/17:22."}
for (d, i, must), s in new.items():
    old = SPL(M[d]["story"])[i]; assert must in old, old
    C["corrections"].append({"decision": d, "field": "story", "old": old, "new": s, "sources": M[d]["sources"]["story"][i]})
C["why"] = C.get("why", "") + " Version 7: two more rephrasings for the same form rule."
json.dump(C, open(sys.argv[3], "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(len(C["corrections"]))
