import sys
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBF\work")
from wlib import *
print("roles", {k: str(v)[:8] for k, v in ROLE.items()})
print("FAM keys", sorted(FAM))
info("5:14 6:1 6:2 6:3 6:4 6:5 6:6 6:7 6:8 6:9 6:10 6:11 6:12 6:15 6:17 7:1 7:8 7:9 7:12 7:13 7:17 8:1 8:2 8:3 8:6".split())
import re
for v in ("6:8",):
    print("rp ", [m.group(0) for m in re.finditer(r"ἐδόθη \S+ ἐξουσία", RP[v])])
    print("sbl", [m.group(0) for m in re.finditer(r"ἐδόθη \S+ ἐξουσία", SBL[v])])
print("6:4 rp horse:", re.findall(r"ἵππος \S+", RP["6:4"]), "sbl:", re.findall(r"ἵππος \S+", SBL["6:4"]))
ctx("W4-002", "boundary_rationale", r"red|πυρ"); ctx("W4-002", "device_notes", r"red|πυρ"); ctx("W4-002", "strongest_rejected_alternative", r"red|πυρ")
print("lit W4-002", row("W4-002")["literature_type_guess"], "| W4-001:", row("W4-001")["literature_type_guess"], "| W4-003:", row("W4-003")["literature_type_guess"], "| W4-004:", row("W4-004")["literature_type_guess"])
strat(r"KAI_EDOTHE", 400)
strat(r"between (its|members|the sixth)|sixth and seventh", 500)
print("cal_no_onset", {k: (v if not isinstance(v, list) else len(v)) for k, v in PLAN["cal_no_onset"].items()} if isinstance(PLAN["cal_no_onset"], dict) else PLAN["cal_no_onset"])
cn = PLAN["cal_no_onset"]
print("8:2 in cal_no_onset:", any("8.2" in str(x) or x == [8, 2] for k in cn for x in (cn[k] if isinstance(cn[k], list) else [])), str(cn)[:300])
print("8:6 rp:", RP["8:6"])
for w in ("ἄγγελ", "ἀγγέλ", "σάλπι"): print(w, "in 8:1", w in RP["8:1"], "in 8:2", w in RP["8:2"], "in 8:6", w in RP["8:6"])
print("8:2 has σφραγ/ἤνοιξ:", "σφραγ" in RP["8:2"], "ἤνοιξ" in RP["8:2"], "| SBL 8:2 starts:", SBL["8:2"][:30])
ctx("W4-005", "boundary_rationale", r"6:8")
print("6:8 after τῆς γῆς:", RP["6:8"].split("ἐπὶ τὸ τέταρτον τῆς γῆς")[1][:60])
