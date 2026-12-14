import json
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
d=json.load(open(SP+r"\strategy_plan_Heb.json",encoding="utf-8"))
print(list(d.keys()))
for k,v in d.items():
    if k in("parents","writer_parts","parts"):
        for p in v:
            if any(x in json.dumps(p) for x in ("P16","P17","W7")): print(k,json.dumps(p,ensure_ascii=False))
    elif k in ("for_fable_end_review",): 
        for i,x in enumerate(v,1):
            s=json.dumps(x,ensure_ascii=False); print("F",i,s[:500])
    elif "cal" in k: print(k,json.dumps(v,ensure_ascii=False)[:2500])
for f in ("verse_inventory.json","web_greek_verse_check.json","web_greek_offset_map.json"):
    print(f,open(SP+"\\"+f,encoding="utf-8").read()[:1500])
