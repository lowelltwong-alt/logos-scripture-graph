"""Shares of about 8 hard decisions, contiguous in book order, balanced by material; token ESTIMATE by Matthew's model (Matt_2026-12-22T0304Z.md):
each call re-reads the context, which grows from about 30K to 30K + the share's material + about 30K of the reader's own work. usage: plan.py SIZES.json OUT.json"""
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); P = d["per_decision"]; n = len(P); k = round(n / 8)
best = None
for cut in range(1):  # balanced contiguous split by greedy target
    tgt = sum(x["chars"] for x in P) / k; shares, cur = [], []
    for x in P:
        if cur and sum(y["chars"] for y in cur) + x["chars"] / 2 > tgt and len(shares) < k - 1: shares.append(cur); cur = []
        cur.append(x)
    shares.append(cur)
cases = {"low (2.28 calls per unit, 0.43 tok/char)": (2.28, 0.43), "central (3 calls per decision, 0.435 tok/char)": (3, 0.435), "high (4 calls per decision, 0.518 tok/char)": (4, 0.518)}
est = {}
for name, (cpu, tpc) in cases.items():
    per = []
    for s in shares:
        mat = sum(x["chars"] for x in s) * tpc; calls = cpu * len(s); per.append(calls * (30e3 + (mat + 30e3) / 2))
    worst2 = sum(sorted(per)[-2:]); est[name] = {"per_lane_M": [round(x / 1e6, 2) for x in per], "all_lanes_M": round(sum(per) / 1e6, 1), "with_2_shares_read_again_M": round((sum(per) + worst2) / 1e6, 1)}
plan = {"shares": [{"lane": "KR%d" % (i + 1), "decisions": [x["decision_id"] for x in s], "count": len(s), "chars": sum(x["chars"] for x in s), "first": s[0]["decision_id"], "last": s[-1]["decision_id"]} for i, s in enumerate(shares)], "estimate": est}
json.dump(plan, open(sys.argv[2], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for s in plan["shares"]: print(s["lane"], s["count"], s["chars"], s["first"], s["last"])
for k2, v in est.items(): print(k2, v["all_lanes_M"], "M; with 2 read again", v["with_2_shares_read_again_M"], "M; per lane", min(v["per_lane_M"]), "-", max(v["per_lane_M"]))
