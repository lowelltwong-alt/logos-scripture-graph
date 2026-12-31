"""Which background commands did a reader start, and which .output files did it open? Prints task ids and the parts of its own commands that name one; no tool results. usage: REC.jsonl"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); n = 0; started, opened, seen = [], [], set()
for line in open(sys.argv[1], encoding="utf-8"):
    d = json.loads(line); c = (d.get("message") or {}).get("content")
    for x in c if isinstance(c, list) else []:
        if x.get("type") == "tool_use" and x["id"] not in seen:
            seen.add(x["id"]); n += 1; s = json.dumps(x["input"], ensure_ascii=False)
            if ".output" in s: opened.append((n, x["name"], sorted(set(re.findall(r"[\w-]+\.output", s))), s[:230]))
        if x.get("type") == "tool_result":
            t = json.dumps(x.get("content"), ensure_ascii=False)
            for m in re.findall(r"background \(?(?:with )?ID: (\w+)", t): started.append((n, m))
print("tool calls", n, "| background commands started", started)
for o in opened: print(o)
