import json,re,sys
SP="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/"
def load(f):
    d={}
    for l in open(SP+f,encoding='utf8'):
        l=l.rstrip('\n')
        if '\t' in l:
            k,t=l.split('\t',1); d[k.replace('Heb.','')]=t
    return d
rp=load('Heb_rp.txt'); sbl=load('Heb_sbl.txt')
rows={}
for l in open(SP+'review/Heb_rows.v3.jsonl',encoding='utf8'):
    r=json.loads(l); rows[r['decision_id']]=r
def norm(s): return re.sub(r'\s+',' ',s.replace('⸀','').replace('⸂','').replace('⸃','').replace('ʼ','’'))
def run(ids):
    for i in ids:
        r=rows[i]
        for f,v in r.items():
            if not isinstance(v,str): v='\n'.join(map(str,v)) if isinstance(v,list) else str(v)
            v=re.sub(r'\s+',' ',v)
            for m in re.finditer(r'[“"]([^”"]+)[”"] \((rp|sbl):Heb\.(\d+\.\d+)\)',v):
                q,w,ref=m.groups(); src=(rp if w=='rp' else sbl).get(ref,'')
                ok=norm(q) in norm(src) or norm(q).replace('⸂','') in norm(src)
                if not ok: print(i,f,'QUOTE NOT FOUND',w,ref,repr(q))
        print(i,'quotes checked')
if __name__=='__main__': run(sys.argv[1:])
