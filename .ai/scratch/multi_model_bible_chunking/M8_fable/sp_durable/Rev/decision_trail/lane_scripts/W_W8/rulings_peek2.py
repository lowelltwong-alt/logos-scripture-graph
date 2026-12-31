import json,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
files=[r"\Rev\phase0_landed\SB\strategy_ruling_sb.json",r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json",r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json",r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json"]
pat=re.compile(r"(?<![\d.:])(17:\d+|18:\d+|19:(?:[1-9]|10)(?!\d))|Rev\.(?:17|18)\.\d|Rev\.19\.(?:[1-9]|10)(?!\d)|P29|P30|P31|\bW8\b")
def walk(x,path=""):
    if isinstance(x,dict):
        for k,v in x.items(): yield from walk(v,path+"."+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from walk(v,path+"[%d]"%i)
    else: yield path,x
out=[]
for f in files:
    d=json.load(open(SP+f,encoding="utf-8"))
    for path,v in walk(d):
        if isinstance(v,str):
            for m in pat.finditer(v):
                s=max(0,m.start()-150); out.append("%s %s :: ...%s..."%(f.split("\\")[-1][:12],path,v[s:m.end()+150].replace("\n"," ")))
                break
open("rulings_hits.txt","w",encoding="utf-8").write("\n".join(out))
print(len(out))
