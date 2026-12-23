import re,hashlib,sys
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
b=open(SP+r"\Heb\writer_lanes\BRIEF_W3_e2.md",encoding='utf-8').read()
n=bad=0
for m in re.finditer(r"^\| `SP\\(.+?)` \| `([0-9a-f]{64})` \|",b,re.M):
    rel,h=m.groups()
    if rel.startswith("..\\greek_substrate"): p=SP+"\\"+rel
    else: p=SP+"\\"+rel
    try: d=hashlib.sha256(open(p,'rb').read()).hexdigest()
    except FileNotFoundError: d='MISSING '+p
    n+=1
    if d!=h: bad+=1; print('MISMATCH',rel,d)
print(n,'pins checked;',bad,'bad')
