import re,hashlib
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
b=open(SP+r"\Heb\writer_lanes\BRIEF_W6.md",encoding="utf-8").read()
ok=bad=0
for p,h in re.findall(r"^\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|$",b,re.M):
    path=SP+p[2:]
    d=hashlib.sha256(open(path,'rb').read()).hexdigest()
    if d==h: ok+=1
    else: bad+=1; print("MISMATCH",p,d)
print("ok",ok,"bad",bad)
