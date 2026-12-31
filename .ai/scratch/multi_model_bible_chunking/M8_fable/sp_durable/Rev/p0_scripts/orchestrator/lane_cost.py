import json, sys
from pathlib import Path
from datetime import datetime
td = Path(sys.argv[1])
print("lane        reqs  in_k  cwrite_k  cread_k  out_k  weighted_k  big_cwrite_reqs  maxctx_k  mins  gaps>5min  results>40KB")
for spec in sys.argv[2:]:
    name, a = spec.split(":")
    fs = [p for p in td.iterdir() if a in p.name and p.suffix == ".jsonl"]
    if not fs: print(name, "no file"); continue
    seen = {}; ts = []; big = 0
    for ln in fs[0].open(encoding="utf-8"):
        try: o = json.loads(ln)
        except Exception: continue
        t = o.get("timestamp")
        if t:
            try: ts.append(datetime.fromisoformat(t.replace("Z", "+00:00")))
            except Exception: pass
        m = o.get("message") or {}
        if o.get("type") == "user" and isinstance(m.get("content"), list):
            for c in m["content"]:
                if isinstance(c, dict) and c.get("type") == "tool_result" and len(json.dumps(c.get("content"), ensure_ascii=False)) > 40000: big += 1
        u = m.get("usage")
        if u and m.get("id"): seen[m["id"]] = u
    I = sum(u.get("input_tokens", 0) for u in seen.values()); CW = sum(u.get("cache_creation_input_tokens", 0) for u in seen.values())
    CR = sum(u.get("cache_read_input_tokens", 0) for u in seen.values()); O = sum(u.get("output_tokens", 0) for u in seen.values())
    bigcw = sum(1 for u in seen.values() if u.get("cache_creation_input_tokens", 0) > 60000)
    mx = max((u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0)) for u in seen.values())
    gaps = sum(1 for x, y in zip(ts, ts[1:]) if (y - x).total_seconds() > 300)
    mins = (ts[-1] - ts[0]).total_seconds() / 60 if ts else 0
    w = I + 1.25 * CW + 0.1 * CR + 5 * O
    print("%-10s %5d %5d %9d %8d %6d %11d %16d %9d %5d %10d %13d" % (name, len(seen), I // 1000, CW // 1000, CR // 1000, O // 1000, w // 1000, bigcw, mx // 1000, mins, gaps, big))
