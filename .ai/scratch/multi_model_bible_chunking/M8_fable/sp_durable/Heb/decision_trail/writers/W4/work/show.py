import sys,json,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0,SP+r"\Heb\tools")
import heb_lib as H
def load(p):
    d={}
    for l in open(p,encoding="utf-8",newline="\n"):
        l=l.rstrip("\n")
        if l: k,t=l.split("\t",1); d[k]=t
    return d
RP=load(SP+r"\Heb\Heb_rp.txt"); SB=load(SP+r"\Heb\Heb_sbl.txt")
web=open(SP+r"\Heb\Heb_web_clean.txt",encoding="utf-8").read().split("\n")
pm=json.load(open(SP+r"\Heb\pmarks_Heb.json",encoding="utf-8"))
print({k:(type(v).__name__,len(v) if hasattr(v,'__len__') else v) for k,v in pm.items()})
rng=[(7,v) for v in range(8,29)]+[(8,v) for v in range(1,14)]+[(9,v) for v in range(1,4)]
for c,v in rng:
    print(f"RP  {c}:{v} {RP[f'Heb.{c}.{v}']}")
    if H.skeleton(RP[f'Heb.{c}.{v}'])!=H.skeleton(SB[f'Heb.{c}.{v}']) or any(0x2e00<=ord(x)<=0x2e0f for x in SB[f'Heb.{c}.{v}']):
        print(f"SBL {c}:{v} {SB[f'Heb.{c}.{v}']}")
