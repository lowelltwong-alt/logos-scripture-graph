W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5\work" + "\\"
def sub(p, pairs):
    t = open(W + p, encoding="utf-8").read()
    for a, b in pairs:
        assert t.count(a) == 1, (p, t.count(a), a)
        t = t.replace(a, b)
    open(W + p, "w", encoding="utf-8", newline="\n").write(t)
sub("build.py", [
    ("Confidence is medium_low because the onset has the C-graded seam", "Confidence is held below medium because the onset has the C-graded seam"),
    ("Confidence is medium_low because the ordinal at 8:7", "Confidence is held below medium because the ordinal at 8:7"),
    ("vision_report is taken because the seven angels came in", "The vision report type is taken because the seven angels came in"),
])
sub("finalize.py", [("The three MEASURED claims of the 8:6 and 8:7 rows name", "The MEASURED claims of the 8:6 and 8:7 rows name")])
print("ok")
