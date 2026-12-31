import json, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2\work"
def load(fn):
    d = {}
    for l in open(SP + "\\" + fn, encoding="utf-8", newline="\n"):
        l = l.rstrip("\n")
        if "\t" in l:
            a, b = l.split("\t", 1)
            d[a] = b
    return d
rp, sb, web = load("Rev_rp.txt"), load("Rev_sbl.txt"), load("Rev_web_clean.txt")
o = []
def vs(c, a, b): return [(c, v) for v in range(a, b + 1)]
for c, v in vs(1, 17, 20) + vs(2, 1, 29) + vs(3, 1, 22) + vs(4, 1, 1):
    k = "Rev.%d.%d" % (c, v)
    o.append("%s\n R %s\n S %s\n W %s" % (k, rp.get(k), sb.get(k), web.get(k)))
open(OUT + r"\wit.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n")
pm = json.load(open(SP + r"\pmarks_Rev.json", encoding="utf-8"))
def shape(x, d=0, name=""):
    pad = "  " * d
    if isinstance(x, dict):
        ks = list(x)
        print(pad + name, "dict", len(ks), ks[:14])
        if d < 2 and len(ks) < 40:
            for k in ks: shape(x[k], d + 1, k)
    elif isinstance(x, list):
        print(pad + name, "list", len(x), json.dumps(x[:1], ensure_ascii=False)[:220])
    else:
        print(pad + name, type(x).__name__, str(x)[:160])
print("PMARKS"); shape(pm)
dep = json.load(open(SP + r"\rev_web_departures.v1.json", encoding="utf-8"))
print("DEP"); shape(dep)
inv = json.load(open(SP + r"\rev_device_inventory.json", encoding="utf-8"))
print("INV"); shape(inv)
