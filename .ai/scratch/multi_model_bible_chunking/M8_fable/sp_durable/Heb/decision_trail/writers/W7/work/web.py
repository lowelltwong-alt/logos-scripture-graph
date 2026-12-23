import re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
c=0;on=False
for l in open(SP+r"\Heb_web_clean.txt",encoding="utf-8"):
    l=l.rstrip("\n")
    m=re.match(r"===== HEBREWS (\d+)",l)
    if m: c=int(m.group(1))
    m=re.match(r"\[v\] (\d+)",l)
    if m: on=(10,36)<=(c,int(m.group(1)))<=(12,17)
    if on or (l.startswith("=") and c in(11,12)): print(c,l)
