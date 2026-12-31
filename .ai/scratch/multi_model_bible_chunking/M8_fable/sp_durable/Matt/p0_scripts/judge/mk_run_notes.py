"""The judge's run notes for the decision trail; numbers are read from the filed records. usage: mk_run_notes.py SP_MATT OUT.json"""
import hashlib, json, sys
from pathlib import Path
M = Path(sys.argv[1]); J = M / "decision_trail/judge"; rd = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
pins, rc = rd(J / "pins_during.v1.json"), rd(M / "decision_trail/reverse_case.v1.json"); ok = all(x["same_digest"] and x["written_before_launch"] for x in pins["files"]); F = ["7:27/7:28", "10:42/11:1", "13:52/13:53", "18:35/19:1", "25:46/26:1"]
both = [x["break"] for x in rc["both_drew_rows_lack"] if x["break"] in F]; assert ok and len(both) == 4
d = {"schema": "m8_matt_judge_run_notes.v1", "execution": "matt_judge_a1#e1", "ruling_sha256": sha(J / "ruling_checked.json"),
     "launch_line_late": "The judge ran from %sZ to %sZ without the in-flight pin guard knowing of it, because its launch line was written after the landing; all %d input files still matched their digests afterwards and were last written before the launch (pins_during.v1.json)." % (pins["record_from"][:19], pins["record_to"][:19], len(pins["files"])),
     "replaces_D1": "The ruling replaces rule D1 of book_strategy_Matt.md at 7:28-29, 11:1 and 26:1-2 only, on the coordinating session's order of 2026-12-21; the plan is not edited.",
     "what_the_judge_did_not_know": "In their own first divisions, made before they saw any row, both readers had drawn a break before four of the five closing formulas (%s); at the fifth, 10:42/11:1, one drew it and the other listed it as doubtful. The judge was not told this." % ", ".join(both),
     "limit": "The judge and one of the two readers are the same model, claude-fable-5-2, so their agreement is not independent support.",
     "beyond_the_owners_yes": {"13:53": "the judge would open the next row there; neither reader asked for a change", "19:1-2": "the judge would make it a row of its own; neither reader asked for a change", "12:22-37": "the judge would take the row to 12:37; both readers kept the break at 12:30/12:31, and one asked for 12:22-30; the question goes to the end review"}}
Path(sys.argv[2]).write_bytes((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(d["launch_line_late"]); print(d["what_the_judge_did_not_know"])
