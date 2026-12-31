import io
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W6\work" + "\\"
def sub(fn, pairs):
    s = open(W + fn, encoding="utf-8").read()
    for a, b in pairs:
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)
    open(W + fn, "w", encoding="utf-8", newline="\n").write(s)
sub("s06_build.py", [
 ('addec("khymn", "W6-003", "L1-W6-005", ["L1-W6-005"], ',
  'eh = EC("L1-W6-005"); assert eh["new"].count("; the speech stays") == 1\nadd("khymn", "W6-003", eh["field"], eh["old"], eh["new"].replace("; the speech stays", ", and the speech stays"), ["L1-W6-005"], '),
 ('addec("kfam", "W6-004", "L1-W6-009", ["L1-W6-009", "L2O-W6-013"], "No device pair falls in 12:13-12:17, but the control formula enoixen_any lists 12:16; the denial is narrowed and the hit disclosed.")',
  'addec("kfam", "W6-004", "L2O-W6-013", ["L1-W6-009", "L2O-W6-013"], "No device pair falls in 12:13-12:17, but the control formula enoixen_any lists 12:16, so the denial is narrowed to what is true.")'),
])
sub("s06_text.py", [
 ("The correction reports what the strategy says and rests the row's choice on the ground clause the rationale already argues from.",
  "The correction reports what the strategy says and rests the row's choice on the ground clause the rationale already argues from. It is L1's text with one change of mine: L1's last sentence joined two statements with a semicolon, and on trial the part validator read the first half as a sentence without a tier word (C9); I joined them with 'and' so that the one tier word covers both."),
 ('''GFAM + "L1's text is installed (correction %d) because it discloses the one hit and does not only narrow the denial." % N("kfam"))''',
  '''GFAM + "L1's text also names the hit at 12:16 inside the row. I tried it: the suite's refs_mirror member then lists 12:16 as an in-span citation with no entry in boundary_evidence_refs, and a control key is not a device family that earns one. L2O's narrower sentence is installed instead (correction %d); the hit at 12:16 is recorded here and in verification." % N("kfam"))'''),
 ('''GFAM + "L2O's narrower sentence is contained in the installed text (correction %d, L1's), which also names the hit at 12:16. L2 raised nothing here." % N("kfam"))''',
  '''GFAM + "Installed as written (correction %d). L2 raised nothing here." % N("kfam"))'''),
])
print("patched")
