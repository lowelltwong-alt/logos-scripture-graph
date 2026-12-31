import json,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
files=[r"\Rev\phase0_landed\SB\strategy_ruling_sb.json",r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json",r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json",r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json",r"\Rev\rev_web_departures.v1.json"]
def walk(x,path=""):
    if isinstance(x,dict):
        for k,v in x.items(): yield from walk(v,path+"."+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from walk(v,path+"[%d]"%i)
    else: yield path,x
for f in files:
    d=json.load(open(SP+f,encoding="utf-8"))
    print("#####",f.split("\\")[-1], list(d.keys())[:20])
    for path,v in walk(d):
        if isinstance(v,str) and re.search(r"(?<![\d.])(17|18|19):\d|Rev\.(17|18|19)\.|P29|P30|P31|\bW8\b|writer",v):
            print(path,"::",v[:400])
