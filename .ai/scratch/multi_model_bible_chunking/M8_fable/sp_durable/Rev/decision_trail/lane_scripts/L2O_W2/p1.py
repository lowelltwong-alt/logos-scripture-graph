p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2\work\s11_build.py"
s = open(p, encoding="utf-8").read()
a = '"field": "lexicon.tbesg.gloss (%s)" % e["gloss"]'
assert s.count(a) == 1
s = s.replace(a, '"field": "lexicon.tbesg.text (gloss column: %s)" % e["text"].split("\\t")[6]')
open(p, "w", encoding="utf-8", newline="\n").write(s)
q = p.replace("s11_build.py", "tool_runs.json")
t = open(q, encoding="utf-8").read()
b = "twins differ in gender at 1 pair (3:4), in no case, number, person or mood;"
assert t.count(b) == 1
t = t.replace(b, "1104 twin pairs; where both editions decode the field, gender differs at 1 pair (3:4) and case, number, person and mood at none;")
open(q, "w", encoding="utf-8", newline="\n").write(t)
