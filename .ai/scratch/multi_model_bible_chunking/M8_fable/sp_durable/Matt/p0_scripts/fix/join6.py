"""Join Matthew's six confirm sittings (C1-C6) and assemble the confirm record for the final rows. usage: join6.py SP OUTDIR"""
import json, subprocess, sys
from pathlib import Path
SP, W = Path(sys.argv[1]), Path(sys.argv[2]); R = SP / "Matt/review"; R1 = R / "r1"; C = R1 / "confirm"; fin = R1 / "rows_fixed.b5.jsonl"
def run(*a): g = subprocess.run([sys.executable, "-B", *map(str, a)], capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL); print(g.stdout[-1500:], g.stderr[-1500:]); return g.returncode
S = [[C / "packet_1" / ("todo_C%d.json" % n), R1 / "rows_fixed.b3.jsonl", R1 / "FIX_LIST.b1-b3.json"] for n in (1, 2, 3, 4)] + [[C / "packet_2/todo_C5.json", R1 / "rows_fixed.b4.jsonl", R1 / "FIX_LIST.b1-b4.json"], [C / "packet_3/todo_C6.json", fin, R1 / "FIX_LIST.b1-b5.json"]]
S = [",".join(map(str, s + [C / ("C%d" % n) / "own_first.json"] + sorted((C / ("C%d" % n)).glob("A[0-9][0-9].json")))) for n, s in enumerate(S, 1)]
J = W / "J"; rc = run(R / "join_sittings.py", "--final", fin, "--list", R1 / "FIX_LIST.b1-b5.json", "--report", R1 / "fix_check.b1-b5.json", *[x for s in S for x in ("--sitting", s)], "--out", J)
if rc: sys.exit("join refused")
rc = run(R / "assemble_confirm.py", "--todo", J / "todo_joined.json", "--answers", *json.loads((J / "answers_joined.json").read_text(encoding="utf-8")), "--rows", fin, "--model", "claude-sonnet-5-5", "--writer-model", "claude-opus-5-5", "--out", J / "confirm.json", "--own-first", J / "own_first_joined.json")
c = json.loads((J / "confirm.json").read_text(encoding="utf-8")); need = set(json.loads((R1 / "fix_check.b1-b5.json").read_text(encoding="utf-8"))["closer_needs"])
print("rc", rc, "verdict", c["verdict"], "rows", len(c["rows"]), "items", len(c["items"]), "read again", len(c["read_again"]), "earlier fails", [x["decision_id"][-3:] for x in c["read_again"] if x.get("earlier_verdict") == "fail"], "needed and not checked", sorted(need - set(c["checked_decision_ids"])))
