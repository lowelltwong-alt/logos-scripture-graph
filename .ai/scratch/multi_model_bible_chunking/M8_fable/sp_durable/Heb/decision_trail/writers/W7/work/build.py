# W7 rows builder: every Greek string is sliced from the witness files by verse and token index; none is typed.
import json,re,sys,os
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
W=os.path.dirname(os.path.abspath(__file__))
def load(n):
    d={}
    for l in open(SP+"\\"+n,encoding="utf-8"):
        l=l.rstrip("\n")
        if "\t" in l:
            r,t=l.split("\t",1); d[r.split(".",1)[1]]=t
    return d
RP,SB=load("Heb_rp.txt"),load("Heb_sbl.txt")
ATT=json.load(open(SP+r"\heb_device_inventory.json",encoding="utf-8"))["attribution"]["greek"]
def sl(w,cv,a,b):
    t=(RP if w in "Rr" else SB)[cv]; m=list(re.finditer(r"\S+",t)); s=t[m[a].start():m[b].end()]
    return s.rstrip(" ,.\u00b7\u0387;-")
def ex(s):
    def f(m):
        w,cv,a,b=m.group(1),m.group(2),int(m.group(3)),int(m.group(4) or m.group(3))
        q=sl(w,cv,a,b)
        return q if w in "rs" else q+" (%s:Heb.%s)"%("rp" if w=="R" else "sbl",cv)
    return re.sub(r"\{([RrSs])(\d+\.\d+):(\d+)(?:-(\d+))?\}",f,s)
PC={"P16":"P16 (The opening statement on faith and the faith catalogue with its summary)","P17":"P17 (Run with endurance; the Lord's discipline)"}
exec(open(os.path.join(W,"rows_src.py"),encoding="utf-8").read())
out=[]
for i,r in enumerate(ROWS,1):
    rr={"decision_id":"W7-%03d"%i,"book":"Heb","model_id":"M8_fable","chunk_index_in_book":i,
     "span":"Heb.%s-Heb.%s"%r["span"],
     "boundary_rationale":ex(" ".join(r["rat"])),
     "boundary_evidence_refs":[ex(x) for x in r["refs"]],
     "strongest_rejected_alternative":ex(" ".join(r["rival"])),
     "literature_type_guess":r["lit"],"confidence":r["conf"],
     "strong_or_hebrew_tags_used":r["tags"],"wj_or_red_letter_considered":True,
     "frontier_flag_considered":r["front"],"non_authorizing":True,"review_status":"pending",
     "parent_collection":PC[r["p"]],"unit_type":r["ut"],"writer_part":"W7","writer_decision_id":"W7-%d"%i,
     "writer_attempt_id":"heb_writer_W7_a1","observed_substrate_signals":r["sig"],
     "device_notes":ex(" ".join(r["dev"]))+" "+ATT,"language":"G","lxx_vs_mt":r.get("lxx",""),
     "confidence_reason":ex(" ".join(r["why"]))}
    out.append(rr)
with open(sys.argv[1],"w",encoding="utf-8",newline="\n") as f:
    for r in out: f.write(json.dumps(r,ensure_ascii=False)+"\n")
print(len(out),"rows ->",sys.argv[1])
