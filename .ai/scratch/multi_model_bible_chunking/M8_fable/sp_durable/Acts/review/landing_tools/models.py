import collections, json, re, sys
m = collections.Counter(); inline = []; comp = 0; n = 0
for l in open(sys.argv[1], encoding="utf-8"):
    try: d = json.loads(l)
    except ValueError: continue
    x = d.get("message") or {}
    if x.get("model"): m[x["model"]] += 1
    comp += bool(d.get("isCompactSummary"))
    for b in x.get("content") if isinstance(x.get("content"), list) else []:
        if isinstance(b, dict) and b.get("type") == "tool_use":
            n += 1; c = str((b.get("input") or {}).get("command", ""))
            if re.search(r"\bpython3?\b(?!\S*\.py)", re.sub(r"\S*run_py\.sh", "", c)): inline.append(c[:160])
print(json.dumps({"models": m, "tool_calls": n, "compact_summaries": comp, "python_typed": inline[:5]}))
