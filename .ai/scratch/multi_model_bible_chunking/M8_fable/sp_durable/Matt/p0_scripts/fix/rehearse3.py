"""The whole end of the confirm pass on Matthew's real rows: the four real sittings, and two made-up ones for batch 4 and batch 5. usage: rehearse.py KIT SP B4DIR B5DIR PK5DIR WORK"""
import hashlib, json, subprocess, sys
from pathlib import Path
K, SP, B4, B5, P5, W = map(Path, sys.argv[1:7]); W.mkdir(); R1 = SP / "Matt/review/r1"; C = R1 / "confirm"; RV = SP / "Matt/review"; sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); w = lambda p, x: Path(p).write_bytes((json.dumps(x, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
def run(s, *a):
    r = subprocess.run([sys.executable, "-B", str(s), *map(str, a)], capture_output=True, text=True, encoding="utf-8"); return r.returncode, (r.stdout + r.stderr).strip()
MK = Path(r"C:/Users/lowel/AppData/Local/Temp/claude/s/114047245999/scratchpad/matt_seen/kit4/mk_confirm_packet.py"); bad = []
def ok(nm, c, why=""): print("ok  " if c else "FAIL", nm, "" if c else str(why)[-700:]); bad.append(nm) if not c else None
LL = [x for b in ("b1", "b2", "b3") for x in (R1 / ("FIX_LIST.%s.json" % b), R1 / ("FIX_LOG.%s.json" % b))]
print(run(RV / "combine_lists.py", R1 / "reviewed_rows.jsonl", W / "list.json", W / "log.json", *LL, B4 / "FIX_LIST.json", B4 / "FIX_LOG.json", B5 / "FIX_LIST.json", B5 / "FIX_LOG.json"))
fin = B5 / "rows_fixed.jsonl"; r = run(RV / "check_fix_pass.py", "--before", R1 / "reviewed_rows.jsonl", "--after", fin, "--list", W / "list.json", "--log", W / "log.json", "--out", W / "rep.json", "--review", R1 / "review.json"); ok("final check", j(W / "rep.json")["status"] == "PASS", r)
ids = [json.loads(l)["decision_id"] for l in fin.read_text(encoding="utf-8").split("\n") if l]; keep = ["M8-Matt-%03d" % x for x in (86, 87, 88, 89, 90, 119, 120, 121, 122, 123)]
r = run(MK, SP, "Matt", "--before", R1 / "reviewed_rows.jsonl", "--after", fin, "--list", W / "list.json", "--log", W / "log.json", "--report", W / "rep.json", "--out", W / "packet_3", "--part-kb", 45, "--first-part", 34, "--small-letters", "--groups", "M8-Matt-086,M8-Matt-087,M8-Matt-088,M8-Matt-089,M8-Matt-090/M8-Matt-119,M8-Matt-120,M8-Matt-121,M8-Matt-122,M8-Matt-123", "--hold", ",".join(x for x in ids if x not in keep)); ok("packet 3", r[0] == 0, r); print(r[1][:300])
def fake(todo, d, fail=()):
    d.mkdir(); T = j(todo); P, F = [], []
    for p in T["parts"]:
        f = d / ("A%02d.json" % p["part"]); w(f, {"reviewer_model": "claude-sonnet-5-5", "rows": [{"decision_id": k, "verdict": "fail" if k in fail else "pass", "kind": "fact", "note": "a planted fault that is long enough to read"} for k in p["rows"]], "items": [{"n": n, "settled": True, "note": "planted note with six words in it"} for n in p["items"]], "renumbered_table_read": True, "open_end_rulings": []}); F.append(f); P.append({"part": p["part"], "answers_sha256": sha(f)})
    w(d / "own_first.json", {"status": "PASS", "parts": P}); return ",".join(map(str, [d / "own_first.json"] + F))
real = [",".join(map(str, [C / "packet_1" / ("todo_C%d.json" % n), R1 / "rows_fixed.b3.jsonl", R1 / "FIX_LIST.b1-b3.json", C / ("C%d" % n) / "own_first.json"] + sorted((C / ("C%d" % n)).glob("A[0-9][0-9].json")))) for n in (1, 2, 3, 4)]
s5 = ",".join(map(str, [P5 / "packet_2t/todo.json", B4 / "rows_fixed.jsonl", P5 / "FIX_LIST.b1-b4.json"])) + "," + fake(P5 / "packet_2t/todo.json", W / "C5")
s6 = ",".join(map(str, [W / "packet_3/todo.json", fin, W / "list.json"])) + "," + fake(W / "packet_3/todo.json", W / "C6")
join = lambda S, o: run(K / "join_sittings.py", "--final", fin, "--list", W / "list.json", "--report", W / "rep.json", *[x for s in S for x in ("--sitting", s)], "--out", W / o)
r = join(real + [s5, s6], "J"); ok("six sittings join", r[0] == 0, r); print(r[1][:300])
asm = lambda o, S: run(K / "assemble_confirm.py", "--todo", W / o / "todo_joined.json", "--answers", *j(W / o / "answers_joined.json"), "--rows", fin, "--model", "claude-sonnet-5-5", "--writer-model", "claude-opus-5-5", "--out", W / o / "confirm.json", "--own-first", W / o / "own_first_joined.json")
r = asm("J", None); ok("assembled, pass", r[0] == 0 and '"pass"' in r[1], r); print(r[1][:300]); c = j(W / "J/confirm.json"); print(len(c["rows"]), "rows", len(c["items"]), "items", len(c["read_again"]), "read again;", [x["decision_id"][-3:] for x in c["read_again"] if x.get("earlier_verdict") == "fail"], [x["item"] for x in c["read_again"] if x.get("earlier_settled") is False]); ok("the earlier fails stay in the record", len([x for x in c["read_again"] if x.get("earlier_verdict") == "fail"]) == 6)
ok("every row that needs it is covered", set(j(W / "rep.json")["closer_needs"]) <= set(c["checked_decision_ids"]), sorted(set(j(W / "rep.json")["closer_needs"]) - set(c["checked_decision_ids"])))
r = join(real + [s5], "J2"); ok("refused without the held rows", r[0] == 2, r)
r = join(real + [s6], "J3"); ok("refused without the corrected rows' new reading", r[0] == 2, r)
# a fail on a row that nobody changed, read again as a pass: C5 fails 063 and a later made-up sitting passes it
f5 = ",".join(s5.split(",")[:3]) + "," + fake(P5 / "packet_2t/todo.json", W / "C5f", fail=("M8-Matt-063",)); T7 = j(P5 / "packet_2t/todo.json")
for p in T7["parts"]: p["part"] += 20
w(W / "todo7.json", T7); s7 = ",".join(map(str, [W / "todo7.json", B4 / "rows_fixed.jsonl", P5 / "FIX_LIST.b1-b4.json"])) + "," + fake(W / "todo7.json", W / "C7")
r = join(real + [f5, s6, s7], "J4"); ok("refused: a fail replaced without a change", r[0] == 2 and "063" in r[1], r)
r = join(real + [f5, s6], "J5"); ok("a new fail joins", r[0] == 0, r); r = asm("J5", None); ok("and makes the verdict fail", '"verdict": "fail"' in r[1] and "063" in r[1], r)
print("ALL OK" if not bad else bad)
