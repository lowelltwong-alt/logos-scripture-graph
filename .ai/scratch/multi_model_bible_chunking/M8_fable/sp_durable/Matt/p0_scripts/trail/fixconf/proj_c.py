"""Course C projection (the orchestrating session's ruling, 2026-12-22): fit tokens = fixed + rate x characters on FC sittings 1-3; sitting 4 at that fit plus 10% growth; the find test at the
highest measured find lane on the fixed tools; go only if measured + projected central (with the allowance) stays under 81M.
Two fits are computed: on the part characters (the ruling's x) and on all tool-result characters (parts plus the record files each reader opened). usage: proj_c.py R9.json SITTINGS (tokens:part_chars:tool_chars,...) S4_PART_CHARS FIND_TOKENS FIND_NOTE OUT.json"""
import json, sys
a = sys.argv; r9 = json.load(open(a[1], encoding="utf-8")); M = [tuple(map(int, x.split(":"))) for x in a[2].split(",")]; p4, find, fnote = int(a[3]), int(a[4]), a[5]
def fit(xs, ys):
    n = len(xs); mx, my = sum(xs) / n, sum(ys) / n; sxx = sum((x - mx) ** 2 for x in xs); b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx; return my - b * mx, b
T = [t for t, _, _ in M]; fp, bp = fit([p for _, p, _ in M], T); ft, bt = fit([c for _, _, c in M], T)
other = [c - p for _, p, c in M]; meas = r9["measured_total"] + sum(T)
x4c, x4h = p4 + sum(other) / len(other), p4 + max(other); s4c, s4h = ft + bt * x4c, ft + bt * x4h
ok_fit = bt > 0 and ft > 0
cen = meas + 1.1 * s4c + find; hi = meas + 1.1 * s4h + find
rep = {"schema": "m8_fixconf_projection.v4", "label": "MEASURED: lanes through K68 (r9) and FC sittings 1-3 (usage.py on each transcript; tool-result characters from the same). ESTIMATE: sitting 4 from the fit, +10% growth (ruling), and the find test.",
       "measured_total": int(meas), "sittings": [{"real_tokens": t, "part_chars": p, "tool_result_chars": c, "other_reading_chars": c - p} for t, p, c in M],
       "fit_on_part_chars": {"fixed": int(fp), "rate": round(bp, 3), "usable": False, "why": "the three sittings held 191,560-192,152 part characters while their tokens ran 3.30M-4.83M, so a line through them says nothing about a smaller sitting (its slope is %s)" % round(bp, 1)},
       "fit_on_tool_result_chars": {"fixed": int(ft), "rate": round(bt, 3), "usable": ok_fit},
       "s4": {"part_chars": p4, "tool_result_chars_central": int(x4c), "tool_result_chars_high": int(x4h), "basis": "part characters plus the mean (central) or largest (high) other reading of sittings 1-3", "tokens_central": int(s4c), "tokens_high": int(s4h), "growth_allowance": "10%"},
       "find_test": {"tokens": find, "basis": fnote}, "projection": {"central_with_allowance": int(cen), "high_with_allowance": int(hi)},
       "rule": "central plus allowance under 81M -> sitting 4 then the find test; otherwise launch nothing and file the numbers (the orchestrating session puts A/B/C to Lowell)", "verdict": "GO" if cen <= 81e6 and ok_fit else "LAUNCH NOTHING: over 81M or no usable fit", "margin_M": round((81e6 - cen) / 1e6, 2)}
open(a[6], "x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({k: rep[k] for k in ("measured_total", "fit_on_part_chars", "fit_on_tool_result_chars", "s4", "projection", "verdict", "margin_M")}, ensure_ascii=False)[:1500])
