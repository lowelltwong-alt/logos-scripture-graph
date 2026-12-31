"""Print numbered line ranges of pass-1 base files. Args: tool:a-b [tool:a-b ...]. Lines cut at 220 chars."""
import sys
BASE = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T2\work\pass1_base"
for spec in sys.argv[1:]:
    tool, rng = spec.rsplit(":", 1)
    a, b = (int(x) for x in rng.split("-"))
    lines = open(BASE + "\\" + tool, encoding="utf-8").read().split("\n")
    print("=== %s %d-%d (of %d)" % (tool, a, b, len(lines)))
    for i in range(a, min(b, len(lines)) + 1):
        print("%d|%s" % (i, lines[i - 1][:220]))
