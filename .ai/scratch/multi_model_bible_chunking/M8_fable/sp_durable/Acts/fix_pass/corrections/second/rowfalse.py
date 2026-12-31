"""rowfalse.py : every reader finding (any kind) whose quoted text stands in the closed row of its passage, against the filed list of false row statements"""
import json,glob,os,sys,re,unicodedata
sys.stdout.reconfigure(encoding="utf-8"); Z=os.environ["Z"]
def N(s):
    s=unicodedata.normalize("NFC",s or "")
    s=re.sub(r"\((?:rp|web|sbl):[^)]*\)","",s); s=re.sub(r"\[[A-Z, ]+\]","",s)
    return re.sub(r"[^\w]+"," ",s.replace("’","'").replace("'","")).strip().lower()
rows={}
for l in open("Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl",encoding="utf-8"):
    r=json.loads(l); rows[r.get("decision_id") or r.get("unit_id") or r.get("id")]=r
def leaves(x,p=""):
    if isinstance(x,str): yield p,x
    elif isinstance(x,dict):
        for k,v in x.items(): yield from leaves(v,p+"/"+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from leaves(v,p+"/"+str(i))
L=json.load(open(Z+"/o/row_statements_called_false.v3.json",encoding="utf-8")); print("list keys",sorted(L["items"][0]))
listed={}
for i in L["items"]: listed.setdefault(i.get("decision_id") or i.get("row"),[]).append(i)
seen=set(); print("row key sample",list(rows)[:1], len(rows))
tot=0; stand=0
for p in sorted(glob.glob("Acts/decision_trail/readers/*/record_check_*.json"))+sorted(glob.glob("Acts/decision_trail/readers/*/prose_check_*.json")):
    x=json.load(open(p,encoding="utf-8")); who=p.replace("\\","/").split("/")[-2]
    for f in x.get("findings",[]):
        tot+=1; d=f.get("decision_id"); r=rows.get(d)
        if not r: print("no row",who,f.get("id"),d); continue
        t=N(f.get("text")); hit=[q for q,s in leaves(r) if t and t in N(s)]
        if not hit: continue
        stand+=1
        inlist=any(who==i.get("reader") and (N(i.get("statement") or i.get("text") or "") in t or t in N(i.get("statement") or i.get("text") or "")) for i in listed.get(d,[]))
        anyl=len(listed.get(d,[]))
        print(who,f["id"],d[-3:],f["kind"],f["where"],hit,"LISTED" if inlist else "not listed (%d on row)"%anyl,"|",f["text"][:170])
print("findings",tot,"standing in a row",stand)
