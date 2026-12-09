import re, unicodedata
P='/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Hos/Hos_work.txt'
def load():
    V=[];cur=None
    for line in open(P,encoding='utf-8'):
        m=re.match(r'^Hos\.(\d+)\.(\d+)\s+\[MT (\d+):(\d+)\]\s+WEB: (.*)$',line.rstrip('\n'))
        if m:
            cur=dict(w=(int(m[1]),int(m[2])),mt=(int(m[3]),int(m[4])),raw=m[5],heb='',mark=None);V.append(cur);continue
        m=re.match(r'^\s+MT: (.*)$',line.rstrip('\n'))
        if m and cur:
            h=m[1]
            mm=re.search(r'<<(PETUHA|SETUMA) .>>',h)
            if mm: cur['mark']=mm[1].lower(); h=h[:mm.start()]
            cur['heb']=h.strip()
    for v in V:
        r=v['raw']
        lead=re.match(r'^\{([^}]*)\}',r)
        v['lead']=lead[1] if lead else ''
        t=re.sub(r'\{[^}]*\}','',r); t=re.sub(r'\[fn [^\]]*\]','',t); v['inner']=re.findall(r'/(\w+)/',t)
        t=re.sub(r'/\w+/',' ',t); v['web']=' '.join(t.split())
    return V
if __name__=='__main__':
    V=load(); print(len(V))
    depth=0
    for i,v in enumerate(V):
        for ch in v['web']:
            if ch=='“': depth+=1
            elif ch=='”': depth-=1
        nxt=V[i+1]['web'][:1] if i+1<len(V) else ''
        unp=[t for t in re.split(r'[ ־]',v['heb']) if t and not any(unicodedata.combining(c) or 0x5B0<=ord(c)<=0x5C7 for c in t) and re.search('[א-ת]',t)]
        print(v['w'],'mt',v['mt'],'depth',depth,'next“' if nxt=='“' else '', v['mark'] or '', 'lead:'+v['lead'], 'end:'+v['web'][-12:], 'UNPOINTED:'+','.join(unp) if unp else '')
