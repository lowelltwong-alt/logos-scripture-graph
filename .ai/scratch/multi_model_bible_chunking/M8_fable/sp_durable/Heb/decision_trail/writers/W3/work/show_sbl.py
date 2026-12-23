import sys,difflib
B=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
sys.path.insert(0,B+r'\tools')
import heb_lib as h
from importlib import util
def load(f):
    return dict(l.rstrip('\n').split('\t',1) for l in open(B+'\\'+f,encoding='utf-8') if '\t' in l)
rp=load('Heb_rp.txt'); sb=load('Heb_sbl.txt')
L=[(4,v) for v in range(12,17)]+[(5,v) for v in range(1,15)]+[(6,v) for v in range(1,21)]+[(7,v) for v in range(1,12)]
import re
for c,v in L:
    k=f'Heb.{c}.{v}'
    a=rp[k].split(); b=sb[k].split()
    sa=[h.skeleton(x) for x in a]; sbk=[h.skeleton(x).strip() for x in b]; sa=[x.strip() for x in sa]
    o=[]
    for t,i,j,m,n in difflib.SequenceMatcher(None,sa,sbk,autojunk=False).get_opcodes():
        if t!='equal': o.append(f"RP[{' '.join(a[i:j])}] SBL[{' '.join(b[m:n])}]")
    sg=[x for x in b if re.search('[\u2e00-\u2e0f]',x)]
    if o or sg: print(c,v,' | '.join(o),'  signs:',' '.join(sg))
