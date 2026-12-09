#!/usr/bin/env python3
"""Joel writer a1 generator. Every WEB quotation is verified as an exact substring of the
normalised WEB verse in Joel_work.txt; every Hebrew citation is sliced by token index from the
MT line of the same file (never typed). Refuses to write on any failure."""
import json, re, sys
from src import V, order, k
from rows_data import ROWS, PARENTS
OUT='/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Joel/rows.jsonl'
ERR=[]; NQ={'w':0,'h':0}
def zone(c): return V[c]['mt']!=c
def cv(c): return f"{c[0]}:{c[1]}"
def ref1(c):
    return f"{cv(c)} (MT {cv(V[c]['mt'])})" if zone(c) else cv(c)
def rng(a,b):
    def f(x,y): return cv(x) if x==y else (f"{cv(x)}-{y[1]}" if x[0]==y[0] else f"{cv(x)}-{cv(y)}")
    s=f(a,b)
    if zone(a) or zone(b): s+=f" (MT {f(V[a]['mt'],V[b]['mt'])})"
    return s
def web(c,q):
    if q not in V[c]['web']: ERR.append(f"WEB quote not in {c}: {q!r}")
    NQ['w']+=1
    return q
def heb(c,sl):
    a,b=[int(x) for x in sl.split(':')]
    t=V[c]['tok'][a:b]
    if len(t)!=b-a or not t: ERR.append(f"bad heb slice {c} {sl}")
    s=' '.join(t)
    if s not in V[c]['heb']: ERR.append(f"heb slice not contiguous {c} {sl}")
    NQ['h']+=1
    return s
def oshb(c): m=V[c]['mt']; return f"oshb:Joel.{m[0]}.{m[1]}"
def webr(c): return f"web:Joel.{c[0]}.{c[1]}"
def expand(s):
    def sub(m):
        kind,arg=m.group(1),m.group(2)
        p=arg.split('|')
        if kind=='r':
            if '-' in p[0]:
                a,b=p[0].split('-'); return rng(k(a),k(b))
            return ref1(k(p[0]))
        c=k(p[0])
        if kind=='w': return f"“{web(c,p[1])}” ({webr(c)})"
        if kind=='h': return f"{heb(c,p[1])} ({oshb(c)})"
        if kind=='hw': return f"{heb(c,p[1])} ({oshb(c)}), “{web(c,p[2])}” ({webr(c)})"
        ERR.append('bad kind '+kind); return ''
    out=re.sub(r"\{(hw|h|w|r) ([^{}]*)\}",sub,s)
    if '{' in out or '}' in out: ERR.append('unexpanded: '+out[:80])
    return out
def ev(item):
    kind,ref,note=item
    c=k(ref); note=expand(note)
    if kind=='w': return f"{webr(c)} ({note})"
    return f"{oshb(c)} ({note}; = WEB {cv(c)})" if zone(c) else f"{oshb(c)} ({note})"
def tag(item):
    ref,sl,gloss=item; c=k(ref)
    return f"{oshb(c)} {heb(c,sl)} ({gloss}; = WEB {cv(c)})" if zone(c) else f"{oshb(c)} {heb(c,sl)} ({gloss})"
def marks(a,b):
    ia,ib=order.index(a),order.index(b)
    if ia==0: front="book onset"
    else:
        p=order[ia-1]; front=f"{V[p]['mark']} after {ref1(p)}" if V[p]['mark'] else f"no mark after {ref1(p)}"
    inter=[f"{V[c]['mark']} after {ref1(c)}" for c in order[ia:ib] if V[c]['mark']]
    end=f"{V[b]['mark']} after {ref1(b)}" if V[b]['mark'] else f"no mark after {ref1(b)}"
    if ib==len(order)-1: end+=" (book end)"
    return front,inter,end
def layout(c):
    l=V[c]['layout'].replace('¶','\\')
    return l
rows=[]
src_text=open('rows_data.py',encoding='utf-8').read()
if re.search(r'[֐-׿]',src_text): ERR.append('hand-typed Hebrew in rows_data.py')
if re.search(r'[“”]',src_text): ERR.append('hand-typed curly double quote in rows_data.py')
prev_end=None
for i,R in enumerate(ROWS,1):
    a,b=k(R['a']),k(R['b'])
    if prev_end is not None and order.index(a)!=order.index(prev_end)+1: ERR.append(f"gap before {a}")
    prev_end=b
    front,inter,end=marks(a,b)
    msent=(" Received Hebrew paragraph layer (EXTRACTED from the mark column of the working view): "
           f"front seam, {front}; interior, {'; '.join(inter) if inter else 'none'}; end seam, {end}.")
    sig=[expand(s) for s in R['signals']]
    if zone(a) or zone(b):
        sig.insert(0,f"versification zone: WEB {rng(a,b).replace(' (MT ',' = MT ').rstrip(')')}")
    sig.append(f"MT front seam, {front}")
    for x in inter: sig.append(f"MT interior mark: {x}")
    sig.append(f"MT end seam, {end}")
    sig.append(f"WEB layout at onset: {layout(a)} before {ref1(a)}")
    for c in order[order.index(a)+1:order.index(b)+1]:
        if 'b' in V[c]['layout'].replace('¶','\\').split() or '\\b' in layout(c):
            sig.append(f"WEB interior stanza break (\\b) before {ref1(c)}")
    row={"decision_id":f"M8-Joel-{i:03d}","book":"Joel","model_id":"M8_fable","chunk_index_in_book":i,
         "span":f"Joel.{a[0]}.{a[1]}-Joel.{b[0]}.{b[1]}",
         "boundary_rationale":expand(R['rationale'])+msent,
         "boundary_evidence_refs":[ev(x) for x in R['evidence']],
         "strongest_rejected_alternative":expand(R['alt']),
         "literature_type_guess":expand(R['lit']),
         "unit_type":R['unit_type'],"confidence":R['confidence'],
         "parent_collection":expand(PARENTS[R['parent']]),
         "observed_substrate_signals":sig,
         "device_notes":expand(R['device']),
         "strong_or_hebrew_tags_used":[tag(x) for x in R['tags']],
         "wj_or_red_letter_considered":False,"frontier_flag_considered":R['frontier'],
         "non_authorizing":True,"review_status":"writer_draft",
         "candidate_hold_state":None,"candidate_hold_basis":None,
         "writer_part":"W1","writer_decision_id":f"W1-{i}","writer_attempt_id":"joel_writer_a1","language":"H"}
    rows.append(row)
if prev_end!=order[-1]: ERR.append('does not reach book end')
# ---- lints on the finished rows
def toks(s): return re.findall(r"[a-z’]+",s.lower().replace("'"," "))
webgrams={}
for c in order:
    t=toks(V[c]['web'])
    for j in range(len(t)-4): webgrams.setdefault(tuple(t[j:j+5]),c)
for row in rows:
    blob=json.dumps(row,ensure_ascii=False)
    # zone lint: bare WEB zone refs must carry MT
    for f in ('boundary_rationale','strongest_rejected_alternative','device_notes','literature_type_guess','parent_collection'):
        s=row[f]
        for m in re.finditer(r"(?<![\d:.])(?:2:(?:28|29|30|31|32)|3:\d+)(?:-(?:\d+:)?\d+)?",s):
            pre=s[max(0,m.start()-4):m.start()]
            if 'MT ' in pre or pre.endswith('-') or pre.endswith('WEB '): continue
            if not s[m.end():].startswith(' (MT '):
                ERR.append(f"{row['span']} {f}: zone ref without MT: ...{s[max(0,m.start()-30):m.end()+12]}")
        # unquoted 5-word runs
        pass
    for f,s in [(f,row[f]) for f in ('boundary_rationale','strongest_rejected_alternative','device_notes','literature_type_guess','parent_collection')]+[(f,x) for f in ('boundary_evidence_refs','observed_substrate_signals','strong_or_hebrew_tags_used') for x in row[f]]:
        un=re.sub(r"“[^”]*”"," | ",s)
        for seg in un.split('|'):
            t=toks(seg)
            for j in range(len(t)-4):
                if tuple(t[j:j+5]) in webgrams:
                    ERR.append(f"{row['span']} {f}: unquoted run {' '.join(t[j:j+5])!r} (WEB {webgrams[tuple(t[j:j+5])]})")
    # every curly-quoted string in any field is a WEB substring of the cited verse
    for m in re.finditer(r"“([^”]*)” \(web:Joel\.(\d+)\.(\d+)\)",blob):
        if m.group(1) not in V[(int(m.group(2)),int(m.group(3)))]['web']: ERR.append('recheck web fail '+m.group(0))
    for m in re.finditer(r"([֐-׿][֐-׿ ־]*[֐-׿]) \(oshb:Joel\.(\d+)\.(\d+)\)",blob):
        mt=(int(m.group(2)),int(m.group(3))); c=[x for x in order if V[x]['mt']==mt][0]
        if m.group(1) not in V[c]['heb']: ERR.append('recheck heb fail '+m.group(0))
    for t in row['strong_or_hebrew_tags_used']:
        m=re.match(r"oshb:Joel\.(\d+)\.(\d+) ([^(]+) \(",t); mt=(int(m.group(1)),int(m.group(2)))
        c=[x for x in order if V[x]['mt']==mt][0]
        if m.group(3) not in V[c]['heb']: ERR.append('recheck tag fail '+t)
    n1=len(re.findall(r"“",blob)); n2=len(re.findall(r"“[^”]*” \(web:Joel",blob))
    if n1!=n2: ERR.append(f"{row['span']}: curly quote not followed by web cite ({n1} vs {n2})")
if ERR:
    print('\n'.join(ERR)); print(f"REFUSED: {len(ERR)} errors"); sys.exit(1)
with open(OUT,'w',encoding='utf-8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(f"wrote {len(rows)} rows; WEB quotations verified={NQ['w']}; Hebrew slices verified={NQ['h']}")
for r in rows: print(r['span'],r['unit_type'],r['confidence'],len(r['boundary_rationale']))
