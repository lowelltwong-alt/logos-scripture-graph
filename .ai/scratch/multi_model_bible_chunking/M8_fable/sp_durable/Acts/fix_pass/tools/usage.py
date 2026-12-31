"""Real token use of a run, summed from its own transcript (each API call's usage, counted once per message id): input, cache write, cache read, output; calls; tool-result chars; largest context.
usage: usage.py NAME=AGENT.jsonl ..."""
import json, sys
for arg in sys.argv[1:]:
    n, p = arg.split("=", 1); seen, U, ch, mx = set(), [0, 0, 0, 0], 0, 0
    for l in open(p, encoding="utf-8"):
        o = json.loads(l); m = o.get("message") or {}
        for c in (m.get("content") if isinstance(m.get("content"), list) else []):
            if c.get("type") == "tool_result": t = c.get("content"); ch += len("".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t))
        u = m.get("usage")
        if u and m.get("id") not in seen:
            seen.add(m.get("id")); v = [u.get("input_tokens", 0), u.get("cache_creation_input_tokens", 0), u.get("cache_read_input_tokens", 0), u.get("output_tokens", 0)]
            U = [a + b for a, b in zip(U, v)]; mx = max(mx, v[0] + v[1] + v[2])
    print(n, "calls", len(seen), "input", U[0], "cache_write", U[1], "cache_read", U[2], "output", U[3], "| all", sum(U), "| tool-result chars", ch, "| largest context", mx)
