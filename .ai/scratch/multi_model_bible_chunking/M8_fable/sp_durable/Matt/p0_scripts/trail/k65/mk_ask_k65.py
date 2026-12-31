"""The one question to the record reader K65 about its thin grade of M8-Matt-182 (the coordinating session's answer R206: one earlier reader asked again, the one with the smallest
context): the standard's neutral question word for word (check_minimum_trail.ASKED_AGAIN), with the entry as it now stands, as the lean viewer v5 prints it. Writes the message
and the facts the later-answer record needs (entry digest by the check's own entry_digest, K65's first report digest, the span). usage (from SP/..): mk_ask_k65.py OUTDIR (create-only)"""
import hashlib, json, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.path.insert(0, "sp_durable/campaign/decision_index")
import check_minimum_trail as C  # noqa: E402
O = Path(sys.argv[1]); u = "M8-Matt-182"; M = Path("sp_durable/Matt")
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in (M / "review/r1/rows_fixed.b8.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}; span = rows[u]["span"]
ents = json.loads((M / "disputes.json").read_text(encoding="utf-8"))["entries"]; e = [x for x in ents if x.get("decision_id") == u]; assert len(e) == 1
first = json.loads((M / "decision_trail/readers/K65/record_check_K65.json").read_text(encoding="utf-8")); g = [x for x in first["decisions"] if x["decision_id"] == u]; assert g and g[0]["grade"] == "thin"
v = subprocess.run([sys.executable, "-B", str(M / "p0_scripts/trail/rc_view.v5.py"), "entry", "182"], capture_output=True, text=True, encoding="utf-8"); assert not v.returncode and v.stdout.strip()
verses = span.replace("Matt.", "").replace(".", ":")
msg = ("Matthew record check: one question about a grade you gave earlier. Do not open or run anything; answer in this one reply.\n\n"
       "In your record check you graded the reason of decision %s (%s) thin. The entry has been corrected since. Here it is as it now stands, exactly as the lean viewer prints it "
       "(`rc_view.v5.py entry 182`):\n\n%s\n\n%s\n\nReply in exactly this form, and give no mark on the entry or the story:\nGRADE: real, thin or false\nREASON: your reason, in one paragraph\n") % (u, verses, v.stdout.rstrip("\n"), C.ASKED_AGAIN)
(O / "ask_K65.txt").open("x", encoding="utf-8", newline="\n").write(msg)
facts = {"run": "matt_trailread_K65_a1#e1", "first_report": "Matt/decision_trail/readers/K65/record_check_K65.json", "first_report_sha256": hashlib.sha256((M / "decision_trail/readers/K65/record_check_K65.json").read_bytes()).hexdigest(),
         "question": C.ASKED_AGAIN, "asked_about": [{"decision_id": u, "span": span, "entry_sha256": C.entry_digest(e[0])}], "first_grade": g[0]["grade"], "first_why": g[0]["grade_why"],
         "message": {"path": str(O / "ask_K65.txt"), "sha256": hashlib.sha256((O / "ask_K65.txt").read_bytes()).hexdigest(), "chars": len(msg)}, "disputes_sha256": hashlib.sha256((M / "disputes.json").read_bytes()).hexdigest()}
(O / "ask_K65.facts.json").open("x", encoding="utf-8", newline="\n").write(json.dumps(facts, ensure_ascii=False, indent=1) + "\n"); print("chars", len(msg), "span", verses, "entry", facts["asked_about"][0]["entry_sha256"][:12], "msg", facts["message"]["sha256"][:12])
