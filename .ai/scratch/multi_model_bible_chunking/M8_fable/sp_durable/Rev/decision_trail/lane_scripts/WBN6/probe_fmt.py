import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
for n in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt"):
    L = open(SP + "\\Rev\\" + n, encoding="utf-8", newline="").read().split("\n")
    print(n, "lines", len(L), "first", ascii(L[0][:60]), "| second", ascii(L[1][:40]))
def shape(o, d=0, k=""):
    if d > 2:
        return
    if isinstance(o, dict):
        print("  " * d + k, "dict", len(o), list(o.keys())[:12])
        for kk, v in list(o.items())[:12]:
            shape(v, d + 1, kk)
    elif isinstance(o, list):
        print("  " * d + k, "list", len(o), ascii(json.dumps(o[:3], ensure_ascii=False)[:200]))
    else:
        print("  " * d + k, type(o).__name__, ascii(str(o)[:100]))
for n in ("pmarks_Rev.json", "rev_web_departures.v1.json", "rev_device_inventory.json"):
    print("==", n)
    shape(json.load(open(SP + "\\Rev\\" + n, encoding="utf-8")))
