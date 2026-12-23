import sys,re
for g in sys.argv[1:]:
    t=open(f"l_{g}.txt",encoding="utf-8").read()
    for sec in ("abbott_smith",):
        m=re.search(r"---- "+sec+r" \[(.*?)\]\n(.*?)(?=\n---- )",t,re.S)
        print("##",g,("link:"+re.search(r"link (\w+)",m[1]).group(1)) if m else "none"); 
        if m: print("  ",m[2][:520].replace("\n"," / "))
