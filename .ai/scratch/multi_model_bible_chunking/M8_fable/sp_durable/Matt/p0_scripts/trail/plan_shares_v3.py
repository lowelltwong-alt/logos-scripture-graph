"""Plan v3 of the lean record readers (the orchestrating session's answer (a) of 2026-12-22, after the hard stop of plan v2): the shares already read (K6-K11) kept as they are, and the
remaining decisions, in book order, cut into N contiguous shares of about equal material (lean viewer characters), lanes numbered from FIRST.
usage: plan_shares_v3.py SIZES.json PLAN_V2.json KEEP(comma lanes) N FIRST OUT.json (create-only)"""
import json, sys
S = json.load(open(sys.argv[1], encoding="utf-8")); P2 = json.load(open(sys.argv[2], encoding="utf-8")); keep = sys.argv[3].split(","); N, first = int(sys.argv[4]), int(sys.argv[5]); per = S["per"]
assert P2["disputes_sha256"] == S["disputes_sha256"]
kept = [x for x in P2["shares"] if x["lane"] in keep]; assert [x["lane"] for x in kept] == keep
for x in kept: x.setdefault("status", "read and accepted under plan v2")
done = {d[-3:] for x in kept for d in x["decisions"]}; ids = [d for d in sorted(per) if d not in done]; tot = sum(per[d]["chars"] for d in ids); out, cur, acc = [], [], 0
for i, d in enumerate(ids):
    cur.append(d); acc += per[d]["chars"]
    left = len(ids) - i - 1; need = N - len(out) - 1
    if need and (acc >= tot * (len(out) + 1) / N or left == need):
        out.append(cur); cur = []
out.append(cur); assert len(out) == N and sum(map(len, out)) == len(ids) and len(done) + len(ids) == len(per)
assert first > max(int(x["lane"][1:]) for x in P2["shares"]), "lane names must not reuse plan v2's"
new = [{"lane": "K%d" % (first + n), "decisions": ["M8-Matt-" + d for d in s], "n": len(s), "chars": sum(per[d]["chars"] for d in s), "lines": sum(per[d]["lines"] for d in s)} for n, s in enumerate(out)]
rep = {"schema": "m8_lean_reading_plan.v3", "book": "Matt", "viewer": "p0_scripts/trail/rc_view.v3.py", "disputes_sha256": S["disputes_sha256"], "decisions": len(per), "chars": S["chars"],
       "made_from": {"plan_v2": "decision_trail/readers/lean_reading_plan.v2.json", "why": "the orchestrating session's answer (a) after plan v2's hard stop: shares of 5 cost more per character than shares of 8-10 (lean_reprojection_r2.v1.json), so the remaining decisions go back to shares of about 8; plan v2's unlaunched lanes K12-K49 are dropped and their names not reused"},
       "shares": kept + new}
open(sys.argv[6], "x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
ch = [x["chars"] for x in new]; ns = [x["n"] for x in new]
print("new lanes", new[0]["lane"], "-", new[-1]["lane"], len(new), "| decisions per share min/max", min(ns), max(ns), "| chars min/max", min(ch), max(ch), "| remaining", len(ids), tot)
