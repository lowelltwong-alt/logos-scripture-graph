"""List would_change_it fields that state no condition: no word among if / were / had / without / should / unless / once / would (case-insensitive),
and not UNAVAILABLE. A candidate list for a ruling, not a verdict. usage: scan_wci.py STORIES.json [...]"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
C = re.compile(r"\b(if|were|had|without|should|unless|once|would)\b", re.I)
for p in sys.argv[1:]:
    d = json.load(open(p, encoding="utf-8")); hit = []
    for k, v in d.items():
        w = v.get("would_change_it")
        if isinstance(w, str) and w != "UNAVAILABLE" and not C.search(w): hit.append(k[-3:])
    print(p.rsplit("/", 1)[-1], "entries", len(d), "UNAVAILABLE", sum(v.get("would_change_it") == "UNAVAILABLE" for v in d.values()), "no-condition", len(hit), hit)
