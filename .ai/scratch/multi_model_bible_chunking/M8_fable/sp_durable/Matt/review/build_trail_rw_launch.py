"""SECOND WRITING (after the record check; template BRIEF_TRAIL_RW.template.md). Build the brief and launch message of one story writer (Opus) for Matthew's decision trail. Writes, create-only: Matt/review/BRIEF_TRAIL_T<n>.md and launch_message_TRAIL_T<n>.txt; --dry-run writes nothing.
usage: build_trail_launch.py --packet REL --share N [--execution N] [--calls N] [--dry-run]"""
import argparse, json, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent; sys.path[:0] = [str(HERE), str(BK / "tools")]
import build_reader_launch as rd  # noqa: E402
w, lmc = rd.w, rd.lmc; win = lambda r: "SP\\" + r.replace("/", "\\")  # noqa: E731
ap = argparse.ArgumentParser(); ap.add_argument("--packet", required=True); ap.add_argument("--share", type=int, required=True); ap.add_argument("--execution", type=int, default=1); ap.add_argument("--calls", type=int, default=60); ap.add_argument("--dry-run", action="store_true"); a = ap.parse_args()
model = lmc.OPUS; tag = "_T%d%s" % (a.share, "" if a.execution == 1 else "_e%d" % a.execution); att = "matt_trail_T%d_a1" % a.share; out = rd.OUTS / ("trail" + tag); digest = lambda r: w.sha((SP / r).read_bytes())  # noqa: E731
facts, ids = ("%s/T%d_%s" % (a.packet, a.share, x) for x in ("facts.md", "ids.json")); F = json.loads((SP / ids).read_text(encoding="utf-8")); spans = [f["span"] for f in F.values()]
P = [(facts, "READ whole, in ranges", "the facts of your decisions"), (ids, "for check_stories.py; do not open it", "the same facts as data"), ("Matt/review/check_stories.py", "RUN as named under SELF-CHECK", "the form check of the stories"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names")]
pins = ["| input | sha256 |", "|---|---|"] + ["| `%s` | `%s` |" % (win(r), digest(r)) for r, _, _ in P] + ["", "How you may use each input:", ""] + ["- `%s`: %s. %s." % (win(r), u, x[0].upper() + x[1:]) for r, u, x in P]
rng = [lmc.ledger_range(w.M8, g) for g in ("OW-36", "OW-49")]; pins.append("- `SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines %d-%d and %d-%d only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change." % (*rng[0], *rng[1]))
eff = w.worker_block(w.M8); body = (HERE / "BRIEF_TRAIL_RW.template.md").read_text(encoding="utf-8")
for k, v in {"{{MODEL}}": model, "{{SHARE}}": str(a.share), "{{N}}": str(len(F)), "{{SPAN}}": "%s to %s" % (spans[0].split("-")[0], spans[-1].split("-")[-1]), "{{ATTEMPT}}": att, "{{EXECUTION}}": "%s#e%d" % (att, a.execution), "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out, "{{OUT}}": str(out), "{{SP}}": str(SP), "{{PINS}}": "\n".join(pins), "{{IDS}}": win(ids), "{{CALLS}}": str(a.calls)}.items(): body = body.replace(k, v)
if re.search(r"\{\{[A-Z_]+\}\}", body) or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
rep = {"role": "trail", "model": model, "decisions": len(F), "brief_bytes": len(body.encode("utf-8")), "out": str(out)}; lane = lmc.lane_sentence("Matt", "writer", model)
if a.dry_run: print(json.dumps({"dry_run": True, **rep, "lane": lane})); sys.exit(0)
brief, msgf = HERE / ("BRIEF_TRAIL%s.md" % tag), HERE / ("launch_message_TRAIL%s.txt" % tag); w.write_once(brief, body.encode("utf-8")); b = w.sha(brief.read_bytes())
w.write_once(msgf, w.MESSAGE.format(ledger=str(w.LEDGER), lane=lane, brief=str(brief), sha=b, work="writing down, from the readers' own records, how each hard division of the book was decided", efficiency=eff, out=str(out)).encode("utf-8"))
r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Matt", "--message", str(msgf), "--lane-model", model], cwd=str(SP), capture_output=True, text=True, encoding="utf-8"); print(json.dumps({**rep, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout)}, ensure_ascii=False))
