import subprocess,sys,re,os
os.environ['PYTHONDONTWRITEBYTECODE']='1'; os.environ['PYTHONUTF8']='1'
L=r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\lexical\lexical_layer.py'
for v in sys.argv[1:]:
    p=subprocess.run(['python','-B',L,'--book','Heb','verse',v],capture_output=True,text=True,encoding='utf-8')
    sec=''
    out=[]
    for l in p.stdout.split('\n'):
        if l.startswith('== '): sec=l.split(':')[0][3:]; out.append('  ['+sec+']'); continue
        m=re.match(r'\[(\d+)\] (\S+) \| lemma (\S+).*?strongs (\S+).*? \| (\S+) = (.*?)\[',l)
        if m and sec.startswith('rp'):
            i,w,lem,st,code,dec=m.groups(); out.append(' %s %s %s %s %s'%(i,w,lem,st,code))
        elif m and sec.startswith('sbl'):
            i,w,lem,st,code,dec=m.groups(); out.append(' %s %s %s %s'%(i,w,lem,code))
    print(v,' '.join(o.strip() if o.startswith(' ') and False else o for o in out)[:3500])
