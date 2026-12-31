"""cost_figure.v3.py from v2: base from K70 (the brief every sitting left will use: base = K70's largest context - r x its tool-result chars), r still fitted on the 21 lean lanes.
v2 took base from the lean lanes, whose briefs were bigger, and missed K70 by -32% and K69 by -26%. usage: mk_v3.py V2.py OUT.py (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(a, b):
    global t; assert t.count(a) == 1, a[:50]; t = t.replace(a, b)
rep("r = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs); base = my - r * mx",
    "r = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs); base = L[\"K70\"][\"largest\"] - r * L[\"K70\"][\"tr_chars\"]  # v3: base from K70's brief")
rep('"schema": "m8_matt_cost_figure.v2"', '"schema": "m8_matt_cost_figure.v3"')
rep('"replaces": {"path": "cost_figure.v1.json", "why": "its straight-line fit misses K70 by -39% and K65 by -38%"}',
    '"replaces": [{"path": "cost_figure.v1.json", "why": "its straight-line fit misses K70 by -39% and K65 by -38%"}, {"path": "cost_figure.v2.json", "why": "its base came from the lean lanes, whose briefs were bigger; it misses K70 by -32% and K69 by -26%"}]')
rep('"form": "real = calls x (base + peak) / 2; peak = base + r x tool-result chars"', '"form": "real = calls x (base + peak) / 2; peak = base + r x tool-result chars; base from K70 (the brief the sittings left use), r fitted on the lean lanes"')
t = '"""v3 (mk_v3.py): base from K70. ' + t[3:]
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
