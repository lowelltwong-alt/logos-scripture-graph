"""Tokens per character of tool-result text, measured from a run's own usage: for consecutive API calls with no compaction between them, the context growth minus the previous output,
set against the tool-result characters that came back in between (only steps whose tool results are >= 20,000 chars, so wrapper tokens are small beside them). usage: tok_per_char.py NAME=AGENT.jsonl ..."""
import json, sys
for arg in sys.argv[1:]:
    n, p = arg.split("=", 1); calls, chars, seen = [], 0, set()
    for l in open(p, encoding="utf-8"):
        o = json.loads(l); m = o.get("message") or {}
        for c in (m.get("content") if isinstance(m.get("content"), list) else []):
            if c.get("type") == "tool_result": t = c.get("content"); chars += len("".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t))
        u = m.get("usage")
        if u and m.get("id") not in seen:
            seen.add(m.get("id")); calls.append((u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0), u.get("output_tokens", 0), chars)); chars = 0
    T = C = 0; k = 0
    for (c0, o0, _), (c1, _, ch) in zip(calls, calls[1:]):
        d = c1 - c0 - o0
        if ch >= 20000 and d > 0: T += d; C += ch; k += 1
    print(n, "steps", k, "tokens", T, "chars", C, "tokens per char %.3f" % (T / C if C else 0))
