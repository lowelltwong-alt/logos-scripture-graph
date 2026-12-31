"""K5's reading, measured against the viewer's own output as K5 read it (rc_view.v2.py on the record it read, decision_trail/readers/disputes_read_by_K5.json), not against K5's own files:
part 1 units text+reasons, part 2 decisions all seven parts. Lines >= 25 chars, found whole in the run's tool results. usage: measure_k5.py SP OUTDIR AGENT.jsonl (OUTDIR created; create-only)"""
import json, re, subprocess, sys
from pathlib import Path
SP, O, rec = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]; M = SP / "Matt"; O.mkdir(); v = (M / "p0_scripts/trail/rc_view.v2.py").read_text(encoding="utf-8")
old_b, old_d = "B = Path(__file__).resolve().parents[2]", '"disputes": B / "disputes.json"'; assert v.count(old_b) == 1 and v.count(old_d) == 1
view = O / "rc_view_v2_as_read.py"; view.open("x", encoding="utf-8", newline="\n").write(v.replace(old_b, "B = Path(%r)" % str(M)).replace(old_d, '"disputes": T / "readers/disputes_read_by_K5.json"'))
s = json.loads((M / "decision_trail/readers/record_check_shares.v2.json").read_text(encoding="utf-8"))["shares"]["K5"]; R = []
for l in open(rec, encoding="utf-8"):
    o = json.loads(l)
    for c in ((o.get("message") or {}).get("content") if isinstance((o.get("message") or {}).get("content"), list) else []):
        if c.get("type") == "tool_result": t = c.get("content"); R.append("".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t))
blob = "\n".join("\n".join(re.sub(r"^\s*\d+\t", "", x) for x in t.split("\n")) for t in R); per = {}; D = O / "out"; D.mkdir()
for part, ids, cmds in (("units", s["units"], ("text", "reasons")), ("decisions", s["hard"], ("text", "reasons", "readers", "changes", "endreview", "entry", "story"))):
    for d in ids:
        tot = got = 0; by = {}
        for c in cmds:
            out = subprocess.run([sys.executable, "-B", str(view), c, d[-3:]], cwd=str(SP), capture_output=True, text=True, encoding="utf-8").stdout; assert out.strip(), (c, d)
            (D / ("%s_%s_%s.txt" % (part, d[-3:], c))).open("x", encoding="utf-8", newline="\n").write(out)
            L = [x.strip() for x in out.split("\n") if len(x.strip()) >= 25]; g = sum(x in blob for x in L); by[c] = [g, len(L)]; tot += len(L); got += g
        per["%s %s" % (part, d[-3:])] = {"lines": tot, "shown": got, "share": round(got / tot, 4), "by_part": by}
T_, S_ = sum(x["lines"] for x in per.values()), sum(x["shown"] for x in per.values()); low = {k: x for k, x in per.items() if x["share"] < 0.99}
rep = {"reader": "K5", "viewer": "p0_scripts/trail/rc_view.v2.py on decision_trail/readers/disputes_read_by_K5.json", "lines": T_, "shown": S_, "share": round(S_ / T_, 4), "least_share": min(x["share"] for x in per.values()), "under_99": len(low), "per": per}
(O / "measure_K5.json").open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
by = {}
for x in per.values():
    for c, (g, n) in x["by_part"].items(): by.setdefault(c, [0, 0]); by[c][0] += g; by[c][1] += n
print(json.dumps({k: rep[k] for k in ("lines", "shown", "share", "least_share", "under_99")}), by, sorted(((x["share"], k) for k, x in per.items()))[:4])
