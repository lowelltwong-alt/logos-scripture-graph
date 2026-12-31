import json, sys, statistics
from pathlib import Path
td = Path(sys.argv[1])
print("lane        reqs  out_k  out/req_median  out/req_max  thinking_blocks  thinking_kchars  tooluse_kchars  text_kchars  write_calls  bash_calls")
for spec in sys.argv[2:]:
    name, a = spec.split(":")
    fs = [p for p in td.iterdir() if a in p.name and p.suffix == ".jsonl"]
    if not fs: print(name, "no file"); continue
    use = {}; th = thc = tu = tx = wr = ba = 0; ids = set()
    for ln in fs[0].open(encoding="utf-8"):
        try: o = json.loads(ln)
        except Exception: continue
        m = o.get("message") or {}
        if m.get("usage") and m.get("id"): use[m["id"]] = m["usage"].get("output_tokens", 0)
        if o.get("type") == "assistant" and isinstance(m.get("content"), list):
            for c in m["content"]:
                if not isinstance(c, dict): continue
                k = (m.get("id"), c.get("type"), c.get("id") or len(json.dumps(c, ensure_ascii=False)))
                if k in ids: continue
                ids.add(k)
                if c.get("type") == "thinking": th += 1; thc += len(c.get("thinking") or "")
                elif c.get("type") == "tool_use":
                    tu += len(json.dumps(c.get("input"), ensure_ascii=False)); n = c.get("name")
                    wr += n in ("Write", "Edit"); ba += n in ("Bash", "PowerShell")
                elif c.get("type") == "text": tx += len(c.get("text") or "")
    v = sorted(use.values())
    print("%-10s %5d %6d %15d %12d %16d %16d %15d %12d %12d %11d" % (name, len(v), sum(v) // 1000, statistics.median(v) if v else 0, v[-1] if v else 0, th, thc // 1000, tu // 1000, tx // 1000, wr, ba))
