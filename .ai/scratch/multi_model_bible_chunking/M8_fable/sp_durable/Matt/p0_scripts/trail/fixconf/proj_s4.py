"""Projection after FC sittings 1-3 for sitting 4 options: measured (r9 + sittings) + option chars x pooled rate (low: least sitting rate; high: most) + find test (Luke's 5 find lanes: least / mean / most).
usage: proj_s4.py R9.json SITTINGS (t:c,...) FIND_LOW FIND_MEAN FIND_HIGH OUT.json NAME=CHARS ... (OUT create-only)"""
import json, sys
a = sys.argv; r9 = json.load(open(a[1], encoding="utf-8")); M = [tuple(map(int, x.split(":"))) for x in a[2].split(",")]; fl, fm, fh = map(int, a[3:6])
T, C = sum(t for t, _ in M), sum(c for _, c in M); rate, lo, hi = T / C, min(t / c for t, c in M), max(t / c for t, c in M); meas = r9["measured_total"] + T
opts = {k: int(v) for k, v in (x.split("=") for x in a[7:])}
P = {k: {"chars": c, "low": int(meas + c * lo + fl), "central": int(meas + c * rate + fm), "high": int(meas + c * hi + fh)} for k, c in opts.items()}
rep = {"schema": "m8_fixconf_projection.v3", "label": "MEASURED: lanes through K68 (r9) and FC sittings 1-3 (usage.py on each transcript). ESTIMATE: sitting 4 options at the sittings' pooled tokens per character (low = least sitting rate, high = most), plus the find test from Luke's five measured find lanes.",
       "measured_total": int(meas), "fc_sittings": [{"real_tokens": t, "chars": c, "tokens_per_char": round(t / c, 3)} for t, c in M], "pooled_tokens_per_char": round(rate, 3), "options": P,
       "rule": "over 81M on measured plus projected central -> pause and ask", "verdict": {k: ("under 81M" if v["central"] <= 81e6 else "OVER 81M: pause and ask") for k, v in P.items()}}
open(a[6], "x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n"); print(json.dumps({"measured_total": rep["measured_total"], "pooled": rep["pooled_tokens_per_char"], "options": P}))
