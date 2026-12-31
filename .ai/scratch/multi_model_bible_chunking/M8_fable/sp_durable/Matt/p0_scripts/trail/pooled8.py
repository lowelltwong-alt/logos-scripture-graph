"""Projection at the pooled rate of every share of 7-10 decisions read so far (K6-K8 of plan v1, K50-K52 of plan v3), against plan v3's remaining characters. ESTIMATE.
usage: pooled8.py PLAN_V3.json REPROJ_R3.json LANE=TOKENS..."""
import json, sys
plan = json.load(open(sys.argv[1], encoding="utf-8")); r3 = json.load(open(sys.argv[2], encoding="utf-8")); meas = {a.split("=")[0]: int(a.split("=")[1]) for a in sys.argv[3:]}
S = {x["lane"]: x for x in plan["shares"]}; big = [k for k in meas if len(S[k]["decisions"]) >= 7]; rate = sum(meas[k] for k in big) / sum(S[k]["chars"] for k in big); mean = sum(meas[k] for k in big) / len(big)
c = round(r3["measured_total"] + r3["remaining_chars"] * rate); print(json.dumps({"lanes_pooled": big, "tokens_per_char": round(rate, 2), "mean_per_lane": round(mean), "measured_total": r3["measured_total"], "remaining_lanes": r3["remaining_lanes"], "central": c, "central plus 2 refused": round(c + 2 * mean)}))
