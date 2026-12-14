#!/usr/bin/env python3
"""Jonah writer (jonah_writer_opus_a1) generator, adapted from the Obadiah writer's build.py.
Every WEB quotation is verified as an exact substring of the normalised WEB verse (Jonah_work.txt,
inline poetry marks /q1/ /q2/ /p/ removed; Joel from the raw WEB zip); every Hebrew citation is sliced
by token index from the MT line of Jonah_work.txt (Joel from the pinned OSHB XML), never typed.
Inside the versification zone (WEB 1:17 = MT 2:1; WEB 2:1-10 = MT 2:2-11) every inline cite and every
prose reference carries both numbers, and a lint refuses a bare zone reference. Refuses to write on
any failure."""
import json, re, sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from src import V, order, k
from oshbsrc import load
from rows_data import ROWS, PARENTS, SRC_TEXT
sys.path.insert(0,'/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/checks')
import lean_quality_check as q
OUT=os.path.join(os.path.dirname(HERE),'rows.jsonl')
if len(sys.argv)>1: OUT=sys.argv[1]
XW={'Joel':q.web_verses('JOL')}; XO={'Joel':load('Joel')}
ERR=[]; NQ={'w':0,'h':0,'xw':0,'xh':0}
def inzone(c): return V[c]['mt']!=c
def cv(c): return f"{c[0]}:{c[1]}"
def mtcv(c): m=V[c]['mt']; return f"{m[0]}:{m[1]}"
def dual(c): return f"{cv(c)} (MT {mtcv(c)})" if inzone(c) else cv(c)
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
    if t and (t[0]=='׀' or t[-1]=='׀'): ERR.append(f"heb slice starts/ends on paseq {c} {sl}")
    NQ['h']+=1; return s
def oshb(c):
    m=V[c]['mt']; s=f"oshb:Jonah.{m[0]}.{m[1]}"
    return s+(f", WEB {cv(c)}" if inzone(c) else "")
def webr(c): return f"web:Jonah.{c[0]}.{c[1]}"+(f", MT {mtcv(c)}" if inzone(c) else "")
def rng(a,b):
    if '.' not in b: b=a.split('.')[0]+'.'+b
    ca,cb=k(a),k(b)
    if ca[0]==cb[0]: w=f"{ca[0]}:{ca[1]}-{cb[1]}"
    else: w=f"{cv(ca)}-{cv(cb)}"
    if not (inzone(ca) or inzone(cb)): return w
    ma,mb=V[ca]['mt'],V[cb]['mt']
    m=f"{ma[0]}:{ma[1]}-{mb[1]}" if ma[0]==mb[0] else f"{ma[0]}:{ma[1]}-{mb[0]}:{mb[1]}"
    return f"{w} (MT {m})"
def expand(s):
    def sub(m):
        kind,arg=m.group(1),m.group(2); p=arg.split('|')
        if kind=='r':
            if '-' in p[0]:
                a,b=p[0].split('-'); return rng(a,b)
            return dual(k(p[0]))
        if kind in ('xw','xh'):
            bk,ref=p[0].split(' '); c=k(ref)
            if kind=='xw':
                if p[1] not in XW[bk][c]: ERR.append(f"{bk} WEB quote not in {c}: {p[1]!r}")
                NQ['xw']+=1; return f"“{p[1]}” (web:{bk}.{c[0]}.{c[1]})"
            a,b=[int(x) for x in p[1].split(':')]; t=XO[bk][c]['tok'][a:b]; s=' '.join(t)
            if not t or s not in XO[bk][c]['line']: ERR.append(f"bad {bk} heb slice {c}")
            NQ['xh']+=1; return f"{s} (oshb:{bk}.{c[0]}.{c[1]})"
        c=k(p[0])
        if kind=='w': return f"“{web(c,p[1])}” ({webr(c)})"
        if kind=='h': return f"{heb(c,p[1])} ({oshb(c)})"
        if kind=='hw': return f"{heb(c,p[1])} ({oshb(c)}), “{web(c,p[2])}” ({webr(c)})"
        ERR.append('bad kind '+kind); return ''
    out=re.sub(r"\{(hw|h|w|r|xw|xh) ([^{}]*)\}",sub,s)
    if '{' in out or '}' in out: ERR.append('unexpanded: '+out[:80])
    return out
def ev(item):
    kind,ref,note=item; note=expand(note)
    if ' ' in ref:
        bk,r=ref.split(' '); c=k(r); return f"{'web' if kind=='w' else 'oshb'}:{bk}.{c[0]}.{c[1]} ({note})"
    c=k(ref)
    if kind=='w': base=f"web:Jonah.{c[0]}.{c[1]}"
    else: m=V[c]['mt']; base=f"oshb:Jonah.{m[0]}.{m[1]}"
    z=f"WEB {cv(c)} = MT {mtcv(c)}; " if inzone(c) else ""
    return f"{base} ({z}{note})"
def tag(item):
    ref,sl,gloss=item; c=k(ref); m=V[c]['mt']
    z=f"WEB {cv(c)} = MT {mtcv(c)}; " if inzone(c) else ""
    return f"oshb:Jonah.{m[0]}.{m[1]} {heb(c,sl)} ({z}{gloss})"
def markname(c): return f"{V[c]['mark']} after {dual(c)}"
def marks(a,b):
    ia,ib=order.index(a),order.index(b)
    if ia==0: front="book onset"
    else:
        p=order[ia-1]; front=markname(p) if V[p]['mark'] else f"no mark after {dual(p)}"
    inter=[markname(c) for c in order[ia:ib] if V[c]['mark']]
    end=markname(b) if V[b]['mark'] else f"no mark after {dual(b)}"
    if ib==len(order)-1: end+=" (book end)"
    return front,inter,end
def layout(c):
    l=V[c]['layout'].replace('¶','\\')
    return f"WEB layout at onset: {l} before {dual(c)}" if l else f"WEB layout at onset: no layout mark before {dual(c)}"
def qdepth():
    """Depth of WEB double quotation at verse end. An opening mark at the head of a verse while a
    quotation is already open is WEB's paragraph-continuation mark and does not deepen the quotation."""
    d=0; out={}
    for c in order:
        t=V[c]['web']; o=t.count('“'); cl=t.count('”')
        if t.startswith('“') and d>0: o-=1
        d+=o-cl; out[c]=d
    return out
QD=qdepth()
def lst(xs):
    xs=list(xs)
    if not xs: return 'none'
    if len(xs)==1: return xs[0]
    return ', '.join(xs[:-1])+' and '+xs[-1]
def bookstats():
    ends=[k(R['b']) for R in ROWS[:-1]]; onsets=[k(R['a']) for R in ROWS[1:]]
    marked=[c for c in order if V[c]['mark']]
    seam_m=[c for c in marked if c in ends]; int_m=[c for c in marked if c not in ends and c!=order[-1]]
    pv=[c for c in order if '¶p' in V[c]['layout']]
    p_on=[c for c in pv if c in onsets]; p_in=[c for c in pv if c not in onsets and c!=order[0]]
    nop=[c for c in onsets if '¶p' not in V[c]['layout']]
    poet=[c for c in order if '¶q' in V[c]['layout'] or V[c]['inline'] and any(x.startswith('q') for x in V[c]['inline'])]
    sb=[c for c in order if '¶b' in V[c]['layout']]
    qo=[c for c in ends if QD[c]>0]
    s=("Book-level check of the received layers against the seams of this draft (MEASURED by the generator, writer_tools/build.py, from the working view; layer facts re-checked by writer_tools/check_claims.py): "
       f"the Hebrew layer has {len(marked)} paragraph marks in Jonah, {lst(markname(c) for c in marked)}. "
       f"Of these, {len(seam_m)} falls at a seam of this draft ({lst(dual(c) for c in seam_m)}) and {len(int_m)} fall inside units ({lst(dual(c) for c in int_m)}); each is argued in its row. "
       f"WEB begins a paragraph (\\p) at the head of {len(pv)} verses, {lst(dual(c) for c in pv)}; it sets {rng(cv(poet[0]).replace(':','.'),cv(poet[-1]).replace(':','.'))} as poetry lines, with one stanza break (\\b) before {lst(dual(c) for c in sb)}. "
       f"Of the {len(onsets)} unit onsets after 1:1 in this draft, {len(p_on)} carry a WEB paragraph opening ({lst(dual(c) for c in p_on)})"
       +(f" and {len(nop)} do not ({lst(dual(c) for c in nop)}); " if nop else "; ")
       +f"{len(p_in)} WEB paragraph openings fall inside units ({lst(dual(c) for c in p_in)}), so WEB paragraphing is much finer than this draft and does not decide its seams. "
       +f"{len(qo)} of the {len(ends)} seams between units fall inside an open WEB quotation. "
       "The seams of this draft are argued from formulas, agents, scene, speech turns and repeated words (INFERRED), with the received marks disclosed in every row.")
    return s
STATS=bookstats()
rows=[]
src_text=SRC_TEXT+open(os.path.join(HERE,'rows_data.py'),encoding='utf-8').read()
if re.search(r'[֐-׿]',src_text): ERR.append('hand-typed Hebrew in row sources')
if re.search(r'[“”]',src_text): ERR.append('hand-typed curly double quote in row sources')
prev_end=None
FIELDS=["decision_id","book","model_id","chunk_index_in_book","span","boundary_rationale","boundary_evidence_refs","strongest_rejected_alternative","literature_type_guess","unit_type","confidence","parent_collection","observed_substrate_signals","device_notes","strong_or_hebrew_tags_used","wj_or_red_letter_considered","frontier_flag_considered","non_authorizing","review_status","candidate_hold_state","candidate_hold_basis","writer_part","writer_decision_id","writer_attempt_id","language","continuation","writer_model"]
obad_keys=list(json.loads(open('/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Obad/chunks.jsonl',encoding='utf-8').readline()).keys())
if obad_keys!=FIELDS: ERR.append('field order differs from Obadiah')
for i,R in enumerate(ROWS,1):
    a,b=k(R['a']),k(R['b'])
    if (prev_end is None and a!=order[0]) or (prev_end is not None and order.index(a)!=order.index(prev_end)+1): ERR.append(f"gap before {a}")
    prev_end=b
    front,inter,end=marks(a,b)
    msent=(" Received Hebrew paragraph layer (EXTRACTED from the mark column of the working view; a mark divides the verse it is recorded on from the next): "
           f"front seam, {front}; interior, {'; '.join(inter) if inter else 'none'}; end seam, {end}.")
    sig=[expand(s) for s in R['signals']]
    sig.append(f"MT front seam, {front}")
    for x in inter: sig.append(f"MT interior mark: {x}")
    sig.append(f"MT end seam, {end}")
    sig.append(layout(a))
    for c in order[order.index(a)+1:order.index(b)+1]:
        if '¶p' in V[c]['layout']: sig.append(f"WEB interior paragraph opening before {dual(c)}")
        if '¶b' in V[c]['layout']: sig.append(f"WEB interior stanza break before {dual(c)}")
    sig.append(f"WEB quotation {'open' if QD[b]>0 else 'closed'} at the end of {dual(b)}")
    row={"decision_id":f"M8-Jonah-{i:03d}","book":"Jonah","model_id":"M8_fable","chunk_index_in_book":i,
         "span":f"Jonah.{a[0]}.{a[1]}-Jonah.{b[0]}.{b[1]}",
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
         "writer_part":"W1","writer_decision_id":f"W1-{i}","writer_attempt_id":"jonah_writer_opus_a1","language":"H",
         "continuation":R.get('continuation',False),"writer_model":"claude-opus-5-5"}
    if list(row)!=FIELDS: ERR.append('row field order')
    if QD[b]>0 and i<len(ROWS): ERR.append(f"{row['span']} ends inside an open WEB quotation")
    rows.append(row)
if prev_end!=order[-1]: ERR.append('does not reach book end')
# ---- lints on the finished rows
def toks(s): return re.findall(r"[a-z’]+",s.lower().replace("'"," "))
webgrams={}
for c in order:
    t=toks(V[c]['web'])
    for j in range(len(t)-4): webgrams.setdefault(tuple(t[j:j+5]),c)
ZONE={cv(c) for c in order if inzone(c)}
REFRE=re.compile(r"(?<![\d:.\w])(\d+):(\d+)(?:-(?:(\d+):)?(\d+))?(?![\d:])")
NREC=0
PROSE=('boundary_rationale','strongest_rejected_alternative','device_notes','literature_type_guess','parent_collection')
for row in rows:
    blob=json.dumps(row,ensure_ascii=False)
    fields=[(f,row[f]) for f in PROSE]+[(f,x) for f in ('boundary_evidence_refs','observed_substrate_signals','strong_or_hebrew_tags_used') for x in row[f]]
    for f,s in fields:
        un=re.sub(r"“[^”]*”"," | ",s)
        for seg in un.split('|'):
            t=toks(seg)
            for j in range(len(t)-4):
                if tuple(t[j:j+5]) in webgrams:
                    ERR.append(f"{row['span']} {f}: unquoted run {' '.join(t[j:j+5])!r} (WEB {webgrams[tuple(t[j:j+5])]})")
        # dual-numbering lint: a WEB-numbered zone reference must be followed by its MT number
        for m in REFRE.finditer(s):
            pre=s[max(0,m.start()-4):m.start()]
            if pre.endswith('MT ') or pre.endswith('WEB ') or pre.endswith('Jer ') or 'Joel' in s[max(0,m.start()-6):m.start()]: continue
            c1=f"{m.group(1)}:{m.group(2)}"
            c2=f"{m.group(3) or m.group(1)}:{m.group(4)}" if m.group(4) else c1
            if (c1 in ZONE or c2 in ZONE) and not s[m.end():].startswith(' (MT'):
                ERR.append(f"{row['span']} {f}: zone reference without MT number: {s[max(0,m.start()-30):m.end()+12]!r}")
    for m in re.finditer(r"“([^”]*)” \(web:(Jonah|Joel)\.(\d+)\.(\d+)",blob):
        c=(int(m.group(3)),int(m.group(4))); NREC+=1
        src=V[c]['web'] if m.group(2)=='Jonah' else XW['Joel'][c]
        if m.group(1) not in src: ERR.append('recheck web fail '+m.group(0))
    for m in re.finditer(r"([֐-׿][֐-׿ ־׀]*[֐-׿]) \(oshb:(Jonah|Joel)\.(\d+)\.(\d+)",blob):
        c=(int(m.group(3)),int(m.group(4))); NREC+=1
        if m.group(2)=='Jonah':
            w=[x for x in order if V[x]['mt']==c][0]; src=V[w]['heb']
        else: src=XO['Joel'][c]['line']
        if m.group(1) not in src: ERR.append('recheck heb fail '+m.group(0))
    for t in row['strong_or_hebrew_tags_used']:
        m=re.match(r"oshb:Jonah\.(\d+)\.(\d+) ([^(]+) \(",t); NREC+=1
        w=[x for x in order if m and V[x]['mt']==(int(m.group(1)),int(m.group(2)))]
        if not m or not w or m.group(3) not in V[w[0]]['heb']: ERR.append('recheck tag fail '+t)
    n1=len(re.findall(r"“",blob)); n2=len(re.findall(r"“[^”]*” \(web:(?:Jonah|Joel)",blob))
    if n1!=n2: ERR.append(f"{row['span']}: curly quote not followed by web cite ({n1} vs {n2})")
    for kf in ('boundary_rationale','strongest_rejected_alternative','device_notes'):
        if not re.search(r'\b(EXTRACTED|MEASURED|INFERRED|ASSUMED|REPORTED|UNAVAILABLE)\b',row[kf]): ERR.append(f"{row['span']} {kf}: no tier word")
    if 'continuation' in (row['boundary_rationale']+row['device_notes']).lower() and not row['continuation']:
        ERR.append(f"{row['span']}: the word 'continuation' in prose would mark the row as a flagged continuation")
if ERR:
    print('\n'.join(ERR)); print(f"REFUSED: {len(ERR)} errors"); sys.exit(1)
with open(OUT,'w',encoding='utf-8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(f"wrote {len(rows)} rows to {OUT}; quotations verified at build: {NQ}; re-checked in the finished rows: {NREC}")
for r in rows: print(r['span'],r['unit_type'],r['confidence'],len(r['boundary_rationale']))
