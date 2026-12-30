"""Build the brief and launch message of Luke's find test (trail standard T10; role record_check, one fresh Sonnet lane). Ported from Hebrews' K2 builder.
The finder gets the index and its lookup script, nothing else. Create-only.
usage: build_find_launch.py --lane FT1 --index Luke/decision_trail/index_trial1/decision_index_Luke.v1.jsonl --rows ROWS [--disputes FILE] [--dry-run]"""
import argparse, importlib.util, json, os, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent; sys.path[:0] = [str(BK / "writer_lanes"), str(SP / "campaign"), str(BK / "tools")]
import build_writer_launch as w  # noqa: E402
import launch_check_lean as lcl  # noqa: E402
lmc = lcl.load(); ap = argparse.ArgumentParser()
for f in ("lane", "index", "rows", "disputes"): ap.add_argument("--" + f)
ap.add_argument("--dry-run", action="store_true"); a = ap.parse_args(); out = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv") / ("find_" + a.lane)
rows = (SP / a.rows).read_bytes(); n = sum(1 for l in rows.split(b"\n") if l.strip()); ix = [json.loads(l) for l in (SP / a.index).read_bytes().decode("utf-8").split("\n") if l.strip()]
if len(ix) != n: sys.exit("REFUSED: the index holds %d passages and the rows %d" % (len(ix), n))
P = [("campaign/decision_index/show_decision.py", "RUN in place, with `--index` as shown above; do not open it as text"), (a.index, "the index, read through that script; do not print it whole. A script of your own may search it to check your quotes"), ("campaign/decision_index/GLOSSARY.v1.md", "READ as needed: the glossary of project words that the lookup script's output points to; opening it isn't a step"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole: the continuation contract the efficiency block names")]
win = lambda f: "SP\\" + f.replace("/", "\\"); t = (HERE / "BRIEF_FIND.template.md").read_text(encoding="utf-8")
for k, v in {"LANE": a.lane, "EXECUTION": "luke_find_%s_a1#e1" % a.lane, "MODEL": lcl.MODEL, "N_ROWS": str(n), "OUT": str(out), "SP": str(SP), "INDEX": win(a.index), "ROWS_SHA": w.sha(rows), "DISPUTES_SHA": w.sha((SP / a.disputes).read_bytes()) if a.disputes else "none yet",
             "PINS": "\n".join("| `%s` | `%s` |" % (win(f), w.sha((SP / f).read_bytes())) for f, _ in P), "USES": "\n".join("- `%s`: %s." % (win(f), u) for f, u in P)}.items(): t = t.replace("{{%s}}" % k, v)
if "{{" in t or t.count("LANE-MODEL: ") != 1: sys.exit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
if a.dry_run: print(t); sys.exit(0)
eff = w.worker_block(w.M8); tag = "FIND_" + a.lane; brief, msgf = HERE / ("BRIEF_%s.md" % tag), HERE / ("launch_message_%s.txt" % tag)
w.write_once(brief, t.encode("utf-8")); b = w.sha(brief.read_bytes())
w.write_once(msgf, w.MESSAGE.format(authority=lmc.authority_paragraph("Luke", w.M8, role=lcl.ROLE, model=lcl.MODEL), brief=str(brief), sha=b, work="finding out, from a saved index alone, why one candidate reading unit of the book was divided as it was", efficiency=eff, out=str(out)).encode("utf-8"))
r = subprocess.run([sys.executable, "-B", "Luke/tools/launch_check_lean.py", "--book", "Luke", "--message", str(msgf), "--lane-model", lcl.MODEL], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
print(json.dumps({"lane": a.lane, "rows": n, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": (r.stdout or r.stderr)[-500:]}, ensure_ascii=False))
