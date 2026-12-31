import json, re
S = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
dev = json.load(open(S + r"\rev_device_inventory.json", encoding="utf-8"))
for fk in ("kyrios_ho_theos_ho_pantokrator", "pantokrator_any", "meta_tauta_ekousa", "meta_tauta_eidon"):
    fe = dev["formulae"][fk]
    print(fk, json.dumps({kk: v for kk, v in fe.items() if kk not in ("rp_quotes", "sbl_quotes", "quotes")}, ensure_ascii=False)[:700])
raw = open(S + r"\rev_device_inventory.json", encoding="utf-8").read()
for lab in ("VISION_META_TAUTA", "PANTOKRATOR_TITLE"):
    for m in re.finditer(lab, raw):
        print(lab, "::", raw[max(0, m.start() - 160):m.end() + 200].replace("\n", " "))
        break
rp = open(S + r"\Rev_rp.txt", encoding="utf-8").read().split("\n")
for l in rp:
    if l.startswith("Rev.19.6\t"):
        i = l.find("ὅτι"); print("RP 19:6 tail:", l[i:])
st = open(S + r"\book_strategy_Rev.md", encoding="utf-8").read()
for lab in ("VISION_META_TAUTA", "PANTOKRATOR_TITLE"):
    m = re.search(lab, st); print("STRAT", lab, "::", st[max(0, m.start() - 200):m.end() + 250].replace("\n", " ") if m else None)
