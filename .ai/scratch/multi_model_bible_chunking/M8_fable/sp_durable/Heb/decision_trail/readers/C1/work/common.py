import json,re,sys
SP=r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable'
def rows(v=2):
    return [json.loads(l) for l in open(SP+r'\Heb\review\Heb_rows.v%d.jsonl'%v,encoding='utf-8') if l.strip()]
def ch():
    return json.load(open(SP+r'\Heb\review\changes_for_confirm.v1.json',encoding='utf-8'))
def verses(fn):
    d={}
    for l in open(SP+r'\Heb\%s'%fn,encoding='utf-8'):
        l=l.rstrip('\n')
        if '\t' in l:
            k,t=l.split('\t',1); d[k]=t
    return d
