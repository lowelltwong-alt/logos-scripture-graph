from common import *
c=json.load(open('glcache.json',encoding='utf-8'))
def info(g):
    l=c.get(g)
    if not l: return g+' ?'
    h=re.search(r"headwords \[(.*?)\]",l[0]); rp=[x for x in l if x.startswith('rp occ')]
    m=re.search(r': (\d+)\s+(.*)$',rp[0]) if rp else None
    refs=m.group(2).replace('Heb.','') if m else ''
    nt=[x for x in l if x.startswith('NT set A')]
    mt=re.search(r'total (\d+)',nt[0]).group(1) if nt else '?'
    return '%s %s rpHeb=%s [%s] NTA=%s'%(g,h.group(1) if h else '',m.group(1) if m else '?',refs[:110],mt)
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for i in range(a-1,b):
        r=rows[i]; txt=' '.join(v for v in r.values() if isinstance(v,str))
        gs=sorted(set(re.findall(r'\b(G\d{4})\b',txt)))
        print('== row',i+1)
        for g in gs: print('  ',info(g))
