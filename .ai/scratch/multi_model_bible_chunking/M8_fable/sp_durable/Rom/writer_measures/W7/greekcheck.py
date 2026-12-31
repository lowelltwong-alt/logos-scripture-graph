import sys, json, re
sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding="utf-8")
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP+r"\Rom\tools"); import rom_lib as R
rp=open(SP+r"\Rom\Rom_rp.txt",encoding="utf-8").read(); sb=open(SP+r"\Rom\Rom_sbl.txt",encoding="utf-8").read()
STRIP=" ,.·;·’ʼ;"
n=bad=0
def strs(x):
    if isinstance(x,str): yield x
    elif isinstance(x,list):
        for y in x: yield from strs(y)
    elif isinstance(x,dict):
        for y in x.values(): yield from strs(y)
for line in open(sys.argv[1],encoding="utf-8"):
    r=json.loads(line)
    for s in strs(r):
        for run in R.GREEK_RUN.findall(s):
            run=run.strip(STRIP)
            if sum(1 for c in run if c.isalpha())<2: continue
            n+=1
            if run not in rp and run not in sb: bad+=1; print("NOT BYTE-EXACT",r["decision_id"],run)
print(json.dumps({"greek_runs":n,"not_byte_exact":bad}))
raw=open(sys.argv[1],"rb").read(); print("CR bytes:",raw.count(b"\r"))
