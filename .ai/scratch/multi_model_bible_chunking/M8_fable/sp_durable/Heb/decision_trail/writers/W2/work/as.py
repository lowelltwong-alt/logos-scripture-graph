import sys,re
W=sys.argv[1]; n=int(sys.argv[2])
for g in sys.argv[3:]:
    t=open(f'{W}/lex/{g}.txt',encoding='utf-8').read()
    i=t.find('---- abbott_smith'); j=t.find('---- tbesg')
    s=t[i:j] if i>=0 else 'NO AS'
    print('##',g,('LINK-INFERRED' if 'link INFERRED' in s.split('\n')[0] else ''),re.sub(r'\s+',' ','\n'.join(s.split('\n')[1:]))[:n])
