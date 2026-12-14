import sys,re
W=sys.argv[1]; n=int(sys.argv[2])
for g in sys.argv[3:]:
    L=open(f"{W}/lex_l_{g}.txt",encoding="utf-8").read().splitlines()
    print("##",L[0][:90])
    for l in L:
        if l.startswith("rp occ"): print("  RP",re.sub(r"rp occurrences.*?\]: ","",l).replace("Heb.","")[:700])
        if l.startswith("sbl contested"): print("  cont",l.split("]: ")[1][:80])
        if l.startswith("NT set A"): print("  A",re.search(r"total (\d+)",l).group(1), l.split("): ")[-1][:230])
    i=[k for k,l in enumerate(L) if l.startswith("---- abbott")]
    if i and n: print("  AS",L[i[0]][:0]," ".join(L[i[0]+1:i[0]+12]).split("----")[0][:n])
