# runs the two permitted lexical_layer.py commands, saves output in work/, prints compact lines
import subprocess,sys,re,os
L='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Matt/lexical/lexical_layer.py'
def run(cmd,arg):
    fn=('v_' if cmd=='verse' else 'l_')+arg.replace('.','_')+'.txt'
    if not os.path.exists(fn):
        o=subprocess.run([sys.executable,'-I','-X','utf8','-B',L,cmd,'--book','Matt',arg],capture_output=True)
        open(fn,'wb').write(o.stdout+o.stderr)
    return open(fn,encoding='utf-8').read()
if __name__=='__main__':
    mode=sys.argv[1]
    for a in sys.argv[2:]:
        t=run(mode,a)
        if mode=='verse':
            print('##',a); out=[]; 
            for l in t.split('\n'):
                if l.startswith('== '): 
                    if out: print('  '.join(out)); out=[]
                    out=[l[3:6]+':']
                m=re.match(r'\[\d+\] (\S+) \| lemma (\S+).*?strongs (\S+).*?\] \| (\S+)',l)
                if m: out.append('%s{%s %s}'%(m[1],m[3],m[4]))
            print('  '.join(out))
