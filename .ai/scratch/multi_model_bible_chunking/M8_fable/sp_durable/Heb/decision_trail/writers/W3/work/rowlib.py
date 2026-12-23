# Private helper: every Greek string is sliced by word index from the witness files; nothing is typed.
import json,re,hashlib
SPH=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
def _load(f):
    return dict(l.rstrip('\n').split('\t',1) for l in open(SPH+'\\'+f,encoding='utf-8') if '\t' in l)
RP=_load('Heb_rp.txt'); SBL=_load('Heb_sbl.txt')
def _cut(D,c,v,i,j):
    t=D[f'Heb.{c}.{v}']; w=t.split(); s=' '.join(w[i:j+1]).strip(' .,;·-')
    assert s and s in t,(c,v,i,j,s); return s
def r(c,v,i,j): return _cut(RP,c,v,i,j)+f" (rp:Heb.{c}.{v})"
def s(c,v,i,j): return _cut(SBL,c,v,i,j)+f" (sbl:Heb.{c}.{v})"
def gr(c,v,i,j): return _cut(RP,c,v,i,j)
def gs(c,v,i,j): return _cut(SBL,c,v,i,j)
INV=json.load(open(SPH+r'\heb_device_inventory.json',encoding='utf-8'))
AG=INV['attribution']['greek']
PAR={'P07':'P07 (The great high priest: hold fast, draw near; called like Aaron, after Melchizedek)',
     'P08':'P08 (The digression: dullness, the warning, better things, the oath and the anchor)',
     'P09':'P09 (Melchizedek and Abraham)'}
def row(n,a,b,parent,ut,conf,frontier,lit,rat,refs,rej,tags,sig,notes,lxx,creason):
    assert AG not in notes
    return {"decision_id":f"W3-{n:03d}","book":"Heb","model_id":"M8_fable","chunk_index_in_book":n,
     "span":f"Heb.{a}-Heb.{b}","boundary_rationale":' '.join(rat),"boundary_evidence_refs":refs,
     "strongest_rejected_alternative":' '.join(rej),"literature_type_guess":lit,"confidence":conf,
     "strong_or_hebrew_tags_used":tags,"wj_or_red_letter_considered":True,"frontier_flag_considered":frontier,
     "non_authorizing":True,"review_status":"pending","parent_collection":PAR[parent],"unit_type":ut,
     "writer_part":"W3","writer_decision_id":f"W3-{n}","writer_attempt_id":"heb_writer_W3_a1",
     "observed_substrate_signals":sig,"device_notes":' '.join(notes)+' '+AG,"language":"G","lxx_vs_mt":lxx,
     "confidence_reason":' '.join(creason)}
def save(path,rows):
    with open(path,'w',encoding='utf-8',newline='\n') as f:
        for x in rows: f.write(json.dumps(x,ensure_ascii=False)+'\n')
