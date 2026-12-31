"""seen.py unchanged but for its rows: they are given, with the number of breaks expected. usage: seen_given_rows.py <rows> <breaks>
Romans: which of our breaks did each worker's papers show before it divided the text? Read only.
named = written as a break (5:11/5:12); edge = start or end of a verse range (7:7-25); point = a verse of ours named alone in the instructions, the plan or a tool's list
(not the verse numbers of the Bible text). Counts come from the stored run, up to the call that wrote the division."""
import json,re,sys,unicodedata,glob,os
sys.stdout.reconfigure(encoding="utf-8")
B=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
A=r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\8630de85-4b08-4408-acf2-ccbe763580e7\subagents"
rd=lambda p:open(os.path.join(B,p),encoding="utf-8").read()
jl=lambda p:[json.loads(x) for x in rd(p).split("\n") if x.strip()]
V=["%s:%s"%tuple(l.split("\t")[0][4:].split(".")) for l in rd("Rom_rp.txt").split("\n") if l.startswith("Rom.")]; at={v:i for i,v in enumerate(V)}; assert len(V)==433
st=lambda s:s.split("-")[0][4:].replace(".",":")
OUR=[st(json.loads(x)["span"]) for x in open(sys.argv[1],encoding="utf-8")][1:]; assert len(OUR)==int(sys.argv[2])
WR=[st(r["span"]) for i in range(1,10) for r in jl("writer/W%d_rows.jsonl"%i)][1:]
P=json.loads(rd("strategy_plan_Rom.json")); PAR=[p["start"] for p in P["parents"]][1:]
C2=[re.findall(r"\d+:\d+",s["seam_between"])[1] for s in json.loads(rd("close/landed/rom_strategy_check_c2_a1/c2_independent_reading.json"))["seams"]]
RP=[r[4:].replace(".",":") for r in json.loads(rd("pmarks_Rom.json"))["rp_paragraph_starts"]]
WEBP=[r[4:].replace(".",":") for r in json.loads(rd("pmarks_Rom.json"))["web_paragraph_starts"]]
body=lambda c:c if isinstance(c,str) else "\n".join(b.get("text","") for b in c or [] if isinstance(b,dict))
RANGE=re.compile(r"(?<![\d:.])(?:Rom\.)?(\d{1,2})[:.](\d{1,2})\s?[-–]\s?(?:(?:Rom\.)?(\d{1,2})[:.])?(\d{1,2})(?![\d:.]\d|\d)")
SEAM=re.compile(r"(?<![\d:.])(\d{1,2}:\d{1,2})\s?[/|]\s?(\d{1,2}:\d{1,2})(?!\d)"); POINT=re.compile(r"(?<![\d:.\-–/])(?:Rom\.)?(\d{1,2})[:.](\d{1,2})(?![\d\-–/:])")
def shown(texts):
    g={"named":set(),"edge":set(),"point":set()}
    for t,isbible in texts:
        for m in SEAM.finditer(t):
            if m[2] in at and at.get(m[1],-9)+1==at[m[2]]: g["named"].add(m[2])
        for m in RANGE.finditer(t):
            a="%s:%s"%(m[1],m[2]); b="%s:%s"%(m[3] or m[1],m[4])
            if a in at and b in at and at[b]>at[a]:
                g["edge"].add(a)
                if at[b]+1<len(V): g["edge"].add(V[at[b]+1])
        if not isbible:
            for m in POINT.finditer(t):
                v="%s:%s"%(m[1],m[2])
                if v in at: g["point"].add(v)
    return g
def load(agent,stop):
    out=[]; i=0
    for l in open(os.path.join(A,"agent-%s.jsonl"%agent),encoding="utf-8"):
        d=json.loads(l); c=(d.get("message") or {}).get("content")
        if d.get("type") not in("user","assistant"): continue
        if isinstance(c,str): out.append(c); continue
        for b in c or []:
            if b["type"]=="tool_use" and stop(b): return out
            if b["type"]=="tool_result": out.append(body(b.get("content")))
    raise SystemExit("no stop found in "+agent)
bib=lambda t:len(re.findall(r"(?m)^\s*\d+\s+\d+:\d+ [P-] \[",t))>20
if __name__=="__main__":
    T=load("aa18cbbae5a730087",lambda b:"gen_stage_a.py" in json.dumps(b["input"])); print("C2: texts",len(T),"chars",sum(map(len,T)))
    g=shown([(re.sub(r"\[[^\]]*\]","",t) if bib(t) else t,bib(t)) for t in T]); O=set(OUR); c=set(C2)
    assert len(c)==61
    print("ours",len(O),"parents",len(PAR),"of ours",len(set(PAR)&O),"| C2",len(c),"at ours",len(c&O),"| at parents",len(c&set(PAR)),"of",len(PAR),"| at ours not parents",len(c&(O-set(PAR))),"of",len(O-set(PAR)))
    print("C2 not ours",sorted(c-O,key=at.get))
    rest=set(O)
    for k in("named","edge","point"):
        s=g[k]&rest; rest-=s; print(k,len(s),"of ours; C2 drew",len(s&c),sorted(s,key=at.get))
    print("not printed",len(rest),"drew",len(rest&c))
    e=(g["named"]|g["edge"]); print("named or edge: all places",len(e),"; not ours",sorted(e-O,key=at.get),"drawn of these",sorted((e-O)&c,key=at.get))
    json.dump({k:sorted(v,key=at.get) for k,v in g.items()},open("c2_shown.json","w"))
    r=set(RP); print("RP marks",len(r),"ours",len(r&O),"C2 drew at RP&ours",len(r&O&c),"| RP not ours",sorted(r-O,key=at.get),"C2 drew",sorted((r-O)&c,key=at.get),"| ours without RP",len(O-r),"C2 drew",len((O-r)&c))
    w=set(WEBP)-{"1:1"}; print("WEB para",len(w),"ours",len(w&O))
