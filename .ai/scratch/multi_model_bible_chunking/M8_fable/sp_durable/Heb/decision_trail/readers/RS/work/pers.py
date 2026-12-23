import subprocess,re,sys
L=r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\lexical\lexical_layer.py'
def rpw(v):
    p=subprocess.run(['python','-B',L,'--book','Heb','verse',v],capture_output=True,text=True,encoding='utf-8')
    out=[];sec=''
    for l in p.stdout.split('\n'):
        if l.startswith('== '): sec=l[3:5]; continue
        m=re.match(r'\[(\d+)\] (\S+) \| .*? \| ([A-Z0-9\-]+) = ',l)
        if m and sec=='rp': out.append((m.group(2),m.group(3)))
    return out
c=sys.argv[1]
for v in range(int(sys.argv[2]),int(sys.argv[3])+1):
    h=[w+' '+k for w,k in rpw('Heb.%s.%d'%(c,v)) if re.search(r'-[12][SP]$',k) and not re.search(r'-2[A-Z]',k.split('-')[1] if False else '') or re.match(r'^[PS]-[12]',k)]
    print(c+':'+str(v),h)
