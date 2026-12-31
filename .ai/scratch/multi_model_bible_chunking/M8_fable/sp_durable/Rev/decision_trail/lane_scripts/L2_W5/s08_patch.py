import io
p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W5\work\s04_build.py"
s = io.open(p, encoding="utf-8").read()
a = '''deliverable written and its Greek collated" % (sum(len(v) for v in LAYER.values()), len(F), len(END))},\n]'''
b = '''deliverable written and its Greek collated; run four times in all (first build, then after each of three patches), the last run producing this file" % (sum(len(v) for v in LAYER.values()), len(F), len(END))},
 {"tool": "s05_patch.py, s06_patch.py, s08_patch.py (own)", "args": "none", "rc": 0, "result": "text patches to s04_build.py only: the mark-sentence splitter of its self-check (a first build had merged a sign sentence with a pilcrow sentence and raised a false flag on W5-007, which no deliverable kept), the wording of two result strings, a note on end_review entries at difference verses, a print of the lexicon context for one lemma, and these tool_runs lines"},
 {"tool": "s07_verify.py (own)", "args": "none", "rc": 0, "result": "reads the deliverable back: JSON parses, 0 CR bytes, 13 rows_checked with 8 checks each, summary equals the counts over findings; prints the sha256"},
 {"tool": "s01_pins.py (own), second run", "args": "none", "rc": 0, "result": "same result as the first run; its output was sent to work\\\\s01_out.txt because the first run's printout was too long to read"},
]'''
assert s.count(a) == 1, s.count(a)
io.open(p, "w", encoding="utf-8", newline="\n").write(s.replace(a, b))
print("patched")
