import collections, json, re, sys
c, mod, bad, comp = collections.Counter(), collections.Counter(), [], 0; n = 0
for l in open(sys.argv[1], encoding="utf-8"):
    try: m = json.loads(l)
    except ValueError: continue
    g = m.get("message") or {}; mod[g.get("model")] += 1 if g.get("role") == "assistant" else 0; comp += bool(m.get("isCompactSummary")) or "compact_boundary" in str(m.get("subtype"))
    for b in g.get("content") if isinstance(g.get("content"), list) else []:
        if b.get("type") == "tool_use":
            c[b["name"]] += 1; s = json.dumps(b["input"], ensure_ascii=False); q = b["input"].get("command", "")
            if b["name"] in ("Glob", "Grep") or re.search(r"(^|[;&|]\s*)(ls|find|dir|git|tree)\b|python[^|;&]* -c |python[^|;&]* - |rm -|subagents|\.output|[^\\]\*\.(json|md|txt|py)", q): bad.append((b["name"], q[:200] or s[:200]))
print(dict(c), {k: v for k, v in mod.items() if v}, "compactions", comp, "| to look at:", len(bad)); [print("  ", x) for x in bad[:12]]
