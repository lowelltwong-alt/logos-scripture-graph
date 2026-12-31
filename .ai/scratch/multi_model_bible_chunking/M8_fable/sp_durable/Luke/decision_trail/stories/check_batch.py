"""Early check of one batch of hand-written trail stories against the rules of check_minimum_trail.py that can be checked before disputes.json exists. usage: check_batch.py b02.json ..."""
import json, re, sys
seen = {}
for p in sys.argv[1:]:
    D = json.load(open(p, encoding="utf-8")); bad = 0
    for k, e in D.items():
        n = len(re.findall(r"[.?!][\"”’)]*(?=\s|$)", e["story"])); w = len(re.findall(r"[^\W\d_]+", e["reason"])); P = []
        if not 4 <= n <= 8: P.append("%d sentences" % n)
        if w < 12 or not re.search(r"\d+:\d+", e["reason"]): P.append("reason")
        if set(e) != {"reason", "story", "would_change_it", "still_open"} or not all(e.values()): P.append("fields")
        if re.search(r"M8-|\bR[SF]\b|\bS\d\d\b|\bG\d{4}|\bP\d\d?\b|[Ͱ-Ͽἀ-῿“”\"]", " ".join(e.values())): P.append("label, Greek or quotation")
        for f in ("reason", "story"):
            if seen.setdefault(e[f], k) != k: P.append("same " + f)
        if P: bad += 1; print(p[-8:], k, P)
    print(p[-8:], len(D), "entries", bad, "to mend")
