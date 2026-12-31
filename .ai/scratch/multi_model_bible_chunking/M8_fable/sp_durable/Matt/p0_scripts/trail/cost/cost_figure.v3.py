"""v3 (mk_v3.py): base from K70. v2 of cost_figure.py. v1's straight line of real tokens on tool-result characters fits badly (residuals -39% to +59% over the lean lanes; K70 -39%, K65 -38%), because a
reader's cost is driven by its calls: each call re-reads the whole context. v2 uses the model real = calls x (base + peak) / 2, with peak = base + r x tool-result chars, base and r
fitted on the measured largest contexts of the lean lanes (K50-K70), and reports its error on every measured lane at that lane's own call count. Sittings left are priced at K70's
7 calls plus one more read per 25,000 tokens of share (central) and at 6 more calls (high: K69, one decision on the older brief, took 13). Reads cost_figure.v1.json for the
measured lanes and parts; writes nothing but OUT.  usage (from SP/Matt): cost_figure.v2.py V1.json OUT.json (create-only)"""
import json, math, sys
from pathlib import Path
V = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); L = V["lanes"]; lean = {k: v for k, v in L.items() if int(k[1:]) >= 50}
xs, ys = [v["tr_chars"] for v in lean.values()], [v["largest"] for v in lean.values()]; n = len(xs); mx, my = sum(xs) / n, sum(ys) / n
r = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs); base = L["K70"]["largest"] - r * L["K70"]["tr_chars"]  # v3: base from K70's brief
model = lambda calls, tr: calls * (2 * base + r * tr) / 2  # noqa: E731
err = {k: round(v["real"] / model(v["calls"], v["tr_chars"]) - 1, 3) for k, v in L.items()}
other = V["k70"]["other_reading_chars"]; P3, P4 = V["parts_034_070_164"], V["parts_099_108_113_073"]
def sit(name, ds, parts):
    ch = sum(parts[d] for d in ds); tr = ch + other; calls = 7 + max(0, math.ceil(r * ch / 25000) - 1)
    return {"sitting": name, "decisions": ds, "share_chars": ch, "tr_chars": tr, "calls_central": calls, "central": round(model(calls, tr)), "high": round(model(calls + 6, tr))}
PA = P3 | P4; t = lambda S: {"central": sum(s["central"] for s in S), "high": sum(s["high"] for s in S)}  # noqa: E731
shapes = {
 "three_small (one decision per sitting)": [sit("R1", ["070"], PA), sit("R1", ["164"], PA), sit("R2", ["034"], PA), sit("R2", ["070"], PA), sit("R2", ["164"], PA)],
 "three_large (one sitting per reader)": [sit("R1", ["070", "164"], PA), sit("R2", ["034", "070", "164"], PA)],
 "four_large (R205 B 099 108 113 073, one sitting per reader)": [sit("R1", ["099", "108", "113", "073"], PA), sit("R2", ["099", "108", "113", "073"], PA)],
 "merged (two sittings: R1 the six K70 did not read, R2 all seven)": [sit("R1", ["070", "164", "099", "108", "113", "073"], PA), sit("R2", ["034", "070", "164", "099", "108", "113", "073"], PA)]}
AG, FT, meas, cap = V["asked_again_ten"], V["find_test"], V["measured_total"], V["cap"]
def total(S):
    c = t(S)["central"] + AG["central"] + FT["central"]; h = round((t(S)["high"] + AG["high"] + FT["high"]) * 1.10)
    return {"left_central": c, "left_high_with_10pct": h, "book_central": meas + c, "book_high": meas + h, "over_cap_central": meas + c - cap, "over_cap_high": meas + h - cap}
k70 = L["K70"]; fixed = model(k70["calls"], other); per = model(k70["calls"], k70["tr_chars"]) - fixed
rep = {"schema": "m8_matt_cost_figure.v3", "book": "Matt", "replaces": [{"path": "cost_figure.v1.json", "why": "its straight-line fit misses K70 by -39% and K65 by -38%"}, {"path": "cost_figure.v2.json", "why": "its base came from the lean lanes, whose briefs were bigger; it misses K70 by -32% and K69 by -26%"}],
 "label": V["label"], "measured_total": meas, "cap": cap, "left_under_cap": cap - meas,
 "model": {"form": "real = calls x (base + peak) / 2; peak = base + r x tool-result chars; base from K70 (the brief the sittings left use), r fitted on the lean lanes", "base_tokens": round(base), "r_tokens_per_char": round(r, 4), "fitted_on": sorted(lean, key=lambda k: int(k[1:])),
           "error_by_lane_at_its_own_calls": err, "check": {k: {"calls": L[k]["calls"], "tr_chars": L[k]["tr_chars"], "real": L[k]["real"], "model": round(model(L[k]["calls"], L[k]["tr_chars"])), "error": err[k]} for k in ("K11", "K65", "K69", "K70")}},
 "k70_fixed_vs_share": {"real": k70["real"], "calls": k70["calls"], "model": round(model(k70["calls"], k70["tr_chars"])), "fixed_part": round(fixed), "share_part": round(per), "share_chars": P3["034"],
                        "share_tokens_per_char_at_7_calls": round(per / P3["034"], 2), "plain_rate_overstates": round(k70["real"] / P3["034"], 2)},
 "sittings": {k: {"sittings": S, **t(S)} for k, S in shapes.items()},
 "asked_again_ten": {"central": AG["central"], "high": AG["high"], "readers": AG["readers"], "basis": "K65's later answer: its prior last context plus the message at the measured rate"},
 "find_test": FT, "close": V["close"], "not_priced": V["not_priced"],
 "totals": {"separate (three_large + four_large)": total(shapes["three_large (one sitting per reader)"] + shapes["four_large (R205 B 099 108 113 073, one sitting per reader)"]),
            "small (three_small + four as eight one-decision sittings)": total(shapes["three_small (one decision per sitting)"] + [sit(f"R{i}", [d], PA) for i in (1, 2) for d in ("099", "108", "113", "073")]),
            "merged": total(shapes["merged (two sittings: R1 the six K70 did not read, R2 all seven)"])}}
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"model": {"base": rep["model"]["base_tokens"], "r": rep["model"]["r_tokens_per_char"], "check": rep["model"]["check"], "abs_err_max": max(abs(e) for e in err.values()), "abs_err_mean": round(sum(abs(e) for e in err.values()) / len(err), 3)},
                  "k70": rep["k70_fixed_vs_share"], "sittings": {k: [v["central"], v["high"]] for k, v in rep["sittings"].items()}, "totals": rep["totals"]}))
