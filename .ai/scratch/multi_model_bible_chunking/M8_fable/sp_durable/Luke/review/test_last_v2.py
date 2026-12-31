"""Made-up answers against the general one-row checker: a full set passes, and each gap is caught. usage, from SP: test_last_v2.py CHECKER TODO WORK"""
import copy, json, subprocess, sys
from pathlib import Path
C, T, W = sys.argv[1], sys.argv[2], Path(sys.argv[3]); W.mkdir(parents=True, exist_ok=True); t = json.load(open(T, encoding="utf-8")); why = "the words in the text are these"
ok = {"decision_id": t["decision_id"], "reviewer_model": "claude-sonnet-5-5", "verdict": "pass", "kind": None, "note": "", "signs": [{"at": v, "signed": []} for v in t["verses_of_the_row"]], "statements": [{"n": n, "answer": "true", "why": why} for n in t["statements"]], "edges": {e: {"holds": True, "why": why} for e in t["edges"]}, "neighbours": [{"decision_id": n, "agrees": True, "why": why} for n in t["neighbours"]]}
def run(d, out=None): (W / "A01.json").write_text(json.dumps(d), encoding="utf-8"); return subprocess.run([sys.executable, "-B", C, "--todo", T, "--dir", str(W)] + (["--out", str(W / "confirm.json")] if out else []), capture_output=True, text=True, encoding="utf-8")
def bad(f): d = copy.deepcopy(ok); f(d); return d
cases = [("full set", ok, 0), ("no neighbours", bad(lambda d: d.pop("neighbours")), 2), ("one neighbour twice", bad(lambda d: d["neighbours"].append(d["neighbours"][0])), 2), ("neighbour without a reason", bad(lambda d: d["neighbours"][0].update(why="")), 2), ("edge missing", bad(lambda d: d["edges"].pop(t["edges"][1])), 2), ("statement missing", bad(lambda d: d["statements"].pop()), 2), ("passes with a false statement", bad(lambda d: d["statements"][5].update(answer="false")), 2), ("another passage", bad(lambda d: d.update(decision_id="M8-Luke-018")), 2), ("fail with a note", bad(lambda d: (d["statements"][5].update(answer="false"), d.update(verdict="fail", kind="fact", note="six words are needed for a note"))), 0)]
n = 0
for name, d, want in cases: r = run(d); g = r.returncode == want; n += g; print("ok " if g else "BAD", name, r.returncode, "" if g else r.stdout[:300] + r.stderr[-300:])
r = run(ok, True); print(r.stdout.strip()[-120:]); print(n, "of", len(cases)); sys.exit(0 if n == len(cases) and r.returncode == 0 else 1)
