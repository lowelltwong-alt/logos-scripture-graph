"""How much of the source a reader was given came back to it, measured from its own run record (the method of reading_check_K3.py): the source is cut into
80-character pieces after removing whitespace and backslashes; a piece is seen if it stands in a tool result the run got back (Read line numbers removed).
The run's own words, its commands and the harness's full copy of a result (toolUseResult) do not count.
usage: measure_seen.py RECORD.jsonl SOURCES.json OUT.json   (SOURCES.json: {"name": "text", ...}; a name's group is its first word)
       measure_seen.py --selftest"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); sq = lambda s: re.sub(r"[\s\\]+", "", s)
def pieces(t): x = sq(t); return [x[i:i + 80] for i in range(0, len(x), 80)] if x else []
def back(rec):
    out = []
    for l in rec.split("\n"):
        try: m = json.loads(l)
        except ValueError: continue
        c = (m.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "tool_result":
                q = b.get("content"); q = q if isinstance(q, str) else "\n".join(x.get("text", "") for x in q or [] if isinstance(x, dict)); out.append(sq(re.sub(r"(?m)^ *\d+[\t\u2192]", "", q)))
    return "\n".join(out)
def measure(rec, src):
    B = back(rec); per = {}
    for k, t in src.items(): p = pieces(t); per[k] = [sum(x in B for x in p), len(p)]
    g = collections.defaultdict(lambda: [0, 0])
    for k, (s, n) in per.items(): g[k.split()[0]][0] += s; g[k.split()[0]][1] += n
    tot = [sum(v[0] for v in per.values()), sum(v[1] for v in per.values())]; pct = lambda s, n: round(100 * s / n, 2) if n else None
    low = sorted(((pct(*v), k) for k, v in per.items() if v[1]), key=lambda x: x[0])[:8]
    return {"overall_pct": pct(*tot), "pieces_seen": tot[0], "pieces": tot[1], "by_group_pct": {k: pct(*v) for k, v in sorted(g.items())}, "lowest_items": [{"item": k, "pct": p} for p, k in low],
            "items_under_99": sum(1 for v in per.values() if v[1] and pct(*v) < 99), "items": len(per)}
def selftest():
    t = " ".join("v%d" % i for i in range(400)); r = lambda q: json.dumps({"message": {"content": [{"type": "tool_result", "content": q}]}})
    assert measure(r(t), {"a x": t})["overall_pct"] == 100.0, "whole"; h = measure(r(t[:len(t) // 2]), {"a x": t})["overall_pct"]; assert 40 < h < 60, ("half", h)
    assert measure(json.dumps({"message": {"content": [{"type": "text", "text": t}]}}), {"a x": t})["overall_pct"] == 0.0, "own words do not count"
    assert measure(r("\n".join("%6d\u2192%s" % (i, x) for i, x in enumerate(t.split(" ")))), {"a x": t})["overall_pct"] == 100.0, "Read line numbers removed"
    print("selftest 4/4 PASS")
if __name__ == "__main__":
    if sys.argv[1] == "--selftest": selftest(); sys.exit(0)
    o = measure(Path(sys.argv[1]).read_text(encoding="utf-8"), json.loads(Path(sys.argv[2]).read_bytes())); Path(sys.argv[3]).write_bytes(json.dumps(o, ensure_ascii=False, indent=1).encode())
    print(json.dumps({k: v for k, v in o.items() if k != "lowest_items"}, ensure_ascii=False), "| lowest:", [(x["item"], x["pct"]) for x in o["lowest_items"][:4]])
