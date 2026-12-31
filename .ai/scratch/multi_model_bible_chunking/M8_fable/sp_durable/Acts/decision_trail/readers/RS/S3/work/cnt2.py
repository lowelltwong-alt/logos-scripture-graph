import re
p="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/Acts_rp.txt"
s="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/Acts_sbl.txt"
def load(f):
    d={}
    for ln in open(f,encoding="utf-8"):
        a=ln.rstrip("\n").split("\t")
        if len(a)>=2: d[a[0]]=a[1]
    return d
rp=load(p); sb=load(s)
def find(d,pat):
    r=re.compile(pat,re.I); return [k[5:] for k,v in d.items() if r.search(v)]
for pat in [r"εὗρόν με", r"Ἡμερῶν δὲ διαγενομένων", r"τῇ οὖν ἐπαύριον", r"τῇ δὲ ἐπαύριον", r"Ἀκούσας δὲ ταῦτα", r"Ἐγὼ μὲν οὖν", r"μὲν οὖν ἔδοξα", r"Μετὰ δὲ"]:
    print(pat,"RP",find(rp,pat),"SBL",find(sb,pat))
