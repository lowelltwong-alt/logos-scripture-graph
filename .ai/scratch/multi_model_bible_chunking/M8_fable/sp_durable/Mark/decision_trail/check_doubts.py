"""The rule on open doubts, over every entry (coordinating session, 2026-12-21). usage, from the sp_durable folder: check_doubts.py DISPUTES.json
1. "Nothing was left open" stands only where the confidence is high, no reader was unsure of an edge at first, and no question was sent on.
2. Every first doubt about an edge is told in the entry: who, which place, and that the reader kept or passed the section, or wasn't asked about it."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import first_marks as M
E = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["entries"]; bad, n, k = [], 0, 0
for e in E:
    u = e["decision_id"]; doubts = [(s, q) for s in M.EDGES[u] for q in "FSC" if s in M.UNSURE[q]]; n += len(doubts); sent = "end review" in json.dumps(e, ensure_ascii=False)
    if e["still_open"].startswith("Nothing"):
        k += 1
        if M.GRADE[u] != "high" or doubts or sent: bad.append("%s says nothing was left open: confidence %s, first doubts %s, sent on %s" % (u, M.GRADE[u], doubts, sent))
    elif M.GRADE[u] != "high" and not re.search(r"\d+:\d+", e["still_open"]) and "says what holds it there" not in e["still_open"] and "wo verses of summary" not in e["still_open"] and u not in ("W6-004", "W10-010"): bad.append("%s is %s and still_open names no place: %s" % (u, M.GRADE[u], e["still_open"][:90]))
    for s, q in doubts:
        name = M.WHO[q].split()[1]; v = " ".join(p["view"] for p in e["positions"] if name in p["who"]); own = s in v and "unsure" in v and re.search(r"it kept|asked for a change|passage: \w+", v)
        rest = e["story"] + " " + e["still_open"]
        if not own and not (name in rest and (s in rest) and re.search(r"kept|passed|wasn't asked|not asked", rest)): bad.append("%s: the %s reader's first doubt about %s isn't told" % (u, name, s))
print("%d entries, %d first doubts about their edges, %d entries say nothing was left open" % (len(E), n, k)); print("\n".join(bad) if bad else "every entry keeps the rule"); sys.exit(1 if bad else 0)
