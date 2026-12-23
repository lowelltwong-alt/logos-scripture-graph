import sys,json,re
W=sys.argv[1]; sys.path.insert(0,W)
from rowlib import *
print('8:3',RP['Heb.8.3'].split()[:9]); print('5:1',RP['Heb.5.1'].split()[:9])
for c,v in ((5,3),(5,4),(5,9),(6,2),(6,3),(6,7),(6,10),(6,14),(6,16),(6,17),(6,18),(7,4),(7,6),(7,9),(7,10),(4,11),(4,12),(4,15),(5,6),(5,7)):
    print(c,v,'RP',' '.join(f'{i}{t}' for i,t in enumerate(RP[f'Heb.{c}.{v}'].split()))); 
    if (c,v) not in ((6,17),(4,11),(5,6),(5,7)): print('    SB',' '.join(f'{i}{t}' for i,t in enumerate(SBL[f'Heb.{c}.{v}'].split())))
for l in open(W+'/v_6.2.txt',encoding='utf-8'):
    if 'διδαχ' in l and l.startswith('['): print(l[:60],re.findall(r'case=\w+',l))
