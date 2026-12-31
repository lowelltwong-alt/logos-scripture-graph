import sys
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
for i,l in enumerate(L):
    if l.startswith('## ') or l.startswith('OPEN SENT') : print(l[:150])
    if l.startswith('**Why these') or l.startswith('**Rival'): print(L[i+1][:int(sys.argv[2])])
