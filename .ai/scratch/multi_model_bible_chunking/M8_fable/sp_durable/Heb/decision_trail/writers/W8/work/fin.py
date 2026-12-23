import re
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
CON={"G1063":"gar","G1161":"de","G3767":"oun","G1352":"dio","G5106":"toinyn","G5620":"hoste","G0235":"alla","G2532":"kai"}
for c,v in [(12,v) for v in range(11,30)]+[(13,v) for v in range(1,26)]:
    t=open(f"lex_verse_{c}_{v}.txt",encoding="utf-8").read()
    rp=t.split("== rp")[1].split("== sbl")[0]
    out=[];con=[];first=""
    for m in re.finditer(r"^\[(\d+)\] (\S+) \|(.*)$",rp,re.M):
        s=re.search(r"strongs? (G\d+)",m.group(3)); s=s.group(1) if s else "?"
        p=re.search(r"\| ([A-Z0-9][^=|]{1,14}) = ",m.group(3)); p=p.group(1).strip() if p else ""
        if int(m.group(1))<3 and s in CON: con.append(CON[s]+"@"+m.group(1))
        if p.startswith("V-") and re.search(r"-[123][SP]",p): out.append(m.group(2)+"="+p[2:])
    print(f"{c}:{v}",con," ".join(out))
