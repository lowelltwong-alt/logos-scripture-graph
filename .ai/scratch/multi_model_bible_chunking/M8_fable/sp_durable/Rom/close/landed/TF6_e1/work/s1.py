import hashlib, json, re, os
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_TF6"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
brief = open(SP + r"\Rom\review\BRIEF_TF6.md", "rb").read().decode("utf-8")
pins = re.findall(r"^\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|$", brief, re.M)
res = {}
bad = []
for p, h in pins:
    path = SP + p[2:]
    b = open(path, "rb").read()
    got = hashlib.sha256(b).hexdigest()
    res[p] = {"sha256": got, "match": got == h, "bytes": len(b), "cr": b.count(b"\r")}
    if got != h:
        bad.append(p)
print("pins", len(pins), "bad", bad, "with CR", [k for k, v in res.items() if v["cr"]])
open(OUT + r"\work\inputs_verified.json", "wb").write(json.dumps(res, indent=1).encode("utf-8"))
if bad:
    raise SystemExit("HARD STOP")
rec = json.load(open(SP + r"\Rom\review\byte_fix\OT_SOURCE_fix2.json", encoding="utf-8"))
s = json.dumps(rec, indent=1, ensure_ascii=False)
print(len(s)); print(s[:14000])
def shape(o, d=0):
    if isinstance(o, dict): return {k: shape(v, d+1) if d < 2 else type(v).__name__ for k, v in list(o.items())[:12]}
    if isinstance(o, list): return [len(o), shape(o[0], d+1) if o else None]
    return str(o)[:60]
for f in (r"\Rom\review\byte_fix\OT_SOURCE_fix.json", r"\Rom\review\reviewed_book_composition.v1.json"):
    print("==", f); print(json.dumps(shape(json.load(open(SP + f, encoding="utf-8"))), ensure_ascii=False)[:2500])
