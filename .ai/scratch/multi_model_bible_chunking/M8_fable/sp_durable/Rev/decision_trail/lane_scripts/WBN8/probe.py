# Probe file shapes only (small output): witness line format, pmarks keys, inventory keys, extract row keys.
import json, io
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
for n in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt"):
    L = io.open(SP + "\\Rev\\" + n, encoding="utf-8").read().split("\n")
    print(n, "lines", len(L), "| first:", repr(L[0][:70]), "| a 17:1 line:", [repr(x[:40]) for x in L if "17.1 " in x[:14] or "17:1 " in x[:14] or "17.1\t" in x[:14]][:1])
pm = json.load(io.open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
print("pmarks keys:", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in pm.items()})
for k, v in pm.items():
    if isinstance(v, list) and v:
        print("  ", k, "sample", repr(v[:2])[:160])
    elif isinstance(v, dict) and v:
        kk = list(v)[:2]
        print("  ", k, "sample", repr({a: v[a] for a in kk})[:200])
inv = json.load(io.open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
print("inventory keys:", list(inv)[:20])
for k, v in inv.items():
    if isinstance(v, dict):
        print("  ", k, "->", list(v)[:12])
dep = json.load(io.open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
print("departures keys:", list(dep) if isinstance(dep, dict) else type(dep))
with io.open(SP + r"\Rev\review\extracts\W8_word_study.v1.jsonl", encoding="utf-8") as f:
    hdr = json.loads(f.readline())
    print("extract header keys:", list(hdr)[:15])
    seen = {}
    for i, line in enumerate(f):
        r = json.loads(line)
        kind = r.get("kind") or r.get("type") or r.get("row_type") or "?"
        if kind not in seen:
            seen[kind] = r
        if len(seen) >= 3 or i > 3000:
            break
    for k, r in seen.items():
        print("row kind", k, "keys:", list(r)[:30])
        print("   sample:", json.dumps(r, ensure_ascii=False)[:700])
rows = [json.loads(x) for x in io.open(SP + r"\Rev\review\accepted\W8_rows.jsonl", encoding="utf-8").read().split("\n") if x.strip()]
print("accepted rows:", len(rows), [r.get("decision_id") for r in rows])
for n in ("lens_L1F_W8.json", "lens_L2_W8.json", "lens_L2O_W8.json"):
    d = json.load(io.open(SP + "\\Rev\\review\\landed\\" + n, encoding="utf-8"))
    print(n, "keys:", list(d)[:25])
