import json, sys
SPR = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
def J(n):
    return json.load(open(SPR + "\\" + n, encoding="utf-8"))

def inrange(r):
    # r like "Rev.1.5" or "1:5"
    s = str(r).replace("Rev.", "").replace(":", ".")
    parts = s.split(".")
    try:
        c, v = int(parts[0]), int(parts[1])
    except Exception:
        return False
    return (c == 1) or (c == 2 and v == 1)

def short(x, n=300):
    s = json.dumps(x, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...(%d)" % len(s)

pm = J("pmarks_Rev.json")
print("PMARKS keys:", list(pm.keys()))
for k, v in pm.items():
    if isinstance(v, list):
        hits = [e for e in v if (isinstance(e, str) and inrange(e)) or (isinstance(e, dict) and any(inrange(x) for x in e.values() if isinstance(x, str)))]
        print(" pm", k, "len", len(v), "ch1/2:1 hits:", short(hits, 900))
    elif isinstance(v, dict):
        hk = [kk for kk in v if inrange(kk)]
        print(" pm", k, "dict len", len(v), "ch1/2:1 keys:", short({kk: v[kk] for kk in hk}, 900))
    else:
        print(" pm", k, short(v, 200))

di = J("rev_device_inventory.json")
print("DEVINV keys:", list(di.keys()))
for k, v in di.items():
    if not isinstance(v, (dict, list)):
        print(" di", k, short(v, 200))
    else:
        print(" di", k, type(v).__name__, len(v))

sp = J("strategy_plan_Rev.json")
print("PLAN keys:", list(sp.keys()))
for k, v in sp.items():
    print(" plan", k, type(v).__name__, short(v, 400))
