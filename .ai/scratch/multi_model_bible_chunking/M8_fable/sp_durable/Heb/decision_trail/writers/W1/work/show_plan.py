import json
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
p=json.load(open(SP+r"\strategy_plan_Heb.json",encoding="utf-8"))
for k,v in p.items():
    s=json.dumps(v,ensure_ascii=False)
    print(k,type(v).__name__,len(s))
for x in p["parents"][:5]: print(json.dumps(x,ensure_ascii=False))
for x in p["for_fable_end_review"] if "for_fable_end_review" in p else []:
    s=json.dumps(x,ensure_ascii=False)
    if any(t in s for t in ("1:5","1:13","1:14","2:9","2:5","2:1","catena","C1","exord")): print("F",s[:700])
