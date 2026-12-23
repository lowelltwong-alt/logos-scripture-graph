import re,sys,os
W=os.path.dirname(os.path.abspath(__file__))
n=int(sys.argv[1])
for g in sys.argv[2:]:
    t=open(os.path.join(W,f"lex_lemma_{g}.txt"),encoding="utf-8").read()
    m=re.search(r"^---- abbott_smith \[(.*?)\](.*?)^---- ",t,re.M|re.S)
    print("###",g,(m.group(1)[:70] if m else "no AS"));print(m.group(2).strip()[:n] if m else "")
