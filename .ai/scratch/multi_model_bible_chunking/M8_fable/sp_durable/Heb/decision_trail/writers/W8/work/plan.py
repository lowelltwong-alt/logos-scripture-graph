import json,re
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
p=json.load(open(H+r"\strategy_plan_Heb.json",encoding="utf-8"))
for i,x in enumerate(p["for_fable_end_review"],1):
    print(i,json.dumps(x,ensure_ascii=False)[:420])
print(json.dumps(p["parents"][17],ensure_ascii=False)[:900])
print(p["cal_no_onset"].keys() if isinstance(p["cal_no_onset"],dict) else "")
