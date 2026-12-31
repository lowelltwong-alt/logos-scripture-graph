"""Tally of finite indicatives by tense from saved lex/verse_*.txt (tags as lexical_layer.py prints them). Output: tense.json"""
import re,json
from collections import Counter
rpT={"P":"present","I":"imperfect","F":"future","A":"aorist","2A":"aorist","R":"perfect","L":"pluperfect","2L":"pluperfect","2R":"perfect","2F":"future"}
sbT={"P":"present","I":"imperfect","F":"future","A":"aorist","X":"perfect","Y":"pluperfect"}
def verse(k):
    w=None; d={"rp":[],"sbl":[]}
    for l in open("lex/verse_%s.txt"%k.replace(":","_"),encoding="utf-8"):
        if l.startswith("== "): w=l[3:].split(":")[0]; continue
        m=re.match(r"\[(\d+)\] (\S+) \|",l)
        if not m: continue
        a=re.search(r"\| V-(\d?[A-Z])([A-Z])I-(\d)([SP])\b",l) if w=="rp" else re.search(r"\| V- (\d)([A-Z])([A-Z])I-([SP])--",l)
        if a: d[w].append((m[2],rpT[a[1]] if w=="rp" else sbT[a[2]]))
    return d
def span(c,a,b): return ["%d:%d"%(c,v) for v in range(a,b+1)]
out={}
for name,vs in (("1:12-1:14",span(1,12,14)),("2:41",["2:41"]),("2:42-2:47",span(2,42,47)),("2:1-2:4",span(2,1,4)),("2:5",["2:5"]),("1:23-1:26",span(1,23,26)),("2:43",["2:43"])):
    o={}
    for w in ("rp","sbl"):
        ws=[(v,)+x for v in vs for x in verse(v)[w]]
        o[w]={"tally":dict(Counter(x[2] for x in ws)),"words":ws}
    out[name]=o; print(name,o["rp"]["tally"],"| SBL",o["sbl"]["tally"])
json.dump(out,open("tense.json","w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=0)
