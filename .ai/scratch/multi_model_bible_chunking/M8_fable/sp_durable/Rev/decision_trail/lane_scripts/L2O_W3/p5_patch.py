import re
from g1_common import W, SP, WIT
def sub(fn, pairs):
    t = open(W + "\\" + fn, encoding="utf-8").read()
    for a, b in pairs:
        assert t.count(a) >= 1, (fn, a); t = t.replace(a, b)
    open(W + "\\" + fn, "wb").write(t.encode("utf-8"))
n = len(WIT["sbl"]["Rev.5.13"].split())
sub("g3_rows34.py", [('s("sbl", "5.13", 33, 38)', 's("sbl", "5.13", %d, %d)' % (n - 5, n - 1)),
    ('4:11 ends a speech in the second person, " + s("rp", "4.11", 22, 30)', '4:11 ends a speech in the second person, " + s("rp", "4.11", 23, 30)')])
sub("g2_rows12.py", [("3:22 closes on the hearing formula, ", "3:22 opens with the hearing formula, "),
    ("only the punctuation differs (s07_collate.py: the skeleton difference at 4:1 is at the participle of the door alone).", "only the punctuation differs at this point; the one difference of letters in the verse is at the participle of the door (both lines printed by s03_witness.py and read).")])
sub("g4_final.py", [('s("rp", "4.11", 22, 30)', 's("rp", "4.11", 23, 30)'),
    ('", lacks the sigma of RP\'s " + s("rp", "5.10", 10) + ". The form looks present', '", lacks the sigma that RP\'s " + s("rp", "5.10", 10) + " has before its ending. The form looks present'),
    (' {"tool": "SP/Rev/tools/run_validator_suite.py", "args": "work/W3_rows_corrected_test.jsonl (all', ' {"tool": "work/g2_rows12.py, g3_rows34.py, g4_final.py (with g1_common.py, p5_patch.py)", "args": "", "rc": 0, "result": "row records saved to work/items.jsonl, corrections applied to a test copy, deliverable written; a first draft of the correction of L2O-W3-001 made the part validator RED (C9, a tier word parted from its sentence), was reworded and passes"},\n {"tool": "inline python -B on standard input (one run)", "args": "work/W3_rows.jsonl.validator_report.json", "rc": 0, "result": "printed the register counts; read only. The brief asks for scripts written with the file tool, so this one run departed from its form"},\n {"tool": "SP/Rev/tools/run_validator_suite.py", "args": "work/W3_rows_corrected_test.jsonl (all')])
st = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
a = [i for i, l in enumerate(st) if l.startswith("## §5")][0]; b = [i for i, l in enumerate(st) if l.startswith("## §6")][0]
print("§5 lines", a + 1, b)
for i in range(a, b):
    for m in re.finditer(r"\b[Rr]ows?\b", st[i]): print(i + 1, st[i][max(0, m.start() - 70):m.end() + 70].replace("\n", " "))
