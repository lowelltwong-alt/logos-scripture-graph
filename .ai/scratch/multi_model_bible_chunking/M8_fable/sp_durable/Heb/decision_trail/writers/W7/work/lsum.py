import re,sys,os
W=os.path.dirname(os.path.abspath(__file__))
for g in sys.argv[1:]:
    t=open(os.path.join(W,f"lex_lemma_{g}.txt"),encoding="utf-8").read()
    hw=re.search(r"headwords (\[.*?\])",t).group(1)
    rp=re.search(r"^rp occurrences in Heb .*?\]: (.*)$",t,re.M).group(1)
    ct=re.search(r"^sbl contested.*?\]: (.*)$",t,re.M); sb=re.search(r"^sbl occurrences in Heb .*?\]: (\d+)",t,re.M).group(1)
    nt=re.search(r"^NT set A .*?total (\d+)",t,re.M); gl=re.search(r"gloss=(.*)$",t,re.M)
    print(g,hw,"| RP",rp.replace("Heb.",""),"| SBL",sb,"contested",ct.group(1).strip() if ct else "","| NT-A",nt.group(1) if nt else "","|",gl.group(1) if gl else "")
