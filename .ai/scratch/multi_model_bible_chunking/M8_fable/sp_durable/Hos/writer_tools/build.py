import sys,re,json,unicodedata
sys.path.insert(0,'/tmp/hosw')
from parse import load
import rows_b
ROWS=rows_b.ROWS
OUT='/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Hos/rows.jsonl'
V=load(); K=[v['w'] for v in V]; IDX={k:i for i,k in enumerate(K)}; BY={v['w']:v for v in V}
def key(s): c,v=s.split('.'); return (int(c),int(v))
def inzone(k): return BY[k]['mt']!=k
def r1(k):
    m=BY[k]['mt']; s=f"{k[0]}:{k[1]}"
    return s+(f" (MT {m[0]}:{m[1]})" if m!=k else "")
# ---------- Hebrew slicing ----------
def strip_map(h):
    out=[];mp=[]
    for i,c in enumerate(h):
        if unicodedata.category(c)=='Mn': continue
        if c in '־׀': c=' '
        if c==' ' and out and out[-1]==' ': continue
        out.append(c); mp.append(i)
    return ''.join(out),mp
NH=0;NW=0
def heb(k,cons):
    global NH
    h=BY[k]['heb']; s,mp=strip_map(h)
    cons=' '.join(cons.split())
    hits=[m.start() for m in re.finditer(r'(?<![א-ת])'+re.escape(cons)+r'(?![א-ת])',s)]
    if not hits: raise SystemExit(f"HEB MISS {k} {cons!r} in {s!r}")
    a=hits[0]; b=a+len(cons)-1
    i0=mp[a]; i1=mp[b]+1
    while i1<len(h) and unicodedata.category(h[i1])=='Mn': i1+=1
    sl=h[i0:i1]
    assert strip_map(sl)[0].strip()==cons,(sl,cons)
    NH+=1
    return sl
def web(k,ph):
    global NW
    if ph not in BY[k]['web']: raise SystemExit(f"WEB MISS {k} {ph!r} in {BY[k]['web']!r}")
    NW+=1; return ph
def oshb(k): m=BY[k]['mt']; return f"oshb:Hos.{m[0]}.{m[1]}"
# ---------- dual numbering of bare refs ----------
REF=re.compile(r'(?<![\w:.|])(\d{1,2}):(\d{1,2})(?:-(?:(\d{1,2}):)?(\d{1,2}))?(?![\d:])')
def dual(t):
    def f(m):
        pre=t[max(0,m.start()-4):m.start()]
        if pre.endswith('MT ') or pre.endswith('WEB '): return m.group(0)
        if t[m.end():m.end()+4]==' (MT': return m.group(0)
        a=(int(m[1]),int(m[2]))
        if a not in BY: raise SystemExit(f"bad ref {m.group(0)} in {t[:60]}")
        if m[4]:
            b=(int(m[3]) if m[3] else a[0], int(m[4]))
            if b not in BY: raise SystemExit(f"bad ref {m.group(0)}")
        else: b=None
        if not(inzone(a) or (b and inzone(b))): return m.group(0)
        ma=BY[a]['mt']
        if b:
            mb=BY[b]['mt']
            mt=f"{ma[0]}:{ma[1]}-"+(f"{mb[1]}" if mb[0]==ma[0] else f"{mb[0]}:{mb[1]}")
        else: mt=f"{ma[0]}:{ma[1]}"
        return f"{m.group(0)} (MT {mt})"
    return REF.sub(f,t)
TOK=re.compile(r'\{([hwqr])\|([^|}]+)(?:\|([^}]*))?\}')
def render(t):
    t=dual(t)
    def f(m):
        typ,k,arg=m[1],key(m[2]),m[3]
        if typ=='h': return f"{heb(k,arg)} ({oshb(k)})"
        if typ=='w': return f"“{web(k,arg)}” (web:Hos.{k[0]}.{k[1]})"
        if typ=='q': return f"“{web(k,arg)}”"
        if typ=='r': return r1(k)
    out=TOK.sub(f,t)
    assert '{' not in out and '}' not in out, out
    return out
# ---------- auto signals ----------
def qstate():
    st={};last=None
    for v in V:
        for ch in v['web']:
            if ch in '“”': last=ch
        st[v['w']]=(last=='“')
    return st
QS=qstate()
def layout(k):
    l=BY[k]['lead']; parts=[]
    if '¶b' in l: parts.append('\\b')
    m=re.search(r'\[chapter (\d+)\]',l)
    if m: parts.append(f'chapter {m[1]}')
    if '¶p' in l: parts.append('\\p')
    return parts
out=[];allk=[]
fixes=[("MT 2:8, 2:11, 2:16 and 13:3","MT 2:8, MT 2:11, MT 2:16 and MT 13:3"),("MT 1:5, 2:18, 2:20, 2:23","MT 1:5, MT 2:18, MT 2:20, MT 2:23"),("MT 2:15, 2:18, 2:23, 11:11","MT 2:15, MT 2:18, MT 2:23, MT 11:11"),("MT 2:8, 2:11, 2:16, 13:3","MT 2:8, MT 2:11, MT 2:16, MT 13:3"),("MT 12:10 (= WEB 12:9) and 13:4","MT 12:10 (= WEB 12:9) and MT 13:4")]
def fx(t):
    for a,b in fixes: t=t.replace(a,b)
    return t
for n,r in enumerate(ROWS,1):
    a,b=key(r['a']),key(r['b']); ia,ib=IDX[a],IDX[b]
    allk+=K[ia:ib+1]
    # marks
    if ia==0: front="front seam, book onset"
    else:
        p=V[ia-1]; front=f"front seam, {p['mark']} after {r1(p['w'])}" if p['mark'] else f"front seam, no mark after {r1(p['w'])}"
    inter=[f"{v['mark']} after {r1(v['w'])}" for v in V[ia:ib] if v['mark']]
    e=V[ib]
    if ib==len(V)-1: end="end seam, end of book"+(f" ({e['mark']} after {r1(b)})" if e['mark'] else " (no mark after the last verse)")
    else: end=f"end seam, {e['mark']} after {r1(b)}" if e['mark'] else f"end seam, no mark after {r1(b)}"
    marksent=f" Received Hebrew paragraph layer (EXTRACTED from the mark column of the working view): {front}; interior, {', '.join(inter) if inter else 'none'}; {end}."
    sig=[render(fx(s)) for s in r['sig']]
    sig.append("MT "+front); 
    for x in inter: sig.append("MT interior mark: "+x)
    sig.append("MT "+end)
    lay=layout(a)
    if lay and not any(s.startswith('WEB') and f"before {a[0]}:{a[1]}" in s for s in sig) and not any(f"at {a[0]}:{a[1]}" in s and s.startswith('WEB') for s in sig):
        sig.append("WEB layout at onset: "+" + ".join(lay)+f" before {r1(a)}")
    elif not lay: sig.append(f"WEB layout at onset: no break before {r1(a)}")
    if ib<len(V)-1 and QS[b] and not V[ib+1]['web'].startswith('“'):
        sig.append(f"WEB speech mark open across end seam ({r1(b)} / {r1(K[ib+1])}), not reopened: translation layout")
    refs=[]
    for typ,k,note in r['refs']:
        k=key(k); note=render(fx(note))
        if typ=='w': refs.append(f"web:Hos.{k[0]}.{k[1]} ({note})")
        else: refs.append(f"{oshb(k)} ({note}"+(f"; = WEB {k[0]}:{k[1]})" if inzone(k) else ")"))
    tags=[]
    for k,cons,gl in r['tags']:
        k=key(k); tags.append(f"{oshb(k)} {heb(k,cons)} ({gl}"+(f"; = WEB {k[0]}:{k[1]})" if inzone(k) else ")"))
    row={"decision_id":f"M8-Hos-{n:03d}","book":"Hos","model_id":"M8_fable","chunk_index_in_book":n,
     "span":f"Hos.{a[0]}.{a[1]}-Hos.{b[0]}.{b[1]}",
     "boundary_rationale":render(fx(r['rat']))+marksent,
     "boundary_evidence_refs":refs,
     "strongest_rejected_alternative":render(fx(r['alt'])),
     "literature_type_guess":r['lit'],"unit_type":r['ut'],"confidence":r['conf'],"parent_collection":r['parent'],
     "observed_substrate_signals":sig,"device_notes":render(fx(r['dev'])),
     "strong_or_hebrew_tags_used":tags,"wj_or_red_letter_considered":False,"frontier_flag_considered":r['frontier'],
     "non_authorizing":True,"review_status":"writer_draft","candidate_hold_state":None,"candidate_hold_basis":None,
     "writer_part":"W1","writer_decision_id":f"W1-{n}","writer_attempt_id":"hos_writer_a1","language":"H"}
    for f in ("boundary_rationale","device_notes"):
        assert 'continuation' not in row[f].lower(),(n,f)
    out.append(row)
assert allk==K,"tiling"
with open(OUT,'w',encoding='utf-8') as fh:
    for row in out: fh.write(json.dumps(row,ensure_ascii=False)+"\n")
print("rows",len(out),"hebrew slices verified",NH,"web quotes verified",NW)
from collections import Counter
print(Counter(r['unit_type'] for r in out)); print(Counter(r['confidence'] for r in out)); print(Counter(r['parent_collection'] for r in out))
