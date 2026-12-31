import sys, json, re, importlib.util
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
T = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools")
spec = importlib.util.spec_from_file_location("rom_lib", T/"rom_lib.py"); R = importlib.util.module_from_spec(spec); sys.modules["rom_lib"]=R; spec.loader.exec_module(R)
rp = (T.parent/"Rom_rp.txt").read_bytes().decode("utf-8"); sb = (T.parent/"Rom_sbl.txt").read_bytes().decode("utf-8")
GL = re.compile("[\u0370-\u03ff\u1f00-\u1fff]")
def strings(x):
    if isinstance(x,str): yield x
    elif isinstance(x,list):
        for y in x: yield from strings(y)
    elif isinstance(x,dict):
        for y in x.values(): yield from strings(y)
n=bad=0
for line in open(sys.argv[1],encoding="utf-8"):
    r=json.loads(line)
    for s in strings(r):
        for q in re.findall(r'"([^"]*)"', s):          # every double-quoted segment holding Greek
            if len(GL.findall(q)) >= 2:
                n+=1
                if q not in rp and q not in sb: bad+=1; print("NOT BYTE-EXACT", r["decision_id"], q)
        for run in R.GREEK_RUN.findall(s):             # and every bare Greek run, quoted or not
            run=run.strip(" ,.·;·’ʼ;")
            if len(GL.findall(run))>=2:
                n+=1
                if run not in rp and run not in sb: bad+=1; print("RUN NOT BYTE-EXACT", r["decision_id"], run)
print("greek strings checked", n, "not byte-exact", bad)
