#!/usr/bin/env python3
"""Nahum writer (nah_writer_a1, claude-fable-5-2) generator. Every WEB quotation is verified as an exact
substring of the WEB verse text of Nah_work.txt (footnotes removed; other books
from the raw WEB zip); every Hebrew citation is sliced by token index from the MT line of Nah_work.txt
(other books and the qere forms from the pinned OSHB XML), never typed. References inside the
versification zone (WEB 1:15 = MT 2:1; WEB 2:1-13 = MT 2:2-14) are rendered with both numbers by the generator.
Refuses to write on any failure."""
import json, re, sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from src import V, order, k, ZONE
from oshbsrc import load
from rows_data import ROWS, PARENTS, SRC_TEXT
M8='/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/'
sys.path.insert(0,M8+'checks')
import lean_quality_check as q
OUT=M8+'sp_durable/Nah/rows.jsonl'
MO=load('Nah'); XO={}; XW={}
MT2WEB={V[c]['mt']:c for c in order}
def xo(b):
    if b not in XO: XO[b]=load(b)
    return XO[b]
def xw(b):
    if b not in XW: XW[b]=q.web_verses(q.OSIS_TO_USFM[b])
    return XW[b]
ERR=[]; NQ={'w':0,'h':0,'xw':0,'xh':0,'qere':0}
def cv(c):
    s=f"{c[0]}:{c[1]}"
    if c in ZONE: m=V[c]['mt']; s+=f" (MT {m[0]}:{m[1]})"
    return s
def rng(a,b):
    def f(x,y): return f"{x[0]}:{x[1]}-{y[1]}" if x[0]==y[0] else f"{x[0]}:{x[1]}-{y[0]}:{y[1]}"
    s=f(a,b)
    if a in ZONE or b in ZONE: s+=f" (MT {f(V[a]['mt'],V[b]['mt'])})"
    return s
def web(c,s):
    if s not in V[c]['web']: ERR.append(f"WEB quote not in {c}: {s!r}")
    NQ['w']+=1; return s
def heb(c,sl):
    a,b=[int(x) for x in sl.split(':')]
    toks,line=V[c]['tok'],V[c]['heb']
    t=toks[a:b]
    if len(t)!=b-a or not t: ERR.append(f"bad heb slice {c} {sl}")
    s=' '.join(t)
    if s not in line: ERR.append(f"heb slice not contiguous {c} {sl}")
    NQ['h']+=1; return s
def xheb(b,c,sl):
    a,e=[int(x) for x in sl.split(':')]
    o=xo(b)[c]; t=o['tok'][a:e]
    if len(t)!=e-a or not t: ERR.append(f"bad xheb slice {b} {c} {sl}")
    s=' '.join(t)
    if s not in o['line']: ERR.append(f"xheb slice not contiguous {b} {c} {sl}")
    NQ['xh']+=1; return s
def oshb(c): m=V[c]['mt']; return f"oshb:Nah.{m[0]}.{m[1]}"
def webr(c): return f"web:Nah.{c[0]}.{c[1]}"
def xk(s):
    b,c,v=s.split('.'); return b,(int(c),int(v))
def expand(s):
    def sub(m):
        kind,arg=m.group(1),m.group(2); p=arg.split('|')
        if kind=='r':
            if '-' in p[0]:
                a,b=p[0].split('-'); return rng(k(a),k(b))
            return cv(k(p[0]))
        if kind=='xw':
            b,c=xk(p[0])
            if p[1] not in xw(b)[c]: ERR.append(f"{b} WEB quote not in {c}: {p[1]!r}")
            NQ['xw']+=1; return f"“{p[1]}” (web:{b}.{c[0]}.{c[1]})"
        if kind=='xh':
            b,c=xk(p[0]); return f"{xheb(b,c,p[1])} (oshb:{b}.{c[0]}.{c[1]})"
        c=k(p[0])
        if kind=='w': return f"“{web(c,p[1])}” ({webr(c)})"
        if kind=='h': return f"{heb(c,p[1])} ({oshb(c)})"
        if kind=='hw': return f"{heb(c,p[1])} ({oshb(c)}), “{web(c,p[2])}” ({webr(c)})"
        if kind=='q':
            qr=MO[V[c]['mt']]['qere']
            if len(qr)!=1: ERR.append(f'qere count {c}')
            NQ['qere']+=1; return f"{qr[0]['t']} ({oshb(c)}, qere note)"
        ERR.append('bad kind '+kind); return ''
    out=re.sub(r"\{(hw|h|w|r|xw|xh|q) ([^{}]*)\}",sub,s)
    if '{' in out or '}' in out: ERR.append('unexpanded: '+out[:80])
    return out
def ev(item):
    kind,ref,note=item; note=expand(note)
    if re.match(r'[A-Z0-9]',ref) and ref.count('.')==2:
        b,c=xk(ref); return f"{'web' if kind=='w' else 'oshb'}:{b}.{c[0]}.{c[1]} ({note})"
    c=k(ref)
    if c in ZONE:
        m=V[c]['mt']
        note=(f"MT {m[0]}:{m[1]}; " if kind=='w' else f"WEB {c[0]}:{c[1]}; ")+note
    return f"{webr(c)} ({note})" if kind=='w' else f"{oshb(c)} ({note})"
def tag(item):
    ref,sl,gloss=item; c=k(ref)
    if c in ZONE: gloss=f"WEB {c[0]}:{c[1]}; "+gloss
    return f"{oshb(c)} {heb(c,sl)} ({gloss})"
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
def lst(cs): 
    cs=[cv(c) for c in cs]
    return cs[0] if len(cs)==1 else ', '.join(cs[:-1])+' and '+cs[-1]
def bookstats():
    ends=[k(R['b']) for R in ROWS[:-1]]; onsets=[k(R['a']) for R in ROWS[1:]]
    marked=[c for c in order if V[c]['mark']]
    pe=[c for c in marked if V[c]['mark']=='petuha']; sa=[c for c in marked if V[c]['mark']=='setuma']
    m_on=[c for c in marked if c in ends]; m_in=[c for c in marked if c not in ends and c!=order[-1]]
    nom=[c for c in ends if not V[c]['mark']]
    pv=[c for c in order if '¶p' in V[c]['layout']]
    p_on=[c for c in pv[1:] if c in onsets]; p_in=[c for c in pv[1:] if c not in onsets]
    on_nop=[c for c in onsets if c not in pv]
    ch=[c for c in order[1:] if '[chapter' in V[c]['layout']]
    ch_on=[c for c in ch if c in onsets]
    assert len(marked)==len(m_on)+len(m_in)
    assert all(not re.search(r'/q\d/',V[c]['webraw']) and '¶q' not in V[c]['layout'] and '¶b' not in V[c]['layout'] for c in order)
    s=("Book-level check of the received layers against the seams of this draft (MEASURED by the generator, writer_tools/build.py, from the working view; layer facts re-checked by writer_tools/check_claims.py): "
       f"the Hebrew layer has {len(marked)} paragraph marks in Nahum, {len(pe)} petuha and {len(sa)} setuma, each recorded on the verse it follows. "
       f"Of the {len(ends)} seams between units in this draft, {len(m_on)} fall on a mark (after {lst(m_on)}) and {len(nom)} do not (after {lst(nom)}); "
       +(f"{len(m_in)} marks fall inside a unit (after {lst(m_in)}), and each of them is disclosed and weighed in its row. " if m_in else "no mark falls inside a unit. ")+
       f"WEB sets the whole book as prose paragraphs, with no poetry line and no stanza break, and opens {len(pv)} paragraphs (\\p, before {lst(pv)}); "
       f"of the {len(pv)-1} paragraph openings after 1:1, {len(p_on)} stand at a unit onset of this draft (before {lst(p_on)}) and {len(p_in)} stand inside a unit (before {lst(p_in)}); "
       +(f"{len(on_nop)} unit onsets have no WEB paragraph opening (at {lst(on_nop)}). " if on_nop else "every unit onset of this draft has a WEB paragraph opening. ")+
       f"Of the {len(ch)} chapter openings after 1:1, {len(ch_on)} stand at a unit onset of this draft; no seam is argued from a chapter number, and the Hebrew chapter 2 begins one verse earlier than the WEB chapter 2 (WEB 1:15 = MT 2:1). "
       "Translation layout and chapter numbers are reported, not used as licence (INFERRED).")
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
    msent=(" Received Hebrew paragraph layer (EXTRACTED from the mark column of the working view; a mark is recorded on the verse it follows): "
           f"front seam, {front}; interior, {'; '.join(inter) if inter else 'none'}; end seam, {end}.")
    sig=[expand(s) for s in R['signals']]
    sig.append(f"MT front seam, {front}")
    for x in inter: sig.append(f"MT interior mark: {x}")
    sig.append(f"MT end seam, {end}")
    sig.append(layout(a))
    for c in order[order.index(a)+1:order.index(b)+1]:
        if '¶p' in V[c]['layout']: sig.append(f"WEB interior paragraph opening before {cv(c)}")
        if '¶b' in V[c]['layout']: sig.append(f"WEB interior stanza break before {cv(c)}")
    row={"decision_id":f"M8-Nah-{i:03d}","book":"Nah","model_id":"M8_fable","chunk_index_in_book":i,
         "span":f"Nah.{a[0]}.{a[1]}-Nah.{b[0]}.{b[1]}",
         "boundary_rationale":expand(R['rationale'])+msent,
         "boundary_evidence_refs":[ev(x) for x in R['evidence']],
         "strongest_rejected_alternative":expand(R['alt']),
         "literature_type_guess":expand(R['lit']),
         "unit_type":R['unit_type'],"confidence":R['confidence'],
         "parent_collection":expand(PARENTS[R['parent']]),
         "observed_substrate_signals":sig,
         "device_notes":expand(R['device']).replace("@@STATS@@",STATS),
         "strong_or_hebrew_tags_used":[tag(x) for x in R['tags']],
         "wj_or_red_letter_considered":False,"frontier_flag_considered":True,
         "non_authorizing":True,"review_status":"lean_v1_candidate (review record: review.json, confirm.json, receipts/Nah_lean_close.json)",
         "candidate_hold_state":None,"candidate_hold_basis":None,
         "writer_part":"W1","writer_decision_id":f"W1-{i}","writer_attempt_id":"nah_writer_a1","language":"H",
         "continuation":R.get('continuation',False),"writer_model":"claude-fable-5-2"}
    rows.append(row)
if prev_end!=order[-1]: ERR.append('does not reach book end')
# ---- lints on the finished rows
def toks(s): return re.findall(r"[a-z’]+",s.lower().replace("'"," "))
webgrams={}
for c in order:
    t=toks(V[c]['web'])
    for j in range(len(t)-4): webgrams.setdefault(tuple(t[j:j+5]),c)
NREC=0
ZREF=re.compile(r"\d+:\d+(?:-\d+(?::\d+)?)? \(MT [^)]*\)")
for row in rows:
    blob=json.dumps(row,ensure_ascii=False)
    for f,s in [(f,row[f]) for f in ('boundary_rationale','strongest_rejected_alternative','device_notes','literature_type_guess','parent_collection')]+[(f,x) for f in ('boundary_evidence_refs','observed_substrate_signals','strong_or_hebrew_tags_used') for x in row[f]]:
        un=re.sub(r"“[^”]*”"," | ",s)
        for seg in un.split('|'):
            t=toks(seg)
            for j in range(len(t)-4):
                if tuple(t[j:j+5]) in webgrams:
                    ERR.append(f"{row['span']} {f}: unquoted run {' '.join(t[j:j+5])!r} (WEB {webgrams[tuple(t[j:j+5])]})")
        # dual numbering inside the zone: every bare reference to WEB 1:15 or WEB 2:x (or a range ending there) must carry both numbers
        z=ZREF.sub(' ',s)
        z=re.sub(r"\((?:MT|WEB) [^)]*?[;)]"," ",z)
        z=re.sub(r"^(?:MT|WEB) \d+:\d+; "," ",z)
        z=re.sub(r"(?:web|oshb):[A-Za-z0-9]+\.\d+\.\d+"," ",z)
        z=re.sub(r"WEB 1:15 = MT 2:1|WEB 2:1-13 = MT 2:2-14"," ",z)
        for m in re.finditer(r"(?<![\d:.])(1:15|2:\d+|1:\d+-15)(?!\d)",z):
            ERR.append(f"{row['span']} {f}: zone reference without both numbers: ...{z[max(0,m.start()-40):m.end()+20]}...")
    for m in re.finditer(r"“([^”]*)” \(web:([A-Za-z0-9]+)\.(\d+)\.(\d+)\)",blob):
        c=(int(m.group(3)),int(m.group(4))); NREC+=1
        src=V[c]['web'] if m.group(2)=='Nah' else xw(m.group(2))[c]
        if m.group(1) not in src: ERR.append('recheck web fail '+m.group(0))
    for m in re.finditer(r"([֐-׿][֐-׿ ־]*[֐-׿]) \(oshb:([A-Za-z0-9]+)\.(\d+)\.(\d+)(, qere note)?",blob):
        c=(int(m.group(3)),int(m.group(4))); NREC+=1
        if m.group(2)=='Nah':
            if m.group(5): ok=[x['t'] for x in MO[c]['qere']]==[m.group(1)]
            else: ok=m.group(1) in V[MT2WEB[c]]['heb'] and m.group(1) in MO[c]['line']
        else: ok=m.group(1) in xo(m.group(2))[c]['line']
        if not ok: ERR.append('recheck heb fail '+m.group(0))
    for t in row['strong_or_hebrew_tags_used']:
        m=re.match(r"oshb:Nah\.(\d+)\.(\d+) ([^(]+) \(",t); NREC+=1
        if not m or m.group(3) not in V[MT2WEB[(int(m.group(1)),int(m.group(2)))]]['heb']: ERR.append('recheck tag fail '+t)
    n1=len(re.findall(r"“",blob)); n2=len(re.findall(r"“[^”]*” \(web:[A-Za-z0-9]+\.",blob))
    if n1!=n2: ERR.append(f"{row['span']}: curly quote not followed by web cite ({n1} vs {n2})")
    for kf in ('boundary_rationale','strongest_rejected_alternative','device_notes'):
        if not re.search(r'\b(EXTRACTED|MEASURED|INFERRED|ASSUMED|REPORTED|UNAVAILABLE)\b',row[kf]): ERR.append(f"{row['span']} {kf}: no tier word")
    if not re.search(r'[֐-׿]',row['strongest_rejected_alternative']+row['boundary_rationale']): ERR.append(f"{row['span']}: no Hebrew")
if ERR:
    print('\n'.join(ERR)); print(f"REFUSED: {len(ERR)} errors"); sys.exit(1)
if '--dry' not in sys.argv:
    with open(OUT,'w',encoding='utf-8') as f:
        for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(f"wrote {len(rows)} rows; quotations verified at build: {NQ}; re-checked in the finished rows: {NREC}")
for r in rows: print(r['span'],r['unit_type'],r['confidence'],len(r['boundary_rationale']),len(r['strongest_rejected_alternative']),len(r['device_notes']))
