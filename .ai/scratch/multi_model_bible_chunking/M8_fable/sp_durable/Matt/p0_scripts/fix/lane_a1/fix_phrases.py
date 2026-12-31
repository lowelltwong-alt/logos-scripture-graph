# phrase count on the skeleton, both editions: args are beta-code phrases
import sys;sys.path.insert(0,sys.path[0])
from fx import *
for p in sys.argv[1:]:
    w=p.split()
    for ed,D in(('RP',RP),('SBL',SB)):
        h=[]
        for k,t in D.items():
            b=[x for x in(beta(q) for q in t.split(' ')) if x]
            for i in range(len(b)-len(w)+1):
                if all(a==c or (a.endswith('*') and c.startswith(a[:-1])) for a,c in zip(w,b[i:])): h.append('%d:%d'%k)
        print(p,'|',ed,len(h),' '.join(h[:60]))
