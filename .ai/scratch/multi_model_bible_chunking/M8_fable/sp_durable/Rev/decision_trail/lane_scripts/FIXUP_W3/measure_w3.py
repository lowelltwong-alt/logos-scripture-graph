"""measure_w3.py: the measurements the merged row and the rewrites rest on. Reads pinned files only; prints a summary."""
import json, re, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3\work"
def load(fn):
    d = {}
    for l in open(SP + "\\" + fn, encoding="utf-8"):
        if "\t" in l:
            k, t = l.rstrip("\n").split("\t", 1); d[k] = t
    return d
RP, SBL, WEB = load("Rev_rp.txt"), load("Rev_sbl.txt"), load("Rev_web_clean.txt")
inv = json.load(open(SP + r"\rev_device_inventory.json", encoding="utf-8"))
pm = json.load(open(SP + r"\pmarks_Rev.json", encoding="utf-8"))
plan = json.load(open(SP + r"\strategy_plan_Rev.json", encoding="utf-8"))
def skel(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalpha() and not unicodedata.combining(c))
GREEK = re.compile("[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03]")
out = {}
csc = inv["citation_sweep_constants"]
pairs = {}
for k, v in csc.items():
    if k.endswith("_PAIRS"): pairs[k[:-6]] = v
out["n_pair_families"] = len(pairs)
out["sample_pair_shape"] = json.dumps(next(iter(pairs.values())), ensure_ascii=False)[:160]
roles = csc.get("family_role") or inv.get("family_role") or {}
def has(v, c, n):
    s = json.dumps(v)
    return any((list(x[:2]) == [c, n]) if isinstance(x, (list, tuple)) else (x in ("%d:%d" % (c, n), "Rev.%d.%d" % (c, n))) for x in (v if isinstance(v, list) else v.get("rp", v.get("pairs", []))))
ON12 = "LETTER_OPENING VISION VISION_META_TAUTA DEURO_DEIXO SIGN_OPHTHE SEAL TRUMPET BOWL EPISTOLARY_FRAME KAGO_IOANNES LETTER_COMMISSION TADE_LEGEI".split()
for c, vs in ((3, [22]), (4, range(1, 12)), (5, range(1, 15)), (6, [1])):
    for n in vs:
        out["fam %d:%d" % (c, n)] = sorted(f for f, v in pairs.items() if has(v, c, n))
out["on12_present"] = [f for f in ON12 if f in pairs]
out["on12_hits_4:2-4:11"] = [(f, n) for f in ON12 for n in range(2, 12) if f in pairs and has(pairs[f], 4, n)]
out["keys_csc_other"] = [k for k in csc if not k.endswith("_PAIRS")][:20]
out["inv_keys"] = list(inv.keys())[:40]
def role_of(f):
    def walk(o):
        if isinstance(o, dict):
            if "family_role" in o and isinstance(o["family_role"], dict) and f in o["family_role"]: return o["family_role"][f]
            for x in o.values():
                r = walk(x)
                if r: return r
        return None
    return walk(inv)
out["roles"] = {f: role_of(f) for f in ON12 + ["DOXOLOGY", "AUDITION", "AMEN"]}
cal = None
def find(o, key):
    if isinstance(o, dict):
        if key in o: return o[key]
        for x in o.values():
            r = find(x, key)
            if r is not None: return r
    elif isinstance(o, list):
        for x in o:
            r = find(x, key)
            if r is not None: return r
cal = find(plan, "cal_no_onset")
vw = find(cal, "verses_web")
out["cal_n"] = len(vw); out["cal_has"] = {v: (v in vw or "Rev." + v.replace(":", ".") in vw) for v in ("4:1", "4:9", "4:10", "5:1", "5:6", "5:8", "5:11", "5:14")}
for k in ("sbl_variant_sites", "rp_sbl_differences", "web_paragraph_starts"):
    v = pm[k]; L = v if isinstance(v, list) else v.get("verses", v.get("refs", v))
    ks = [x if isinstance(x, str) else (x.get("ref") if isinstance(x, dict) else "%s.%s" % (x[0], x[1])) for x in (L if isinstance(L, list) else L.keys())]
    out[k] = [x for x in ks if re.search(r"(?:^|Rev\.)(4|5)[.:]\d+$", str(x)) and (re.search(r"(?:^|\.)4[.:]\d+$", str(x)) or re.search(r"(?:^|\.)5[.:]1$", str(x)))]
pk = [k for k in pm if "pilcrow" in k.lower()]
out["pilcrow_keys"] = pk
for k in pk:
    out["pil " + k] = re.findall(r'(?:Rev\.)?\b(?:4\.\d+|5\.1)\b', json.dumps(pm[k]))[:20] or "none at 4.x or 5.1"
for nm, T in (("rp", RP), ("sbl", SBL)):
    out["legein " + nm] = {v: [i for i, w in enumerate(T["Rev." + v].split()) if skel(w).startswith(("λεγ", "ειπ"))] for v in ("4.1", "4.8", "4.9", "4.10", "4.11", "5.11")}
    out["scroll 5.7 " + nm] = [w for w in T["Rev.5.7"].split() if skel(w).startswith("βιβλ")]
out["signs sbl 4.1"] = sum(0x2E00 <= ord(c) <= 0x2E05 for c in SBL["Rev.4.1"])
out["4.1 tail same"] = [skel(w) for w in RP["Rev.4.1"].split()[-5:]] == [skel(w) for w in SBL["Rev.4.1"].split()[-5:]]
out["4.1 stops"] = {"rp": [i - len(RP["Rev.4.1"].split()) for i, w in enumerate(RP["Rev.4.1"].split()) if w.endswith(".")], "sbl": [i - len(SBL["Rev.4.1"].split()) for i, w in enumerate(SBL["Rev.4.1"].split()) if w.endswith(".")]}
sys.path.insert(0, SP + r"\tools")
import rev_lib
run = [n for n in dir(rev_lib) if "RUN" in n.upper() or "GREEK" in n.upper()]
out["rev_lib names"] = run
pat = getattr(rev_lib, "GREEK_RUN", None)
def count(r):
    s = 0; w = 0
    for k, v in r.items():
        for x in (v if isinstance(v, list) else [v]):
            if isinstance(x, str):
                if pat is not None: s += len(pat.findall(x))
                w += len(re.findall("\u201c[^\u201d]*\u201d", x))
    return s, w
out["counts"] = {r["span"]: count(r) for r in map(json.loads, open(W + r"\landed_copy.jsonl", encoding="utf-8"))}
print(json.dumps(out, ensure_ascii=False, indent=0))
