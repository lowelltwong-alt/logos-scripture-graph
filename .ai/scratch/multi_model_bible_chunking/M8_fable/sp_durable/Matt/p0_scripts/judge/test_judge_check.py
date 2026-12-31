"""Selftest of judge_check.py, kept apart from it: its cases name the disputed places. usage: test_judge_check.py DIR_WITH_THE_CHECKER_AND_FILES"""
import json, sys, tempfile
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); HERE = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(HERE))
from judge_check import PASSAGES, run, verses  # noqa: E402
STRETCH = json.loads((HERE / "files.json").read_text(encoding="utf-8"))["stretch"]


def selftest():
    man = json.loads((HERE / "files.json").read_text(encoding="utf-8")); V = verses(HERE / "J1_text.md"); res = []
    w = lambda v: {"ref": v, "words": " ".join(V[v][2].split()[:5])}; f = lambda v: "Matt." + v.replace(":", ".")
    mk = lambda p, div=None: {"place": p, "division": div or [f(STRETCH[p].split("-")[0]) + "-" + f(STRETCH[p].split("-")[1])], "closeness": "close", "why": "x" * 90, "against": "y" * 50, "would_change": "z" * 30, "own_first": "the same as my first", "words": [w(STRETCH[p].split("-")[0]), w(STRETCH[p].split("-")[1])]}
    fr = {"passages": {p: {"seams": [], "unsure": []} for p in PASSAGES}}; fr["passages"]["A"]["seams"] = [{"seam": "1:17/1:18", "why": "a new heading begins at 1:18"}]
    good = {"formula_rule": "r" * 50, "places": [mk(p) for p in STRETCH], "rows_false": [], "open_questions": []}
    def case(name, want, edits=None, f0=None, g=None, order_=("first", "draft", "final"), mid=None):
        with tempfile.TemporaryDirectory() as td:
            o = Path(td); F, D, R = (json.loads(json.dumps(x)) for x in (f0 or fr, g or good, g or good))
            if edits: edits(F, D, R)
            for n, x in (("FIRST.json", F), ("DRAFT.json", D), ("RULING.json", R)): (o / n).write_text(json.dumps(x, ensure_ascii=False), encoding="utf-8")
            try:
                so, sys.stdout = sys.stdout, open(o / "log", "w", encoding="utf-8")
                try:
                    for s in order_:
                        run(o, s, HERE)
                        if mid and s == mid[0]: mid[1](o)
                    got = "pass"
                finally: sys.stdout.close(); sys.stdout = so
            except SystemExit as e: got = str(e)
        ok = (got == "pass") if want == "pass" else want in got; res.append(ok); print("ok  " if ok else "FAIL", name, "" if ok else "| got: " + got[:160])
    case("a good set passes all three steps", "pass")
    case("draft before first", "step first has not passed", order_=("draft",)); case("final before draft", "step draft has not passed", order_=("first", "final"))
    case("first changed after its step", "FIRST.json was changed", mid=("first", lambda o: (o / "FIRST.json").write_text(json.dumps(dict(fr, x=1)), encoding="utf-8")))
    case("draft changed after its step", "DRAFT.json was changed", mid=("draft", lambda o: (o / "DRAFT.json").write_text("{}", encoding="utf-8")))
    case("a passage left out", "passages must be exactly", lambda F, D, R: F["passages"].pop("G")); case("a seam that skips a verse", "not a seam between", lambda F, D, R: F["passages"]["A"]["unsure"].append("1:5/1:7"))
    case("a place left out", "places must be exactly", lambda F, D, R: D["places"].pop()); case("a gap", "without a gap", lambda F, D, R: D["places"][0].update(division=["Matt.1.1-Matt.1.5", "Matt.1.7-Matt.1.17"]))
    case("part of a place uncovered", "must cover all", lambda F, D, R: D["places"][0].update(division=["Matt.1.1-Matt.1.16"])); case("words not in the verse", "does not stand in", lambda F, D, R: D["places"][0]["words"].append({"ref": "1:2", "words": "no such words here"}))
    case("a mark-only quotation", "does not stand in", lambda F, D, R: D["places"][0]["words"].append({"ref": "1:2", "words": "..."}))
    B = [i for i, p in enumerate(STRETCH) if p == "B"][0]; split = lambda F, D, R: [x["places"][B].update(division=["Matt.7.24-Matt.7.27", "Matt.7.28-Matt.7.29"]) for x in (D, R)]
    case("one formula treated apart, no reason", "not treated alike", split); case("the same, with a reason", "pass", lambda F, D, R: (split(F, D, R), [x.update(formula_exceptions="e" * 50) for x in (D, R)]))
    case("a unit ending inside a row", "begin or end inside a row", lambda F, D, R: [x["places"][[i for i, p in enumerate(STRETCH) if p == "D"][0]].update(division=["Matt.12.22-Matt.12.31"]) for x in (D, R)])
    case("the joined unit run on to a row's edge", "pass", lambda F, D, R: [x["places"][[i for i, p in enumerate(STRETCH) if p == "D"][0]].update(division=["Matt.12.22-Matt.12.37"]) for x in (D, R)])
    case("changed after the rows, unexplained", "changed_after_rows", lambda F, D, R: R["places"][0].update(division=["Matt.1.1-Matt.1.11", "Matt.1.12-Matt.1.17"])); case("bad closeness", "closeness is one of", lambda F, D, R: D["places"][0].update(closeness="medium"))
    print("selftest", "PASS" if all(res) else "FAIL", "%d of %d" % (sum(res), len(res))); return 0 if all(res) else 1

if __name__ == "__main__": sys.exit(selftest())
