"""the reader's own uncertainties, word for word from its last message"""
import json,sys,re
last=""
for l in open(sys.argv[1],encoding="utf-8"):
    d=json.loads(l); m=d.get("message") or {}
    if d.get("type")=="assistant" and isinstance(m.get("content"),list):
        t="".join(c.get("text","") for c in m["content"] if c.get("type")=="text")
        if "unresolved_uncertainty" in t: last=t
i=last.index("{"); d,_=json.JSONDecoder().raw_decode(last[i:]); open(sys.argv[2],"w",encoding="utf-8",newline="\n").write(json.dumps(d["unresolved_uncertainty"],ensure_ascii=False,indent=1)+"\n"); print(len(d["unresolved_uncertainty"]),d["unresolved_uncertainty"][0]["what"][:120])
