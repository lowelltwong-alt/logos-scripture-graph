"""Build the brief and launch message of one sitting of Matthew's ONE blind confirm lane FC (the orchestrating session's ruling of 2026-12-22: one lane id, each sitting a
fresh Sonnet execution, the fixed parts plus the witness lines, 99% shown; a refused sitting goes again as a new execution). Modeled on build_lean_launch.v5.py: the same
efficiency block, launch-message form and launch check. Writes, create-only: Matt/review/BRIEF_FIXCONF_FC_s<N>_e<M>.md and launch_message_FIXCONF_FC_s<N>_e<M>.txt.
usage, from SP: build_fixconf_launch.py --packet REL --sitting N --execution M [--calls N] [--dry-run]   (REL: the packet folder mk_confirm_packets.v4.py made, under SP)"""
import argparse, json, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent; sys.path[:0] = [str(HERE), str(BK / "tools")]
import build_reader_launch as rd  # noqa: E402
w, lmc = rd.w, rd.lmc; win = lambda r: "SP\\" + r.replace("/", "\\")  # noqa: E731
ap = argparse.ArgumentParser(); ap.add_argument("--packet", required=True); ap.add_argument("--sitting", type=int, required=True); ap.add_argument("--execution", type=int, required=True); ap.add_argument("--calls", type=int, default=30); ap.add_argument("--n-sittings", type=int); ap.add_argument("--dry-run", action="store_true"); a = ap.parse_args()
model = lmc.SONNET; LANE = "FC"; tag = "_FIXCONF_%s_s%d_e%d" % (LANE, a.sitting, a.execution); att = "matt_fixconf_%s_a1" % LANE; out = rd.OUTS / ("fixconf_%s_s%d_e%d" % (LANE, a.sitting, a.execution))
digest = lambda r: w.sha((SP / r).read_bytes())  # noqa: E731
pk = SP / a.packet; parts = sorted(pk.glob("sitting_%d_part_*.md" % a.sitting), key=lambda p: int(p.stem.split("_")[-1])); ns = a.n_sittings or len({p.name.split("_")[1] for p in pk.glob("sitting_*_part_*.md")})
if not parts: raise SystemExit("REFUSED: no part files for sitting %d in %s" % (a.sitting, a.packet))
ids = [m for p in parts for m in re.findall(r"^### (\w+) \|", p.read_text(encoding="utf-8"), re.M)]
R = [l for l in (SP / "Matt/review/r1/rows_fixed.b7.jsonl").read_text(encoding="utf-8").split("\n") if l.strip()]
P = [(p.relative_to(SP).as_posix(), "part %d of your sitting: read it whole" % i) for i, p in enumerate(parts, 1)] + [
     ("Matt/disputes.json", "the filed record (entries)"), ("Matt/review/r1/rows_fixed.b7.jsonl", "the final units"), ("Matt/review/r1/reviewed_rows.jsonl", "the units as the writer first wrote them"),
     ("Matt/decision_trail/readers/RS/review_RS.json", "RS, the Sonnet blind reader"), ("Matt/decision_trail/readers/RF/review_RF.json", "RF, the Fable blind reader"), ("Matt/review/r1/confirm/joined/confirm.json", "the confirm readers, joined"),
     ("Matt/decision_trail/judge/RULING.json", "the judge's ruling"), ("Matt/decision_trail/judge/FIRST.json", "the judge's own first division"), ("Matt/review/r1/FIX_LIST.b1-b7.json", "the change list"), ("Matt/review/r1/FIX_LOG.b1-b7.json", "the fix log"),
     ("Matt/fable_end_review/routed_items.v1.jsonl", "sent on to the end review")] + [("Matt/fable_end_review/routed_items.addendum_%d.jsonl" % n, "sent on, list %d" % (n + 1)) for n in range(1, 5)] + [
     ("Matt/decision_trail/readers/seen_note.v4.json", "how each break shown beforehand was shown"), ("Matt/decision_trail/stories/corrections.v13.json", "the story sentences changed"),
     ("Matt/Matt_rp.txt", "RP, the primary witness"), ("Matt/Matt_sbl.txt", "SBLGNT"), ("Matt/Matt_web_clean.txt", "the WEB"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "the continuation contract")]
pins = ["| input | sha256 |", "|---|---|"] + ["| `%s` | `%s` |" % (win(r), digest(r)) for r, _ in P] + ["", "What each is for (all READ ONLY):", ""] + ["- `%s`: %s." % (win(r), x) for r, x in P]
rng = [lmc.ledger_range(w.M8, g) for g in ("OW-36", "OW-49")]; pins.append("\n`SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines %d-%d and %d-%d only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change." % (*rng[0], *rng[1]))
eff = w.worker_block(w.M8); body = (HERE / "BRIEF_FIXCONF.template.md").read_text(encoding="utf-8")
for k, v in {"{{LANE}}": LANE, "{{SITTING}}": str(a.sitting), "{{N_SITTINGS}}": str(ns), "{{EXECUTION}}": "%s#e%d" % (att, a.execution), "{{MODEL}}": model, "{{N_ROWS}}": str(len(R)), "{{OUT}}": str(out), "{{SP}}": str(SP), "{{CALLS}}": str(a.calls),
             "{{N_PARTS}}": str(len(parts)), "{{PARTS}}": "\n".join("   %d. `%s`" % (i, win(p.relative_to(SP).as_posix())) for i, p in enumerate(parts, 1)), "{{N_ITEMS}}": str(len(ids)), "{{FIRST_ID}}": ids[0], "{{LAST_ID}}": ids[-1],
             "{{PINS}}": "\n".join(pins), "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out}.items(): body = body.replace(k, v)
if re.search(r"\{\{[A-Z_]+\}\}", body) or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
rep = {"role": "fixconf", "lane": LANE, "sitting": a.sitting, "execution": "%s#e%d" % (att, a.execution), "model": model, "items": len(ids), "parts": len(parts), "part_chars": sum(len(p.read_text(encoding="utf-8")) for p in parts), "brief_bytes": len(body.encode("utf-8")), "out": str(out)}
lane = lmc.lane_sentence("Matt", "reader", model) + " This run is a confirm reader of the changed parts of the decision record, not a blind reader of the text."
if a.dry_run: print(json.dumps({"dry_run": True, **rep})); sys.exit(0)
brief, msgf = HERE / ("BRIEF%s.md" % tag), HERE / ("launch_message%s.txt" % tag); w.write_once(brief, body.encode("utf-8")); b = w.sha(brief.read_bytes())
w.write_once(msgf, w.MESSAGE.format(ledger=str(w.LEDGER), lane=lane, brief=str(brief), sha=b, work="confirming, against the lines they rest on, the parts of the record of the book's hard divisions that were changed after the record readers' check", efficiency=eff, out=str(out)).encode("utf-8"))
r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Matt", "--message", str(msgf), "--lane-model", model], cwd=str(SP), capture_output=True, text=True, encoding="utf-8"); print(json.dumps({**rep, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout)}, ensure_ascii=False))
