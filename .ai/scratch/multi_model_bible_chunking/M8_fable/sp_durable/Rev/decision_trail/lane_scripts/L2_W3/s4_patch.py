import io
p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W3\work\s4_build.py"
s = io.open(p, encoding="utf-8").read()
reps = [
 ("17 distinct RP quotes on a sign", "16 distinct RP quotes on a sign"),
 ('"57 claims located in the rows by anchor slicing, 86', '"%d claims located in the rows by anchor slicing, 86" % len(C) + "'),
 ("RP 5:10 also keeps a first-person genitive after the noun of God in both witnesses, which", "Both witnesses' 5:10 also keep the pronoun form of 4:11 (rp:Rev.4.11:7, P-1GP) after the noun of God, a first-person reading that is this lens's own (INFERRED), which"),
 ("and every Grep-free read was of one exact file.", "and every read named one exact file."),
 ('"Fable (blind CHECKER under OW-42, as the launch message orders)"', '"Fable (blind CHECKER under OW-42, as the launch message orders; the running model reports itself as claude-fable-5-2)"'),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched", len(reps))
