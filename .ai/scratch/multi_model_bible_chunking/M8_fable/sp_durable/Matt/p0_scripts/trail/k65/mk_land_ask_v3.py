"""usage: mk_land_ask_v3.py land_ask.v2.py land_ask.v3.py : one change. A reader (K62) printed its first report again below a line of three dashes after its answer; the reason
ends at that line. The whole reply is kept as it came."""
import sys
t = open(sys.argv[1], encoding="utf-8").read()
old = 'why = w.group(1).strip().rstrip("=-*# \\n")'
assert t.count(old) == 1
t = t.replace(old, 'why = re.split(r"\\n[ \\t]*---+[ \\t]*\\n", w.group(1))[0].strip().rstrip("=-*# \\n")')
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(t)
