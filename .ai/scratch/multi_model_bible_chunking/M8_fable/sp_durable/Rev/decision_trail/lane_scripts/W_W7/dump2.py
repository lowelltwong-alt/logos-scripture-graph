import sys; sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W7\work")
from w7_lib import *
FN = {k(r) for r in PM["web_footnote_verses"]} if isinstance(PM["web_footnote_verses"], list) else {k(r) for r in PM["web_footnote_verses"]}
for x in rng((13, 16), (17, 3)):
    m = []
    if x in STARTS: m.append("RPP")
    if x in MIDS: m.append("RPMID")
    if x in WEBP: m.append("WEBP")
    if x in SIGNS: m.append("SIGN")
    if x in DIFF: m.append("DIFF")
    if x in FN: m.append("FN")
    print("== %d:%d [%s] fam=%s" % (x[0], x[1], " ".join(m), ",".join(fams_at(x))))
    print("RP :", RP[x])
    if x in DIFF or x in SIGNS:
        print("SBL:", SBL[x])
    print("WEB:", WEB[x])
