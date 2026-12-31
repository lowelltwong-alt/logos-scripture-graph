import json
SPR = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
def J(n):
    return json.load(open(SPR + "\\" + n, encoding="utf-8"))

def inr(r):
    s = str(r).replace("Rev.", "").replace(":", ".")
    p = s.split(".")
    try:
        c, v = int(p[0]), int(p[1])
    except Exception:
        return False
    return c == 1 or (c == 2 and v == 1)

sp = J("strategy_plan_Rev.json")
print("CAL_NO_ONSET:", json.dumps(sp["cal_no_onset"], ensure_ascii=False))
di = J("rev_device_inventory.json")
F = di["formulae"]
k0 = next(iter(F))
print("ENTRY KEYS:", k0, list(F[k0].keys()))
for k, e in F.items():
    fam = e.get("family"); role = e.get("role")
    hits = {}
    for fk, fv in e.items():
        if isinstance(fv, list) and fv and all(isinstance(x, str) for x in fv):
            h = [x for x in fv if inr(x)]
            if h:
                hits[fk] = h
        elif isinstance(fv, dict):
            h = {kk: vv for kk, vv in fv.items() if inr(kk)}
            if h:
                hits[fk] = h
        elif isinstance(fv, list) and fv and all(isinstance(x, dict) for x in fv):
            h = [x for x in fv if any(inr(y) for y in x.values() if isinstance(y, str))]
            if h:
                hits[fk] = h
    if hits:
        print("==", k, "| family:", fam, "| role:", role, "| pattern:", json.dumps(e.get("pattern"), ensure_ascii=False)[:120])
        print("   ", json.dumps(hits, ensure_ascii=False)[:700])
csc = di["citation_sweep_constants"]
for k, v in csc.items():
    if isinstance(v, list):
        h = [x for x in v if inr(x)]
        if h:
            print("CSC", k, h)
