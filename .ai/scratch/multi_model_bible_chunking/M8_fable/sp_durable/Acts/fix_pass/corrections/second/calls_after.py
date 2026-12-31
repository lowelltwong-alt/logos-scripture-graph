"""calls_after.py AGENT.jsonl ASKED_AT : each tool call after the question, whole input, and the size and error mark of its result (no result text)"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
for l in open(sys.argv[1], encoding="utf-8"):
    o = json.loads(l)
    if o.get("timestamp", "") < sys.argv[2]: continue
    c = (o.get("message") or {}).get("content")
    for b in c if isinstance(c, list) else []:
        if b.get("type") == "tool_use": print(o["timestamp"], b["name"], json.dumps(b["input"], ensure_ascii=False)[:700] if b["name"] != "SubagentHandback" else "(hand-back)")
        if b.get("type") == "tool_result":
            t = b.get("content"); t = "".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t); print("   result chars", len(t), "error", b.get("is_error"))
