import sys, json
B = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
d = json.loads(open(B + r"\rom_device_inventory.json", encoding="utf-8").read())
def inr(s):
    c, v = s.split(":") if ":" in s else s.split(".")[1:3]
    c, v = int(c), int(v); return (c == 8 and v >= 17) or (c == 9 and v <= 30)
f = d["formulae"]
print(type(f), len(f))
items = f.items() if isinstance(f, dict) else [(x.get("key"), x) for x in f]
for k, x in items:
    vr = x.get("verses_rp") or []
    vs = x.get("verses_sbl") or []
    a = [v for v in vr if inr(v)]; b = [v for v in vs if inr(v)]
    if a or b: print(k, x.get("family"), "RP", a, "SBL", b, "|", (x.get("disagreements") or x.get("witness_disagreements") or "")[:0] if False else "")
for k in ("for_fable_end_review", "gaps"):
    s = json.dumps(d[k], ensure_ascii=False)
    for t in ("8:", "9:", "Rom.8.", "Rom.9."):
        if t in s: print(k, "mentions", t)
p = json.loads(open(B + r"\strategy_plan_Rom.json", encoding="utf-8").read())
print("plan keys:", list(p.keys()))
for q in p.get("for_fable_end_review", []):
    s = json.dumps(q, ensure_ascii=False)
    if any(t in s for t in ("8:1", "8:2", "8:3", "9:", "P17", "P18", "P19", "P20", "W5")): print("FABLE:", s[:600])
