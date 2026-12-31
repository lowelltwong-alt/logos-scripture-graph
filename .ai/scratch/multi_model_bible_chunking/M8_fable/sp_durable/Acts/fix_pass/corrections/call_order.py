"""call_order.py RECORD.jsonl : figures only. One line for each tool call of a reader: its number, its time, the tool, and the names of the files its input points to (no content)."""
import json, re, sys
n = 0
for line in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(line); m = r.get("message") or {}
    if r.get("type") != "assistant" or not isinstance(m.get("content"), list): continue
    for c in m["content"]:
        if c.get("type") != "tool_use": continue
        n += 1; i = c.get("input") or {}; t = i.get("file_path") or i.get("command") or json.dumps(i); f = []
        for x in re.findall(r"[\w.\-]+\.(?:json|jsonl|md|txt|py|output)\b", t):
            if x not in f: f.append(x)
        print(n, str(r.get("timestamp"))[11:19], c["name"], f"o{i['offset']}+{i.get('limit')}" if i.get("offset") else "", " ".join(f)[:150])
