import sys, json
sys.dont_write_bytecode = True
SPR = r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom"
sys.path.insert(0, SPR + "/tools")
import rom_lib as R
rp = open(SPR + "/Rom_rp.txt", encoding="utf-8").read(); sbl = open(SPR + "/Rom_sbl.txt", encoding="utf-8").read()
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
        for run in R.GREEK_RUN.findall(s):
            run = run.strip(" ,.·;·’ʼ;")
            if sum(1 for ch in run if "\u0370" <= ch <= "\u03ff" or "\u1f00" <= ch <= "\u1fff") < 2: continue
            n += 1
            if run not in rp and run not in sbl:
                bad += 1; print("NOT BYTE-EXACT", r["decision_id"], repr(run))
print(json.dumps({"greek_runs_checked": n, "not_byte_exact": bad, "crlf_in_file": b"\r" in open(sys.argv[1], "rb").read()}))
