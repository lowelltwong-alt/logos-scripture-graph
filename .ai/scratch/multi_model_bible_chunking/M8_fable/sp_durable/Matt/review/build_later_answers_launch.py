"""The one reader of R279 point 1: old and new record of the end-review questions that the fix round overtook. Made from build_fixconf_launch.s6.py by mk_la_builder.py: the same efficiency block,
launch-message form and launch check; Sonnet, a reader who did not write the script. Writes, create-only: Matt/review/BRIEF_CHECK_LA_s<N>_e<M>.md and launch_message_CHECK_LA_s<N>_e<M>.txt.
usage, from SP: build_later_answers_launch.py --packet REL --sitting N --execution M [--calls N] [--dry-run]   (REL: the packet folder mk_la_packet.py made, under SP)"""
import argparse, json, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent; sys.path[:0] = [str(HERE), str(BK / "tools")]
import build_reader_launch as rd  # noqa: E402
w, lmc = rd.w, rd.lmc; win = lambda r: "SP\\" + r.replace("/", "\\")  # noqa: E731
ap = argparse.ArgumentParser(); ap.add_argument("--packet", required=True); ap.add_argument("--sitting", type=int, required=True); ap.add_argument("--execution", type=int, required=True); ap.add_argument("--calls", type=int, default=30); ap.add_argument("--n-sittings", type=int); ap.add_argument("--dry-run", action="store_true"); a = ap.parse_args()
model = lmc.SONNET; LANE = "LA"; tag = "_CHECK_%s_s%d_e%d" % (LANE, a.sitting, a.execution); att = "matt_later_answers_%s_a1" % LANE; out = rd.OUTS / ("check_%s_s%d_e%d" % (LANE, a.sitting, a.execution))
digest = lambda r: w.sha((SP / r).read_bytes())  # noqa: E731
pk = SP / a.packet; parts = sorted(pk.glob("sitting_%d_part_*.md" % a.sitting), key=lambda p: int(p.stem.split("_")[-1])); ns = a.n_sittings or len({p.name.split("_")[1] for p in pk.glob("sitting_*_part_*.md")})
if not parts: raise SystemExit("REFUSED: no part files for sitting %d in %s" % (a.sitting, a.packet))
ids = [m for p in parts for m in re.findall(r"^### (\w+) \|", p.read_text(encoding="utf-8"), re.M)]
R = [l for l in (SP / "Matt/review/r1/rows_fixed.b9.jsonl").read_text(encoding="utf-8").split("\n") if l.strip()]
P = [(p.relative_to(SP).as_posix(), "questions, old and new record, the division then and now, and the verses: read it whole") for i, p in enumerate(parts, 1)] + [
     ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "the continuation contract; open it only if your context is compacted")]
pins = ["| input | sha256 |", "|---|---|"] + ["| `%s` | `%s` |" % (win(r), digest(r)) for r, _ in P] + ["", "What each is for (all READ ONLY):", ""] + ["- `%s`: %s." % (win(r), x) for r, x in P]
rng = [lmc.ledger_range(w.M8, g) for g in ("OW-36", "OW-49")]; pins.append("\n`SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: lines %d-%d and %d-%d hold the grant; the check does not need them. Other sessions append to its end while you work, so it carries no digest here; those lines do not change." % (*rng[0], *rng[1]))
eff = w.worker_block(w.M8); body = (HERE / "BRIEF_CHECK.la.template.md").read_text(encoding="utf-8")
for k, v in {"{{LANE}}": LANE, "{{SITTING}}": str(a.sitting), "{{N_SITTINGS}}": str(ns), "{{EXECUTION}}": "%s#e%d" % (att, a.execution), "{{MODEL}}": model, "{{N_ROWS}}": str(len(R)), "{{OUT}}": str(out), "{{SP}}": str(SP), "{{CALLS}}": str(a.calls),
             "{{N_PARTS}}": str(len(parts)), "{{N_LINES}}": str(sum(l.startswith("- ") for p in parts for l in p.read_text(encoding="utf-8").split("\n"))), "{{PARTS}}": "\n".join("   %d. `%s`" % (i, win(p.relative_to(SP).as_posix())) for i, p in enumerate(parts, 1)), "{{N_ITEMS}}": str(len(ids)), "{{FIRST_ID}}": ids[0], "{{LAST_ID}}": ids[-1],
             "{{PINS}}": "\n".join(pins), "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out}.items(): body = body.replace(k, v)
if re.search(r"\{\{[A-Z_]+\}\}", body) or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
rep = {"role": "later_answers", "lane": LANE, "sitting": a.sitting, "execution": "%s#e%d" % (att, a.execution), "model": model, "items": len(ids), "parts": len(parts), "part_chars": sum(len(p.read_text(encoding="utf-8")) for p in parts), "brief_bytes": len(body.encode("utf-8")), "out": str(out)}
lane = lmc.lane_sentence("Matt", "reader", model) + " This run checks whether open questions about the division were answered by later changes; it is not a blind reader of the text."
if a.dry_run: print(json.dumps({"dry_run": True, **rep})); sys.exit(0)
brief, msgf = HERE / ("BRIEF%s.md" % tag), HERE / ("launch_message%s.txt" % tag); w.write_once(brief, body.encode("utf-8")); b = w.sha(brief.read_bytes())
w.write_once(msgf, w.MESSAGE.format(ledger=str(w.LEDGER), lane=lane, brief=str(brief), sha=b, work="checking whether open questions about the book's division were answered by later changes", efficiency=eff, out=str(out)).encode("utf-8"))
r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Matt", "--message", str(msgf), "--lane-model", model], cwd=str(SP), capture_output=True, text=True, encoding="utf-8"); print(json.dumps({**rep, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout)}, ensure_ascii=False))
