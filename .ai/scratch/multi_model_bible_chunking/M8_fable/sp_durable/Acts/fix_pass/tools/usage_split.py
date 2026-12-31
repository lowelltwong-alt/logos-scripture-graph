"""Real token use of a run that holds two executions in one transcript, with the arithmetic of Matt/p0_scripts/trail/usage.py (11ae3dfbf1dc):
each API call's usage counted once per message id; input, cache write, cache read, output; calls; largest context. The transcript is split at
the last user message with text (a follow-up sent by message): before it is execution 1, from it on is execution 2.
usage: usage_split.py NAME=AGENT.jsonl ..."""
import json, sys
for arg in sys.argv[1:]:
    n, p = arg.split("=", 1); L = [json.loads(x) for x in open(p, encoding="utf-8") if x.strip()]; cut = None
    for i, o in enumerate(L):
        m = o.get("message") or {}; c = m.get("content")
        t = c if isinstance(c, str) else "".join(x.get("text", "") for x in (c or []) if isinstance(x, dict) and x.get("type") == "text")
        if o.get("type") == "user" and m.get("role") == "user" and t.strip(): cut = i
    for seg, part in (("e1", L[:cut]), ("e2", L[cut:])):
        seen, U, mx = set(), [0, 0, 0, 0], 0
        for o in part:
            m = o.get("message") or {}; u = m.get("usage")
            if u and m.get("id") not in seen:
                seen.add(m.get("id")); v = [u.get("input_tokens", 0), u.get("cache_creation_input_tokens", 0), u.get("cache_read_input_tokens", 0), u.get("output_tokens", 0)]
                U = [a + b for a, b in zip(U, v)]; mx = max(mx, v[0] + v[1] + v[2])
        print(n, seg, "calls", len(seen), "input", U[0], "cache_write", U[1], "cache_read", U[2], "output", U[3], "| all", sum(U), "| largest context", mx)
