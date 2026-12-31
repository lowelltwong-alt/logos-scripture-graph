"""v_k14 eleventh step, P15: the judge's position on a place it was asked about adds its own first division, before it saw any argument (RULING own_first), as the facts already did.
Reader K58 found 128 missing it (place I: FIRST.json held 19:27-30 to the parable, with 19:30/20:1 unsure). usage: mk_vk14k.py V_K14J OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:70]; t = t.replace(old, new)
rep('"evidence": q["why"] + " Against it: " + q["against"]})\n    for', '"evidence": q["why"] + " Against it: " + q["against"] + " Its own first division: " + q["own_first"]})  # P15\n    for') if t.count('"evidence": q["why"] + " Against it: " + q["against"]})\n    for') == 1 else None
if "# P15" not in t:
    o = 'for p in jp: q = PL[p]; P.append({"who": "the judge (claude-fable-5-2)", "view": "divided here: %s; boundary %s" % (" | ".join(short(z) for z in q["division"]), q["closeness"]), "evidence": q["why"] + " Against it: " + q["against"]})'
    rep(o, o[:-2] + ' + " Its own first division: " + q["own_first"]})  # P15')
rep('mk_vk14i.py, mk_vk14j.py): P1-P14, P2 widened', 'mk_vk14i.py, mk_vk14j.py, mk_vk14k.py): P1-P15, P2 widened')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok", t.count("# P15"))
