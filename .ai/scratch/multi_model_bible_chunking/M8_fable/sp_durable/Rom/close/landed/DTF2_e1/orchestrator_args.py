import json, re
r = json.load(open("land_check.json", encoding="utf-8"))
T = r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\8630de85-4b08-4408-acf2-ccbe763580e7\subagents\agent-aeba531111f80e7ed.jsonl"
for l in open(T, encoding="utf-8"):
    c = (json.loads(l).get("message") or {}).get("content")
    for b in c if isinstance(c, list) else []:
        if b.get("type") == "tool_use" and "show_decision" in (b["input"].get("command") or ""):
            s = b["input"]["command"]; print("ARGS", re.findall(r"--(?:help|hardest \S+|book \S+|unit \S+|trail|full|find \S+)", s), "| pipe/filter:", bool(re.search(r"\|\s*(Select|Where|head|tail|grep|Out-String -Width)|Select-Object -First|Select-String", s)))
