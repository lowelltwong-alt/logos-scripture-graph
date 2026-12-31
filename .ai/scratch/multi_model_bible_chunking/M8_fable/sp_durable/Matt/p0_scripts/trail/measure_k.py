"""How much of what each record reader K1-K4 had to read its own tool results showed, decision by decision. The viewer's output is rebuilt as it stood when they read
(rc_view.py pointed at the version read, decision_trail/readers/disputes_read_by_K1-K4.json); a line (25+ characters) counts as shown if it stands in a tool result of the reader's
first run (before BEFORE, the time of any later message). Sample units: text and reasons; hard decisions: text, reasons, readers, changes, endreview, entry, story.
usage: measure_k.py SP OUTDIR K AGENT.jsonl BEFORE (create-only OUTDIR/K/)"""
import json, re, subprocess, sys
from pathlib import Path
SP, O, K, rec, before = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]; M = SP / "Matt"
v = (M / "p0_scripts/trail/rc_view.py").read_text(encoding="utf-8"); assert v.count('"disputes": B / "disputes.json"') == 1
view = O / "rc_view_as_read.py"
assert v.count("B = Path(__file__).resolve().parents[2]") == 1
if not view.exists(): view.open("x", encoding="utf-8", newline="\n").write(v.replace('"disputes": B / "disputes.json"', '"disputes": T / "readers/disputes_read_by_K1-K4.json"').replace("B = Path(__file__).resolve().parents[2]", "B = Path(%r)" % str(M)))
sh = json.loads((M / "decision_trail/readers/record_check_shares.v1.json").read_text(encoding="utf-8"))["shares"][K]; D = O / K; D.mkdir()
R = []
for l in open(rec, encoding="utf-8"):
    o = json.loads(l)
    if o.get("timestamp", "") >= before: break
    for c in ((o.get("message") or {}).get("content") if isinstance((o.get("message") or {}).get("content"), list) else []):
        if c.get("type") == "tool_result": t = c.get("content"); R.append("".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t))
blob = "\n".join("\n".join(re.sub(r"^\s*\d+\t", "", x) for x in t.split("\n")) for t in R); per = {}
for d in sh["hard"] + sh["sample"]:
    cmds = ("text", "reasons") if d in sh["sample"] else ("text", "reasons", "readers", "changes", "endreview", "entry", "story"); tot = sh_ = 0
    for c in cmds:
        out = subprocess.run([sys.executable, "-B", str(view), c, d[-3:]], cwd=str(SP), capture_output=True, text=True, encoding="utf-8").stdout
        (D / ("%s_%s.txt" % (d[-3:], c))).open("x", encoding="utf-8", newline="\n").write(out)
        assert out.strip(), "empty viewer output: %s %s" % (c, d)
        L = [x.strip() for x in out.split("\n") if len(x.strip()) >= 25]; tot += len(L); sh_ += sum(x in blob for x in L)
    per[d[-3:]] = {"lines": tot, "shown": sh_, "share": round(sh_ / tot, 4) if tot else 1.0}
T_, S_ = sum(x["lines"] for x in per.values()), sum(x["shown"] for x in per.values()); low = {k: x for k, x in per.items() if x["share"] < 0.99}
rep = {"reader": K, "first_run_before": before, "decisions": len(per), "lines": T_, "shown": S_, "share": round(S_ / T_, 4), "least_share": min(x["share"] for x in per.values()), "under_99": low, "per_decision": per}
(O / ("measure_%s.json" % K)).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, indent=1)); print(K, {k: rep[k] for k in ("decisions", "lines", "shown", "share", "least_share")}, "under_99", low)
