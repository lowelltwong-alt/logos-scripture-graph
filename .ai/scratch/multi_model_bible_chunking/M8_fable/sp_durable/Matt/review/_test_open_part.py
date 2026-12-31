"""Planted cases for open_part.py and the text_first check of assemble_confirm.py. usage: test_open_part.py KIT_DIR NEW_WORK_DIR"""
import hashlib, json, subprocess, sys, time
from pathlib import Path
K, W = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); W.mkdir(); D = W / "packet"; D.mkdir(); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); wr = lambda p, x: Path(p).write_bytes((x if isinstance(x, str) else json.dumps(x)).encode())
for n in (1, 2): wr(D / ("P%02d_rows.md" % n), "rows %d\n" % n)
rows = W / "rows.jsonl"; wr(rows, "{}\n"); V = lambda a, b: ["1:%d" % i for i in range(a, b + 1)]
P = [{"part": 1, "files": ["P01_text.md", "P01_rows.md"], "rows": ["R1", "R2"], "items": [1], "passages": [{"from": "1:1", "to": "1:12", "verses": V(1, 12)}], "edge_zone": V(3, 9), "row_starts": ["1:3", "1:6", "1:9"], "touch": {v: (["R1"] if int(v[2:]) < 6 else ["R1", "R2"] if v == "1:6" else ["R2"]) for v in V(3, 9)}},
     {"part": 2, "files": ["P02_text.md", "P02_rows.md"], "rows": ["R3"], "items": [2], "passages": [{"from": "1:20", "to": "1:30", "verses": V(20, 30)}], "edge_zone": V(23, 27), "row_starts": ["1:23", "1:27"], "touch": {v: ["R3"] for v in V(23, 27)}}]
wr(D / "todo.json", {"text_first": True, "book": "Matt", "rows_sha256": sha(rows), "judge_rows": ["R1", "R2", "R3"], "renumbered_rows": [], "items": [1, 2], "not_made": [], "fix_list_sha256": "x", "files": {"P01_rows.md": sha(D / "P01_rows.md"), "P02_rows.md": sha(D / "P02_rows.md")}, "parts": P})
why = "the narrator starts a new scene in another place"
def e(n, starts, **k): q = P[n - 1]["passages"][0]; return {"part": n, "passages": [{"from": q["from"], "to": q["to"], "starts": [{"at": s, "sure": "clear", "why": why} for s in starts], "doubts": [], "none": "", **k}]}
def ans(n, edges, fail=()): return {"reviewer_model": "m", "edges": [{"at": a, "keep": k, "why": why} for a, k in edges], "rows": [{"decision_id": r, "verdict": "fail" if r in fail else "pass", "kind": "boundary", "note": why} for r in P[n - 1]["rows"]], "items": [{"n": i, "settled": True, "note": why} for i in P[n - 1]["items"]], "renumbered_table_read": True, "open_end_rulings": []}
N = [0, 0]; c = [0]
def out(): c[0] += 1; o = W / ("o%02d" % c[0]); o.mkdir(); return o
def run(*a): time.sleep(.03); r = subprocess.run([sys.executable, "-B", str(K / a[0]), *map(str, a[1:])], capture_output=True, text=True, encoding="utf-8"); return r.returncode, r.stdout + r.stderr
def op(o, n): return run("open_part.py", "open", "--todo", D / "todo.json", "--out", o, "--part", n)
def fin(o): return run("open_part.py", "finish", "--todo", D / "todo.json", "--out", o)
def asm(o, own=True): return run("assemble_confirm.py", "--todo", D / "todo.json", "--answers", o / "A01.json", o / "A02.json", "--rows", rows, "--model", "m", "--writer-model", "w", *(["--own-first", o / "own_first.json"] if own else []), "--out", o / "confirm.json")
def case(name, got, code, word=""): ok = got[0] == code and word in got[1]; N[ok] += 1; print("ok  " if ok else "FAIL", name, "" if ok else got)
def put(o, f, x): time.sleep(.03); wr(o / f, x)
o = out(); case("open without an own division is refused", op(o, 1), 2, "save your own division"); case("no rows were handed over", (int((o / "P01_rows.md").exists()), ""), 0)
put(o, "E01.json", e(1, ["1:3", "1:5"])); case("open after the own division", op(o, 1), 0, "1:5"); s = json.loads((o / "seal_01.json").read_text())["differences"]
case("the differences are exact", (int(s != [{"at": "1:5", "who": "mine only"}, {"at": "1:6", "who": "row only"}, {"at": "1:9", "who": "row only"}]), str(s)), 0); case("a second open is refused", op(o, 1), 2, "opened before")
put(o, "E02.json", e(2, ["1:23", "1:27"])); case("part 2 before the answers of part 1 is refused", op(o, 2), 2, "no answer file yet")
put(o, "A01.json", ans(1, [("1:5", "row"), ("1:6", "row"), ("1:9", "row")])); case("part 2 opens after part 1 is answered", op(o, 2), 0, '"differences_to_answer_in_edges": []'); put(o, "A02.json", ans(2, []))
case("assemble before finish is refused", asm(o, False), 2, "open_part.py finish"); case("finish passes", fin(o), 0, "PASS"); case("assemble after finish passes", asm(o), 0)
put(o, "A02.json", ans(2, [], ["R3"])); (o / "confirm.json").rename(o / "confirm_1.json"); case("answers changed after finish are refused", asm(o), 2, "answers must be the ones")
def full(e1, a1, late=None):
    o = out(); put(o, "E01.json", e1); r = op(o, 1); put(o, "A01.json", a1); put(o, "E02.json", e(2, ["1:23", "1:27"])); op(o, 2); put(o, "A02.json", ans(2, []))
    if late: put(o, "E01.json", late)
    return o
A = [("1:5", "row"), ("1:6", "row"), ("1:9", "row")]
case("own division changed after the seal", fin(full(e(1, ["1:3", "1:5"]), ans(1, A), e(1, ["1:3", "1:6", "1:9"]))), 2, "changed after")
case("a difference without an answer", fin(full(e(1, ["1:3", "1:5"]), ans(1, A[:2]))), 2, "must answer exactly"); case("own division kept, but no row fails", fin(full(e(1, ["1:3", "1:5"]), ans(1, [("1:5", "mine")] + A[1:]))), 2, "must fail with kind boundary")
case("own division kept and the row fails", fin(full(e(1, ["1:3", "1:5"]), ans(1, [("1:5", "mine")] + A[1:], ["R1"]))), 0, "PASS")
for name, x, w in (("a start outside the passage", e(1, ["2:3"]), "not a verse"), ("no start and no reason", e(1, []), "must say why"), ("another part's file", {**e(1, ["1:3"]), "part": 2}, "it says part"), ("a passage left out", {"part": 1, "passages": []}, "are not the 1 passages")):
    o = out(); put(o, "E01.json", x); case(name + " is refused", op(o, 1), 2, w)
o = out(); put(o, "E01.json", e(1, ["1:3"])); put(o, "A01.json", ans(1, [])); case("an answer written before the rows were opened is refused", op(o, 1), 2, "never opened")
o = out(); put(o, "E01.json", e(1, [], none="one long speech runs through the whole passage")); case("no start, with a reason, opens", op(o, 1), 0, "OPEN")
print(json.dumps({"passed": N[1], "failed": N[0]})); sys.exit(bool(N[0]))
