import sys; sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W7\work")
from w7_lib import *
for x in [(13,18)] + rng((14,1),(16,21)) + [(17,1)]:
    t = RP[x].split()
    print("%d:%d R " % x + " ".join("%d=%s" % (i, w) for i, w in enumerate(t)))
    if x in DIFF:
        s = SBL[x].split()
        print("%d:%d S " % x + " ".join("%d=%s" % (i, w) for i, w in enumerate(s)))
