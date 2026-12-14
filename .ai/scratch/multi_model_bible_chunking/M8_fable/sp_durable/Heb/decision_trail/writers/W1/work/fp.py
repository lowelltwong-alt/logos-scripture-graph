import re
W=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W1_e2\work"
for c,n in ((1,14),(2,18)):
    for v in range(1,n+1):
        t=open(W+"\\lex_verse_%d_%d.txt"%(c,v),encoding="utf-8").read().split("== sbl")[0]
        vb=re.findall(r"^\[\d+\] (\S+) \|.*?\| (V-\S+-1P|V-\S+-3S|V-\S+-2S|V-\S+-1S) =",t,re.M)
        pr=re.findall(r"^\[\d+\] (\S+) \|.*?\| (P-1\S*P) =",t,re.M)
        print("%d:%d"%(c,v),"1pl:",[x for x in vb if x[1].endswith("1P")],pr,"| 3sg:",[x[0] for x in vb if x[1].endswith("3S")])
