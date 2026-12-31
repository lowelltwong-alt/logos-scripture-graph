import json, sys, re, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib
print("rev_lib names:", [n for n in dir(rev_lib) if not n.startswith("__")][:80])
W = rev_lib.load_witnesses()
print("witness keys", list(W.keys()), {k: len(v) for k, v in W.items()})

def inrange(c, v):
    return (c, v) == (16, 21) or c in (17, 18) or (c == 19 and v <= 11)

REFRE = re.compile(r"(?:Rev\.)?(\d+)[.:](\d+)")
def hit(s):
    m = REFRE.fullmatch(s.strip()) if isinstance(s, str) else None
    if m:
        return inrange(int(m.group(1)), int(m.group(2)))
    return False

def walk(o, path, out, depth=0):
    if isinstance(o, dict):
        ks = list(o.keys())
        refk = [k for k in ks if hit(k)]
        if refk:
            out.append((path, "dictkeys", {k: o[k] for k in refk}))
        for k in ks:
            if not hit(k):
                walk(o[k], path + "/" + str(k), out, depth + 1)
    elif isinstance(o, list):
        refs = [x for x in o if hit(x)]
        if refs:
            out.append((path, "list", refs))
        for i, x in enumerate(o):
            if isinstance(x, (dict, list)):
                if isinstance(x, dict):
                    vals = [v for v in x.values() if isinstance(v, str) and hit(v)]
                    if vals:
                        out.append((path + "[%d]" % i, "obj", x))
                        continue
                walk(x, path + "[%d]" % i, out, depth + 1)

def show(name, p, maxlen=600):
    j = json.load(open(p, encoding="utf-8"))
    print("=====", name, "top keys:", list(j.keys()) if isinstance(j, dict) else type(j))
    out = []
    walk(j, "", out)
    for path, kind, val in out:
        s = json.dumps(val, ensure_ascii=False)
        print(" ", path, kind, s[:maxlen])
    return j

pm = show("pmarks", SP + r"\Rev\pmarks_Rev.json")
dep = show("departures", SP + r"\Rev\rev_web_departures.v1.json", 1500)
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
print("===== device top keys", list(dev.keys()))
csc = dev.get("citation_sweep_constants", {})
for k, v in csc.items():
    if isinstance(v, list):
        hs = []
        for x in v:
            if isinstance(x, (list, tuple)) and len(x) == 2 and all(isinstance(t, int) for t in x):
                if inrange(x[0], x[1]): hs.append("%d:%d" % tuple(x))
            elif isinstance(x, str) and hit(x):
                hs.append(x)
        if hs:
            print("  CSC", k, hs)
print("attribution", json.dumps(dev.get("attribution"), ensure_ascii=False)[:400])
# extract structure
EX = SP + r"\Rev\review\extracts\W8_word_study.v1.jsonl"
n = 0; kinds = {}
samples = {}
with open(EX, encoding="utf-8") as f:
    for line in f:
        n += 1
        r = json.loads(line)
        if n == 1:
            print("===== extract header keys", list(r.keys()))
            print(json.dumps({k: (v if len(json.dumps(v)) < 300 else "<%d chars>" % len(json.dumps(v))) for k, v in r.items()}, ensure_ascii=False)[:1500])
            continue
        kind = r.get("kind") or r.get("row_type") or r.get("type") or ("word" if "id" in r else "lemma" if "key" in r else "?")
        kinds[kind] = kinds.get(kind, 0) + 1
        if kind not in samples:
            samples[kind] = r
print("extract rows", n, kinds)
for k, r in samples.items():
    print("SAMPLE", k, "keys", list(r.keys()))
    print(json.dumps({kk: (vv if len(json.dumps(vv, ensure_ascii=False)) < 400 else "<%d chars: %s>" % (len(json.dumps(vv, ensure_ascii=False)), json.dumps(vv, ensure_ascii=False)[:300])) for kk, vv in r.items()}, ensure_ascii=False)[:3000])
