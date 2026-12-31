import sys, json, re
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
sys.path.insert(0, SP + r"\tools")
import rom_lib as R
from pathlib import Path
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_w\lane_W9\work")
w = R.load_witnesses()
vs = [(15, v) for v in range(21, 34)] + [(16, v) for v in range(1, 25)]
o = []
for x in vs:
    o.append("== %d:%d" % x)
    o.append("RP : " + w["rp"].get(x, "<none>"))
    o.append("SBL: " + w["sbl"].get(x, "<none>"))
    o.append("WEB: " + w["web"].get(x, "<none>"))
pm = R.load_pmarks()
def inr(r):
    try:
        c, v = R._k(r) if isinstance(r, str) else (None, None)
    except Exception:
        return False
    return (c == 15 and v >= 21) or c == 16
o.append("== PMARKS keys: %s" % list(pm.keys()))
for k, val in pm.items():
    if isinstance(val, list):
        sel = []
        for e in val:
            s = e if isinstance(e, str) else json.dumps(e, ensure_ascii=False)
            m = re.search(r"Rom\.(\d+)\.(\d+)", s)
            if m and ((int(m.group(1)) == 15 and int(m.group(2)) >= 21) or int(m.group(1)) == 16):
                sel.append(s)
        if sel:
            o.append("PM %s: %s" % (k, " | ".join(sel)))
    elif isinstance(val, (str, dict)):
        s = json.dumps(val, ensure_ascii=False)
        if re.search(r"Rom\.16\.|Rom\.15\.(2[1-9]|3\d)", s):
            o.append("PM %s: %s" % (k, s[:1500]))
(OUT / "x01_out.txt").write_text("\n".join(o), encoding="utf-8")
print(len(o))
