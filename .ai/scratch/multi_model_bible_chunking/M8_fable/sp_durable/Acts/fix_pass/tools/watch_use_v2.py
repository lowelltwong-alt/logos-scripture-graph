"""Waits for a run and stops waiting when its own transcript shows more tokens than the limit. Prints figures only. It doesn't stop the run itself: the caller does that.
usage: watch_use.py AGENT.jsonl LIMIT MAX_SECONDS QUIET_SECONDS -> rc 7 over the limit, rc 0 the run ended, rc 5 time is up"""
import json, sys, time
from pathlib import Path
p, lim, most, quiet = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); t0 = time.time()
def look():
    seen, use, last, back = set(), 0, None, False
    for l in p.read_text(encoding="utf-8", errors="replace").splitlines():
        try: m = json.loads(l).get("message") or {}
        except ValueError: continue
        back = back or any(isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == "SubagentHandback" for b in (m.get("content") if isinstance(m.get("content"), list) else []))
        u = m.get("usage"); last = m.get("stop_reason") if m.get("role") == "assistant" else None
        if u and m.get("id") not in seen: seen.add(m.get("id")); use += sum(u.get(k, 0) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"))
    return use, "end_turn" if back else last
while True:
    use, last = look()
    if use > lim: print("OVER", use); sys.exit(7)
    if last == "end_turn" and time.time() - p.stat().st_mtime > quiet: print("ENDED", use); sys.exit(0)
    if time.time() - t0 > most: print("TIME UP", use); sys.exit(5)
    time.sleep(15)
