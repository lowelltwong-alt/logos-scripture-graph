import sys
sys.dont_write_bytecode=True
H='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb'
sys.path.insert(0,H+'/tools')
import heb_lib as L
def rd(f): return dict(l.split('\t',1) for l in open(f'{H}/{f}',encoding='utf-8',newline='').read().split('\n') if '\t' in l)
for nm,d in (('RP',rd('Heb_rp.txt')),('SBL',rd('Heb_sbl.txt'))):
    G=lambda r,n:{tuple(x[i:i+n]) for x in [L.skeleton(d['Heb.'+r]).split()] for i in range(len(x)-n+1)}
    print('==',nm)
    vs=['3.%d'%i for i in range(1,20)]+['4.%d'%i for i in range(1,17)]+['5.11','2.17','2.18','10.23']
    for i,a in enumerate(vs):
        for b in vs[i+1:]:
            for n in (3,):
                s=G(a,n)&G(b,n)
                if s: print(a,b,n,len(s),' / '.join(' '.join(t) for t in sorted(s))[:150],'| 4g',len(G(a,4)&G(b,4)))
    q=[r[4:] for r in d if ';' in d[r]]; print('question marks',q)
