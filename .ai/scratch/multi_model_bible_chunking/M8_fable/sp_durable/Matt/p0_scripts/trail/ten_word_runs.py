"""Every ten-word run that stands in more than three stories or reasons, as check_stories counts them (story and reason fields). usage: runs.py MERGED.json"""
import json, re, sys
M = json.load(open(sys.argv[1], encoding="utf-8")); runs = {}
norm = lambda s: " ".join(re.findall(r"[a-z]+", s.lower()))  # noqa: E731
for k, v in M.items():
    for f in ("reason", "story"):
        w = norm(v[f]).split()
        for q in range(len(w) - 9): runs.setdefault(" ".join(w[q:q + 10]), set()).add(k[-3:])
rep = sorted(((len(v), k, sorted(v)) for k, v in runs.items() if len(v) > 3), reverse=True)
grp = {}
for n, k, ids in rep: grp.setdefault(tuple(ids), []).append(k)
for ids, ks in grp.items(): print(len(ids), ids, "|", ks[0], "| +%d overlapping runs" % (len(ks) - 1))
