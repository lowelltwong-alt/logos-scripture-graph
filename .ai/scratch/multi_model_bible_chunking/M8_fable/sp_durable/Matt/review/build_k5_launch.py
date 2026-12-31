"""K5 (made by mk_k5_kit.py from build_trailread_launch.py): the one blind confirm lane after the third writing. Build the brief and launch message of one lane of Matthew's record check (two or more fresh Sonnet readers over shares of the filed record; decision-trail standard T10). Create-only;
refused on an unfilled placeholder; prints the launch check's verdict. usage, from SP: build_trailread_launch.py --lane K1 [--execution N] [--calls N] [--dry-run]"""
import argparse, json, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent; sys.path[:0] = [str(HERE), str(BK / "tools")]
import build_reader_launch as rd  # noqa: E402
w, lmc = rd.w, rd.lmc; win = lambda r: "SP\\" + r.replace("/", "\\")  # noqa: E731
ap = argparse.ArgumentParser(); ap.add_argument("--lane", required=True, choices=["K5"]); ap.add_argument("--execution", type=int, default=1); ap.add_argument("--calls", type=int, default=450); ap.add_argument("--dry-run", action="store_true"); a = ap.parse_args()
model = lmc.SONNET; tag = "_TRAILREAD_%s%s" % (a.lane, "" if a.execution == 1 else "_e%d" % a.execution); att = "matt_trailread_%s_a1" % a.lane; out = rd.OUTS / ("trailread_" + a.lane + ("" if a.execution == 1 else "_e%d" % a.execution))
digest = lambda r: w.sha((SP / r).read_bytes())  # noqa: E731
SH = "Matt/decision_trail/readers/record_check_shares.v2.json"; sh = json.loads((SP / SH).read_text(encoding="utf-8")); me = sh["shares"][a.lane]
R = {json.loads(l)["decision_id"]: json.loads(l)["span"] for l in (SP / "Matt/review/r1/rows_fixed.b6.jsonl").read_text(encoding="utf-8").split("\n") if l.strip()}
if w.sha((SP / "Matt/disputes.json").read_bytes()) != sh["disputes_sha256"]: raise SystemExit("REFUSED: the shares were drawn on another disputes record")
dec = me["hard"] + me["sample"]; sp = lambda d: R[d].replace("Matt.", "").replace(".", ":")  # noqa: E731
lst = "\n".join("%d. %s (%s)%s" % (i, d, sp(d), " - sample unit, part A only" if d in me["sample"] else "") for i, d in enumerate(dec, 1))
note = ("The last %d are a tenth of the units that were not hard decisions, drawn by a fixed rule (`%s`). They have no entry and no story: give them part A only." % (len(me["sample"]), win(SH))) if me["sample"] else "All of them are hard decisions."
miss = "" if not me["missing_search"] else ("**D. Is a hard decision missing?** (once, after the last decision)\n7. A decision is hard if its confidence is low or medium_low, if anyone objected to it (a reader's verdict asked for another boundary, or said a statement in it was wrong), "
        "if a reader disagreed (divided it differently in its own first division, or called the boundary very close), if its boundary moved, if a question about it was sent on to the end review, or if any change to it was asked for. "
        "Check all %d units against that by a script of your own over RS, RF, `confirm`, `fixlist`, `fixlog` and `endreview` (their paths are in INPUTS; remember that the blind readers used the older numbers that `Matt_number_crosswalk.v2.json` maps), "
        "not by trusting the list above. `rc_view.py list` shows which units have an entry. A unit that meets the rule and has no entry goes into `decisions_missing`. A list of Greek words that two editions parse differently is not a question sent on.\n" % len(R))
wp = "" if not me["words"] else ("**E. The words the two editions read differently** (once)\n8. `rc_view.py words` prints %d words. Yours are numbers %d to %d. Each has an answer on whether the boundary rests on it (YES or NO), the reason, and who said so. "
      "For each, look at the verses and at the unit's reasons and its rival. Is YES or NO right? Is the reason true of this passage? Is what it says the readers said true to RS and RF? The verdict is `true` only if all of that holds.\n" % (len(json.loads((SP / "Matt/decision_trail/greek_disagreements.v2.json").read_text(encoding="utf-8"))["pairs"]), me["words"][0], me["words"][-1]))
P = [("Matt/disputes.json", "the filed record you check"), ("Matt/review/r1/rows_fixed.b6.jsonl", "the final units"), ("Matt/review/r1/reviewed_rows.jsonl", "the units as the blind readers read them"),
     ("Matt/decision_trail/readers/RS/review_RS.json", "RS"), ("Matt/decision_trail/readers/RF/review_RF.json", "RF"), ("Matt/review/r1/confirm/joined/confirm.json", "the confirm readers, joined"),
     ("Matt/decision_trail/judge/RULING.json", "the judge"), ("Matt/review/r1/FIX_LIST.b1-b6.json", "the change list"), ("Matt/review/r1/FIX_LOG.b1-b6.json", "the fix log"),
     ("Matt/fable_end_review/routed_items.v1.jsonl", "sent on to the end review"), ("Matt/fable_end_review/routed_items.addendum_1.jsonl", "sent on, second list"), ("Matt/fable_end_review/routed_items.addendum_2.jsonl", "sent on, third list"),
     ("Matt/decision_trail/greek_disagreements.v2.json", "the words two editions parse differently"), ("Matt/decision_trail/Matt_number_crosswalk.v2.json", "old numbers to final numbers"), ("Matt/book_strategy_Matt.md", "the plan"),
     ("Matt/Matt_rp.txt", "RP"), ("Matt/Matt_sbl.txt", "SBLGNT"), ("Matt/Matt_web_clean.txt", "the WEB"), ("Matt/p0_scripts/trail/rc_view.v2.py", "the viewer you run"), (SH, "the shares"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "the continuation contract")]
pins = ["| input | sha256 |", "|---|---|"] + ["| `%s` | `%s` |" % (win(r), digest(r)) for r, _ in P] + ["", "What each is for (all READ ONLY; run only the viewer):", ""] + ["- `%s`: %s." % (win(r), x) for r, x in P]
rng = [lmc.ledger_range(w.M8, g) for g in ("OW-36", "OW-49")]; pins.append("\n`SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines %d-%d and %d-%d only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change." % (*rng[0], *rng[1]))
eff = w.worker_block(w.M8); body = (HERE / "BRIEF_K5.template.md").read_text(encoding="utf-8")
for k, v in {"{{LANE}}": a.lane, "{{EXECUTION}}": "%s#e%d" % (att, a.execution), "{{MODEL}}": model, "{{N_ROWS}}": str(len(R)), "{{N_HARD}}": str(len(json.loads((SP / "Matt/disputes.json").read_text(encoding="utf-8"))["entries"])), "{{N_UNITS}}": str(len(me["units"])), "{{UNITS}}": "\n".join("%d. %s (%s)" % (i, d, sp(d)) for i, d in enumerate(me["units"], 1)), "{{N_DEC}}": str(len(dec)),
             "{{DECISIONS}}": lst, "{{SAMPLE_NOTE}}": note, "{{MISSING_PART}}": miss, "{{WORDS_PART}}": wp, "{{OUT}}": str(out), "{{SP}}": str(SP), "{{CALLS}}": str(a.calls), "{{PINS}}": "\n".join(pins), "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out}.items(): body = body.replace(k, v)
if re.search(r"\{\{[A-Z_]+\}\}", body) or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
rep = {"role": "trailread", "lane": a.lane, "model": model, "decisions": len(dec), "words": len(me["words"]), "brief_bytes": len(body.encode("utf-8")), "out": str(out)}; lane = lmc.lane_sentence("Matt", "reader", model) + " This run is a reader of the decision record, not a blind reader of the text."
if a.dry_run: print(json.dumps({"dry_run": True, **rep})); sys.exit(0)
brief, msgf = HERE / ("BRIEF%s.md" % tag), HERE / ("launch_message%s.txt" % tag); w.write_once(brief, body.encode("utf-8")); b = w.sha(brief.read_bytes())
w.write_once(msgf, w.MESSAGE.format(ledger=str(w.LEDGER), lane=lane, brief=str(brief), sha=b, work="checking, against the readers' own saved records, the filed record of how each hard division of the book was decided", efficiency=eff, out=str(out)).encode("utf-8"))
r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Matt", "--message", str(msgf), "--lane-model", model], cwd=str(SP), capture_output=True, text=True, encoding="utf-8"); print(json.dumps({**rep, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout)}, ensure_ascii=False))
