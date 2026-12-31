"""Print each Bash command a lane ran (one line each, cut to N characters), from its agent record; each tool_use id once. For landing checks of the read-whole rule:
what a pipe, head or grep ran on. usage: show_bash.py RECORD.jsonl [N]"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8"); n = int(sys.argv[2]) if len(sys.argv) > 2 else 240; seen = set()
for l in open(sys.argv[1], encoding="utf-8"):
    try: d = json.loads(l)
    except ValueError: continue
    c = (d.get("message") or {}).get("content")
    for b in c if isinstance(c, list) else []:
        if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == "Bash" and b.get("id") not in seen:
            seen.add(b.get("id")); print(" ".join(str(b.get("input", {}).get("command", "")).split())[:n])
