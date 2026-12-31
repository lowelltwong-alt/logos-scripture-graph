import sys, json
sys.dont_write_bytecode = True
SPREV = r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev"
d = json.load(open(SPREV + "/rev_device_inventory.json", encoding="utf-8"))
csc = d["citation_sweep_constants"]
role = csc["family_role"]
rng = lambda x: (8,1) <= x <= (11,19)
per = {}
for f in role:
    for p in csc.get(f + "_PAIRS", []):
        t = tuple(p)
        if rng(t): per.setdefault(t, []).append(f)
    for p in csc.get(f + "_SBL_ONLY_PAIRS", []):
        t = tuple(p)
        if rng(t): per.setdefault(t, []).append(f + "(SBL_ONLY)")
for x in sorted(per): print("%d:%d" % x, per[x])
print("families:", len(role))
print("attribution:", d["attribution"])
print("family_members WOE:", csc["family_members"].get("WOE"), "WOE_DEPARTED:", csc["family_members"].get("WOE_DEPARTED"), "TRUMPET:", csc["family_members"].get("TRUMPET"), "VISION:", csc["family_members"].get("VISION"), "AUDITION:", csc["family_members"].get("AUDITION"), "KAI_EDOTHE:", csc["family_members"].get("KAI_EDOTHE"), "DOXOLOGY:", csc["family_members"].get("DOXOLOGY"))
for k in ["DEVICE_NO_ONSET","split_zone_hits"]: print(k, csc.get(k))
pl = json.load(open(SPREV + "/strategy_plan_Rev.json", encoding="utf-8"))
print("plan keys:", list(pl.keys()))
for p in pl["parents"]:
    if p["id"] in ("P15","P16","P17","P18","P19","P20"): print(json.dumps(p, ensure_ascii=False))
for p in pl["parts"]:
    if p["id"]=="W5": print(json.dumps(p, ensure_ascii=False))
pm = json.load(open(SPREV + "/pmarks_Rev.json", encoding="utf-8"))
k = lambda r: tuple(int(n) for n in r.split(".")[1:])
print("WEB para starts in range:", ["%d:%d"%k(r) for r in pm["web_paragraph_starts"] if rng(k(r))])
print("WEB midverse in range:", [r for r in pm["web_paragraph_midverse"] if rng(k(r if isinstance(r,str) else r.get('ref','Rev.0.0')))] if pm["web_paragraph_midverse"] and isinstance(pm["web_paragraph_midverse"][0], str) else pm["web_paragraph_midverse"])
print("WEB fn verses in range:", [r for r in pm["web_footnote_verses"] if rng(k(r if isinstance(r,str) else r["ref"]))] if isinstance(pm["web_footnote_verses"], list) else type(pm["web_footnote_verses"]))
print("rp_paragraph_note:", pm["rp_paragraph_note"][:400])
print("midverse offsets sample:", list(pm["rp_paragraph_midverse_offsets"].items())[:2] if isinstance(pm["rp_paragraph_midverse_offsets"], dict) else pm["rp_paragraph_midverse_offsets"][:2])
