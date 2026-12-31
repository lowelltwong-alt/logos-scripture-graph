"""Planted cases for --ruled in Matthew's part validator: exactly the ruled closures may stand as rows, every other is still refused. Uses the book's own reviewed rows, recut; looks only at the C1 and C7 problems.
usage: test_ruled_closures.py VALIDATOR SP_MATT RULED.json NEW_WORK_DIR"""
import json, os, re, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); V, BK, RU, W = (Path(x).resolve() for x in sys.argv[1:5]); W.mkdir(parents=True); R = [json.loads(x) for x in (BK / "review/r1/reviewed_rows.jsonl").read_text(encoding="utf-8").split("\n") if x.strip()]; fails = n = 0
def run(part, recut, name, ruled=RU):
    out = []
    for r in [r for r in R if r["writer_part"] == part]:
        for sp, ut in recut.get(r["decision_id"][-3:], [(r["span"], r["unit_type"])]): out.append({k: v for k, v in r.items() if k not in ("continuation", "writer_model")} | {"span": sp, "unit_type": ut, "review_status": "pending"})
    for i, q in enumerate(out, 1): q.update(decision_id="%s-%03d" % (part, i), chunk_index_in_book=i)
    f = W / (name + ".jsonl"); f.write_bytes("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in out).encode("utf-8"))
    g = subprocess.run([sys.executable, "-B", str(V), str(f), "--part", part, "--book-dir", str(BK)] + (["--ruled", str(ruled)] if ruled else []), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1"), stdin=subprocess.DEVNULL)
    return [x for x in json.loads(g.stdout[g.stdout.index("{"):]).get("problems", []) if re.search(r"\((C1|C7)\)", str(x))] if "{" in g.stdout else ["ERROR " + g.stderr[-200:]]
def case(name, want, got):
    global fails, n; n += 1; ok = (not got) if want is None else any(want in str(x) for x in got); fails += not ok; print("ok  " if ok else "FAIL", name, "" if ok else str(got)[:400])
m = lambda a, b=None: "Matt.%s-Matt.%s" % (a.replace(":", "."), (b or a).replace(":", ".")); D, U = "discourse_closure", "discourse_unit"
B = {"040": [(m("7:24", "7:27"), "parable"), (m("7:28", "7:29"), D)]}; C = {"063": [(m("10:40", "10:42"), U), (m("11:1"), D)]}; L = {"172": [(m("25:41", "25:46"), U)], "173": [(m("26:1", "26:2"), D)]}
for nm, p, cut in (("7:28-29", "W02", B), ("11:1", "W04", C), ("26:1-2", "W10", L)):
    case("%s as its own row is accepted with the ruling" % nm, None, run(p, cut, "ok_" + nm.replace(":", "_"))); case("%s as its own row is refused without the ruling" % nm, "(C1)", run(p, cut, "no_" + nm.replace(":", "_"), None)); case("%s left with the sayings before it is refused with the ruling" % nm, "a ruling made it a row", run(p, {}, "left_" + nm.replace(":", "_")))
case("the rows as they stood pass without the ruling (7:28)", None, run("W02", {}, "old_W02", None))
case("13:53 as its own row is still refused", "(C1)", run("W05", {"088": [(m("13:51", "13:52"), "parable"), (m("13:53"), D)]}, "e_own")); r121 = next(r for r in R if r["decision_id"].endswith("121")); case("19:1-2 as its own row is still refused", "(C1)", run(r121["writer_part"], {"121": [(m("18:23", "18:35"), "parable"), (m("19:1", "19:2"), D)]}, "h_own"))
case("a row 26:1-26:5 is still refused", "(C7)", run("W10", {"172": [(m("25:41", "25:46"), U)], "173": [(m("26:1", "26:5"), D)]}, "l5")); case("7:28 without 7:29 is refused", "(C7)", run("W02", {"040": [(m("7:24", "7:27"), "parable"), (m("7:28"), D), (m("7:29"), U)]}, "b_cut"))
case("7:28-29 typed otherwise is refused", "(C1)", run("W02", {"040": [(m("7:24", "7:27"), "parable"), (m("7:28", "7:29"), U)]}, "b_type")); r = next(r for r in R if re.match(r"Matt\.2\.\d+-Matt\.2\.23$", r["span"])); a = r["span"].split("-")[0][5:].replace(".", ":"); case("a row opening at 2:23 is still refused", "(C1)", run("W01", {r["decision_id"][-3:]: [(m(a, "2:22"), r["unit_type"]), (m("2:23"), r["unit_type"])]}, "a223"))
base = json.loads(RU.read_text(encoding="utf-8"))
for nm, ch in (("half a closure", {"closures_as_rows": [{"from": "19:1", "to": "19:1"}]}), ("a verse that is no closure", {"closures_as_rows": [{"from": "8:1", "to": "8:4"}]}), ("no closure at all", {"closures_as_rows": []}), ("no ruling named", {"ruled_by": ""})):
    q = W / ("ru_%s.json" % nm.replace(" ", "_")); q.write_text(json.dumps(base | ch), encoding="utf-8"); case("a ruling file with %s stops the run" % nm, "--ruled names something", run("W02", B, "ru", q))
print("%d of %d" % (n - fails, n)); sys.exit(1 if fails else 0)
