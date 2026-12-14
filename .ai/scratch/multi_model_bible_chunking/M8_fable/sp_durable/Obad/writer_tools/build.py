#!/usr/bin/env python3
"""Obadiah writer (obad_writer_opus_a1) generator. Every WEB quotation is verified as an exact
substring of the normalised WEB verse (Obad_work.txt; Jeremiah from the raw WEB zip); every Hebrew
citation is sliced by token index from the MT line of Obad_work.txt (Jeremiah and the qere from the
pinned OSHB XML), never typed. Refuses to write on any failure."""
import json, re, sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from src import V, order, k
from oshbsrc import load
from rows_data import ROWS, PARENTS, SRC_TEXT
sys.path.insert(0,'/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/checks')
import lean_quality_check as q
OUT='/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Obad/rows.jsonl'
JW=q.web_verses('JER'); JO=load('Jer'); OO=load('Obad')
ERR=[]; NQ={'w':0,'h':0,'jw':0,'jh':0,'qere':0}
def cv(c): return f"{c[0]}:{c[1]}"
def web(c,s):
    if s not in V[c]['web']: ERR.append(f"WEB quote not in {c}: {s!r}")
    NQ['w']+=1; return s
def heb(c,sl,src='obad'):
    a,b=[int(x) for x in sl.split(':')]
    if src=='obad': toks,line=V[c]['tok'],V[c]['heb']
    else: toks,line=JO[c]['tok'],JO[c]['line']
    t=toks[a:b]
    if len(t)!=b-a or not t: ERR.append(f"bad heb slice {src} {c} {sl}")
    s=' '.join(t)
    if s not in line: ERR.append(f"heb slice not contiguous {src} {c} {sl}")
    NQ['h' if src=='obad' else 'jh']+=1; return s
def oshb(c): m=V[c]['mt']; return f"oshb:Obad.{m[0]}.{m[1]}"
def webr(c): return f"web:Obad.{c[0]}.{c[1]}"
def expand(s):
    def sub(m):
        kind,arg=m.group(1),m.group(2); p=arg.split('|')
        if kind=='r':
            if '-' in p[0]:
                a,b=p[0].split('-'); return f"{a.replace('.',':')}-{b.split('.')[1]}"
            return p[0].replace('.',':')
        c=k(p[0])
        if kind=='w': return f"“{web(c,p[1])}” ({webr(c)})"
        if kind=='h': return f"{heb(c,p[1])} ({oshb(c)})"
        if kind=='hw': return f"{heb(c,p[1])} ({oshb(c)}), “{web(c,p[2])}” ({webr(c)})"
        if kind=='jw':
            if p[1] not in JW[c]: ERR.append(f"Jer WEB quote not in {c}: {p[1]!r}")
            NQ['jw']+=1; return f"“{p[1]}” (web:Jer.{c[0]}.{c[1]})"
        if kind=='jh': return f"{heb(c,p[1],'jer')} (oshb:Jer.{c[0]}.{c[1]})"
        ERR.append('bad kind '+kind); return ''
    out=re.sub(r"\{(hw|h|w|r|jw|jh) ([^{}]*)\}",sub,s)
    if '{' in out or '}' in out: ERR.append('unexpanded: '+out[:80])
    if '@@QERE@@' in out:
        qr=OO[(1,11)]['qere']
        if len(qr)!=1: ERR.append('qere count')
        NQ['qere']+=1
        out=out.replace('@@QERE@@',f"{qr[0]['t']} (oshb:Obad.1.11, qere note)")
    return out
def ev(item):
    kind,ref,note=item; note=expand(note)
    if ref.startswith('Jer.'):
        c=k(ref[4:]); return f"{'web' if kind=='w' else 'oshb'}:Jer.{c[0]}.{c[1]} ({note})"
    c=k(ref)
    return f"{webr(c)} ({note})" if kind=='w' else f"{oshb(c)} ({note})"
def tag(item):
    ref,sl,gloss=item; c=k(ref); return f"{oshb(c)} {heb(c,sl)} ({gloss})"
def marks(a,b):
    ia,ib=order.index(a),order.index(b)
    if ia==0: front="book onset"
    else:
        p=order[ia-1]; front=f"{V[p]['mark']} after {cv(p)}" if V[p]['mark'] else f"no mark after {cv(p)}"
    inter=[f"{V[c]['mark']} after {cv(c)}" for c in order[ia:ib] if V[c]['mark']]
    end=f"{V[b]['mark']} after {cv(b)}" if V[b]['mark'] else f"no mark after {cv(b)}"
    if ib==len(order)-1: end+=" (book end)"
    return front,inter,end
def layout(c):
    l=V[c]['layout'].replace('¶','\\')
    return f"WEB layout at onset: {l} before {cv(c)}" if l else f"WEB layout at onset: no layout mark before {cv(c)}"
def qdepth():
    d=0; out={}
    for c in order:
        d+=V[c]['web'].count('“')-V[c]['web'].count('”'); out[c]=d
    return out
QD=qdepth()
def bookstats():
    ends=[k(R['b']) for R in ROWS[:-1]]; onsets=[k(R['a']) for R in ROWS[1:]]
    marked=[c for c in order if V[c]['mark']]
    pv=[c for c in order[1:] if '¶p' in V[c]['layout']]
    p_on=[c for c in pv if c in onsets]; p_in=[c for c in pv if c not in onsets]
    nop=[c for c in onsets if '¶p' not in V[c]['layout']]
    qo=[c for c in ends if QD[c]>0]
    s=("Book-level check of the received layers against the seams of this draft (MEASURED by the generator, writer_tools/build.py, from the working view; layer facts re-checked by writer_tools/check_claims.py): "
       +("the Hebrew layer has no paragraph mark in Obadiah: no petuha and no setuma stand in the mark column, and Obad.xml has no paragraph segment of any kind. " if not marked else f"the Hebrew layer has {len(marked)} paragraph marks. ")
       +f"WEB sets the book as prose and begins a paragraph (\\p) at the head of {len(pv)+1} verses, {', '.join(['1:1']+[cv(c) for c in pv][:-1])} and {cv(pv[-1])}; it has no poetry line and no stanza break. "
       f"Of the {len(onsets)} unit onsets after 1:1 in this draft, {len(p_on)} carry a WEB paragraph opening ({', '.join(cv(c) for c in p_on)}) and {len(nop)} do not ({', '.join(cv(c) for c in nop)}); "
       +(f"{len(p_in)} WEB paragraph openings fall inside a unit. " if p_in else "no WEB paragraph opening falls inside a unit. ")
       +f"WEB opens quotations in 1:1, 1:5 and 1:8 and closes them in 1:4, 1:7 and 1:18 (a further pair of marks inside 1:8 only sets off the speech tag); {len(qo)} of the {len(ends)} seams between units fall inside an open WEB quotation (after {', '.join(cv(c) for c in qo)}), both inside the speech opened at 1:8. "
       "With both received layers this thin, the seams of this draft are argued from formulas, address, tense and theme (INFERRED).")
    return s
STATS=bookstats()
rows=[]
src_text=SRC_TEXT+open(os.path.join(HERE,'rows_data.py'),encoding='utf-8').read()
if re.search(r'[֐-׿]',src_text): ERR.append('hand-typed Hebrew in row sources')
if re.search(r'[“”]',src_text): ERR.append('hand-typed curly double quote in row sources')
prev_end=None
for i,R in enumerate(ROWS,1):
    a,b=k(R['a']),k(R['b'])
    if (prev_end is None and a!=order[0]) or (prev_end is not None and order.index(a)!=order.index(prev_end)+1): ERR.append(f"gap before {a}")
    prev_end=b
    front,inter,end=marks(a,b)
    msent=(" Received Hebrew paragraph layer (EXTRACTED from the mark column of the working view): "
           f"front seam, {front}; interior, {'; '.join(inter) if inter else 'none'}; end seam, {end}.")
    sig=[expand(s) for s in R['signals']]
    sig.append(f"MT front seam, {front}")
    for x in inter: sig.append(f"MT interior mark: {x}")
    sig.append(f"MT end seam, {end}")
    sig.append(layout(a))
    for c in order[order.index(a)+1:order.index(b)+1]:
        if '¶p' in V[c]['layout']: sig.append(f"WEB interior paragraph opening before {cv(c)}")
    row={"decision_id":f"M8-Obad-{i:03d}","book":"Obad","model_id":"M8_fable","chunk_index_in_book":i,
         "span":f"Obad.{a[0]}.{a[1]}-Obad.{b[0]}.{b[1]}",
         "boundary_rationale":expand(R['rationale'])+msent,
         "boundary_evidence_refs":[ev(x) for x in R['evidence']],
         "strongest_rejected_alternative":expand(R['alt']),
         "literature_type_guess":expand(R['lit']),
         "unit_type":R['unit_type'],"confidence":R['confidence'],
         "parent_collection":expand(PARENTS[R['parent']]),
         "observed_substrate_signals":sig,
         "device_notes":expand(R['device']).replace("@@STATS@@",STATS),
         "strong_or_hebrew_tags_used":[tag(x) for x in R['tags']],
         "wj_or_red_letter_considered":False,"frontier_flag_considered":R['frontier'],
         "non_authorizing":True,"review_status":"writer_draft",
         "candidate_hold_state":None,"candidate_hold_basis":None,
         "writer_part":"W1","writer_decision_id":f"W1-{i}","writer_attempt_id":"obad_writer_opus_a1","language":"H"}
    rows.append(row)
if prev_end!=order[-1]: ERR.append('does not reach book end')
# ---- lints on the finished rows
def toks(s): return re.findall(r"[a-z’]+",s.lower().replace("'"," "))
webgrams={}
for c in order:
    t=toks(V[c]['web'])
    for j in range(len(t)-4): webgrams.setdefault(tuple(t[j:j+5]),c)
NREC=0
for row in rows:
    blob=json.dumps(row,ensure_ascii=False)
    for f,s in [(f,row[f]) for f in ('boundary_rationale','strongest_rejected_alternative','device_notes','literature_type_guess','parent_collection')]+[(f,x) for f in ('boundary_evidence_refs','observed_substrate_signals','strong_or_hebrew_tags_used') for x in row[f]]:
        un=re.sub(r"“[^”]*”"," | ",s)
        for seg in un.split('|'):
            t=toks(seg)
            for j in range(len(t)-4):
                if tuple(t[j:j+5]) in webgrams:
                    ERR.append(f"{row['span']} {f}: unquoted run {' '.join(t[j:j+5])!r} (WEB {webgrams[tuple(t[j:j+5])]})")
    for m in re.finditer(r"“([^”]*)” \(web:(Obad|Jer)\.(\d+)\.(\d+)\)",blob):
        c=(int(m.group(3)),int(m.group(4))); NREC+=1
        src=V[c]['web'] if m.group(2)=='Obad' else JW[c]
        if m.group(1) not in src: ERR.append('recheck web fail '+m.group(0))
    for m in re.finditer(r"([֐-׿][֐-׿ ־]*[֐-׿]) \(oshb:(Obad|Jer)\.(\d+)\.(\d+)",blob):
        c=(int(m.group(3)),int(m.group(4))); NREC+=1
        src=V[c]['heb'] if m.group(2)=='Obad' else JO[c]['line']
        if m.group(1) not in src and not (m.group(2)=='Obad' and c==(1,11) and m.group(1)==OO[c]['qere'][0]['t']):
            ERR.append('recheck heb fail '+m.group(0))
    for t in row['strong_or_hebrew_tags_used']:
        m=re.match(r"oshb:Obad\.(\d+)\.(\d+) ([^(]+) \(",t); NREC+=1
        if not m or m.group(3) not in V[(int(m.group(1)),int(m.group(2)))]['heb']: ERR.append('recheck tag fail '+t)
    n1=len(re.findall(r"“",blob)); n2=len(re.findall(r"“[^”]*” \(web:(?:Obad|Jer)",blob))
    if n1!=n2: ERR.append(f"{row['span']}: curly quote not followed by web cite ({n1} vs {n2})")
    for kf in ('boundary_rationale','strongest_rejected_alternative','device_notes'):
        if not re.search(r'\b(EXTRACTED|MEASURED|INFERRED|ASSUMED|REPORTED|UNAVAILABLE)\b',row[kf]): ERR.append(f"{row['span']} {kf}: no tier word")
if ERR:
    print('\n'.join(ERR)); print(f"REFUSED: {len(ERR)} errors"); sys.exit(1)
with open(OUT,'w',encoding='utf-8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(f"wrote {len(rows)} rows; quotations verified at build: {NQ}; re-checked in the finished rows: {NREC}")
for r in rows: print(r['span'],r['unit_type'],r['confidence'],len(r['boundary_rationale']))
