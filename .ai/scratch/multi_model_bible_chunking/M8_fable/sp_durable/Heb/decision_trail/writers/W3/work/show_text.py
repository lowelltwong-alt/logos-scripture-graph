import re
B=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
def load(f):
    d={}
    for l in open(B+'\\'+f,encoding='utf-8'):
        l=l.rstrip('\n')
        if '\t' in l:
            k,t=l.split('\t',1); d[k]=t
    return d
rp=load('Heb_rp.txt'); sb=load('Heb_sbl.txt')
L=[(4,v) for v in range(11,17)]+[(5,v) for v in range(1,15)]+[(6,v) for v in range(1,21)]+[(7,v) for v in range(1,14)]
for c,v in L:
    k=f'Heb.{c}.{v}'
    print(k); print(' RP ',rp[k]); print(' SB ',sb[k])
