import json, sys
B = r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
pm = json.load(open(B+"pmarks_Rom.json", encoding="utf-8"))
def inr(r):
    try:
        _, c, v = r.split("."); c=int(c); v=int(v)
    except Exception: return False
    return (c,v) >= (2,16) and (c,v) <= (4,1)
for k in ["rp_paragraph_starts","rp_paragraph_midverse","web_paragraph_starts","web_paragraph_midverse","sbl_variant_sites","rp_sbl_differences","web_footnote_verses"]:
    v = pm[k]
    if isinstance(v, list):
        print(k, [x if isinstance(x,str) else x for x in v if (isinstance(x,str) and inr(x)) or (isinstance(x,dict) and any(inr(str(y)) for y in x.values()))])
    else:
        print(k, type(v), str(v)[:200])
print("rp_paragraph_note:", pm["rp_paragraph_note"][:300])
print("web_paragraph_note:", str(pm["web_paragraph_note"])[:300])
d = json.load(open(B+"rom_device_inventory.json", encoding="utf-8"))
print("inv keys:", list(d.keys()))
