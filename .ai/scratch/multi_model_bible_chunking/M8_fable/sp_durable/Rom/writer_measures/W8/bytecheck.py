import sys,json,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
rp=open(SP+r"\Rom_rp.txt",encoding="utf-8").read(); sb=open(SP+r"\Rom_sbl.txt",encoding="utf-8").read()
G="\u0370-\u03ff\u1f00-\u1fff"; SG="\u2e00-\u2e05"
run=re.compile("[%s]*[%s][%s\u0300-\u036f\u02bc\u2019]*(?:[ ,.\u00b7;%s]+[%s][%s\u0300-\u036f\u02bc\u2019]*)*"%(SG,G,G,SG,G,G))
bad=n=0
def walk(o):
    global bad,n
    if isinstance(o,str):
        for m in run.finditer(o):
            q=m.group(0).strip(" ,.;\u00b7")
            if sum(1 for c in q if re.match("[%s]"%G,c))<2: continue
            n+=1
            if q not in rp and q not in sb: bad+=1; print("NOT BYTE:",q)
    elif isinstance(o,list): [walk(x) for x in o]
    elif isinstance(o,dict): [walk(x) for x in o.values()]
for l in open(sys.argv[1],encoding="utf-8"):
    if l.strip(): walk(json.loads(l))
print("greek_runs",n,"not_byte",bad)
