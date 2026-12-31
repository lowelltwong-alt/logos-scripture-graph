import json
p=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\pmarks_Luke.json"
d=json.load(open(p,encoding='utf-8'))
m=d['rp_paragraph_midverse']
print(str(m)[:900])
