import json,sys,importlib.util,unicodedata
SP=r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
spec=importlib.util.spec_from_file_location("rom_lib",SP+"tools/rom_lib.py"); R=importlib.util.module_from_spec(spec); sys.modules["rom_lib"]=R; spec.loader.exec_module(R)
rp_all=open(SP+"Rom_rp.txt",encoding="utf-8",newline="").read(); sbl_all=open(SP+"Rom_sbl.txt",encoding="utf-8",newline="").read()
raw=open(sys.argv[1],"rb").read()
assert b"\r" not in raw, "CR byte present"
STRIP=" ,.·;·’ʼ;"
def strs(x):
    if isinstance(x,str): yield x
    elif isinstance(x,list):
        for y in x: yield from strs(y)
    elif isinstance(x,dict):
        for y in x.values(): yield from strs(y)
n=bad=0; hebrew=0
for line in raw.decode("utf-8").splitlines():
    r=json.loads(line)
    for s in strs(r):
        hebrew+=sum(1 for ch in s if "\u0590"<=ch<="\u05ff")
        for run in R.GREEK_RUN.findall(s):
            q=run.strip(STRIP)
            if sum(1 for ch in q if unicodedata.category(ch).startswith("L") and ("\u0370"<=ch<="\u03ff" or "\u1f00"<=ch<="\u1fff"))<2: continue
            n+=1
            if q not in rp_all and q not in sbl_all:
                bad+=1; print("NOT BYTE:",r["decision_id"],q)
print(json.dumps({"greek_runs_checked":n,"not_byte_substring":bad,"hebrew_chars":hebrew,"cr_bytes":0}))
