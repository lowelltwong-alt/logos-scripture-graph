"""Matthew's find-test kit (trail standard T10), ported from Luke's FT3 by exact replacements: review/BRIEF_FIND.template.md and review/build_find_launch.py (Matthew's launch helpers and launch check).
usage: mk_find_kit.py SP OUTDIR (create-only)"""
import sys
from pathlib import Path
SP, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(exist_ok=True)
t = (SP / "Luke/review/BRIEF_FIND.template.md").read_text(encoding="utf-8"); L = t.split("\n")
i = [n for n, l in enumerate(L) if l.startswith("M8-EFFICIENCY-V1")]; assert len(i) == 1 and L[i[0] + 3].startswith("EFFICIENCY-OUT: "), L[i[0]:i[0] + 4]
L[i[0]:i[0] + 4] = ["{{EFFICIENCY}}"]; t = "\n".join(L)
def rep(old, new, n=1):
    global t; assert t.count(old) == n, (t.count(old), old); t = t.replace(old, new)
rep("# Luke find test", "# Matthew find test"); rep("The book of Luke was divided", "The book of Matthew was divided"); rep("places where Luke was divided", "places where Matthew was divided")
rep("your own knowledge of Luke", "your own knowledge of Matthew"); rep('"book": "Luke"', '"book": "Matt"'); rep('"M8-Luke-NNN", "span": "Luke.C.V-Luke.C.V"', '"M8-Matt-NNN", "span": "Matt.C.V-Matt.C.V"')
rep("write a span as `Luke.C.V-Luke.C.V`", "write a span as `Matt.C.V-Matt.C.V`"); assert "Luke" not in t, [l for l in t.split("\n") if "Luke" in l]
(O / "BRIEF_FIND.template.md").open("x", encoding="utf-8", newline="\n").write(t)
b = '''"""Build the brief and launch message of Matthew's find test (trail standard T10; one fresh Sonnet lane that knows nothing of the work and gets only the index). Made by mk_find_kit.py from Luke's
build_find_launch.py, with Matthew's launch helpers (build_reader_launch) and the campaign's launch check. Create-only; refused on an unfilled placeholder.
usage, from SP: build_find_launch.py --lane FT1 --index Matt/decision_trail/index/decision_index_Matt.v1.jsonl --rows Matt/review/r1/rows_fixed.b6.jsonl --disputes Matt/disputes.json [--dry-run]"""
import argparse, json, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent; sys.path[:0] = [str(HERE), str(BK / "tools")]
import build_reader_launch as rd  # noqa: E402
w, lmc = rd.w, rd.lmc; win = lambda f: "SP\\\\" + f.replace("/", "\\\\")  # noqa: E731
ap = argparse.ArgumentParser()
for f in ("lane", "index", "rows", "disputes"): ap.add_argument("--" + f, required=True)
ap.add_argument("--dry-run", action="store_true"); a = ap.parse_args(); out = rd.OUTS / ("find_" + a.lane); model = lmc.SONNET
rows = (SP / a.rows).read_bytes(); n = sum(1 for l in rows.split(b"\\n") if l.strip()); ix = [json.loads(l) for l in (SP / a.index).read_bytes().decode("utf-8").split("\\n") if l.strip()]
if len(ix) != n: sys.exit("REFUSED: the index holds %d passages and the rows %d" % (len(ix), n))
P = [("campaign/decision_index/show_decision.py", "RUN in place, with `--index` as shown above; do not open it as text"), (a.index, "the index, read through that script; do not print it whole. A script of your own may search it to check your quotes"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole: the continuation contract the efficiency block names")]
eff = w.worker_block(w.M8); t = (HERE / "BRIEF_FIND.template.md").read_text(encoding="utf-8")
for k, v in {"LANE": a.lane, "EXECUTION": "matt_find_%s_a1#e1" % a.lane, "MODEL": model, "N_ROWS": str(n), "OUT": str(out), "SP": str(SP), "INDEX": win(a.index), "ROWS_SHA": w.sha(rows), "DISPUTES_SHA": w.sha((SP / a.disputes).read_bytes()),
             "PINS": "\\n".join("| `%s` | `%s` |" % (win(f), w.sha((SP / f).read_bytes())) for f, _ in P),
             "USES": "\\n".join("- `%s`: %s." % (win(f), u) for f, u in P), "EFFICIENCY": eff + "EFFICIENCY-OUT: %s\\n" % out}.items(): t = t.replace("{{%s}}" % k, v)
if "{{" in t or t.count("LANE-MODEL: ") != 1: sys.exit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
rep = {"role": "find", "lane": a.lane, "model": model, "passages": n, "brief_bytes": len(t.encode("utf-8")), "out": str(out)}
if a.dry_run: print(json.dumps({"dry_run": True, **rep})); sys.exit(0)
tag = "_FIND_" + a.lane; brief, msgf = HERE / ("BRIEF%s.md" % tag), HERE / ("launch_message%s.txt" % tag); w.write_once(brief, t.encode("utf-8")); b = w.sha(brief.read_bytes())
lane = lmc.lane_sentence("Matt", "reader", model) + " This run is the find test: a newcomer who reads only the index of the decision record, not a blind reader of the text."
w.write_once(msgf, w.MESSAGE.format(ledger=str(w.LEDGER), lane=lane, brief=str(brief), sha=b, work="finding out, from a saved index alone, why one reading unit of the book was divided as it was", efficiency=eff, out=str(out)).encode("utf-8"))
r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Matt", "--message", str(msgf), "--lane-model", model], cwd=str(SP), capture_output=True, text=True, encoding="utf-8"); print(json.dumps({**rep, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout)}, ensure_ascii=False))
'''
(O / "build_find_launch.py").open("x", encoding="utf-8", newline="\n").write(b); print("ok")
