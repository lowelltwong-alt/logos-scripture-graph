"""port_land_two.py LAND_ASK.py OUT.py : a copy of land_ask_acts.py that also lets through a plain `cat` of the reader's own question file, and records it.
The share shown is still measured on the reader's own numbered Read alone, so a cut `cat` view counts for nothing."""
import sys
from pathlib import Path
s = Path(sys.argv[1]).read_text(encoding="utf-8")
old = 'assert reads and all(b.get("name") == "Read" and norm(b["input"].get("file_path")).endswith(rel.lower()) for b in reads), ('
new = ('BP = "/" + Path(ask).resolve().as_posix().replace(":", "", 1); BP = BP[:2].lower() + BP[2:]; cats = [b for b in reads if b.get("name") == "Bash" and b["input"].get("command", "").strip() in (f"cat \'{BP}\'", f\'cat "{BP}"\', f"cat {BP}")]; reads = [b for b in reads if b not in cats]\n'
       + old)
assert s.count(old) == 1; s = s.replace(old, new)
old2 = '"tool_calls_in_answer": tools,'
new2 = '"tool_calls_in_answer": tools, "also_opened": [{"tool": "Bash", "command": b["input"]["command"], "note": "a plain cat of the same question file; it returned a cut view, and the share shown is measured on the Read alone"} for b in cats],'
assert s.count(old2) == 1; s = s.replace(old2, new2)
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(s); print("written", len(s))
