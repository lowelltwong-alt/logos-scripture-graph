import re
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
W=dict(l.rstrip("\n").split("\t",1) for l in open(H+r"\Heb_web_clean.txt",encoding="utf-8") if "\t" in l)
for v in("12.17","12.24","12.29","13.6","13.9","13.17","13.19","13.21","13.25"): print(v,ascii(W["Heb."+v][-25:]))
for g,keys in(("G2675",("Heb","prepar")),("G3868",("12:19","12:25","beg","Heb")),("G3874",("13:22","13:15","Heb")),("G2379",("13:10","7:13")),("G1377",("12:14","3:11")),("G3341",("12:17",)),("G5360",("13:1","brethren"))):
    t=open("lex_lemma_%s.txt"%g,encoding="utf-8").read()
    ls=[(k,l) for k,l in enumerate(t.splitlines()) if re.search(r"abbott|A-S|\bAS\b",l,re.I)]
    print("==",g,[(k,re.sub(r"\s+"," ",l)[:700]) for k,l in ls][:2])
