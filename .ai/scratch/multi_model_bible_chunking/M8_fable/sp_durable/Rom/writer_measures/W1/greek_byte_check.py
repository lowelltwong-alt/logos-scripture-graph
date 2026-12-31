import sys, json, re
from pathlib import Path
sys.dont_write_bytecode = True
BK = Path(r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom")
rp = (BK/"Rom_rp.txt").read_bytes().decode("utf-8"); sb = (BK/"Rom_sbl.txt").read_bytes().decode("utf-8")
# Greek letters, combining marks, elision marks, SBLGNT signs; inner separators space , . · ;
RUN = re.compile("[\u2e00-\u2e05]*[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u02bc\u2019\u2e00-\u2e05]*"
                 "(?:[ ,.\u00b7\u0387;]+[\u2e00-\u2e05]*[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u02bc\u2019\u2e00-\u2e05]*)*")
def strings(x):
    if isinstance(x,str): yield x
    elif isinstance(x,list):
        for y in x: yield from strings(y)
    elif isinstance(x,dict):
        for y in x.values(): yield from strings(y)
n=bad=0
for line in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    r=json.loads(line)
    for s in strings(r):
        for m in RUN.finditer(s):
            q=m.group(0).rstrip(" ,.\u00b7\u0387;")
            if sum(ch.isalpha() for ch in q) < 2: continue
            n+=1
            if q not in rp and q not in sb:
                bad+=1; print("NOT BYTE-EXACT", r["decision_id"], repr(q))
print(json.dumps({"greek_runs_checked": n, "not_byte_exact": bad, "verdict": "PASS" if bad==0 else "FAIL"}))
