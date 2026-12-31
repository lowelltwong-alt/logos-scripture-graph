import sys, re, json
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBF\work")
from wlib import *
def signs(v): return [c for c in SBL[v] if 0x2E00 <= ord(c) <= 0x2E2F or c in "[]"]
info("8:1 8:2 8:3 8:5 8:6 11:14 11:15 12:17 13:1 13:2 13:4 14:1 14:6 14:8 14:9 14:13 14:14 14:15 14:17 15:1 15:2 15:5 16:1 16:2 16:3 16:4 16:8 16:9 16:10 16:11 16:12 16:13 16:14 16:15 16:16 16:17 17:1".split())
print("SBL signs:", {v: len(signs(v)) for v in "16:2 16:3 16:10 16:11 16:8 16:9".split()})
for v, q in (("13:2", "καὶ ἔδωκεν αὐτῷ ὁ δράκων"), ("13:4", "καὶ προσεκύνησαν τῷ δράκοντι")):
    q2 = [m.group(0) for m in re.finditer(r"καὶ (ἔδωκεν αὐτῷ ὁ|προσεκύνησαν τῷ) \S+", RP[v])]
    print(v, "rp has:", q2, "| sbl same bytes:", [x in SBL[v] for x in q2], "| sbl signs in verse:", len(signs(v)))
print("dragon word in 13:1,13:3:", "δράκ" in RP["13:1"], "δράκ" in RP["13:3"])
strat(r"THEOPHANY_CATALOGUE", 420)
strat(r"12:17.*13:1|13:1.*12:17", 700)
hs = [(i, l) for i, l in enumerate(STRAT.split("\n"), 1) if l.startswith("## ")]
print("headings", [(i, l[:28]) for i, l in hs])
for rid, pat in (("W6-005", r"Both verb forms"), ("W6-005", r"never rests on the clause"), ("W6-004", r"Against a clean close")):
    ctx(rid, "boundary_rationale", pat, 420)
print("W6-005 before had 'Both verb forms' right after 'never rests':", "It never rests on the clause (INFERRED). Both verb forms are singular" in row("W6-005", "before.jsonl")["boundary_rationale"])
ctx("W6-005", "boundary_rationale", r"singular|plural", 60)
for rid in ("W7-001", "W7-003", "W7-006", "W7-007"):
    t = row(rid)["boundary_rationale"]
    print(rid, "mentions VISION:", len(re.findall("VISION", t)), "| 'Close, far side' in:", "Close, far side" in t, "| conf", row(rid)["confidence"])
print("W7-008 conf", row("W7-008")["confidence"], "W7-014 conf", row("W7-014")["confidence"])
ctx("W7-001", "boundary_rationale", r"Close, far side", 300)
print("11:15 DOXOLOGY pos:", RP["11:15"].find("εἰς τοὺς αἰῶνας"), "of", len(RP["11:15"]))
print("8:5 object words after ἔβαλεν:", RP["8:5"].split("καὶ ἔβαλεν")[1][:20])
