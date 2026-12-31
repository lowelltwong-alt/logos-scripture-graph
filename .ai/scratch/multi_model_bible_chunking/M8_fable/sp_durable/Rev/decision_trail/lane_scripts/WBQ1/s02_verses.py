import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
def load(name):
    d = {}
    for ln in open(SP + "\\" + name, encoding="utf-8", newline="\n").read().split("\n"):
        m = re.match(r"^\D*?(\d+)[.:](\d+)\s*(.*)$", ln)
        if m:
            d[(int(m.group(1)), int(m.group(2)))] = (ln, m.group(3))
    return d
RP, SBL, WEB = load("Rev_rp.txt"), load("Rev_sbl.txt"), load("Rev_web_clean.txt")
pm = json.load(open(SP + "\\pmarks_Rev.json", encoding="utf-8"))
def refs(arg):
    out = []
    for part in arg.split(","):
        if "-" in part:
            a, b = part.split("-")
            c, v1 = a.split("."); v2 = b.split(".")[-1]
            out += [(int(c), v) for v in range(int(v1), int(v2) + 1)]
        else:
            c, v = part.split("."); out.append((int(c), int(v)))
    return out
def marks(c, v):
    key = "Rev.%d.%d" % (c, v); hits = []
    def walk(o, path):
        if isinstance(o, dict):
            for k, x in o.items():
                if k == key:
                    hits.append(path + "{key}")
                walk(x, path + "/" + k)
        elif isinstance(o, list):
            for x in o:
                if x == key:
                    hits.append(path)
                elif isinstance(x, (dict, list)):
                    if isinstance(x, dict) and key in [str(y) for y in x.values()]:
                        hits.append(path + ":" + json.dumps(x, ensure_ascii=False)[:160])
                    else:
                        walk(x, path)
        elif o == key:
            hits.append(path)
    walk(pm, "")
    return sorted(set(hits))
mode = sys.argv[1]
if mode == "fmt":
    print("pmarks keys:", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in pm.items()})
    print(repr(open(SP + "\\Rev_rp.txt", encoding="utf-8").readline()[:60]))
    print(repr(open(SP + "\\Rev_web_clean.txt", encoding="utf-8").readline()[:60]))
    print(len(RP), len(SBL), len(WEB))
for arg in sys.argv[2:]:
    limit = 0
    if "@" in arg:
        arg, limit = arg.split("@"); limit = int(limit)
    for c, v in refs(arg):
        if mode == "marks":
            print("%d:%d" % (c, v), marks(c, v))
            continue
        for nm, d in (("rp", RP), ("sbl", SBL), ("web", WEB)):
            if mode == "rp" and nm != "rp":
                continue
            if (c, v) in d:
                t = d[(c, v)][1]
                print("%s %d:%d %s" % (nm, c, v, t[:limit] if limit else t))
            else:
                print("%s %d:%d ABSENT" % (nm, c, v))
        print("   marks:", marks(c, v))
