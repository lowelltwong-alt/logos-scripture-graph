import sys
B=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
sys.path.insert(0,B+r'\tools')
import heb_lib as h
w=h.load_witnesses()
for name in ('rp','sbl'):
    d={k:h.skeleton(t).split() for k,t in w[name].items()}
    print('##',name)
    def has(ph):
        p=h.skeleton(ph).split()
        return [f'{c}:{v}' for (c,v),t in d.items() if any(t[i:i+len(p)]==p for i in range(len(t)-len(p)+1))]
    t56=d[(5,6)]; print('taxis phrase (5:6 last4)',' '.join(t56[-4:]),has(' '.join(t56[-4:])))
    t413=d[(4,13)]; print('4:13 last3',' '.join(t413[-3:]),has(' '.join(t413[-3:])))
    # longest common run 1:5 / 5:5 ; 5:6/5:10 ; 5:10/6:20 ; 6:20/7:1 ; 6:1/6:6; 5:12/6:1
    for a,b in (((1,5),(5,5)),((5,6),(5,10)),((5,10),(6,20)),((5,6),(6,20)),((6,12),(6,13)),((6,12),(6,15)),((7,1),(7,10)),((4,14),(10,19)),((4,16),(10,22))):
        best=[]
        x,y=d[a],d[b]
        for i in range(len(x)):
            for j in range(len(y)):
                k=0
                while i+k<len(x) and j+k<len(y) and x[i+k]==y[j+k]: k+=1
                if k>len(best): best=x[i:i+k]
        print(a,b,'longest run',len(best),' '.join(best),'| shared',sorted(set(x)&set(y)))
rp=w['rp']; sb=w['sbl']
for k in ((4,13),(4,14),(4,16),(5,1),(5,4),(5,5),(5,10),(5,11),(5,12),(5,14),(6,1),(6,3),(6,4),(6,8),(6,9),(6,12),(6,13),(6,15),(6,16),(6,19),(6,20),(7,1),(7,3),(7,4),(7,7),(7,8),(7,10),(7,11)):
    print(k,' '.join(f'{i}{t}' for i,t in enumerate(rp[k].split())))
