"""Corrections v10 on the third writing, one correction per sentence, against the writers' own text (it replaces v9, which is kept):
(1) what the row as it stands now (fact N) says was told as if the passage of the text said it: 'the passage as it (now) stands' -> 'our division as it (now) stands',
    'as the passage now stands says' -> 'as our division now says', 'the passage itself' -> 'our division itself' (each such sentence must cite N);
    'from the passage itself' -> 'from the record of this passage' (our side's own questions, fact Q);
(2) 093: still_open left out the second rival and the length note that N gives; one sentence added from N.  usage: mkc10.py MERGED_RAW OUT (create-only)"""
import json, re, sys
M = {k[-3:]: v for k, v in json.load(open(sys.argv[1], encoding="utf-8")).items()}; SPL = lambda s: [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]; C = []
R = [(re.compile(r"\bfrom the passage itself\b"), "from the record of this passage", "Q"), (re.compile(r"\bas the passage now stands says\b"), "as our division now says", "N"),
     (re.compile(r"\b([Tt])he passage as it (now )?stands"), lambda m: ("O" if m.group(1) == "T" else "o") + "ur division as it " + (m.group(2) or "") + "stands", "N"),
     (re.compile(r"\b([Tt])he passage itself\b"), lambda m: ("O" if m.group(1) == "T" else "o") + "ur division itself", "N")]
for d, v in M.items():
    for f in ("reason", "story", "would_change_it", "still_open"):
        ss = SPL(v[f]); src = v["sources"].get(f) or []
        for i, s in enumerate(ss):
            new = s
            for rx, to, need in R:
                if rx.search(new): assert len(ss) == len(src) and need in src[i], (d, f, i, need, src[i] if i < len(src) else None); new = rx.sub(to, new)
            if new != s: C.append({"decision": d, "field": f, "old": s, "new": new, "sources": src[i]})
C.append({"decision": "093", "field": "still_open", "after_last": True, "sources": ["N"], "new": "Our division as it now stands also names a second rival that runs the passage on to 14:23, where Jesus himself sends the crowds away as the disciples asked at 14:15, and sets it aside because 14:22 begins the crossing of the sea that runs to 14:33; it notes too that the passage is one verse longer than the length aimed at."})
json.dump({"schema": "story_corrections.v1", "why": "Version 10, on the third writing (T1 e3, T2 e3, T3 e5); it replaces version 9. %d sentences told what the row as it stands now (fact N) says, or what our side asked from the record of the passage (fact Q), as if the passage of the text said it; each now names our division or its record. One sentence added to 093 from N: the second rival and the length note." % (len(C) - 1), "corrections": C}, open(sys.argv[2], "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(len(C), "corrections in", len({c["decision"] for c in C}), "decisions")
