import sys
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
n=int(sys.argv[2])
for i,l in enumerate(L):
    if l.startswith('## ') or l.startswith('OPEN SENT') or l.startswith('- confidence') : print(l[:150])
    if l.startswith('**Rival'): print('  RIVAL:',L[i+1][:n])
