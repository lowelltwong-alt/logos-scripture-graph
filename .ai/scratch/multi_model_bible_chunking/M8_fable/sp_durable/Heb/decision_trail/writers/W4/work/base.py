import sys,json
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0,SP+r"\Heb\tools")
import heb_lib as H
_w=H.load_witnesses(); RP,SB=_w["rp"],_w["sbl"]
AG=json.load(open(SP+r"\Heb\heb_device_inventory.json",encoding="utf-8"))["attribution"]["greek"]
def _v(v): c,n=v.split("."); return int(c),int(n)
def _s(d,v,i,j):
    t=d[_v(v)].split(" "); n=len(t)
    i=i if i>=0 else n+i; j=n if j is None else (j if j>=0 else n+j)
    q=" ".join(t[i:j]).rstrip(" ,.·;-)"); assert q and q in d[_v(v)]; return q
def R(v,i,j): return _s(RP,v,i,j)                     # bare RP slice
def S(v,i,j): return _s(SB,v,i,j)
def r(v,i,j): return f"{R(v,i,j)} (rp:Heb.{v})"       # RP slice with its witness tag
def s(v,i,j): return f"{S(v,i,j)} (sbl:Heb.{v})"
P10="P10 (Another priest by oath after the order of Melchizedek)"
P11="P11 (Minister of the true tent; the new covenant quoted)"
def row(n,a,b,parent,ut,lit,conf,rat,refs,rival,creason,notes,signals,tags,lxx="",frontier=False):
    return {"decision_id":"W4-%03d"%n,"book":"Heb","model_id":"M8_fable","chunk_index_in_book":n,
     "span":f"Heb.{a}-Heb.{b}","boundary_rationale":" ".join(rat),"boundary_evidence_refs":refs,
     "strongest_rejected_alternative":" ".join(rival),"literature_type_guess":lit,"confidence":conf,
     "strong_or_hebrew_tags_used":tags,"wj_or_red_letter_considered":False,"frontier_flag_considered":frontier,
     "non_authorizing":True,"review_status":"pending","parent_collection":parent,"unit_type":ut,"writer_part":"W4",
     "writer_decision_id":"W4-%d"%n,"writer_attempt_id":"heb_writer_W4_a1","observed_substrate_signals":signals,
     "device_notes":" ".join(notes)+" "+AG,"language":"G","lxx_vs_mt":lxx,"confidence_reason":" ".join(creason)}
