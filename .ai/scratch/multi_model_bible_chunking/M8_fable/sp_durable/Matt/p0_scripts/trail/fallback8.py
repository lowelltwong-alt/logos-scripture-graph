"""Projection if the rest go back to shares of about 8 (the orchestrating session's fallback): the measured total so far plus the remaining characters at the tokens per character measured
on the shares of 8-10 (K6-K8, plan v1). ESTIMATE. usage: fallback8.py REPROJ_R1.json REPROJ_R2.json"""
import json, sys
r1, r2 = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3]); rates = [v["tokens_per_char"] for v in r1["measured"].values()]
pooled = r1["round1_total"] / sum(v["share_chars"] for v in r1["measured"].values()); done, rest = r2["measured_total"], r2["remaining_chars"]
lane_mean = r1["round1_total"] / 3; lanes = round(sum(1 for _ in range(1)) and rest / (sum(v["share_chars"] for v in r1["measured"].values()) / 3))
p = {"measured_so_far": done, "remaining_chars": rest, "lanes_of_about_8": lanes, "low": round(done + rest * min(rates)), "central": round(done + rest * pooled), "high": round(done + rest * max(rates))}
p["central plus 2 refused shares"] = round(p["central"] + 2 * lane_mean); p["high plus 2 refused shares"] = round(p["high"] + 2 * lane_mean); print(json.dumps(p))
