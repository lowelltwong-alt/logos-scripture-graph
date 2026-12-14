import re,hashlib,sys
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
b=open(SP+r"\Heb\writer_lanes\BRIEF_W1_e2.md",encoding="utf-8").read()
n=bad=0
for m in re.finditer(r"^\| `SP\\([^`]+)` \| `([0-9a-f]{64})` \|",b,re.M):
    p=SP+"\\"+m.group(1)
    h=hashlib.sha256(open(p,"rb").read()).hexdigest()
    n+=1
    if h!=m.group(2): bad+=1; print("MISMATCH",m.group(1),h)
print("pins",n,"bad",bad)
