import re,sys
W=sys.argv[1]
def load(r):
    d={};k=None
    for l in open(f'{W}/lex/v{r}.txt',encoding='utf-8'):
        m=re.match(r'== (\w+):',l)
        if m: k=m.group(1); d[k]=[]; continue
        m=re.match(r'\[(\d+)\] (\S+) \| lemma (\S+).*?\| strongs (\S+) \[(\w+).*?\] \| (.*)$',l)
        if m: d[k].append((m.group(2),m.group(4),m.group(5),m.group(6)))
        elif re.match(r'\[\d+\]',l): d[k].append((l.strip()[:150],'?','?','?'))
    return d
if __name__=='__main__':
    for r in sys.argv[2:]:
        d=load(r); print('##',r,{k:len(v) for k,v in d.items()})
        print('  '+' | '.join(f"{w} {s} {p.split(' = ')[0]}" for w,s,t,p in d['rp']))
