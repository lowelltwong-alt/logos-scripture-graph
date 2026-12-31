"""Add the token projection (ESTIMATE from MEASURED inputs) to the lean reading plan. usage: add_projection.py PLAN.json OUT.json (create-only)"""
import json, sys
p = json.load(open(sys.argv[1], encoding="utf-8")); n = len(p["shares"])
MEAS = {"real_tokens_K1_K5": {"K1": 16864197, "K2": 23402127, "K3": 23054189, "K4": 25310666, "K5": 36270695}, "calls_K1_K5": {"K1": 81, "K2": 104, "K3": 110, "K4": 114, "K5": 171},
        "K5_calls_per_unit": round(171 / 75, 2), "largest_context_K1_K5": "363,225 to 366,667", "source": "each run's own transcript, every API call's usage counted once (p0_scripts/trail/usage.py)"}
def lane(calls, ctx_end, out=55000, start=30000): return calls * (start + ctx_end) / 2 + ctx_end + out
mat = sum(x["material_tokens_est"][1] for x in p["shares"]) / n; hi_mat = sum(x["material_tokens_est"][2] for x in p["shares"]) / n; d = p["decisions"] / n
cases = {"low (K5's 2.28 calls per unit, 0.43 tokens per char)": lane(d * 2.28 + 15, 30000 + mat + 30000),
         "central (3 calls per decision)": lane(d * 3 + 15, 30000 + mat + 30000),
         "high (4 calls per decision, 0.518 tokens per char)": lane(d * 4 + 15, 30000 + hi_mat + 30000)}
proj = {k: {"per_lane": round(v), "lanes_12": round(v * n), "with_2_refused_shares_read_again": round(v * (n + 2))} for k, v in cases.items()}
p["projection"] = {"label": "ESTIMATE: real tokens (input + cache write + cache read + output), from the measured inputs below; not a measurement", "model": "each call re-reads the context; context grows from about 30K (brief, contract) to 30K + the share's material + about 30K of the reader's own work; tokens per char 0.43 central (measured 0.344-0.518 on K2-K5)",
                   "measured_inputs": MEAS, "cases": proj, "anchor": "K1-K5 together used 124,901,874 real tokens (measured)", "at_most_running": 3}
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(json.dumps(p, ensure_ascii=False, indent=1) + "\n"); print(json.dumps(proj, indent=0))
