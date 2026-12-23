import re,sys
W=sys.argv[1]
for g in sys.argv[2:]:
    t=open(W+"/lex_l_%s.txt"%g,encoding="utf-8").read()
    k=re.search(r"^KEY (\S+).*?headwords (\[.*?\])",t,re.M)
    rp=re.search(r"^rp occurrences in Heb.*?: (.*)$",t,re.M); con=re.search(r"^sbl contested.*?: (.*)$",t,re.M)
    sb=re.search(r"^sbl occurrences in Heb.*?: (.*)$",t,re.M)
    n=re.search(r"^NT set A.*?total (\d+)",t,re.M)
    print(g,k.group(2) if k else t[:80],"| RP",rp.group(1) if rp else None,"| SBL",(sb.group(1).split()[0] if sb else None),"| cont",con.group(1).strip() if con else None,"| NT-A",n.group(1) if n else None)
