"""Do three sittings' answers pass assemble_confirm.py one by one and then all together, and are the broken ones refused? Made-up answers only. usage: test_sittings.py PACKET FINAL_ROWS NEW_DIR"""
import json, subprocess, sys
from pathlib import Path
D, F, W = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); W.mkdir(parents=True); T = json.loads((D / "todo.json").read_text(encoding="utf-8")); M = "claude-sonnet-5-5"; ref = {x["n"] for x in T["not_made"]}; last = T["parts"][-1]["part"]; bad = 0
def ans(p, name=None, **kw):
    y = {"reviewer_model": M, "rows": [{"decision_id": r, "verdict": "pass", "note": ""} for r in p["rows"]], "items": [{"n": n, "settled": True, "note": "made up: the words of the verse bear it out" if n in ref else ""} for n in p["items"]], "renumbered_table_read": p["part"] == last, "open_end_rulings": []}; y.update(kw)
    q = W / (name or "A%02d.json" % p["part"]); q.write_text(json.dumps(y), encoding="utf-8"); return str(q)
A = [ans(p) for p in T["parts"]]
def first(p, name=None, turn="yes", drop=0, **kw):
    y = {"part": p["part"], "reviewer_model": M, "places": [{"at": v, "turn": turn, "why": "made up for the test"} for v in p["places"][drop:]], "elsewhere": []}; y.update(kw); q = W / (name or "D%02d.json" % p["part"]); q.parent.mkdir(exist_ok=True); q.write_text(json.dumps(y), encoding="utf-8"); return str(q)
B = [first(p) for p in T["parts"]]
def run(label, todo, files, want, d=None):
    global bad; n = {"1": B[:5], "2": B[5:10], "3": B[10:]}.get(todo[6:7], B); r = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("assemble_confirm.py")), "--todo", str(D / todo), "--first", *(n if d is None else d), "--answers", *files, "--rows", F, "--model", M, "--writer-model", "claude-opus-5-5", "--out", str(W / (label + ".json"))], capture_output=True, text=True, encoding="utf-8")
    ok = (r.returncode == 0) == want; bad += not ok; print("ok " if ok else "BAD", label, (r.stdout or r.stderr).strip()[:150])
run("C1", "todo_C1.json", A[:5], True); run("C2", "todo_C2.json", A[5:10], True); run("C3", "todo_C3.json", A[10:], True); run("all", "todo.json", A, True)
run("wrong_sitting", "todo_C2.json", A[:5], False); run("one_missing", "todo.json", A[:14], False); run("table_unread", "todo_C3.json", A[10:14] + [ans(T["parts"][-1], "x.json", renumbered_table_read=False)], False)
p = T["parts"][6]; run("row_left_out", "todo_C2.json", [A[5], ans(p, "y.json", rows=[]), *A[7:10]], False)
run("no_first_files", "todo_C1.json", A[:5], False, []); run("first_place_missing", "todo_C1.json", A[:5], False, [first(T["parts"][0], "m/D01.json", drop=1), *B[1:5]]); run("first_wrong_part", "todo_C1.json", A[:5], False, [B[1], B[0], *B[2:5]])
run("no_then_pass_without_a_word", "todo_C1.json", A[:5], False, [first(T["parts"][0], "n/D01.json", turn="no"), *B[1:5]]); q0 = T["parts"][0]; said = ans(q0, "z.json", rows=[{"decision_id": r, "verdict": "pass", "note": "made up: the new time in the verse changed my mind"} for r in q0["rows"]])
run("no_then_pass_with_a_reason", "todo_C1.json", [said, *A[1:5]], True, [first(q0, "n/D01.json", turn="no"), *B[1:5]])
def ready(label, f, todo, want):
    global bad; r = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("check_first.py")), "--todo", str(D / todo), "--file", f], capture_output=True, text=True, encoding="utf-8"); ok = (r.returncode == 0) == want; bad += not ok; print("ok " if ok else "BAD", label, (r.stdout or r.stderr).strip()[:120])
ready("ready", first(q0), "todo_C1.json", True); ready("not_ready_missing", first(q0, "m/D01.json", drop=2), "todo_C1.json", False); ready("not_ready_bad_answer", first(q0, "b/D01.json", turn="maybe"), "todo_C1.json", False)
print("bad:", bad); sys.exit(bool(bad))
