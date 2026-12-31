import sys; sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W7\work")
from w7_lib import *
F = DINV["formulae"]
for fam in ("VICTOR", "BOWL", "BEATITUDE", "PANTOKRATOR_TITLE", "AUDITION", "DOXOLOGY"):
    mems = CSC["family_members"][fam]
    print(fam, CSC["family_role"][fam], [(m, F[m].get("pattern_kind"), F[m]["pattern"]) for m in mems])
for x in [(15,1),(15,3),(16,4),(16,15),(14,20)]:
    t = WEB[x].replace("[fn]", "").split()
    print("%d:%d W " % x + " ".join("%d=%s" % (i, w) for i, w in enumerate(t)))
print(DEPS["departure_list"][[d["ref"] for d in DEPS["departure_list"]].index("Rev.16.4")]["disclosure_line"])
