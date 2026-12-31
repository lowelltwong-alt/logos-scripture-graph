import json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def vmap(f):
    d = {}
    for l in open(os.path.join(SP, "Rev", f), encoding="utf-8").read().split("\n"):
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
RP = vmap("Rev_rp.txt"); SBL = vmap("Rev_sbl.txt")
def key(k):
    m = re.search(r"(\d+)[.:](\d+)", str(k)); return (int(m.group(1)), int(m.group(2))) if m else None
mode = sys.argv[1]
if mode == "heads":
    lo = tuple(int(x) for x in sys.argv[2].split(".")); hi = tuple(int(x) for x in sys.argv[3].split("."))
    n = int(sys.argv[4])
    for k in RP:
        if lo <= key(k) <= hi:
            a = RP[k]; b = SBL.get(k, "")
            print(k, "RP", a[:n], "..." if len(a) > n else "", "| END", a[-45:] if len(a) > n else "")
            if "sbl" in sys.argv: print(k, "SB", b[:n], "| END", b[-45:] if len(b) > n else "")
if mode == "dev":
    lo = tuple(int(x) for x in sys.argv[2].split(".")); hi = tuple(int(x) for x in sys.argv[3].split("."))
    di = json.load(open(os.path.join(SP, "Rev", "rev_device_inventory.json"), encoding="utf-8"))
    F = di["formulae"]
    k0 = list(F)[0]
    print("entry keys of", k0, {a: type(b).__name__ for a, b in F[k0].items()})
    for name, e in F.items():
        hits = []
        def walk(o, path):
            if isinstance(o, dict):
                for a, b in o.items(): walk(b, path + [a])
            elif isinstance(o, list):
                for x in o:
                    if isinstance(x, str) and key(x) and re.match(r"^(Rev\.)?\d+[.:]\d+$", x) and lo <= key(x) <= hi:
                        hits.append((".".join(path[-1:]), x))
                    elif isinstance(x, (dict, list)): walk(x, path)
            elif isinstance(o, str) and re.match(r"^(Rev\.)?\d+[.:]\d+$", o) and lo <= key(o) <= hi:
                hits.append((".".join(path[-1:]), o))
        walk(e, [])
        if hits:
            agg = {}
            for p, v in hits: agg.setdefault(p, []).append(v)
            print(name, {p: sorted(set(v), key=key) for p, v in agg.items()})
    for k in di:
        if k not in ("formulae",) and isinstance(di[k], (dict, list)):
            s = json.dumps(di[k], ensure_ascii=False)
            if re.search(r"Rev\.[78]\.\d+|\b[78]:\d+", s) and k not in ("inputs", "totals", "web_format"):
                print("TOPKEY with ch7/8 refs:", k, len(s))
    pm = json.load(open(os.path.join(SP, "Rev", "pmarks_Rev.json"), encoding="utf-8"))
    print("sbl sign sites:", sorted([k for k in pm["sbl_variant_sites"] if lo <= key(k) <= hi], key=key))
if mode == "plan":
    sp = json.load(open(os.path.join(SP, "Rev", "strategy_plan_Rev.json"), encoding="utf-8"))
    for k, v in sp.items():
        s = json.dumps(v, ensure_ascii=False)
        print(k, type(v).__name__, len(s))
    def find(o, path):
        if isinstance(o, dict):
            s = json.dumps(o, ensure_ascii=False)
            if any(isinstance(x, (dict, list)) for x in o.values()):
                for a, b in o.items(): find(b, path + [a])
            elif re.search(r"\b(7:\d+|8:[1-5])\b|P14|P15|W4", s):
                print("/".join(map(str, path)), s[:900])
        elif isinstance(o, list):
            for i, x in enumerate(o): find(x, path + [i])
        elif isinstance(o, str) and re.search(r"\b(7:\d+|8:[1-5])\b|P14|P15", o):
            print("/".join(map(str, path)), o[:900])
    find(sp, [])
