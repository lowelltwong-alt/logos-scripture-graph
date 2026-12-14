import subprocess,sys,os
SP=r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable'
RC=SP+r'\Heb\p0_scripts\rc_view.py'
def run(m,i):
    return subprocess.run([sys.executable,'-B',RC,m,i],capture_output=True,text=True,encoding='utf-8',env=dict(os.environ,PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1')).stdout
def textcompact(t):
    out=[];span=[]
    for ln in t.split('\n'):
        if ln.startswith('  > '): span.append(ln); continue
        if span:
            out.append(span[0][:260]);
            if len(span)>2: out.append('  ...(%d span verses)'%(len(span)-2))
            if len(span)>1: out.append(span[-1][:260])
            span=[]
        out.append(ln[:200])
    return '\n'.join(out)
ids=sys.argv[1:]
for i in ids:
    parts=['#### '+i,'=TEXT',textcompact(run('text',i)),'=REASONS',run('reasons',i)]
    if '--nostory' not in sys.argv: pass
    open(i+'.txt','w',encoding='utf-8').write('\n'.join(parts))
    for m in ('reviewers','entry','story'):
        t=run(m,i)
        if m=='entry': t='\n'.join(l for l in t.split('\n') if not l.startswith('  positions[0].'))
        open(i+'.'+m+'.txt','w',encoding='utf-8').write(t)
    print(i,[os.path.getsize(i+s) for s in ('.txt','.reviewers.txt','.entry.txt','.story.txt')])
