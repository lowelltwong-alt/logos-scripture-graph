import json, re, sys
B = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
rp = open(B + "Rom_rp.txt", encoding="utf-8").read(); sbl = open(B + "Rom_sbl.txt", encoding="utf-8").read()
G = "\u0370-\u03ff\u1f00-\u1fff"
RUN = re.compile("[" + G + "\u2e00-\u2e05][" + G + "\u2e00-\u2e05\u0300-\u036f\u2019 ,·;]*[" + G + "\u2e00-\u2e05]")
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, list):
        for y in x: yield from strings(y)
    elif isinstance(x, dict):
        for y in x.values(): yield from strings(y)
n = bad = 0
for line in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(line)
    for s in strings(r):
        for m in RUN.finditer(s):
            q = m.group(0); n += 1
            if q not in rp and q not in sbl:
                bad += 1; print("NOT BYTE-EXACT", r["decision_id"], repr(q))
print("greek runs checked:", n, "not byte-exact:", bad)
