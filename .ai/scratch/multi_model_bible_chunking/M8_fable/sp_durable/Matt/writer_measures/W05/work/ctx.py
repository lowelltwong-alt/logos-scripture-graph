import sys,json,re
SP='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Matt/'
sys.path.insert(0,SP+'tools')
def load(fn):
    d={}
    for l in open(SP+fn,encoding='utf-8',newline=''):
        l=l.rstrip('\n')
        if '\t' in l:
            k,t=l.split('\t',1); d[k]=t
    return d
RP=load('Matt_rp.txt'); SB=load('Matt_sbl.txt')
PM=json.load(open(SP+'pmarks_Matt.json',encoding='utf-8'))
DI=json.load(open(SP+'matt_device_inventory.json',encoding='utf-8'))
PL=json.load(open(SP+'strategy_plan_Matt.json',encoding='utf-8'))
ORD=[k for k in RP]
def rng(a,b):
    i=ORD.index('Matt.'+a); j=ORD.index('Matt.'+b); return ORD[i:j+1]
