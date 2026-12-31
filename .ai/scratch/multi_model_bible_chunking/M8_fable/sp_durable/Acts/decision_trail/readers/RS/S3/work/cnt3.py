import re
b="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/"
def load(f):
    d={}
    for ln in open(f,encoding="utf-8"):
        a=ln.rstrip("\n").split("\t")
        if len(a)>=2: d[a[0]]=a[1]
    return d
rp=load(b+"Acts_rp.txt"); sb=load(b+"Acts_sbl.txt")
def find(d,pat):
    r=re.compile(pat,re.I); return [k[5:] for k,v in d.items() if r.search(v)]
for pat in [r"εἰς ῥώμην", r"ἡ βασιλεία τοῦ θεοῦ|τὴν βασιλείαν τοῦ θεοῦ|βασιλείας τοῦ θεοῦ|τῇ βασιλείᾳ τοῦ θεοῦ", r"ὅτε δὲ ἤλθομεν|ὅτε δὲ ἡμέρα", r"μετὰ δὲ τρεῖς|μετὰ ἡμέρας τρεῖς", r"τοῦ θεοῦ ηὔξανεν|ηὔξανεν", r"ἀκωλύτως"]:
    print(pat,"RP",find(rp,pat),"SBL",find(sb,pat))
for v in ["Acts.28.16"]:
    print(v,len(rp[v].split()),len(sb[v].split()))
