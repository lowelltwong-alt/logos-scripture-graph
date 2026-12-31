import sys, json, re
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
from pathlib import Path
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_w\lane_W9\work")
inv = json.loads(Path(SP + r"\rom_device_inventory.json").read_text(encoding="utf-8"))
plan = json.loads(Path(SP + r"\strategy_plan_Rom.json").read_text(encoding="utf-8"))
o = ["INV top keys: %s" % list(inv.keys())]
def inrange(r):
    m = re.match(r"(?:Rom\.)?(\d+)[.:](\d+)$", str(r))
    if not m: return False
    c, v = int(m.group(1)), int(m.group(2))
    return (c == 15 and v >= 21) or c == 16
def walk(x, path):
    if isinstance(x, dict):
        for k, y in x.items():
            yield from walk(y, path + "." + k)
    elif isinstance(x, list):
        for i, y in enumerate(x):
            yield from walk(y, path + "[%d]" % i)
    else:
        yield path, x
# formula keys
forms = inv.get("formulas") or inv.get("formula_entries") or {}
o.append("formulas type %s" % type(forms).__name__)
if isinstance(forms, dict):
    items = forms.items()
else:
    items = [(f.get("key") or f.get("id"), f) for f in forms]
for k, f in items:
    vr = f.get("verses_rp") or []
    vsb = f.get("verses_sbl") or []
    hit = [v for v in vr if inrange(v)]
    hs = [v for v in vsb if inrange(v)]
    if hit or hs:
        o.append("F %s fam=%s rp=%s sbl=%s pat=%s" % (k, f.get("family"), hit, hs, str(f.get("pattern"))[:80]))
o.append("attribution: %s" % json.dumps(inv.get("attribution"), ensure_ascii=False))
csc = inv["citation_sweep_constants"]
for k, v in csc.items():
    if isinstance(v, list):
        sel = [p for p in v if isinstance(p, list) and len(p) == 2 and all(isinstance(z, int) for z in p) and ((p[0] == 15 and p[1] >= 21) or p[0] == 16)]
        if sel:
            o.append("CSC %s: %s" % (k, sel))
o.append("PLAN keys: %s" % list(plan.keys()))
for p, val in walk(plan, "plan"):
    s = str(val)
    if re.search(r"15:(2[1-9]|3\d)|16:\d|P3[5-9]|W9|Rom\.16|Rom\.15\.(2|3)", s) or re.search(r"P3[5-9]|W9", p):
        o.append("PL %s = %s" % (p, s[:600]))
(OUT / "x02_out.txt").write_text("\n".join(o), encoding="utf-8")
print(len(o))
