import json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W5\work"
def J(rel): return json.load(open(os.path.join(SP, rel), encoding="utf-8"))
def key(ref):
    c, v = ref.replace("Rev.", "").split(".")[:2]
    return (int(c), int(v))
LO, HI = (8, 5), (11, 15)
def inr(ref):
    try: k = key(ref)
    except Exception: return False
    return LO <= k <= HI
out = []
P = out.append
for rel, k in ((r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    P("RULING " + rel + " :: " + json.dumps(J(rel)[k], ensure_ascii=False))
pm = J(r"Rev\pmarks_Rev.json")
P("RP starts in range: " + str([r for r in pm["rp_paragraph_starts"] if inr(r)]))
P("RP mid in range: " + str({r: v for r, v in pm["rp_paragraph_midverse_offsets"].items() if inr(r)}))
P("SBL sign verses in range: " + json.dumps({r: v for r, v in pm["sbl_variant_sites"].items() if inr(r)}))
P("RP/SBL diff in range: " + str([r for r in pm["rp_sbl_differences"] if inr(r)]))
P("WEB para starts in range: " + str([r for r in pm["web_paragraph_starts"] if inr(r)]))
P("WEB fn in range: " + str({r: v for r, v in pm["web_footnote_verses"].items() if inr(r)}))
dev = J(r"Rev\rev_device_inventory.json")
f0k = next(iter(dev["formulae"]))
P("formula entry keys: " + str(list(dev["formulae"][f0k].keys())))
for fk, fe in dev["formulae"].items():
    rv = fe.get("rp_verses") or fe.get("verses_rp") or []
    if isinstance(rv, dict): rv = list(rv.keys())
    hits = [r for r in rv if isinstance(r, str) and inr(r)]
    if hits:
        P("FORMULA %s fam=%s pat=%s rp_hits_in_range=%s" % (fk, fe.get("family"), json.dumps(fe.get("pattern", fe.get("patterns")), ensure_ascii=False)[:120], hits))
csc = dev["citation_sweep_constants"]
P("family_members: " + json.dumps(csc.get("family_members"), ensure_ascii=False)[:1500])
P("family_role: " + json.dumps(csc.get("family_role"), ensure_ascii=False)[:1500])
for k2, v in csc.items():
    if k2.endswith("_PAIRS") and not k2.endswith("SBL_ONLY_PAIRS"):
        vv = v if isinstance(v, list) else list(v)
        hits = [x for x in vv if (isinstance(x, str) and inr(x)) or (isinstance(x, list) and inr("Rev.%s.%s" % tuple(x[:2])))]
        if hits: P("PAIRS %s in range: %s" % (k2, hits))
P("attribution: " + json.dumps(dev["attribution"], ensure_ascii=False))
dep = J(r"Rev\rev_web_departures.v1.json")
s = json.dumps(dep, ensure_ascii=False)
P("departures top: " + str(list(dep.keys()) if isinstance(dep, dict) else type(dep)))
def walk(o, path=""):
    if isinstance(o, dict):
        for k3, v in o.items(): walk(v, path + "/" + k3)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, path + "[%d]" % i)
    elif isinstance(o, str) and any(("Rev.%d.%d" % (c, v2)) in o for c in (8, 9, 10, 11) for v2 in range(1, 22)):
        P("DEP " + path + " :: " + o[:300])
walk(dep)
plan = J(r"Rev\strategy_plan_Rev.json")
P("plan top: " + str(list(plan.keys())))
for k4, v in plan.items():
    if isinstance(v, list):
        for e in v:
            se = json.dumps(e, ensure_ascii=False)
            if any(t in se for t in ('"P16"', '"P17"', '"P18"', '"P19"', '"W5"', "8:12/8:13", "9:12/9:13", "9:21/10:1", "8:5/8:6", "11:14/11:15")):
                P("PLAN %s :: %s" % (k4, se[:900]))
open(os.path.join(WORK, "facts.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("lines", len(out))
