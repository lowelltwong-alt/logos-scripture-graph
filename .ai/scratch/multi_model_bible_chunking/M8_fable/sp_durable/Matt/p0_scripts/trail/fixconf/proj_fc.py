"""Projection after confirm sitting FC s1 (the orchestrating session's ruling: measure the first sitting and file a projection before the second; 81M stop on measured plus projected central).
usage: proj_fc.py R9.json S1_TOKENS S1_CHARS S2_CHARS S3_CHARS MEAN_ITEM_CHARS S4_ITEMS_CENTRAL FIND_LOW FIND_MEAN FIND_HIGH OUT.json (create-only)"""
import json, sys
a = sys.argv; r9 = json.load(open(a[1], encoding="utf-8")); t1, c1, c2, c3, mi, n4, fl, fm, fh = (float(x) for x in a[2:11]); rate = t1 / c1
meas = r9["measured_total"] + t1; s23 = (c2 + c3) * rate; s4c = n4 * mi * rate; s4h = c1 * rate
P = {"low": meas + (c2 + c3) * 14.2 + s4c * 14.2 / rate + fl, "central": meas + s23 + s4c + fm, "high": meas + s23 + s4h + fh}
P["central plus 1 refused sitting"] = P["central"] + c2 * rate; P["central plus 2 refused sittings"] = P["central"] + (c2 + c3) * rate
rep = {"schema": "m8_fixconf_projection.v1", "label": "MEASURED: every lane read through K68 (lean_reprojection_r9 measured_total) and FC sitting 1 (usage.py on its own transcript). ESTIMATE: sittings 2-3 at sitting 1's tokens per character; a sitting 4 for items found false or shown on a wrong witness (central = S4_ITEMS_CENTRAL items at the mean item size of the packets, high = one full sitting); the find test from Luke's five measured find lanes (low = least, central = mean, high = most).",
       "measured_before_fc": r9["measured_total"], "fc_s1": {"real_tokens": int(t1), "chars": int(c1), "tokens_per_char": round(rate, 3)}, "measured_total": int(meas),
       "remaining": {"s2_chars": int(c2), "s3_chars": int(c3), "s4_items_central": int(n4), "mean_item_chars": int(mi), "find_test_lanes": 1}, "projection": {k: int(v) for k, v in P.items()},
       "rule": "over 81M on measured plus projected central -> pause and ask (the orchestrating session's ruling 81M)", "verdict": "GO ON: central under 81M" if P["central"] <= 81e6 else "PAUSE AND ASK: central over 81M",
       "margin_central_M": round((81e6 - P["central"]) / 1e6, 2)}
open(a[11], "x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n"); print(json.dumps({"measured_total": rep["measured_total"], "projection": rep["projection"], "verdict": rep["verdict"], "margin_central_M": rep["margin_central_M"], "rate": rep["fc_s1"]["tokens_per_char"]}))
