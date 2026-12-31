"""mk_seen7.v2: as mk_seen7.py, but the R207 note goes at the end of the docstring (replacing the old usage line), because the script writes its docstring's first lines into
the output ('how', 'ways'); mk_seen7 put the note first and so replaced the description in the output. usage: mk_seen7_v2.py MK_SEEN7.py OUT_MAKER.py (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
a = """t = '\"\"\"seen7 (mk_seen7.py, R207): blind readers scored against the final breaks; output names the file it corrects. ' + t[3:]"""
assert t.count(a) == 1, "anchor"
t = t.replace(a, """rep('usage: seen.py SP SUBAGENTS OUT.json\"\"\"', 'seen7 (mk_seen7.v2.py, R207): the blind readers are scored against the final breaks; the output names the file it corrects.\\nusage: seen7.py SP SUBAGENTS OUT.json FINAL_ROWS.jsonl CORRECTS.json\"\"\"')""")
t = t.replace('"made_by": "p0_scripts/trail/seen7.py"', '"made_by": "p0_scripts/trail/seen7.py (made by mk_seen7.v2.py from seen6.py)"')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
