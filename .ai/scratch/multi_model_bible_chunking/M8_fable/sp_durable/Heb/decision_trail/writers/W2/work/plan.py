import json
H='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/'
p=json.load(open(H+'strategy_plan_Heb.json',encoding='utf-8'))
print(list(p.keys()))
for k,v in p.items():
    s=json.dumps(v,ensure_ascii=False)
    if k in('parents','cal_no_onset','calendar_mentions','parts'): print(k,s[:900])
    if 'fable' in k.lower():
        for x in v:
            t=json.dumps(x,ensure_ascii=False)
            if any(w in t for w in('3:','4:1','Ps','95','warning','cal_no')): print('-',t[:700])
