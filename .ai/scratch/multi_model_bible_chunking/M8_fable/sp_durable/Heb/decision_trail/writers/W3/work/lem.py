import re,sys
W=sys.argv[1]
for g in sys.argv[2:]:
    t=open(f'{W}/l_{g}.txt',encoding='utf-8').read()
    hw=re.search(r"headwords \[(.*?)\]",t); r=re.search(r'rp occurrences in Heb \[.*?\]: (\d+)\s*(.*)',t); s=re.search(r'sbl occurrences in Heb \[.*?\]: (\d+)\s*(.*)',t); n=re.search(r'NT set A \[.*?\] total (\d+)',t)
    rr=r[2].replace('Heb.',''); ss=s[2].replace('Heb.','')
    gl=re.search(r'\| gloss=(.*)',t)
    print(g,hw[1],'| RP',r[1],rr,'' if rr==ss else f'| SBL {s[1]} {ss}','| NT-A',n[1] if n else '?','|',gl[1] if gl else '')
