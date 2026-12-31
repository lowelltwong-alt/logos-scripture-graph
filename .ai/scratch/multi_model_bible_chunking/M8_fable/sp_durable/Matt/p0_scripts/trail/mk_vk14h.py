"""v_k14 eighth step, P12: ruling.by names the judge as the source of the division only where the row now stands as one of the judge's own units; where the judge drew another division, ruling.by says so and names it.
Reader K52 found 073 (12:22-12:30) credited to the judge, who drew 12:22-12:37 as one unit (judge_applied.py: the only such entry). usage: mk_vk14h.py V_K14G OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:70]; t = t.replace(old, new)
rep('    if e["decision_id"] in OX and e["moved"]: by =',
    '    SE = lambda z: [tuple(map(int, v)) for v in (re.findall(r"(\\d+)[.:](\\d+)", z) * 2)[:2]]; ju = [PL[j["place"]] for j in e["judge"]]\n'
    '    if ju and not any(SE(z) == SE(e["row_now"]["span"]) for q in ju for z in q["division"]): by = "the orchestrating session (claude-opus-5-5); the judge (claude-fable-5-2), asked about the place, drew %s, and this passage is not one of its units" % " | ".join(short(z) for q in ju for z in q["division"])  # P12\n'
    '    if e["decision_id"] in OX and e["moved"]: by =')
rep('mk_vk14f.py, mk_vk14g.py): P1-P11, P2 widened', 'mk_vk14f.py, mk_vk14g.py, mk_vk14h.py): P1-P12, P2 widened')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
