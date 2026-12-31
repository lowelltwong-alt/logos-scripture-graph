import sys, json
sys.dont_write_bytecode = True
B = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
sys.path.insert(0, B + r"\tools")
import rom_lib as R
pm = R.load_pmarks()
def inr(ref):
    _, c, v = ref.split(".")[:3]; c, v = int(c), int(v)
    return (c == 8 and v >= 17) or (c == 9 and v <= 30)
for k in ("rp_paragraph_starts", "web_paragraph_starts", "web_footnote_verses", "rp_paragraph_midverse", "web_paragraph_midverse"):
    x = pm[k]
    if isinstance(x, dict): x = list(x.keys())
    print(k, [r for r in x if isinstance(r, str) and r.startswith("Rom.") and inr(r)] if isinstance(x, list) else type(x))
print("rp_paragraph_note:", pm["rp_paragraph_note"][:300])
print("web_paragraph_note:", pm["web_paragraph_note"][:300])
print("rp_sbl_note:", pm["rp_sbl_note"][:400])
d = json.loads(open(B + r"\rom_device_inventory.json", encoding="utf-8").read())
print("inventory top keys:", list(d.keys()))
csc = d["citation_sweep_constants"]
for k, v in csc.items():
    if k.endswith("_PAIRS") and isinstance(v, list):
        hits = [tuple(p) for p in v if (p[0] == 8 and p[1] >= 17) or (p[0] == 9 and p[1] <= 30)]
        if hits: print(k, hits)
print("attribution:", d["attribution"])
