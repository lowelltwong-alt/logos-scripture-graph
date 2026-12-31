"""How much of what a Revelation review run had to read was really displayed to it, from the harness record of the run and not from what it says.
Adapted from sp_durable/Matt/review/read_coverage.py (same measure: 80-character pieces, a piece counts if it stands in any tool result). What is measured here:
rows = every text of every row under review; brief = the brief; lens_* (rulings only) = every finding of each reviewer; checks_* = the reviewers' notes on their steps.
control = the rows of a part the run was never given, less any piece that also stands in its own rows: it must be near zero, or the measure proves nothing.
It shows what was displayed, never whether it was weighed. usage: read_coverage_rev.py OUT.json [LANE_PART ...]"""
import collections, json, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"
TD = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\9c1714af-600f-4fcc-bdef-ab98f3be8902\subagents")
sq = lambda s: re.sub(r"\s+", " ", s.replace("\\n", " ").replace("\\", "")).strip()
def shown(p):
    out = []
    for line in p.read_text(encoding="utf-8", errors="replace").split("\n"):
        try: r = json.loads(line)
        except ValueError: continue
        c = (r.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if isinstance(b, dict) and b.get("type") == "tool_result":
                t = b.get("content"); t = t if isinstance(t, str) else " ".join(x.get("text", "") for x in t or [] if isinstance(x, dict))
                out.append(sq(re.sub(r"(?m)^\s*\d+\t", "", t)))                       # the Read tool's line numbers are not text
    return "\n".join(out)
def leaves(o):
    if isinstance(o, dict):
        for v in o.values(): yield from leaves(v)
    elif isinstance(o, list):
        for v in o: yield from leaves(v)
    elif isinstance(o, str): yield o
pieces = lambda s, n=80: [s[i:i + n] for i in range(0, len(s), n)] if len(s) >= 12 else []
def share(texts, seen, skip=""):
    P = [p for t in texts for p in pieces(sq(t)) if len(p) >= 12 and not (skip and p in skip)]; got = sum(len(p) for p in P if p in seen); tot = sum(map(len, P)); return (round(got / tot, 4) if tot else None), tot
def rows(p): return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
def one(w):
    run = w["run"]; m = re.match(r"rev_review_(l1f|l1|l2o|l2|pb2|pb|fixup)_(w\d+)_", run); lane, part = m[1].upper(), m[2].upper(); f = [p for p in TD.glob("agent-*%s*.jsonl" % w["agent_id"])]
    if not f: return {"run": run, "lane": lane, "part": part, "measured": False, "why": "the tool record no longer exists"}
    seen = shown(f[0]); base = R / ("writer_landed/%s/%s_rows%s.jsonl" % (part, part, "_fx1" if lane == "PB2" else "")); D = rows(base); out = {"run": run, "lane": lane, "part": part, "measured": True, "rows_file": base.relative_to(SP).as_posix()}
    mine = sq(" ".join(t for r in D for t in leaves(r))); out["rows"], out["rows_chars"] = share([t for r in D for t in leaves(r)], seen)
    low = {r["decision_id"]: share(list(leaves(r)), seen)[0] for r in D}; out["rows_under_99"] = {k: v for k, v in low.items() if v is not None and v < .99}
    bf = (SP / w["instructions"]["path"]).read_text(encoding="utf-8"); out["brief"] = share(bf.split("\n"), seen)[0]
    other = "W%d" % (int(part[1:]) % 10 + 1); other = other if abs(int(other[1:]) - int(part[1:])) > 1 else "W%d" % ((int(part[1:]) + 4) % 10 + 1); out["control_part"] = other
    out["control"] = share([t for r in rows(R / ("writer_landed/%s/%s_rows.jsonl" % (other, other))) for t in leaves(r)], seen, mine)[0]
    if lane in ("PB",):
        for ln in ("L1", "L1F", "L2", "L2O"):
            j = json.loads((R / ("review/landed/lens_%s_%s.json" % (ln, part))).read_text(encoding="utf-8")); out["lens_" + ln] = share(list(leaves(j["findings"])), seen)[0]; out["checks_" + ln] = share(list(leaves(j["rows_checked"])), seen)[0]
    return out
if __name__ == "__main__":
    reg = {r["run"]: r for r in map(json.loads, (Path(__file__).parent / "worker_register.v1.jsonl").read_text(encoding="utf-8").splitlines())}
    W = [dict(r) for k, r in reg.items() if re.match(r"rev_review_(l1f|l1|l2o|l2|pb2|pb|fixup)_w\d", k)]; pick = [a.lower() for a in sys.argv[2:]]; md = json.loads((Path(__file__).parent / "runs_md.json").read_text(encoding="utf-8"))
    for w in W: w["instructions"] = {"path": md[w["run"]]}
    W = [w for w in W if not pick or any("review_%s_a" % p in w["run"] for p in pick)]
    with ProcessPoolExecutor(6) as ex: O = list(ex.map(one, W))
    Path(sys.argv[1]).write_text(json.dumps(O, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(len(O), "runs, measured", sum(o["measured"] for o in O), "| control at most", max([o["control"] or 0 for o in O if o["measured"]] or [0]))
    for o in O:
        if o["measured"]: print("%-6s%-4s rows %.4f brief %.4f control %.4f %s | low rows %s" % (o["lane"], o["part"], o["rows"], o["brief"], o["control"] or 0, " ".join("%s=%.3f" % (k.replace("lens_", "f:").replace("checks_", "c:"), v) for k, v in o.items() if k.startswith(("lens_", "checks_")) and v is not None), len(o["rows_under_99"])))
        else: print("%-6s%-4s cannot be measured: %s" % (o["lane"], o["part"], o["why"]))
