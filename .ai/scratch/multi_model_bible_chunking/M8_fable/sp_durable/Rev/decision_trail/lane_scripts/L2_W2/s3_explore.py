import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def short(v, n=160):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...(%d)" % len(s)
def inpart(s):
    s = str(s)
    return ("Rev.2." in s or "Rev.3." in s or s.startswith("2:") or s.startswith("3:"))
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
print("PMARKS keys:")
for k, v in pm.items():
    print(" ", k, type(v).__name__, len(v) if hasattr(v, "__len__") else "", short(v, 200))
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
print("DEPARTURES top:", short(dep, 600) if not isinstance(dep, dict) else {k: short(v, 300) for k, v in dep.items()})
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
print("DEVICE keys:", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in dev.items()})
csc = dev.get("citation_sweep_constants", {})
for k, v in csc.items():
    if any(t in k for t in ("LETTER", "HEARING", "VICTOR", "TADE", "OIDA", "ALLA", "REPENT", "COMING", "GRAPSON", "AMEN", "NO_ONSET", "VISION_META")):
        print("  CSC", k, short(v, 500))
for t in ("T1B\\t1_ruling_t1b.json:writer_brief_rules", "T3B\\t3_ruling_t3b.json:writer_brief_bindings", "FXB\\fx_ruling_fxb.json:writer_brief_bindings"):
    p, key = t.split(":")
    d = json.load(open(SP + "\\Rev\\phase0_landed\\" + p, encoding="utf-8"))
    v = d[key]
    print("RULING", p, key, type(v).__name__, len(v))
    for x in (v if isinstance(v, list) else v.items()):
        print("   ", short(x, 700))
# extract header and shapes
n = 0
kinds = {}
with open(SP + r"\Rev\review\extracts\W2_word_study.v1.jsonl", encoding="utf-8") as f:
    for line in f:
        n += 1
        o = json.loads(line)
        if n == 1:
            print("EXTRACT HEADER:", short(o, 2500))
            continue
        kk = tuple(sorted(o.keys()))
        if kk not in kinds:
            kinds[kk] = [0, o]
        kinds[kk][0] += 1
print("extract lines", n)
for kk, (c, o) in kinds.items():
    print("SHAPE count", c, "keys", kk)
    print("   sample", short({k: (v if not isinstance(v, (list, dict)) or len(json.dumps(v)) < 300 else "<%s len %d>" % (type(v).__name__, len(v))) for k, v in o.items()}, 1800))
