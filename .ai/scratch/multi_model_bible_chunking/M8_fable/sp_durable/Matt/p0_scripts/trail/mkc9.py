"""Corrections v9 on the third writing: 'the passage as it (now) stands' -> "our division as it (now) stands" wherever the sentence reports what N (the row as it stands now) says.
A passage of the text does not say, add or call anything; the row does. Refuses a sentence that does not cite N. usage: mkc9.py MERGED OUT (create-only)"""
import json, re, sys
M = {k[-3:]: v for k, v in json.load(open(sys.argv[1], encoding="utf-8")).items()}; SPL = lambda s: [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]; P = re.compile(r"\b([Tt])he passage as it (now )?stands"); C = []
for d, v in M.items():
    for f in ("reason", "story", "would_change_it", "still_open"):
        ss = SPL(v[f])
        for i, s in enumerate(ss):
            if P.search(s):
                assert len(ss) == len(v["sources"][f]) and "N" in v["sources"][f][i], (d, f, i); C.append({"decision": d, "field": f, "old": s, "new": P.sub(lambda m: ("O" if m.group(1) == "T" else "o") + "ur division as it " + (m.group(2) or "") + "stands", s), "sources": v["sources"][f][i]})
json.dump({"schema": "story_corrections.v1", "why": "Version 9, on the third writing (T1 e3, T2 e3, T3 e5): %d sentences said 'the passage as it now stands' for what the row as it stands now (fact N) says; a passage of the text says nothing of the kind, so each now names our division (the word the stories may not use for it is banned as working jargon)." % len(C), "corrections": C}, open(sys.argv[2], "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(len(C), "in", len({c["decision"] for c in C}))
