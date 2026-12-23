import sys,re,glob
W=sys.argv[1]
for g in sys.argv[2:]:
    t=open(f'{W}/lex/{g}.txt',encoding='utf-8').read().split('\n')
    occ=[l for l in t if l.startswith('rp occurrences')][0].split(': ',1)[1].replace('Heb.','')
    so=[l for l in t if l.startswith('sbl occurrences')][0].split(': ',1)[1].replace('Heb.','')
    nt=re.search(r'total (\d+)',[l for l in t if l.startswith('NT set A')][0]).group(1)
    hw=re.search(r"headwords \[(.*?)\]",t[0]).group(1)
    print(g,hw,'| RP',occ[:260],'| SBL',('same' if so==occ else so[:200]),'| NT-A',nt)
