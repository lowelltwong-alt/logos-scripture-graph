"""Shares for the lean record readers: the 190 hard decisions in book order, cut into N contiguous shares of about equal material (lean viewer characters), and the projection from measured inputs.
usage: plan_shares.py SIZES.json N OUT.json (create-only)"""
import json, sys
S = json.load(open(sys.argv[1], encoding="utf-8")); N = int(sys.argv[2]); per = S["per"]; ids = sorted(per); tot = S["chars"]; out, cur, acc = [], [], 0
for i, d in enumerate(ids):
    cur.append(d); acc += per[d]["chars"]
    left = len(ids) - i - 1; need = N - len(out) - 1
    if need and (acc >= tot * (len(out) + 1) / N or left == need):
        out.append(cur); cur = []
out.append(cur); assert len(out) == N and sum(map(len, out)) == len(ids)
TPC = {"K3": 0.344, "K5": 0.422, "K4": 0.435, "K2": 0.518}; lo, mid, hi = 0.344, 0.43, 0.518
sh = [{"lane": "K%d" % (6 + n), "decisions": ["M8-Matt-" + d for d in s], "n": len(s), "chars": sum(per[d]["chars"] for d in s), "lines": sum(per[d]["lines"] for d in s)} for n, s in enumerate(out)]
for x in sh: x["material_tokens_est"] = [round(x["chars"] * lo), round(x["chars"] * mid), round(x["chars"] * hi)]
rep = {"schema": "m8_lean_reading_plan.v1", "book": "Matt", "viewer": "p0_scripts/trail/rc_view.v3.py", "disputes_sha256": S["disputes_sha256"], "decisions": len(ids), "chars": tot,
       "tokens_per_char_measured": TPC, "shares": sh}
open(sys.argv[3], "x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
for x in sh: print(x["lane"], x["n"], x["decisions"][0][-3:], "-", x["decisions"][-1][-3:], "chars", x["chars"], "material tokens est", x["material_tokens_est"])
