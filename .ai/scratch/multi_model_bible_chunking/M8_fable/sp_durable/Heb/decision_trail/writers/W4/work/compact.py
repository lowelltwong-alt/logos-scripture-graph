import re,sys
def parse(v):
    t=open(f"v_{v}.txt",encoding="utf-8").read().split("\n"); side=None; o={"rp":[],"sbl":[]}
    for l in t:
        m=re.match(r"== (rp|sbl):",l)
        if m: side=m[1]; continue
        m=re.match(r"\[(\d+)\] (\S+) \| lemma (.*?) \[.*?\| strongs (\S+) \[(\w+).*?\| (.+?) = (.*?) \[",l)
        if m and side: o[side].append([m[2],m[4],m[5],m[6],m[7],None]); continue
        m=re.match(r"\s+gloss: (.*)",l)
        if m and o.get(side): o[side][-1][5]=m[1].split(" [link")[0][:45]
    return o
if __name__=="__main__":
    for v in sys.argv[1:]:
        o=parse(v); print("##",v,len(o["rp"]),len(o["sbl"]))
        print(" ; ".join(f"{w} {s} {c} '{g}'" for w,s,_,c,_,g in o["rp"]))
