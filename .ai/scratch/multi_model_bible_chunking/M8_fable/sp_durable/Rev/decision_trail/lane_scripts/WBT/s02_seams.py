import json, re, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
NEED = """1:3 1:4 1:6 1:7 1:8 1:9 2:17 2:18 2:23 2:24 2:25 2:26 2:29 3:1 3:13 3:14 3:19 3:20 3:22 4:1
8:5 8:6 8:7 8:8 8:9 8:10 8:11 8:12 8:13 9:1 9:11 9:12 9:13 9:21 10:1 10:7 10:8 10:11 11:1 11:2 11:3 11:6 11:7
11:13 11:14 11:15 12:6 12:7 12:12 12:13 13:18 14:1 14:5 14:6 16:7 16:8 16:9 16:10 16:16 16:17 16:21 17:1
17:18 18:1 18:3 18:4 21:4 21:5 21:8 21:9 21:27 22:1 22:5 22:6 22:15 22:16 22:17 22:18""".split()
if len(sys.argv) > 1:
    NEED = sys.argv[1:]
REF = re.compile(r"(\d+)[.:](\d+)")

def load(name):
    d = {}
    with open(SP + "\\Rev\\" + name, "rb") as f:
        lines = f.read().decode("utf-8").split("\n")
    for ln in lines:
        if not ln.strip():
            continue
        m = REF.search(ln[:24])
        if not m:
            continue
        rest = ln[m.end():].lstrip(" \t|")
        d[m.group(1) + ":" + m.group(2)] = rest
    return d, lines[0][:60]

rp, h1 = load("Rev_rp.txt")
sbl, h2 = load("Rev_sbl.txt")
print("rp head", repr(h1), "n", len(rp), "| sbl head", repr(h2), "n", len(sbl))

def skel(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c).startswith("L")).lower().replace("ς", "σ")

with open(SP + "\\Rev\\pmarks_Rev.json", "rb") as f:
    pm = json.loads(f.read().decode("utf-8"))
paths = {}
def walk(o, p):
    if isinstance(o, dict):
        for k, v in o.items():
            m = REF.search(k) if isinstance(k, str) and len(k) < 14 else None
            if m:
                paths.setdefault(p + "{key}", set()).add(m.group(1) + ":" + m.group(2))
            walk(v, p + "/" + (k if not m else "*"))
    elif isinstance(o, list):
        for it in o:
            if isinstance(it, str) and len(it) < 30:
                m = REF.search(it)
                if m:
                    paths.setdefault(p, set()).add(m.group(1) + ":" + m.group(2))
            else:
                walk(it, p + "[]")
    elif isinstance(o, str) and len(o) < 14:
        m = REF.fullmatch(o) or re.fullmatch(r"Rev\.(\d+)\.(\d+)", o)
        if m:
            paths.setdefault(p, set()).add(m.group(1) + ":" + m.group(2))
walk(pm, "")
names = sorted(paths)
print("MARK PATHS:")
for i, n in enumerate(names):
    print(" ", i, n, len(paths[n]))
for v in NEED:
    t = rp.get(v)
    if t is None:
        print(v, "RP MISSING"); continue
    toks = t.split()
    n = len(toks)
    if n <= 16:
        show = " ".join("%d:%s" % (i, w) for i, w in enumerate(toks))
    else:
        show = " ".join("%d:%s" % (i, w) for i, w in enumerate(toks[:8])) + " ... " + " ".join("%d:%s" % (n - 8 + i, w) for i, w in enumerate(toks[-8:]))
    s = sbl.get(v)
    same = "SBL-missing" if s is None else ("sbl=same" if skel(s) == skel(t) else "sbl=DIFF")
    sign = "" if s is None else ("signs" if re.search(r"[⸀⸁⸂⸃⸄⸅\[\]]", s) else "nosign")
    marks = ",".join(str(i) for i, nm in enumerate(names) if v in paths[nm])
    print("%s n=%d %s %s marks[%s] | %s" % (v, n, same, sign, marks, show))
