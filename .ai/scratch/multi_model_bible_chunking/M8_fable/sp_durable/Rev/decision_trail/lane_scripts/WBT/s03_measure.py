import json, re, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBT\work"
REF = re.compile(r"(\d+)[.:](\d+)")

def load(name):
    d = {}
    with open(SP + "\\Rev\\" + name, "rb") as f:
        for ln in f.read().decode("utf-8").split("\n"):
            if "\t" in ln:
                k, t = ln.split("\t", 1)
                m = REF.search(k)
                d[m.group(1) + ":" + m.group(2)] = t
    return d
rp = load("Rev_rp.txt"); sbl = load("Rev_sbl.txt")

def skel(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c).startswith("L")).lower().replace("ς", "σ")

def J(name):
    with open(SP + "\\Rev\\" + name, "rb") as f:
        return json.loads(f.read().decode("utf-8"))

def norm(s):
    m = re.search(r"(\d+)[.:](\d+)", s)
    return m.group(1) + ":" + m.group(2) if m else None

# 1 strategy plan
plan = J("strategy_plan_Rev.json")
print("PLAN keys:", list(plan.keys())[:30] if isinstance(plan, dict) else type(plan))
SPAN = re.compile(r"(?:Rev\.)?(\d+)[.:](\d+)\s*-\s*(?:Rev\.)?(\d+)[.:](\d+)")
found = {}
def walk(o, p):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, p + "/" + str(k)[:24])
    elif isinstance(o, list):
        for it in o:
            walk(it, p + "[]")
    elif isinstance(o, str) and len(o) < 40:
        m = SPAN.fullmatch(o.strip())
        if m:
            found.setdefault(p, []).append("%s:%s-%s:%s" % m.groups())
walk(plan, "")
for p, v in found.items():
    print(" spanpath", p, len(v))
    if "parent" in p.lower() and 20 <= len(v) <= 60:
        print("   PARENT FIRSTS:", " ".join(x.split("-")[0] for x in v))
def find_key(o, key, p=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key:
                yield p + "/" + k, v
            yield from find_key(v, key, p + "/" + str(k)[:24])
    elif isinstance(o, list):
        for it in o:
            yield from find_key(it, key, p + "[]")
FIRSTS = "1:4 1:7 1:8 2:18 2:24 3:14 8:6 8:7 8:8 8:10 8:12 8:13 9:1 9:13 10:1 10:8 11:1 11:3 11:7 11:14 12:7 14:1 16:8 16:17 18:1 21:5 22:1 22:16".split()
for p, v in find_key(plan, "cal_no_onset"):
    vs = set()
    def w2(o):
        if isinstance(o, dict):
            for k, x in o.items():
                if k == "verses_web":
                    for s in x:
                        vs.add(norm(s))
                w2(x)
        elif isinstance(o, list):
            for x in o:
                w2(x)
    w2(v)
    print("cal_no_onset at", p, "keys", list(v.keys())[:8] if isinstance(v, dict) else type(v), "n", len(vs))
    print("  row firsts IN:", " ".join(x for x in FIRSTS if x in vs))
    print("  row firsts OUT:", " ".join(x for x in FIRSTS if x not in vs))

# 2 full verses
def show(w, v, a=None, b=None):
    d = rp if w == "rp" else sbl
    toks = d[v].split()
    sl = list(enumerate(toks))[a:b]
    print("%s %s n=%d | %s" % (w, v, len(toks), " ".join("%d:%s" % x for x in sl)))
import sys, traceback
def excepthook(t, e, tb):
    print("TRACEBACK", "".join(traceback.format_exception(t, e, tb))[-900:].encode("ascii", "backslashreplace").decode())
sys.excepthook = excepthook
for k in ("parents", "parts"):
    v = plan[k]
    print(k, type(v).__name__, len(v))
    first = v[0] if isinstance(v, list) else dict(list(v.items())[:1])
    print("  sample:", json.dumps(first, ensure_ascii=True)[:500])
print("sbl 2:24 first8 ascii:", " | ".join(x.encode("ascii", "backslashreplace").decode() for x in sbl["2:24"].split()[:3]), "skeleton-equal first8:", [skel(x) for x in sbl["2:24"].split()[:8]] == [skel(x) for x in rp["2:24"].split()[:8]])
print("sbl 12:12 skeleton tokens 9-14 equal rp:", [skel(x) for x in sbl["12:12"].split()[9:15]] == [skel(x) for x in rp["12:12"].split()[9:15]], "n", len(sbl["12:12"].split()))
# 3 ordinals
for name, vs in [("TRUMPET", "8:7 8:8 8:10 8:12 9:1 9:13 11:15"), ("BOWL", "16:2 16:3 16:4 16:8 16:10 16:12 16:17")]:
    for v in vs.split():
        a = rp[v].split()[:5]; b = sbl[v].split()[:5]
        print(name, v, "rp:", " ".join(a), "| sbl first5 skeleton-equal:", [skel(x) for x in a] == [skel(x) for x in b], "| sbl:", " ".join(b) if [skel(x) for x in a] != [skel(x) for x in b] else "")
# 5 device inventory
inv = J("rev_device_inventory.json")
print("INV keys:", list(inv.keys())[:20])
fm = inv.get("formulae", {})
want = "1:7 1:8 2:24 3:20 8:6 8:13 9:12 10:8 11:1 11:3 11:7 11:14 12:7 12:10 12:13 14:1 14:6 16:18 18:4 21:5 21:9 22:1 22:6 22:16 22:17 22:18".split()
hits = {v: [] for v in want}
if isinstance(fm, dict):
    for k, e in fm.items():
        if not isinstance(e, dict):
            continue
        vr = e.get("verses_rp") or []
        pos = e.get("positions_rp") or []
        for i, s in enumerate(vr):
            n = norm(s) if isinstance(s, str) else None
            if n in hits:
                pp = pos.get(s) if isinstance(pos, dict) else (pos[i] if isinstance(pos, list) and len(pos) == len(vr) else None)
                hits[n].append("%s(%s,%s)" % (k, e.get("family", "?"), pp))
print("PARENT SEAMS:", " ".join(x for p in plan["parts"] for x in ([p["start"] + "<part"] + p.get("internal_parent_seams", []))))
print("parents sample:", json.dumps(plan["parents"][0] if isinstance(plan["parents"], list) else list(plan["parents"].items())[0], ensure_ascii=True)[:400])
for v in want:
    print("INV", v, "; ".join(hits[v]) or "none")
# 6 draft rows
with open(OUT + "\\draft_book.copy.jsonl", "rb") as f:
    rows = [json.loads(l) for l in f.read().decode("utf-8").splitlines() if l.strip()]
mine = set(FIRSTS)
out = []
for r in rows:
    m = re.findall(r"Rev\.(\d+)\.(\d+)", r["span"])
    a = "%s:%s" % m[0]; b = "%s:%s" % m[-1]
    if a in mine:
        out.append("%s %s-%s %s %s part=%s" % (r.get("decision_id"), a, b, r.get("unit_type"), r.get("confidence"), r.get("writer_part")))
print("ROWS", len(rows)); print("\n".join(out))
