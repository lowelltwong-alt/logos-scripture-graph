"""gen_dispositions.v3.py from v2: adds fc_not_on_a_mark: every FC item that no mark reaches (its decision's mark is of another kind), with its verdict and, for a verdict other than true, its follow-up;
the record's tally counts any such item left without one. usage: fix_disp3.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:60]; t = t.replace(old, new)
rep('''rep = {"schema": "m8_mark_dispositions.v1", "book": "Matt", "rule": __doc__.split("usage:")[0].strip(), "inputs": {k: {"path": p, "sha256": H(p)} for k, p in F.items()}, "tally": dict(tally), "marks": out}''',
    '''reached = {z["item"] for r in out for z in r["fc"]}; NM = []
for i in sorted(IT):
    if i not in reached: n, v = V[i]; f = follow(i) if v != "true" else []; NM.append({"item": i, "decision": IT[i]["decision"], "sitting": n, "verdict": v, "follow_up": f, "unhandled": v != "true" and not f})
tally["FC items no mark reaches"] = len(NM); tally["of them other than true"] = sum(z["verdict"] != "true" for z in NM); tally["of them without a follow-up"] = sum(z["unhandled"] for z in NM)
rep = {"schema": "m8_mark_dispositions.v1", "book": "Matt", "rule": __doc__.split("usage:")[0].strip() + " FC items that no mark reaches are listed apart (fc_not_on_a_mark), each other-than-true verdict with its follow-up.", "inputs": {k: {"path": p, "sha256": H(p)} for k, p in F.items()}, "tally": dict(tally), "marks": out, "fc_not_on_a_mark": NM}''')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
