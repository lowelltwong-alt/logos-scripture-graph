import json
p = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\pmarks_Luke.json"
d = json.load(open(p, encoding="utf-8"))
def key(r):
    _, c, v = r.split("."); return (int(c), int(v))
def sel(lst):
    return " ".join(r[5:] for r in lst if (18, 31) <= key(r) <= (24, 53))
print("RP:", sel(d["rp_paragraph_starts"]))
print("WEB:", sel(d["web_paragraph_starts"]))
print("WEBmid:", sel(d["web_paragraph_midverse"]))
print([k for k in d.keys()][12:])
