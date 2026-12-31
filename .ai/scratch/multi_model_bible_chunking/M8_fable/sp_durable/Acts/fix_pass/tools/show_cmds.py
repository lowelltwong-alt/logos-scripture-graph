"""Print only the shell commands of one run that name the lookup script (no results, no other text). Usage: show_cmds.py AGENT.jsonl"""
import json, sys
n = 0
for line in open(sys.argv[1], encoding="utf-8"):
    if not line.strip():
        continue
    m = json.loads(line).get("message") or {}
    c = m.get("content")
    if m.get("role") != "assistant" or not isinstance(c, list):
        continue
    for b in c:
        if b.get("type") == "tool_use":
            n += 1
            s = json.dumps(b.get("input"), ensure_ascii=False)
            if "show_decision" in s:
                print(f"--- call {n} {b.get('name')} ({len(s)} characters)")
                print((b["input"].get("command") or s)[:1300])
