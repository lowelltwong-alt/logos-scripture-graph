import sys,re,json,hashlib
sys.dont_write_bytecode=True
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
OUT=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W8"
RP=dict(l.rstrip("\n").split("\t",1) for l in open(H+r"\Heb_rp.txt",encoding="utf-8") if "\t" in l)
SB=dict(l.rstrip("\n").split("\t",1) for l in open(H+r"\Heb_sbl.txt",encoding="utf-8") if "\t" in l)
AG=json.load(open(H+r"\heb_device_inventory.json",encoding="utf-8"))["attribution"]["greek"]
TIT={"P18":"Pursue peace; Esau; Sinai and Zion; the last warning",
"P19":"Exhortations on love, hospitality, marriage and money",
"P20":"Leaders remembered and obeyed; the altar and the camp; sacrifices of praise",
"P21":"Request for prayer and the benediction","P22":"Postscript: appeal, Timothy, greetings, grace"}
PUNC=" ,.·;·"
def sl(m):
    w,cv,a,b=m.group(1),m.group(2),int(m.group(3)),int(m.group(4))
    v=(RP if w=="rp" else SB)["Heb."+cv]
    s=" ".join(v.split()[a:b]).strip(PUNC)
    assert s and s in v,(m.group(0),s)
    return "%s:Heb.%s %s"%(w,cv,s)
def x(t):
    t=re.sub(r"\s+"," ",t).strip()
    return re.sub(r"\{(rp|sbl) (\d+\.\d+) (\d+):(\d+)\}",sl,t)
def row(n,span,parent,ut,lit,conf,strongs,wj,fr,rat,refs,rival,sig,notes,lxx,reason):
    a,b=span.split("-")
    f=lambda s:"Heb."+s.replace(":",".")
    d="W8-%03d"%n
    greek=re.compile("[Ͱ-Ͽἀ-῿]")
    r={"decision_id":d,"book":"Heb","model_id":"M8_fable","chunk_index_in_book":n,"span":f(a)+"-"+f(b),
     "boundary_rationale":x(rat),"boundary_evidence_refs":[x(q) for q in refs],
     "strongest_rejected_alternative":x(rival),"literature_type_guess":lit,"confidence":conf,
     "strong_or_hebrew_tags_used":strongs,"wj_or_red_letter_considered":wj,"frontier_flag_considered":fr,
     "non_authorizing":True,"review_status":"pending","parent_collection":"%s (%s)"%(parent,TIT[parent]),
     "unit_type":ut,"writer_part":"W8","writer_decision_id":"W8-%d"%n,"writer_attempt_id":"heb_writer_W8_a1",
     "observed_substrate_signals":sig,"device_notes":x(notes)+" "+AG+".","language":"G","lxx_vs_mt":x(lxx),
     "confidence_reason":x(reason)}
    assert greek.search(json.dumps(r,ensure_ascii=False))
    return r
def save(name,rows,nxt):
    import os
    p=OUT+"\\work\\unit_%s.rows.jsonl"%name
    s="".join(json.dumps(r,ensure_ascii=False)+"\n" for r in rows)
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    c={"attempt_id":"heb_writer_W8_a1","execution_id":"heb_writer_W8_a1#e1","brief_sha256":"70a2320a4b55b65576b3d78777304da99f6b641804725d609f1875c452c35f88",
       "unit":name,"rows":[r["decision_id"] for r in rows],"unit_sha256":hashlib.sha256(s.encode()).hexdigest(),"next_cursor":nxt,"status":"partial","accepted":False}
    open(OUT+"\\work\\cursor_%s.json"%name,"w",encoding="utf-8",newline="\n").write(json.dumps(c,indent=1)+"\n")
