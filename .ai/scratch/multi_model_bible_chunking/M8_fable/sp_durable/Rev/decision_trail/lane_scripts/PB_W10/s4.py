import json, os, re, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = os.path.join(SP, "Rev")
def load(fn):
    d = {}
    for line in open(os.path.join(R, fn), encoding="utf-8").read().split("\n"):
        if "\t" in line:
            k, t = line.split("\t", 1)
            d[k] = t
    return d
rp = load("Rev_rp.txt"); sbl = load("Rev_sbl.txt")
def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()
def inpart(k):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", k)
    if not m: return False
    c, v = int(m.group(1)), int(m.group(2))
    return (c == 21 and v >= 8) or c == 22
print("RP verses", len(rp), "SBL verses", len(sbl))
print("A1 exact word edeixen:", [k for k, t in rp.items() if "ἔδειξέν" in t], "| capital phrase exact:", [k for k, t in rp.items() if "Καὶ ἔδειξέν μοι" in t], "| lower phrase exact:", [k for k, t in rp.items() if "καὶ ἔδειξέν μοι" in t])
w1 = [w for w in rp["Rev.22.1"].split() if strip(w).startswith("εδειξ")]; w2 = [w for w in rp["Rev.21.10"].split() if strip(w).startswith("εδειξ")]
print("A2 byte-equal form 22:1 vs 21:10:", w1 == w2, len(w1), len(w2))
print("A3 stem deix/deikn verses RP:", [k for k, t in rp.items() if re.search(r"δειξ|δεικν|δειξαι", strip(t))])
print("A4 martyr stem in part RP:", [k for k, t in rp.items() if inpart(k) and "μαρτυρ" in strip(t)])
print("A5 erchomai tachy RP:", [k for k, t in rp.items() if "ερχομαι ταχυ" in strip(t)])
for k in ("Rev.22.6", "Rev.22.9", "Rev.22.10"):
    print("B", k, "RP head:", " ".join(rp[k].split()[:3]), "| SBL head:", " ".join(sbl[k].split()[:3]))
for k in ("Rev.22.7", "Rev.22.12", "Rev.22.15", "Rev.22.16", "Rev.22.20", "Rev.22.21", "Rev.21.22"):
    print("C", k, "RP:", rp[k]); print("   SBL:", sbl[k])
# inventory
inv = json.load(open(os.path.join(R, "rev_device_inventory.json"), encoding="utf-8"))
print("INV keys", list(inv.keys()))
csc = inv.get("citation_sweep_constants", {})
print("family_role", json.dumps(csc.get("family_role"), ensure_ascii=False))
for k, v in csc.items():
    if k.endswith("_PAIRS"):
        hits = [p for p in v if isinstance(p, list) and len(p) == 2 and ((p[0] == 21 and p[1] >= 8) or p[0] == 22)]
        if hits: print("  PAIRS", k, hits)
def walk(o, acc):
    if isinstance(o, str):
        if inpart(o): acc.add(o)
    elif isinstance(o, list):
        for x in o: walk(x, acc)
    elif isinstance(o, dict):
        for x in o.values(): walk(x, acc)
forms = inv.get("formulae") or inv.get("formulas")
byverse = {}
items = forms.items() if isinstance(forms, dict) else [(f.get("key") or f.get("id"), f) for f in forms]
for key, f in items:
    acc = set(); walk(f, acc)
    for v in acc:
        byverse.setdefault(v, []).append("%s[%s]" % (key, f.get("family") if isinstance(f, dict) else "?"))
for v in sorted(byverse, key=lambda s: tuple(int(x) for x in s.split(".")[1:])):
    print("  F", v, sorted(byverse[v]))
print("  verses in part with NO formula hit:", [("21:%d" % i) for i in range(9, 28) if "Rev.21.%d" % i not in byverse] + [("22:%d" % i) for i in range(1, 22) if "Rev.22.%d" % i not in byverse])
# pmarks
pm = json.load(open(os.path.join(R, "pmarks_Rev.json"), encoding="utf-8"))
for k, v in pm.items():
    acc = set(); walk(v, acc)
    s = json.dumps(v, ensure_ascii=False)
    print("PM", k, len(s), sorted(acc, key=lambda s: tuple(int(x) for x in s.split(".")[1:])) if acc else s[:150])
# plan
plan = json.load(open(os.path.join(R, "strategy_plan_Rev.json"), encoding="utf-8"))
def find(o, name, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == name: yield path + "/" + k, v
            else: yield from find(v, name, path + "/" + k)
    elif isinstance(o, list):
        for i, x in enumerate(o): yield from find(x, name, path + "/%d" % i)
for p, v in find(plan, "cal_no_onset"):
    print("PLAN", p, "rule:", str(v.get("rule"))[:500] if isinstance(v, dict) else "")
    if isinstance(v, dict):
        for kk, vv in v.items():
            if kk != "rule":
                acc = set(); walk(vv, acc); print("   ", kk, sorted(acc) if acc else str(vv)[:200])
# strategy lines
L = open(os.path.join(R, "book_strategy_Rev.md"), encoding="utf-8").read().split("\n")
for n in (62, 64, 193, 194, 231, 258):
    print("STRAT", n, L[n - 1][:1100])
for i, l in enumerate(L):
    if "Expected low" in l or "22:5/22:6 and 22:9/22:10" in l or "BEATITUDE |" in l or "ten " in l and "hymn" in l:
        if i + 1 not in (62, 64, 193, 194, 231, 258): print("STRATm", i + 1, l[:900])
