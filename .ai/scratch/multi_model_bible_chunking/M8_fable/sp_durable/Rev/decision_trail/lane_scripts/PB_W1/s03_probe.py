# Structure probe: extract schema, pmarks keys, inventory shape, rulings keys, applier shape, rev_lib names.
import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def short(v, n=160):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...(%d)" % len(s)
ex = SP + r"\Rev\review\extracts\W1_word_study.v1.jsonl"
kinds = {}
with open(ex, encoding="utf-8") as f:
    for i, line in enumerate(f):
        o = json.loads(line)
        if i == 0:
            print("HEADER keys:", {k: short(v, 100) for k, v in o.items()})
            continue
        k = o.get("kind") or o.get("type") or ("word" if "ref" in o or "token" in o else "lemma")
        if k not in kinds:
            kinds[k] = 0
            print("FIRST of kind", k, ":", {kk: short(vv, 140) for kk, vv in o.items()})
        kinds[k] += 1
print("kinds", kinds)
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
print("PMARKS keys:", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in pm.items()})
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
print("INV keys:", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in inv.items()})
for name, key in (("T1B\\t1_ruling_t1b.json", "writer_brief_rules"), ("T3B\\t3_ruling_t3b.json", "writer_brief_bindings"), ("FXB\\fx_ruling_fxb.json", "writer_brief_bindings")):
    d = json.load(open(SP + "\\Rev\\phase0_landed\\" + name, encoding="utf-8"))
    v = d[key]
    print("RULING", name, key, type(v).__name__, len(v))
    items = v if isinstance(v, list) else list(v.items())
    for it in items: print("   ", short(it, 420))
src = open(SP + r"\Rev\review\apply_part_ruling.py", encoding="utf-8").read()
print("APPLIER lines", src.count("\n"))
for m in re.finditer(r"^(def \w+\(.*|\s+ap\.add_argument\(.*|.*(raise|sys\.exit|refuse|REFUSE).*)$", src, re.M):
    print("  A|", m.group(0).strip()[:200])
lib = open(SP + r"\Rev\tools\rev_lib.py", encoding="utf-8").read()
print("REVLIB defs:", re.findall(r"^def (\w+)\(([^)]*)\)", lib, re.M))
