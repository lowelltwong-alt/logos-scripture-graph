import json
p=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\pmarks_Matt.json"
d=json.load(open(p,encoding='utf-8'))
def f(l):
    out=[]
    for x in l:
        c,v=x.split('.')[1:]
        if int(c)<=12: out.append(f"{c}:{v}")
    return ' '.join(out)
print("RP",f(d['rp_paragraph_starts']))
print("WEB",f(d['web_paragraph_starts']))
print("WEBmid",f(d['web_paragraph_midverse']))
