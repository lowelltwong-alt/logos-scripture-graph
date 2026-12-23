import sys,re
for g in sys.argv[1:]:
    t=open(f"l_{g}.txt",encoding="utf-8").read().split("\n")
    hd=t[0][:70]
    rp=next((l for l in t if l.startswith("rp occ")),"")
    sc=next((l for l in t if l.startswith("sbl contested")),"")
    nt=next((l for l in t if l.startswith("NT set A")),"")
    print(hd); print("  RP",rp.split("]:",1)[-1].strip()[:260]," | contested",sc.split("]:",1)[-1].strip()[:60]," | NTA",re.search(r"total (\d+)",nt).group(1) if nt else "?")
