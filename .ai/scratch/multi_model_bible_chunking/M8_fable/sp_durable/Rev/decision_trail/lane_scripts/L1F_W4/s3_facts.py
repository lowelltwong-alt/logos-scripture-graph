# -*- coding: utf-8 -*-
import json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W4\work"
J = lambda p: json.load(open(p, encoding="utf-8"))
def inr(c, v):
    return (5, 14) <= (c, v) <= (8, 6)
def short(x, n=300):
    s = json.dumps(x, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...[%d]" % len(s)
out = []
P = out.append
plan = J(SP + r"\Rev\strategy_plan_Rev.json")
P("PLAN keys: " + ", ".join("%s(%s)" % (k, type(v).__name__) for k, v in plan.items()))
for k, v in plan.items():
    kl = k.lower()
    if "onset" in kl or "fable" in kl or "scrutiny" in kl:
        P("PLAN[%s] = %s" % (k, short(v, 6000)))
for k in ("parents", "parts"):
    if k in plan:
        for p in plan[k]:
            s = json.dumps(p, ensure_ascii=False)
            if any(t in s for t in ('"P13"', '"P14"', '"P15"', '"P16"', '"W4"')):
                P("PLAN %s: %s" % (k, s[:1500]))
inv = J(SP + r"\Rev\rev_device_inventory.json")
P("INV keys: " + ", ".join("%s(%s)" % (k, type(v).__name__) for k, v in inv.items()))
csc = inv["citation_sweep_constants"]
P("CSC keys n=%d" % len(csc))
def pairs_in(v):
    r = []
    if isinstance(v, list):
        for x in v:
            if isinstance(x, list) and len(x) == 2 and all(isinstance(t, int) for t in x) and inr(x[0], x[1]):
                r.append("%d:%d" % tuple(x))
    return r
for k, v in csc.items():
    r = pairs_in(v)
    if r:
        P("CSC %s: %s" % (k, " ".join(r)))
    elif not isinstance(v, list):
        P("CSC nonlist %s: %s" % (k, short(v, 400)))
for k in inv:
    if k not in ("citation_sweep_constants",):
        P("INV[%s]: %s" % (k, short(inv[k], 500)))
pm = J(SP + r"\Rev\pmarks_Rev.json")
P("PM keys: " + ", ".join("%s(%s)" % (k, type(v).__name__) for k, v in pm.items()))
def refs_in(v):
    r = []
    def walk(x):
        if isinstance(x, str) and x.startswith("Rev."):
            a = x.split(".")
            try:
                if inr(int(a[1]), int(a[2])): r.append(x)
            except Exception: pass
        elif isinstance(x, list):
            for y in x: walk(y)
        elif isinstance(x, dict):
            for kk, y in x.items():
                if isinstance(kk, str) and kk.startswith("Rev."):
                    a = kk.split(".")
                    if inr(int(a[1]), int(a[2])): r.append(kk + "=" + short(y, 200))
                else: walk(y)
    walk(v)
    return r
for k, v in pm.items():
    r = refs_in(v)
    P("PM[%s] in range (%d): %s" % (k, len(r), " ".join(r)))
dep = J(SP + r"\Rev\rev_web_departures.v1.json")
P("DEP keys: " + (", ".join(dep.keys()) if isinstance(dep, dict) else "list %d" % len(dep)))
def walkdep(x, path=""):
    if isinstance(x, dict):
        s = json.dumps(x, ensure_ascii=False)
        if any(isinstance(v, str) and v.startswith("Rev.") and inr(int(v.split(".")[1]), int(v.split(".")[2].split("-")[0])) for v in x.values() if isinstance(v, str) and v.count(".") >= 2 and v.split(".")[1].isdigit() and v.split(".")[2].split("-")[0].isdigit()):
            P("DEP %s: %s" % (path, s[:1500]))
        else:
            for k, v in x.items(): walkdep(v, path + "/" + k)
    elif isinstance(x, list):
        for i, v in enumerate(x): walkdep(v, path + "/%d" % i)
walkdep(dep)
if isinstance(dep, dict):
    for k, v in dep.items():
        if not isinstance(v, (list, dict)) or len(json.dumps(v)) < 600:
            P("DEP[%s]: %s" % (k, short(v, 600)))
for name, key in ((r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    v = J(SP + name)[key]
    P("RULING %s %s:" % (name.split("\\")[-1], key))
    if isinstance(v, list):
        for x in v: P("  * " + (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)))
    else:
        P("  " + json.dumps(v, ensure_ascii=False, indent=1))
open(OUT + r"\facts.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("lines", len(out), "chars", sum(len(x) for x in out))
