"""Add the token projection (ESTIMATE from MEASURED inputs) to the lean reading plan of the go (shares of about 8 decisions, fewest calls). Calls per lane: setup 4 (brief, contract,
pins) + dump 1 + one read per file of the share (material / 40,000 chars, rounded up) + checks + writes. usage: add_projection2.py PLAN.json OUT.json (create-only)"""
import json, math, sys
p = json.load(open(sys.argv[1], encoding="utf-8"))
MEAS = {"real_tokens_K1_K5": {"K1": 16864197, "K2": 23402127, "K3": 23054189, "K4": 25310666, "K5": 36270695}, "sum_K1_K5": 124901874, "calls_K1_K5": {"K1": 81, "K2": 104, "K3": 110, "K4": 114, "K5": 171},
        "tokens_per_char_of_viewer_output": {"K3": 0.344, "K5": 0.422, "K4": 0.435, "K2": 0.518}, "source": "each run's own transcript, every API call's usage counted once (p0_scripts/trail/usage.py, tok_per_char.py)"}
def lane(x, tpc, extra):
    calls = 4 + 1 + math.ceil(x["chars"] / 40000) + extra; end = 30000 + x["chars"] * tpc + 20000
    return calls * (30000 + end) / 2 + end + 6000 * len(x["decisions"])
cases = {"central (0.43 tokens per char; 4 checks + 2 writes)": (0.43, 6), "high (0.518 tokens per char; 12 checks + 4 writes)": (0.518, 16)}
proj = {}
for k, (tpc, extra) in cases.items():
    v = [lane(x, tpc, extra) for x in p["shares"]]; proj[k] = {"lanes": len(v), "per_lane_mean": round(sum(v) / len(v)), "all_lanes": round(sum(v)), "with_2_refused_shares_read_again": round(sum(v) * (len(v) + 2) / len(v))}
p["projection"] = {"label": "ESTIMATE: real tokens (input + cache write + cache read + output) from the measured inputs; not a measurement. The gate of the go: after the first three lanes land, their real use is measured from the transcripts and all lanes are projected again; over 60M, pause and ask.",
                   "measured_inputs": MEAS, "cases": proj, "at_most_running": 3}
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(json.dumps(p, ensure_ascii=False, indent=1) + "\n"); print(json.dumps(proj))
