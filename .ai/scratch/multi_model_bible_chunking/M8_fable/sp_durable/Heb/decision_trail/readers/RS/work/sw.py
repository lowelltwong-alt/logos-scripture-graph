import subprocess,sys,re
L=r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\lexical\lexical_layer.py'
# usage: sw.py chap v1 v2 -> list RP words with code containing 1P
c=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3])
for v in range(a,b+1):
    p=subprocess.run(['python','-B',L,'--book','Heb','verse','Heb.%s.%d'%(c,v)],capture_output=True,text=True,encoding='utf-8')
    sec=''; hits=[]
    for l in p.stdout.split('\n'):
        if l.startswith('== '): sec=l[3:5]; continue
        m=re.match(r'\[(\d+)\] (\S+) \| .*? \| ([A-Z0-9\-]+) = ',l)
        if m and sec=='rp' and re.search(r'-1[PS]|-[A-Z0-9]+-1[SP]',m.group(3)) : hits.append(m.group(2)+' '+m.group(3))
    print(c+':'+str(v),hits)
