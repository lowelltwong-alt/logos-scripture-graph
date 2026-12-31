"""The message that asks record reader K4 again (decision-trail standard: one neutral question, after the entries were corrected) and the entry digests it is asked about.
usage: mk_msg.py SP CHECK_MINIMUM_TRAIL.py OUTDIR (create-only files msg.txt, asked_about.json)"""
import hashlib, json, re, sys
from pathlib import Path
SP, C, O = Path(sys.argv[1]), Path(sys.argv[2]).read_text(encoding="utf-8"), Path(sys.argv[3]); M = SP / "Matt"
AA = re.search(r'^ASKED_AGAIN = "(.*)"$', C, re.M).group(1); ids = ["M8-Matt-158", "M8-Matt-159", "M8-Matt-167", "M8-Matt-171"]
L = lambda p: {json.loads(l)["decision_id"]: json.loads(l) for l in (M / p).read_text(encoding="utf-8").split("\n") if l.strip()}  # noqa: E731
b5, b6 = L("review/r1/rows_fixed.b5.jsonl"), L("review/r1/rows_fixed.b6.jsonl"); assert all(b5[d] == b6[d] for d in ids), "rows differ b5/b6"
raw = (M / "disputes.json").read_bytes(); E = {e["decision_id"]: e for e in json.loads(raw)["entries"]}
dg = lambda e: hashlib.sha256(json.dumps(e, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()  # noqa: E731
about = [{"decision_id": d, "span": b6[d]["span"], "entry_sha256": dg(E[d])} for d in ids]
v = str(M / "p0_scripts/trail/rc_view.py")
msg = ("Matthew record check, lane K4: one more question, about the four decisions whose reasons you graded thin. The record has been corrected since your check; "
       "the filed record is now `%s` (sha256 %s). For each of %s, read the entry as it now stands with `python -B %s entry ID`, and the unit's reasons with `python -B %s reasons ID`. "
       "Then answer, for each of the four, this question:\n\n%s\n\nAnswer in your final message only, as JSON: {\"answers\": [{\"decision_id\": \"...\", \"grade\": \"real|thin|false\", \"why\": \"...\"}]}, "
       "one object for each of the four. Grade only the reason; give no mark on the entry or the story. Write no file, and run no listing, glob or existence check.") % (
    str(M / "disputes.json"), hashlib.sha256(raw).hexdigest(), ", ".join(ids[:-1]) + " and " + ids[-1], v, v, AA)
(O / "msg.txt").open("x", encoding="utf-8", newline="\n").write(msg); (O / "asked_about.json").open("x", encoding="utf-8", newline="\n").write(json.dumps({"question": AA, "asked_about": about, "disputes_sha256": hashlib.sha256(raw).hexdigest()}, indent=1))
print("ok", hashlib.sha256(raw).hexdigest()[:12], [a["entry_sha256"][:12] for a in about])
