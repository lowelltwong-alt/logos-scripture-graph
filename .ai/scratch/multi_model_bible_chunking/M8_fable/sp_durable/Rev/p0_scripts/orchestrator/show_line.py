import json, sys
want = {int(x) for x in sys.argv[2].split(",")}
with open(sys.argv[1], encoding="utf-8") as f:
    for ln, l in enumerate(f):
        if ln in want:
            for b in json.loads(l)["message"]["content"]:
                if b.get("type") == "tool_use": print("#####", ln, b["name"]); print(b["input"].get("command", ""))
        if ln > max(want): break
