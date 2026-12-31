import sys,re
p=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); lim=int(sys.argv[4]) if len(sys.argv)>4 else 2200
L=open(p,encoding='utf-8').read().split('\n')
out=[];row=None;mode=None
for i,l in enumerate(L):
    if l.startswith('## M8'):
        row=l;mode='h'
        out.append(l);continue
    if l.startswith('- unit_type') or l.startswith('- confidence') or l.startswith('- frontier') or 'OPEN SENTENCE' in l:
        out.append(l);continue
    if l.startswith('**'):
        mode=l;continue
    if l.strip() and mode and ('Why these' in mode or 'Rival' in mode):
        out.append(('W: ' if 'Why' in mode else 'R: ')+l[:lim])
    if l.strip() and mode and 'Notes' in mode and re.search(r'parse|differ',l):
        out.append('N: '+ ' '.join(s for s in re.split(r'(?<=\))\. ',l) if re.search(r'pars',s))[:600])
print('\n'.join(out))
