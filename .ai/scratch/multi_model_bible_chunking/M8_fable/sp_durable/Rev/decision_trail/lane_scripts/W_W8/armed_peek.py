import json
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
d=json.load(open(SP+r"\Rev\rev_device_inventory.json",encoding="utf-8"))
csc=d["citation_sweep_constants"]
for f in ["ALLA_ECHO","ALLELUIA","ALPHA_OMEGA","BEATITUDE","BOWL","EN_PNEUMATI","EPISTOLARY_FRAME","GRACE_BENEDICTION","HEARING","KAGO_IOANNES","OIDA","TADE_LEGEI","TRISAGION","VICTOR"]:
    pats=[p for m in csc["family_members"][f] for p in d["formulae"][m]["pattern"]]
    print(f, sorted(tuple(x) for x in csc[f+"_PAIRS"])[:12], json.dumps(pats,ensure_ascii=False))
