import json, re, sys
from collections import Counter
M = json.load(open(sys.argv[1], encoding="utf-8")); SPL = lambda s: [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]; c = Counter(); noN = []
P = re.compile(r"(?:\b(?:as|from|of|by)\s+)?the (?:record of (?:the|this|our) )?(?:passage|division) (?:itself|now stands|as it (?:now )?stands)(?:\s+\w+)?", re.I)
for k, v in M.items():
    for f in ("reason", "story", "would_change_it", "still_open"):
        ss = SPL(v[f]); src = v["sources"].get(f) or []
        for i, s in enumerate(ss):
            for m in P.finditer(s):
                c[m.group(0).lower()] += 1
                if not (len(ss) == len(src) and "N" in src[i]): noN.append((k[-3:], f, i, m.group(0)))
print(sum(c.values()), c.most_common(20)); print("without N:", noN[:10], len(noN))
