"""Damage a copy of one reader's report and see that gen_reader_test_acts.py refuses it. usage (from sp_durable): adv_gen.py CORR_DIR"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path
W = Path(sys.argv[1]); base = json.loads((W / "cfg.json").read_text(encoding="utf-8")); T = Path(tempfile.mkdtemp(prefix="advgen_", dir=W))
RD = T / "readers"; shutil.copytree(base["readers_dir"], RD, ignore=shutil.ignore_patterns("E*.json", "G*.json")); P = RD / "K32" / "record_check_K32.json"; clean = P.read_bytes()
def run(name, change, want, cfgchange=None):
    d = json.loads(clean); change(d); P.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8"); c = {**base, "readers_dir": RD.as_posix(), **(cfgchange or {})}; (T / "c.json").write_text(json.dumps(c), encoding="utf-8"); out = T / ("%s.json" % name)
    r = subprocess.run([sys.executable, str(W / "gen_reader_test_acts.py"), str(T / "c.json"), str(out)], capture_output=True, text=True, encoding="utf-8")
    ok = (r.returncode == 0 and out.exists()) if want is None else (r.returncode == 1 and not out.exists() and want in r.stdout); print("HOLDS" if ok else "FAILS", name, r.returncode, "" if ok else (r.stdout + r.stderr)[-700:]); return ok
F = [{"n": 1, "verdict": "true", "why": "a b c d"}, {"n": 2, "verdict": "false", "why": "a b c d"}]
res = [run("unchanged", lambda d: None, None), run("words_false", lambda d: d.update(words=F), "K32/words/2"), run("others_false", lambda d: d.update(others=F), "K32/others/2"),
 run("missing", lambda d: d.update(missing_from_list=[{"decision_id": "M8-Acts-013"}]), "K32/missing_from_list/M8-Acts-013"), run("boundary", lambda d: d.update(boundary_wrong=[{"decision_id": "M8-Acts-154"}]), "calls a boundary wrong"),
 run("row_unlisted", lambda d: d["row_statements_false"].append({"decision_id": "M8-Acts-153", "text": "x"}), "not on the list"), run("row_dropped", lambda d: d.update(row_statements_false=[]), "names one no report has"),
 run("words_answered", lambda d: d.update(words=F), None, {"list_answers": {**base["list_answers"], "K32/words/2": "said"}}), run("answer_to_nothing", lambda d: None, "an answer to nothing", {"list_answers": {**base["list_answers"], "K32/words/2": "said"}})]
shutil.rmtree(T); print("ALL HOLD" if all(res) else "SOMETHING FAILS"); sys.exit(0 if all(res) else 1)
