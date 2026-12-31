"""r5: NO_RATE env (mk_reproject_r5.py)."""
"""The re-projection of the gate after (b)'s first round (the orchestrating session's answer (a) after plan v2's hard stop): every lane read so far MEASURED (usage.py on its own transcript); the plan-v3 lanes not yet
read ESTIMATED at the tokens per character measured on the plan-v3 lanes read so far. Rule: if the whole
passes 81,000,000 (moved once from 69,000,000 by the orchestrating session, 2026-12-22; over it, the question goes to Lowell) at any point, pause and ask. usage: reproject_r4.py PLAN_V3.json OUT.json LANE=TOKENS ... (create-only)"""
import json, sys
plan = json.load(open(sys.argv[1], encoding="utf-8")); meas = {a.split("=")[0]: int(a.split("=")[1]) for a in sys.argv[3:]}; S = {x["lane"]: x for x in plan["shares"]}
NR = set(__import__("os").environ.get("NO_RATE", "").split(",")) - {""}; v2 = [k for k in meas if "status" not in S[k] and k not in NR]; assert v2, "no plan-v3 lane measured"
rate = {k: meas[k] / S[k]["chars"] for k in v2}; pooled = sum(meas[k] for k in v2) / sum(S[k]["chars"] for k in v2)
rest = [x for x in plan["shares"] if x["lane"] not in meas]; rch = sum(x["chars"] for x in rest); done = sum(meas.values()); mean_v2 = sum(meas[k] for k in v2) / len(v2)
def tot(r): return round(done + rch * r)
proj = {"low": tot(min(rate.values())), "central": tot(pooled), "high": tot(max(rate.values())), "central plus 2 refused shares": round(tot(pooled) + 2 * mean_v2), "high plus 2 refused shares": round(tot(max(rate.values())) + 2 * mean_v2)}
verdict = ("PAUSE AND ASK: over 81M" if proj["central plus 2 refused shares"] > 81e6 else "GO ON WITH PLAN V3: not over 81M")
out = {"label": "MEASURED for every lane read; ESTIMATE for the %d lanes not read (tokens per character of the plan-v2 lanes read, applied to each remaining share)" % len(rest),
       "measured": {k: {"real_tokens": meas[k], "chars": S[k]["chars"], "decisions": len(S[k]["decisions"]), "tokens_per_char": round(meas[k] / S[k]["chars"], 3)} for k in meas},
       "measured_total": done, "remaining_lanes": len(rest), "remaining_chars": rch, "projection_all_lanes": proj, "rule": "over 81M -> pause and ask", "verdict": verdict}
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n"); print(json.dumps(proj), "|", verdict)
