"""End to end on Matthew's real rows with planted answers. usage: test_join.py KIT SP WORK LIST1 LOG1"""
import copy, hashlib, json, subprocess, sys
from pathlib import Path
K, SP, W = Path(sys.argv[1]).resolve(), Path(sys.argv[2]), Path(sys.argv[3]); W.mkdir(); R1 = SP / "Matt/review/r1"; sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); w = lambda p, x: Path(p).write_bytes((json.dumps(x, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))  # noqa: E731
run = lambda s, *a: subprocess.run([sys.executable, "-B", str(K / s), *map(str, a)], capture_output=True, text=True, encoding="utf-8"); rows = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").split("\n") if x]; wr = lambda p, r: Path(p).write_bytes(("\n".join(json.dumps(x, ensure_ascii=False) for x in r) + "\n").encode("utf-8"))  # noqa: E731
bad = []; n = 0
def ok(nm, c, why=""):
    global n
    n += 1; print("ok  " if c else "FAIL", nm, "" if c else str(why)[-600:]); bad.append(nm) if not c else None
rev, b1 = R1 / "reviewed_rows.jsonl", R1 / "rows_fixed.b1.jsonl"; HOLD = ["M8-Matt-%03d" % x for x in (86, 87, 88, 89, 90, 119, 120, 121, 122, 123, 148, 149, 150)]
# the last batch: one held row gets another sentence, 149 another grade
A = rows(b1); B2 = copy.deepcopy(A)
for r in B2:
    if r["decision_id"] == "M8-Matt-121": r["boundary_rationale"] += " Planted."
    if r["decision_id"] == "M8-Matt-149": r["confidence_grade" if "confidence_grade" in r else "confidence"] = "medium_low"
wr(W / "final.jsonl", B2); gf = "confidence_grade" if "confidence_grade" in A[0] else "confidence"
w(W / "l2.json", {"rows_sha256": sha(b1), "items": [{"n": 1, "rows": ["M8-Matt-121"], "kind": "fact", "source": "ruling", "wrong": "planted wrong", "evidence": "planted evidence", "should_stand": "planted"}, {"n": 2, "rows": ["M8-Matt-149"], "kind": "fact", "source": "ruling", "wrong": "planted grade", "evidence": "row 148", "should_stand": "medium_low"}]})
w(W / "g2.json", {"items": [{"n": 1, "status": "done", "rows": {"M8-Matt-121": ["boundary_rationale"]}, "note": ""}, {"n": 2, "status": "done", "rows": {"M8-Matt-149": [gf]}, "note": ""}]})
L1, G1 = R1 / "FIX_LIST.b1.json", R1 / "FIX_LOG.b1.json"
def chain(tag, after, *lg):
    q = run("combine_lists.py", rev, W / (tag + "l.json"), W / (tag + "g.json"), *lg); q2 = run("check_fix_pass.py", "--before", rev, "--after", after, "--list", W / (tag + "l.json"), "--log", W / (tag + "g.json"), "--review", R1 / "review.json", "--out", W / (tag + "rep.json")); return q2.returncode == 0, q.stderr + q2.stdout + q2.stderr
def packet(tag, after, hold, first, out): return run("mk_confirm_packet.py", SP, "Matt", "--before", rev, "--after", after, "--list", W / (tag + "l.json"), "--log", W / (tag + "g.json"), "--report", W / (tag + "rep.json"), "--out", W / out, "--part-kb", 45, "--first-part", first, "--hold", ",".join(hold))
c = chain("one", b1, L1, G1); ok("batch 1 checks as one list", *c); c = chain("two", W / "final.jsonl", L1, G1, W / "l2.json", W / "g2.json"); ok("both batches check as one list", *c)
q = packet("one", b1, HOLD, 1, "pk1"); ok("packet 1", q.returncode == 0, q.stderr); T1 = j(W / "pk1/todo.json"); others = [k for k in (r["decision_id"] for r in B2) if k in T1["judge_rows"]]
q = packet("two", W / "final.jsonl", others, len(T1["parts"]) + 1, "pk2"); ok("packet 2 goes on with the numbers", q.returncode == 0 and j(W / "pk2/todo.json")["parts"][0]["part"] == len(T1["parts"]) + 1, q.stderr); T2 = j(W / "pk2/todo.json"); print("   packet 2 judges", T2["judge_rows"], "items", T2["items"])
def answer(T, d):
    d.mkdir(); fs = []
    for i, p in enumerate(T["parts"]): f = d / ("A%02d.json" % p["part"]); w(f, {"reviewer_model": "claude-sonnet-5-5", "rows": [{"decision_id": k, "verdict": "pass", "note": ""} for k in p["rows"]], "items": [{"n": x, "settled": True, "note": "the words of the verse bear the refusal out"} for x in p["items"]], "renumbered_table_read": p is T["parts"][-1], "open_end_rulings": []}); fs.append(f)
    w(d / "own.json", {"status": "PASS", "parts": [{"part": p["part"], "answers_sha256": sha(f)} for p, f in zip(T["parts"], fs)]}); return fs
f1, f2 = answer(T1, W / "a1"), answer(T2, W / "a2"); s1 = ",".join(map(str, [W / "pk1/todo.json", b1, W / "onel.json", W / "a1/own.json", *f1])); s2 = ",".join(map(str, [W / "pk2/todo.json", W / "final.jsonl", W / "twol.json", W / "a2/own.json", *f2]))
def join(out, *s, final=W / "final.jsonl", tag="two"): return run("join_sittings.py", "--final", final, "--list", W / (tag + "l.json"), "--report", W / (tag + "rep.json"), "--out", W / out, *[x for y in s for x in ("--sitting", y)])
q = join("j", s1, s2); ok("the sittings join", q.returncode == 0 and '"all_same": true' in q.stdout, q.stdout + q.stderr); print("  ", q.stdout.strip())
q = run("assemble_confirm.py", "--todo", W / "j/todo_joined.json", "--own-first", W / "j/own_first_joined.json", "--answers", *j(W / "j/answers_joined.json"), "--rows", W / "final.jsonl", "--model", "claude-sonnet-5-5", "--writer-model", "claude-opus-5-5", "--out", W / "confirm.json"); ok("one confirm record comes out", q.returncode == 0 and '"pass"' in q.stdout, q.stdout + q.stderr)
C = j(W / "confirm.json"); ok("the closer's rule: every changed row and neighbour is in it", set(j(W / "tworep.json")["closer_needs"]) <= set(C["checked_decision_ids"]) and C["rows_sha256"] == sha(W / "final.jsonl"))
q = join("x1", s1); ok("refused: the held rows were read by nobody", q.returncode == 2 and "no sitting read it" in q.stdout, q.stdout)
X = copy.deepcopy(B2); k0 = T1["judge_rows"][0]; [r.update(boundary_rationale=r["boundary_rationale"] + " Later.") for r in X if r["decision_id"] == k0]; wr(W / "late.jsonl", X); g = j(W / "g2.json"); l = j(W / "l2.json"); l["items"].append({"n": 3, "rows": [k0], "kind": "fact", "source": "ruling", "wrong": "x", "evidence": "y", "should_stand": "z"}); g["items"].append({"n": 3, "status": "done", "rows": {k0: ["boundary_rationale"]}, "note": ""}); w(W / "l3.json", l); w(W / "g3.json", g)
c = chain("three", W / "late.jsonl", L1, G1, W / "l3.json", W / "g3.json"); ok("a later change checks", *c); q = join("x2", s1, s2, final=W / "late.jsonl", tag="three"); ok("refused: a row changed after it was read", q.returncode == 2 and "%s is not the row that sitting 1 read" % k0 in q.stdout, q.stdout)
l = j(W / "twol.json"); l["items"][0]["should_stand"] += " More."; w(W / "fourl.json", l); w(W / "fourg.json", j(W / "twog.json")); q = run("check_fix_pass.py", "--before", rev, "--after", W / "final.jsonl", "--list", W / "fourl.json", "--log", W / "fourg.json", "--review", R1 / "review.json", "--out", W / "fourrep.json"); q = join("x3", s1, s2, tag="four"); ok("refused: a change was worded otherwise", q.returncode == 2 and "worded otherwise" in q.stdout, q.stdout)
q = join("x4", s1.replace("a1%sown" % ("\\" if "\\" in s1 else "/"), "a2%sown" % ("\\" if "\\" in s1 else "/")), s2); ok("refused: the seal of another sitting", q.returncode == 2 and "seal" in q.stdout, q.stdout)
print(n - len(bad), "of", n, bad)
