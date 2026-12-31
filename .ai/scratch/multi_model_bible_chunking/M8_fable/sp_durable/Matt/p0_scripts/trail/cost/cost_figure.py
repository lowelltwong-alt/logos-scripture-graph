"""The cost figure for everything left on Matthew (the coordinating session's answers R206, 2026-12-22T17:16-17:19Z, and its K70 note): measured record-reader lanes (usage.py on
each run's own transcript), a fit of real tokens on tool-result characters over the lean lanes, the fixed cost of a one-decision sitting, the two shapes for what is left of the
three new entries (034, 070, 164), the two readers for 099/108/113/073 (R205 B), the ten readers asked again (from their measured last context plus the message, at K65's measured
rate), the find test (the filed basis) and the close. Writes nothing but OUT.  usage (from SP/Matt): cost_figure.py USAGE_PY K65_USAGE_BEFORE K70_AGENT OUT.json (create-only)"""
import json, re, subprocess, sys
from pathlib import Path
UP, K65B, K70A, OUT = sys.argv[1:5]; P = Path(UP).parent  # noqa: F841
TD = Path("C:/Users/lowel/.claude/projects/C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View/3ec0b00b-7ff5-4ce6-b9bf-de32ae832af8/subagents")
def usage(name, tr):
    o = subprocess.run([sys.executable, "-B", UP, f"{name}={tr}"], capture_output=True, text=True, encoding="utf-8").stdout
    g = lambda k: int(re.search(k + r" (\d+)", o).group(1))  # noqa: E731
    return {"real": g("all"), "calls": g("calls"), "tr_chars": g("tool-result chars"), "largest": g("largest context")}
W = [json.loads(l) for l in Path("decision_trail/worker_runs.v4.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
runs = {}
for r in W:
    m = re.fullmatch(r"matt_trailread_K(\d+)_a1#e1", r["run"])
    if m and (6 <= int(m.group(1)) <= 11 or int(m.group(1)) >= 50): runs["K" + m.group(1)] = r["agent_id"]
runs["K70"] = K70A
lanes = {}
for k, a in runs.items():
    tr = TD / f"agent-{a}.jsonl"; u = usage(k, tr)
    if k == "K65":  # its transcript now also holds the later answer: the first run is the usage taken just before the question
        o = Path(K65B).read_text(encoding="utf-8"); g = lambda s: int(re.search(s + r" (\d+)", o).group(1))  # noqa: E731
        u = {"real": g("all"), "calls": g("calls"), "tr_chars": g("tool-result chars"), "largest": g("largest context")}
    rc = json.loads(Path(f"decision_trail/readers/{k}/record_check_{k}.json").read_text(encoding="utf-8")); u["decisions"] = len(rc.get("decisions") or []); lanes[k] = u
lean = {k: v for k, v in lanes.items() if int(k[1:]) >= 50}
def fit(d):
    xs, ys = [v["tr_chars"] for v in d.values()], [v["real"] for v in d.values()]; n = len(xs); mx, my = sum(xs) / n, sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs); return my - b * mx, b
a, b = fit(lean); pred = lambda tr: a + b * tr  # noqa: E731
res = {k: round(v["real"] / pred(v["tr_chars"]) - 1, 4) for k, v in lanes.items()}; hi = max(res[k] for k in lean)
view = lambda c, d: subprocess.run([sys.executable, "-B", "p0_scripts/trail/rc_view.v5.py", c, d], capture_output=True, text=True, encoding="utf-8").stdout  # noqa: E731
def part(d):
    return sum(len(f"===== M8-Matt-{d} : {c} =====\n") + sum(len(l) + 1 for l in view(c, d).rstrip("\n").split("\n")) for c in ("text", "reasons", "readers", "changes", "endreview", "entry", "story"))
P3 = {d: part(d) for d in ("034", "070", "164")}; P4 = {d: part(d) for d in ("099", "108", "113", "073")}
k70 = lanes["K70"]; other = k70["tr_chars"] - P3["034"]          # what a sitting reads besides its share (brief, ledger lines, checks), measured on K70
sit = lambda chars: {"part_chars": chars, "tr_chars": chars + other, "central": round(pred(chars + other)), "high": round(pred(chars + other) * (1 + hi))}  # noqa: E731
shapeA = {"one_decision_per_sitting": [sit(P3["070"]), sit(P3["164"]), sit(P3["034"]), sit(P3["070"]), sit(P3["164"])],
          "one_sitting_per_reader": [sit(P3["070"] + P3["164"]), sit(sum(P3.values()))]}
shapeB = {"one_decision_per_sitting": [sit(P4[d]) for d in P4] * 2, "one_sitting_per_reader": [sit(sum(P4.values()))] * 2}
tot = lambda L: {"central": sum(x["central"] for x in L), "high": sum(x["high"] for x in L)}  # noqa: E731
# asked again: the K65 question cost its prior last context, plus the message, plus the reply (measured)
k65b = lanes["K65"]; ask = json.loads(Path("decision_trail/readers/K65/later_answer_K65.json").read_text(encoding="utf-8"))["cost"]["real_tokens"]
msg65 = len(Path("decision_trail/readers/K65/ask_K65.txt").read_text(encoding="utf-8")); rate = (ask - k65b["largest"]) / msg65
THIN = {"K52": ["076"], "K56": ["111"], "K57": ["117"], "K59": ["135", "136", "140", "141"], "K60": ["142", "145"], "K61": ["157", "158"], "K62": ["167"], "K63": ["168", "169", "171"], "K66": ["194"], "K67": ["204"]}
frame = msg65 - len(view("entry", "182").rstrip("\n"))
again = {}
for k, ds in THIN.items():
    m = frame + sum(len(view("entry", d).rstrip("\n")) + 2 for d in ds); c = lanes[k]["largest"] + rate * m
    again[k] = {"thin": ds, "last_context": lanes[k]["largest"], "message_chars": m, "central": round(c), "high": round(lanes[k]["largest"] + rate * m * 1.25 + 3000)}
AG = {"central": sum(v["central"] for v in again.values()), "high": sum(v["high"] for v in again.values())}
proj = json.loads(Path("decision_trail/readers/FC/projection_course_c.v1.json").read_text(encoding="utf-8"))
FT = {"central": proj["find_test"]["tokens"], "high": round(proj["find_test"]["tokens"] * 1.10), "basis": proj["find_test"]["basis"]}
measured = 80384889 + k70["real"] + ask; cap = 84114393
def total(sa, sb):
    c = sa["central"] + sb["central"] + AG["central"] + FT["central"]; h = sa["high"] + sb["high"] + AG["high"] + FT["high"]
    return {"left_central": c, "left_high_with_10pct": round(h * 1.10), "book_central": measured + c, "book_high": measured + round(h * 1.10), "over_cap_central": measured + c - cap, "over_cap_high": measured + round(h * 1.10) - cap}
rep = {"schema": "m8_matt_cost_figure.v1", "book": "Matt", "label": "MEASURED: every lane's real tokens and tool-result characters by usage.py on its own transcript (K65's first run from the usage taken just before its question); K65's later answer and K70. ESTIMATE: everything left, from the fit and the measured rates named here.",
       "measured_total": measured, "cap": cap, "left_under_cap": cap - measured,
       "lanes": lanes, "fit_lean_K50_K70": {"fixed": round(a), "per_tool_result_char": round(b, 3), "n": len(lean), "residual_by_lane": res, "largest_positive_residual": hi},
       "k70": {"real": k70["real"], "tool_result_chars": k70["tr_chars"], "share_chars": P3["034"], "other_reading_chars": other, "fixed_cost_of_a_sitting": round(a + b * other), "per_share_char": round(b, 3),
               "plain_per_char_rate_misleads": round(k70["real"] / P3["034"], 2)},
       "check_large_shape": {k: {"decisions": lanes[k]["decisions"], "tr_chars": lanes[k]["tr_chars"], "real": lanes[k]["real"], "fit": round(pred(lanes[k]["tr_chars"])), "residual": res[k]} for k in ("K11", "K65")},
       "parts_034_070_164": P3, "parts_099_108_113_073": P4,
       "three_new_entries": {s: {"sittings": L, **tot(L)} for s, L in shapeA.items()}, "r205_b_four": {s: {"sittings": L, **tot(L)} for s, L in shapeB.items()},
       "asked_again_ten": {"rate_tokens_per_message_char_K65": round(rate, 3), "frame_chars": frame, "readers": again, **AG},
       "find_test": FT, "close": {"lane_tokens": 0, "why": "lean_close_book.py and lean_pr.py are scripts; the measured total counts lanes only, not the orchestrating session"},
       "not_priced": "values the R205 A script proof cannot prove beyond 099/108/113/073 (unknown until the proof runs; each one more decision adds about the per-share-char rate times its part characters to each of two readers' sittings); a blind confirm lane if a B reader finds a byte error (OW-40), about one K70-sized sitting",
       "totals": {"large_shapes": total(tot(shapeA["one_sitting_per_reader"]), tot(shapeB["one_sitting_per_reader"])), "small_shapes": total(tot(shapeA["one_decision_per_sitting"]), tot(shapeB["one_decision_per_sitting"]))}}
Path(OUT).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"measured": measured, "fit": rep["fit_lean_K50_K70"] | {"residual_by_lane": None}, "k70": rep["k70"], "check": rep["check_large_shape"], "P3": P3, "P4": P4,
                  "A": {s: tot(L) for s, L in shapeA.items()}, "B": {s: tot(L) for s, L in shapeB.items()}, "again": AG, "ft": [FT["central"], FT["high"]], "totals": rep["totals"]}, indent=None))
