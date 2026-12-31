P = 'C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W4/work/s09_findings.py'
s = open(P, encoding='utf-8').read()
E = [
 ("is tokens 22 to 26 of 41 in", "is tokens 22 to 26 of 0 to 41 in", 1),
 ("ev('rp', 6, 8, 27, 41,", "ev('rp', 6, 8, 27, 42,", 1),
 ("ev('rp', 6, 16, 0, 6,", "ev('rp', 6, 16, 0, 7,", 1),
 ("ev('rp', 6, 15, 16, 24,", "ev('rp', 6, 15, 17, 24,", 2),
 ("ev('sbl', 6, 12, 14, 16) + ' / ' + ev('rp', 6, 12, 14, 16), ev('sbl', 6, 13, 10, 11) + ' / ' + ev('rp', 6, 13, 10, 11)", "ev('sbl', 6, 12, 14, 17) + ' / ' + ev('rp', 6, 12, 14, 17), ev('sbl', 6, 13, 10, 12) + ' / ' + ev('rp', 6, 13, 10, 12)", 1),
 ("ev('sbl', 7, 9, 7, 9) + ' / ' + ev('rp', 7, 9, 7, 9)", "ev('sbl', 7, 9, 8, 11) + ' / ' + ev('rp', 7, 9, 8, 10)", 1),
 ("ev('sbl', 8, 3, 15, 17) + ' / ' + ev('rp', 8, 3, 15, 17)", "ev('sbl', 8, 3, 17, 19) + ' / ' + ev('rp', 8, 3, 17, 19)", 1),
 ("ev('sbl', 6, 5, 14, 17)", "ev('sbl', 6, 5, 13, 17)", 1),
 ("the two that do not stand in 7:4 and 7:16'", "the two without one are in 7:4 and 7:16'", 1),
 ("\"every mountain and island and the earth's people answer the sixth seal\")", "\"the mountains, the islands and the earth's people answer the sixth seal\")", 1),
 ("and this row argues from RP (EXTRACTED).", "per Rev_rp.txt and Rev_sbl.txt (EXTRACTED). This row argues from RP (INFERRED).", 1),
 ("old, ' (EXTRACTED). Its first verb", "old, ', in Rev_rp.txt (EXTRACTED). Its first verb", 1),
 ("and the lack of a mark at 8:2 is disclosed and weighs nothing against the close (INFERRED).", "and that 8:2 has no RP pilcrow is disclosed here and weighs nothing against the close (INFERRED).", 1),
]
for a, b, n in E:
    assert s.count(a) == n, (s.count(a), a)
    s = s.replace(a, b)
open(P, 'wb').write(s.encode('utf-8'))
print('edits', len(E))
