import re
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
t=open(H+r"\Heb_web_clean.txt",encoding="utf-8").read()
ch={int(a):b for a,b in re.findall(r"===== HEBREWS (\d+) =====\n(.*?)(?=\n===== HEBREWS|\Z)",t,re.S)}
print(ascii(ch[13][:160]))
def verse(c,v):
    m=re.search(r"(?:^|\s|\[|\()%d[\])\s.:]+(.*?)(?=(?:\s|\[|\()%d[\])\s.:]|\Z)"%(v,v+1),ch[c],re.S); return re.sub(r"\s+"," ",m.group(1)).strip() if m else "MISSING"
for c,v in((12,17),(12,24),(12,29),(13,6),(13,9),(13,17),(13,19),(13,21),(13,25)): print(c,v,ascii(verse(c,v)[-35:]))
for g,n in(("G2675",26),("G3868",26),("G3874",22),("G2379",20),("G1377",24),("G3341",20),("G5360",16)):
    L=open("lex_lemma_%s.txt"%g,encoding="utf-8").read().splitlines()
    i=[k for k,l in enumerate(L) if "abbott_smith [" in l][0]
    print("==",g); print("\n".join(l[:260] for l in L[i+1:i+14]))
