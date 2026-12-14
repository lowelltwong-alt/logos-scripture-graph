import re
P='/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Zech/Zech_work.txt'
V={}; order=[]
cur=None
for ln in open(P,encoding='utf-8').read().split('\n'):
    m=re.match(r'^Zech\.(\d+)\.(\d+)\s+\[MT (\d+):(\d+)\]\s+WEB: (.*)$',ln)
    if m:
        cur=(int(m[1]),int(m[2])); order.append(cur)
        raw=m[5]; lay=''
        ml=re.match(r'^\{([^}]*)\}\s*(.*)$',raw)
        if ml: lay,raw=ml[1],ml[2]
        txt=re.sub(r'\s*\[fn [^\]]*\]','',raw)
        lines=[x.strip() for x in re.split(r'/(?:q\d|p|b)/',txt)]
        txt=re.sub(r'\s*/(?:q\d|p)/\s*',' ',txt)
        txt=' '.join(txt.split())
        V[cur]={'mt':(int(m[3]),int(m[4])),'layout':lay,'web':txt,'webraw':raw,'lines':lines}
        continue
    m=re.match(r'^\s+MT: (.*)$',ln)
    if m and cur:
        h=m[1]; mark=None
        mm=re.search(r'<<(PETUHA|SETUMA) .>>',h)
        if mm: mark=mm[1].lower(); h=h[:mm.start()]
        h=h.strip()
        V[cur]['heb']=h; V[cur]['mark']=mark; V[cur]['tok']=h.rstrip('׃').split(' ')
def k(s):
    c,v=s.split('.'); return (int(c),int(v))
ZONE={c for c in order if V[c]['mt']!=c}
