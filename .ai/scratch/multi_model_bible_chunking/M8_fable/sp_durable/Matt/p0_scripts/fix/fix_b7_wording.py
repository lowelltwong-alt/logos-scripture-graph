"""Second wording of two b7 fixes (validator C5 and C10, measured): 053 as one clause; 150 says that SBLGNT prints the shut-the-kingdom woe under 23:13.
Rewrites b7.py in place from b7.first_draft.py (each old string must stand once). usage: fix_b7_wording.py FIRST_DRAFT OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
R = [("\"Voice: the Pharisees' words end with 9:34; the narrator names Jesus again only at 9:35, outside the unit; no word of Jesus is reported in the unit (INFERRED).\"",
      "\"Voice: the Pharisees' words end with 9:34, the narrator names Jesus again only at 9:35, outside the unit, and no word of Jesus is reported in the unit (INFERRED).\""),
     ("\"At 23:13 the editions differ in content: SBLGNT's 23:13 holds the saying RP gives at 23:14, and SBLGNT has no 23:14, so the word list pairs two different words at 23:13 (RP \\\"τῶν χηρῶν\\\", SBLGNT \\\"τῶν οὐρανῶν\\\"), not one word parsed two ways; no boundary claim here depends on it (EXTRACTED: witness texts).\"",
      "\"At 23:13 SBLGNT prints the shut-the-kingdom woe, which RP gives at 23:14, and SBLGNT has no 23:14, so the word list pairs two different words at 23:13 (RP \\\"τῶν χηρῶν\\\", SBLGNT \\\"τῶν οὐρανῶν\\\"), not one word parsed two ways, and no boundary claim here depends on it (EXTRACTED: witness texts).\"")]
for o, n in R: assert t.count(o) == 1, o[:40]; t = t.replace(o, n)
Path(sys.argv[2]).write_text(t, encoding="utf-8", newline="\n"); print("ok")
