import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3\work"
sys.path.insert(0, SP + r"\tools")
import rev_lib
inv = json.load(open(SP + r"\rev_device_inventory.json", encoding="utf-8"))
csc = inv["citation_sweep_constants"]
ks = [k[:-6] for k in csc if k.endswith("_PAIRS")]
print("keys", len(ks), "plain", sum(k + "_PAIRS" in csc and not k.startswith("SBL_") and not k.endswith("_SBL") for k in ks))
print([k for k in ks if "SBL" in k or "RP" in k][:6], "family_role n", len(csc["family_role"]))
at = lambda c, n: [k for k in ks if any(list(x[:2]) == [c, n] for x in csc[k + "_PAIRS"])]
print("4:9 all keys:", at(4, 9), "4:8:", at(4, 8))
pm = json.load(open(SP + r"\pmarks_Rev.json", encoding="utf-8"))
print("pmarks keys", {k: type(v).__name__ for k, v in pm.items()})
def vv(o): return re.findall(r'Rev\.4\.\d+|Rev\.5\.(?:1|1[01]|[2-9])\b|Rev\.6\.1\b', json.dumps(o))
for k, v in pm.items():
    if "rp" in k.lower() and "sbl" not in k.lower(): print(k, vv(v)[:8], json.dumps(v, ensure_ascii=False)[:150])
print("GREEK_RUN", rev_lib.GREEK_RUN.pattern)
G = "\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03\u0300-\u036f\u2019\u02bc"
M = re.compile("[%s]+(?:[ ,.;\u00b7\u0387]+[%s]+)*" % (G, G))
for r in map(json.loads, open(W + r"\landed_copy.jsonl", encoding="utf-8")):
    per = {}
    allq = []
    for k, v in r.items():
        for x in (v if isinstance(v, list) else [v]):
            if isinstance(x, str):
                f = M.findall(x); allq += f; per[k] = per.get(k, 0) + len(f)
    cited = sum(len(re.findall(r"[%s][,.;\u00b7]? \((?:rp|sbl):" % G, x)) for v in r.values() for x in (v if isinstance(v, list) else [v]) if isinstance(x, str))
    print(r["span"], "merged", len(allq), "distinct", len(set(allq)), "cited", cited, {k: n for k, n in per.items() if n}, re.findall(r"Quotation check: (\d+ Greek and \d+ WEB)", r["device_notes"]))
    for k, v in r.items():
        if k in ("decision_id",): continue
        for x in (v if isinstance(v, list) else [v]):
            if isinstance(x, str):
                for m in re.finditer(r"W3-00\d", x): print("   names", m.group(0), "in", k, ":", x[max(0, m.start()-60):m.end()+14])
