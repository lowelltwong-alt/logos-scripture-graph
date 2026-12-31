"""compacted.py AGENTS_DIR LATER_DIR K=ID... : figures only. Did the reader's context get compacted between the question and the answer?"""
import json, sys, os
ad, ld = sys.argv[1:3]
for a in sys.argv[3:]:
    k, i = a.split("="); asked = open(os.path.join(ld, "asked_at_" + k)).read().strip(); before = []; after = []; marks = []
    for l in open(os.path.join(ad, f"agent-{i}.jsonl"), encoding="utf-8"):
        o = json.loads(l); ts = o.get("timestamp", ""); m = o.get("message") or {}; u = m.get("usage")
        if (o.get("subtype") or "").startswith("compact") or o.get("isCompactSummary"): marks.append(ts)
        if u: (before if ts < asked else after).append(u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0))
    print(k, "asked", asked, "| last context before", before[-1] if before else None, "| contexts after", list(dict.fromkeys(after)), "| compaction marks after asking", [t for t in marks if t >= asked])
