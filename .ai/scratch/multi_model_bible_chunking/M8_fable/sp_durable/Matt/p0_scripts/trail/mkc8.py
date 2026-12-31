"""Corrections v8 = v7 + 'the arbiter of this division' -> 'the judge' (the second writing avoided the word because the old form check wanted a J fact; a question the judge sent on now counts). usage: mkc8.py V7 MERGED OUT"""
import json, re, sys
C = json.load(open(sys.argv[1], encoding="utf-8")); M = {k[-3:]: v for k, v in json.load(open(sys.argv[2], encoding="utf-8")).items()}; SPL = lambda s: [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]; n = 0
for d, v in M.items():
    for f in ("reason", "story", "would_change_it", "still_open"):
        for i, s in enumerate(SPL(v[f])):
            if "arbiter" in s:
                new = re.sub(r"\b([Tt])he arbiter of (?:this|the) division\b", lambda m: m.group(1) + "he judge", s); new = re.sub(r"\b([Aa]n?|[Tt]he) arbiter\b", lambda m: ("T" if m.group(1)[0].isupper() else "t") + "he judge", new)
                assert "arbiter" not in new, s; C["corrections"].append({"decision": d, "field": f, "old": s, "new": new, "sources": v["sources"][f][i]}); n += 1; print(d, f, i, "|", new[:150])
C["why"] = C.get("why", "") + " Version 8: 'the arbiter of this division' named as the judge, %d sentences." % n
json.dump(C, open(sys.argv[3], "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(n, len(C["corrections"]))
