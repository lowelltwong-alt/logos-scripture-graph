"""The re-projection of the go's gate, after round 1 of the lean readers: their real use (measured from their own transcripts by usage.py) applied to every share of the plan.
usage: reproject_r1.py PLAN.json OUT.json K6=TOKENS K7=TOKENS K8=TOKENS (create-only; tokens as usage.py printed them)"""
import json, sys
plan = json.load(open(sys.argv[1], encoding="utf-8")); meas = {a.split("=")[0]: int(a.split("=")[1]) for a in sys.argv[3:]}
S = {x["lane"]: x for x in plan["shares"]}; done = sum(meas.values()); dch = sum(S[k]["chars"] for k in meas); allch = sum(x["chars"] for x in plan["shares"]); rest = allch - dch
rate = {k: meas[k] / S[k]["chars"] for k in meas}; central = done / dch; high = max(rate.values()); low = min(rate.values()); mean_lane = done / len(meas)
def tot(r): return round(done + rest * r)
out = {"label": "MEASURED for the round-1 lanes; ESTIMATE for the rest (their measured tokens per character of viewer output, applied to each remaining share's characters)",
 "measured": {k: {"real_tokens": meas[k], "share_chars": S[k]["chars"], "decisions": len(S[k]["decisions"]), "tokens_per_char": round(rate[k], 3)} for k in meas},
 "round1_total": done, "all_shares_chars": allch, "remaining_chars": rest, "remaining_lanes": len(S) - len(meas),
 "projection_all_24_lanes": {"low (least rate)": tot(low), "central (pooled rate)": tot(central), "high (greatest rate)": tot(high),
   "central plus 2 refused shares read again (growth allowance)": round(tot(central) + 2 * mean_lane), "high plus 2 refused shares": round(tot(high) + 2 * mean_lane)},
 "gate": "60,000,000 (the orchestrating session's go): over it, pause and ask before round 2"}
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n"); print(json.dumps(out["projection_all_24_lanes"]), "round1", done)
