"""figures only: last context, largest context, compactions, models of each reader's run record"""
import json, sys, collections
for a in sys.argv[2:]:
    n, i = a.split("="); last = big = comp = 0; m = collections.Counter()
    for ln in open("%s/agent-%s.jsonl" % (sys.argv[1], i), encoding="utf-8"):
        if not ln.strip(): continue
        o = json.loads(ln)
        if o.get("isCompactSummary") or o.get("subtype") == "compact_boundary": comp += 1
        g = o.get("message") or {}; u = g.get("usage") or {}
        if o.get("type") == "assistant" and u:
            c = u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("output_tokens", 0)
            if c: last = c; big = max(big, c); m[g.get("model")] += 1
    print(n, last, big, comp, dict(m))
