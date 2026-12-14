import re,hashlib,os
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
t=open(SP+r"\Heb\writer_lanes\BRIEF_W7.md",encoding="utf-8").read()
n=b=0
for p,d in re.findall(r"^\| `SP(\\[^`]+)` \| `([0-9a-f]{64})` \|",t,re.M):
    h=hashlib.sha256(open(os.path.normpath(SP+p),"rb").read()).hexdigest(); n+=1
    sz=os.path.getsize(os.path.normpath(SP+p))
    print("OK " if h==d else "BAD",sz,p)
    b+=h!=d
print(n,"pins",b,"bad")
