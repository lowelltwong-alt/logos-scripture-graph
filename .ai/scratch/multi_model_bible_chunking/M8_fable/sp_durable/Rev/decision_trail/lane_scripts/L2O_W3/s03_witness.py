import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def load(f):
    d = {}
    for l in open(SP + "\\Rev\\" + f, encoding="utf-8", newline=""):
        l = l.rstrip("\n").rstrip("\r")
        if "\t" in l:
            a, b = l.split("\t", 1)
            d[a] = b
    return d
rp, sb, wb = load("Rev_rp.txt"), load("Rev_sbl.txt"), load("Rev_web_clean.txt")
vs = ["Rev.1.10", "Rev.3.21", "Rev.3.22"] + ["Rev.4.%d" % i for i in range(1, 12)] + ["Rev.5.%d" % i for i in range(1, 15)] + ["Rev.6.1", "Rev.6.2"]
for v in vs:
    print("==", v)
    print("RP ", rp.get(v))
    print("SBL", sb.get(v))
    print("WEB", wb.get(v))
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
print("\nPMARKS keys")
for k, v in pm.items():
    s = json.dumps(v, ensure_ascii=False)
    print(" ", k, type(v).__name__, len(v) if hasattr(v, "__len__") else v, s[:300])
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
print("\nDEPARTURES", json.dumps(dep, ensure_ascii=False)[:6000])
