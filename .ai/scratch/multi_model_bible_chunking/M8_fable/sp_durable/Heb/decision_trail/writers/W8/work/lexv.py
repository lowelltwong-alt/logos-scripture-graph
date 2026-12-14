import re,sys
for k in sys.argv[1:]:
    t=open(f"lex_verse_{k.replace('.','_')}.txt",encoding="utf-8").read()
    print("##",k)
    for L in t.splitlines():
        if L.startswith("=="): print(L); continue
        m=re.match(r"\[(\d+)\] (\S+) \|",L)
        if m:
            s=re.search(r"strongs? (G\d+)",L); p=re.search(r"\| ([A-Z0-9][^=|]{1,14}) = ",L)
            print(m.group(1)+":"+m.group(2),s.group(1) if s else "??",p.group(1).strip() if p else "??"+L[-60:],end=" ; ")
        elif not L.startswith("     gloss"): print("\n   >",L[:150])
    print()
