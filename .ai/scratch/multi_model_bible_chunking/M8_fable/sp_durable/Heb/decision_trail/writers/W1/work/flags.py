import json,sys
from collections import Counter
d=json.load(open(sys.argv[1],encoding="utf-8"))
for k in ("web_quotes","universals","register"):
    v=d[k]; fl=None
    cand=v if isinstance(v,dict) else {}
    print("==",k,{a:(b if not isinstance(b,(list,dict)) else len(b)) for a,b in cand.items()})
    def walk(x):
        if isinstance(x,dict):
            if "match" in x or "class" in x or "quote" in x or "word" in x or "span_text" in x: yield x
            else:
                for y in x.values(): yield from walk(y)
        elif isinstance(x,list):
            for y in x: yield from walk(y)
    L=list(walk(cand))
    for x in L[:60]: print("  ",{a:str(b)[:int(sys.argv[2])] for a,b in x.items() if a not in("file",)})
