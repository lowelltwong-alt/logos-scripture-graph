"""How full a running or finished run's context is, from the usage numbers of its own record; and whether it was ever compacted. ctx.py AGENT..."""
import json, sys
from read_coverage_rev import TD
for a in sys.argv[1:]:
    f = next(TD.glob("agent-*%s*.jsonl" % a)); U = []; comp = 0; last = ""
    for l in f.read_text(encoding="utf-8", errors="replace").split("\n"):
        try: r = json.loads(l)
        except ValueError: continue
        u = (r.get("message") or {}).get("usage") if isinstance(r.get("message"), dict) else None
        if u: U.append(sum(u.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))); last = r.get("timestamp", "")
        if r.get("isCompactSummary") or r.get("subtype") == "compact_boundary": comp += 1
    drop = [(x, y) for x, y in zip(U, U[1:]) if y < x * .7 and x > 50000]
    print(a, "requests", len(U), "| context now", U[-1] if U else 0, "| largest", max(U or [0]), "| compactions", comp, "| sudden drops", drop, "| last", last)
