import json, re, sys
SPR = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2\work"
sys.path.insert(0, SPR + r"\tools")
import rev_lib as L
W = L.load_witnesses(); web = L.load_web_clean()
def inpart(k): return (1,17) <= k <= (4,1)
K = lambda s: tuple(int(x) for x in re.search(r"(\d+)\.(\d+)", s).groups())
o = []
def P(*a):
    s = " ".join(str(x) for x in a); o.append(s)
pm = json.load(open(SPR + r"\pmarks_Rev.json", encoding="utf-8"))
P("pmarks keys", list(pm))
for k, v in pm.items():
    if isinstance(v, list) and v and isinstance(v[0], str) and v[0].startswith("Rev."):
        P(k, [x for x in v if inpart(K(x))])
    elif isinstance(v, dict) and any(str(x).startswith("Rev.") for x in v):
        P(k, {x: y for x, y in v.items() if inpart(K(x))})
    elif k not in ("sources",):
        P(k, "::", json.dumps(v, ensure_ascii=False)[:700])
dep = json.load(open(SPR + r"\rev_web_departures.v1.json", encoding="utf-8"))
P("\nDEP keys", list(dep))
def walk(x, path=""):
    if isinstance(x, dict):
        s = json.dumps(x, ensure_ascii=False)
        refs = [v for v in x.values() if isinstance(v, str) and re.match(r"(Rev\.)?\d+[.:]\d+", v)]
        if refs and any(inpart(K(r) if re.search(r"\d+\.\d+", r) else tuple(int(q) for q in r.split(":")[:2])) for r in refs if re.search(r"\d+\.\d+", r)):
            P(path, json.dumps(x, ensure_ascii=False)); return
        for k, v in x.items(): walk(v, path + "/" + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x): walk(v, path + "[%d]" % i)
walk(dep)
inv = json.load(open(SPR + r"\rev_device_inventory.json", encoding="utf-8"))
P("\nINV keys", {k: type(v).__name__ for k, v in inv.items()})
open(OUT + r"\facts.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n")
o2 = []
def walk2(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items():
            if isinstance(v, (dict, list)): walk2(v, path + "/" + str(k))
            elif re.match(r"^Rev\.\d+\.\d+$", str(k)) and inpart(K(str(k))): o2.append(path + " " + k + " " + str(v)[:120])
    elif isinstance(x, list):
        hits = []
        for i, v in enumerate(x):
            if isinstance(v, str) and re.match(r"^Rev\.\d+\.\d+$", v):
                if inpart(K(v)): hits.append(v)
            elif isinstance(v, (dict, list)): walk2(v, path + "[%d]" % i)
        if hits: o2.append(path + " " + " ".join(h[4:] for h in hits))
walk2(inv)
open(OUT + r"\inv.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o2) + "\n")
print(len("\n".join(o)), len("\n".join(o2)))
# WEB
open(OUT + r"\web.txt", "w", encoding="utf-8", newline="\n").write("\n".join("%d:%d %s" % (k[0], k[1], web[k]) for k in sorted(web) if inpart(k)) + "\n")
# skeleton diffs + offsets
import inspect
gl = [n for n in dir(L) if "skel" in n.lower()]
print("skel names", gl, [n for n in dir(L) if "greek" in n.lower()])
raw = open(SPR + r"\Rev_web_clean.txt", encoding="utf-8").read()
print("wj count", len(re.findall(r"wj", raw)), "web first line", raw.split("\n")[0][:120])
for v, off in pm["rp_paragraph_midverse_offsets"].items():
    k = K(v)
    if inpart(k):
        t = W["rp"][k]
        print(v, off, "idx Τάδε", t.find("Τάδε"), repr(t[off[0]-2:off[0]+6]))
