import re,sys
W=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W1_e2\work"
for v in sys.argv[2:]:
    t=open(W+"\\lex_verse_%s.txt"%v.replace(".","_"),encoding="utf-8").read()
    secs=re.split(r"^== ",t,flags=re.M)
    for sec in secs[1:]:
        w=sec.split(":")[0]
        if w!=sys.argv[1] and sys.argv[1]!="all": continue
        out=[]
        for m in re.finditer(r"^\[(\d+)\] (\S+) \|.*?strongs (\S+) \[(\w+).*?\| (\S+) = .*?\n\s+gloss: (.*?)\(",sec,re.M):
            out.append("%s{%s%s %s '%s'}"%(m[2],m[3],"" if m[4]=="REPORTED" else "/"+m[4],m[5],m[6].strip()))
        print(v,w," ".join(out))
