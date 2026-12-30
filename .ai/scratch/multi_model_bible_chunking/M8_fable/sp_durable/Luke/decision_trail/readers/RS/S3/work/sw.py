import re,unicodedata
P=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\Luke_rp.txt"
L=open(P,encoding="utf-8").read().splitlines()
print(len(L), L[0][:100])
def strip(s):
    s=unicodedata.normalize("NFD",s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))
def find(pat):
    r=re.compile(strip(pat))
    out=[]
    for ln in L:
        m=re.match(r"(\S+)\s+(.*)",ln)
        if not m: continue
        if r.search(strip(m.group(2))): out.append(m.group(1))
    return out
for pat in [r"το πως", r"εις πειρασμον", r"σιμων,? σιμων", r"προσεχετε", r"προσεχετε εαυτοις", r"ετι αυτου λαλουντος", r"το τις", r"το τι\b"]:
    print(pat, find(pat))
