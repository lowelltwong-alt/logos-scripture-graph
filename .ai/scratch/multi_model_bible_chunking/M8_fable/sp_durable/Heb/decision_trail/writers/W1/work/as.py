import re,sys
W=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W1_e2\work"
for g in sys.argv[2:]:
    t=open(W+"\\lex_lemma_%s.txt"%g,encoding="utf-8").read()
    m=re.search(r"^---- abbott_smith \[(.*?),.*?link (\w+).*?\n(.*?)(?=^---- )",t,re.M|re.S)
    print(g,(m[2]+": "+re.sub(r"\s+"," ",m[3]))[:int(sys.argv[1])] if m else "no AS")
