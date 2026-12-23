import re,sys
W=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W1_e2\work"
for g in sys.argv[1:]:
    t=open(W+"\\lex_lemma_%s.txt"%g,encoding="utf-8").read()
    h=re.search(r"headwords (\[.*?\])",t)
    r=re.search(r"^rp occurrences[^\n]*?: (\d+)  ([^\n]*)",t,re.M)
    s=re.search(r"^sbl occurrences[^\n]*?: (\d+)  ([^\n]*)",t,re.M)
    n=re.search(r"^NT set A.*?total (\d+)",t,re.M)
    c=re.search(r"^sbl contested[^\n]*?: (\d+)  ?([^\n]*)",t,re.M)
    rr=r[2].replace("Heb.","") if r else "?"; ss=s[2].replace("Heb.","") if s else "?"
    print(g,h and h[1],"RP",r and r[1],rr[:260],"| SBL",s and s[1],("same" if ss==rr else ss[:260]),"| NT-A",n and n[1],"| cont",c and c[1])
