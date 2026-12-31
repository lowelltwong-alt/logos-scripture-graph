"""seen7.py from seen6.py (R207). seen6 scored the two blind readers against our first-draft breaks (reviewed_rows.jsonl, R0), so a break adopted after their read could not
count as theirs: 24:2/24:3, drawn by the blind Fable reader (RF/F3/S10.json, seams), was listed as drawn by no reader (23 instead of 22). seen7 scores the blind readers against
the final breaks (the rows file given as argument 4, required), so 'named' for them means the brief names the first verse of a final passage. Confirm readers are scored as
before, against the rows they were shown (b3; b4 for C5). Argument 5 names the file this corrects, and the output records it with its digest and what was wrong.
usage of the made file (from SP): seen7.py SP SUBAGENTS OUT.json FINAL_ROWS.jsonl CORRECTS.json.  usage: mk_seen7.py SEEN6.py OUT.py (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(a, b, n=1):
    global t; assert t.count(a) == n, (a[:70], t.count(a)); t = t.replace(a, b)
rep('R0, R3 = BR(rows("reviewed_rows.jsonl")), BR(rows("rows_fixed.b3.jsonl"))\n',
    'R0, R3 = BR(rows("reviewed_rows.jsonl")), BR(rows("rows_fixed.b3.jsonl"))\nassert len(sys.argv) == 6, "seen7 needs FINAL_ROWS and CORRECTS"; FINAL = BR([json.loads(l) for l in Path(sys.argv[4]).read_text(encoding="utf-8").split("\\n") if l])  # R207\n')
rep('("READER_S3", D / "RS/S3", (9, 10, 11, 12), "S")], R0)', '("READER_S3", D / "RS/S3", (9, 10, 11, 12), "S")], FINAL)  # R207: was R0')
rep('("READER_F3", D / "RF/F3", (9, 10, 11, 12), "S")], R0)', '("READER_F3", D / "RF/F3", (9, 10, 11, 12), "S")], FINAL)  # R207: was R0')
rep('out = {"schema": "m8_matt_shown_before.v1", "book": "Matt",', 'import hashlib\nout = {"schema": "m8_matt_shown_before.v1", "book": "Matt", "corrects": {"path": Path(sys.argv[5]).relative_to(B).as_posix(), "sha256": hashlib.sha256(Path(sys.argv[5]).read_bytes()).hexdigest(), "ruling": "R207 (2026-12-22T17:23:49Z)", "what_was_wrong": "It scored the two blind readers against our first-draft breaks (reviewed_rows.jsonl), so a break adopted after their read could not count as drawn by them. 24:2/24:3, which the blind Fable reader drew in decision_trail/readers/RF/F3/S10.json (under seams, and also under unsure), was listed as drawn by no reader, making 23 instead of 22. This file scores both blind readers against the final breaks (%s); the confirm readers are scored as before, against the rows they were shown (b3; b4 for C5)." % Path(sys.argv[4]).relative_to(B).as_posix(), "made_by": "p0_scripts/trail/seen7.py (made by mk_seen7.v2.py from seen6.py)"},')
rep('final = set(R3) if len(sys.argv) < 5 else set(BR(', 'final = set(R3) if len(sys.argv) < 5 else set(BR(')
rep('usage: seen.py SP SUBAGENTS OUT.json"""', 'seen7 (mk_seen7.v2.py, R207): the blind readers are scored against the final breaks; the output names the file it corrects.\nusage: seen7.py SP SUBAGENTS OUT.json FINAL_ROWS.jsonl CORRECTS.json"""')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
