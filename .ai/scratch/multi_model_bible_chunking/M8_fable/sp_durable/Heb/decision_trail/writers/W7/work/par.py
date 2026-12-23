import re,sys,os,json
W=os.path.dirname(os.path.abspath(__file__))
def parse(cv):
    out={"rp":[],"sbl":[]};cur=None
    for l in open(os.path.join(W,f"lex_verse_{cv}.txt"),encoding="utf-8"):
        m=re.match(r"== (rp|sbl):",l)
        if m: cur=m.group(1); continue
        m=re.match(r"\[(\d+)\] (.+?) \| lemma (.+?) \[(.+?)\] \| strongs (.+?) \[(.+?)\] \| (.+?) = ",l)
        if m: out[cur].append([m.group(2),m.group(5),m.group(7),""]); continue
        if re.match(r"\[\d+\]",l): out[cur].append([l.strip()[:150],"?","?",""]); continue
        m=re.match(r"\s+gloss: (.+?) \[",l)
        if m and out[cur]: out[cur][-1][3]=m.group(1)
    return out
if __name__=="__main__":
    for cv in sys.argv[1:]:
        p=parse(cv)
        print(cv,"RP",len(p["rp"]))
        print("  "+" | ".join(f"{w} {s} {c}" for w,s,c,g in p["rp"]))
