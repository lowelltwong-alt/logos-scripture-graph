"""Figures only: what the harness put back after each compaction (record type, attachment type, file name, characters), and the size of each API reply. usage: after_compact.py REC.jsonl"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
on, n, seen = False, 0, {}
for i, l in enumerate(Path(sys.argv[1]).read_text(encoding="utf-8").splitlines(), 1):
    d = json.loads(l); m = d.get("message") or {}; u = m.get("usage") or {}
    if d.get("subtype") == "compact_boundary": on, n = True, 0; print("== compaction at line", i); continue
    if on and d.get("type") != "assistant" and n < 60:
        a = d.get("attachment") or {}; c = a.get("content"); f = c.get("file") if isinstance(c, dict) else None
        name = str(a.get("filename") or (f or {}).get("filePath") or "").replace("\\", "/").split("/")[-1]
        body = (f or {}).get("content") if f else None
        print(i, d.get("type"), a.get("type"), name, "chars", len(body) if isinstance(body, str) else len(json.dumps(a or m.get("content"), ensure_ascii=False)), "lines", (f or {}).get("numLines"), "of", (f or {}).get("totalLines")); n += 1
    elif d.get("type") == "assistant": on = False
    if m.get("id") and u: seen[m["id"]] = (i, (d.get("timestamp") or "")[11:19], u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("input_tokens", 0), u.get("output_tokens", 0))
print("replies", len(seen)); print(" ".join("%s:%d+%d" % (x[1][3:], x[2] // 1000, x[3]) for x in seen.values()))
