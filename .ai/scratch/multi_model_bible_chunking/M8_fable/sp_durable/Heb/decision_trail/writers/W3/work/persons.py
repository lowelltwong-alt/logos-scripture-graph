import re,sys
W=sys.argv[1]
L=[(4,v) for v in range(11,17)]+[(5,v) for v in range(1,15)]+[(6,v) for v in range(1,21)]+[(7,v) for v in range(1,12)]
for c,v in L:
    wit=None;o=[]
    for l in open(f'{W}/v_{c}.{v}.txt',encoding='utf-8'):
        m=re.match(r'== (\w+)',l)
        if m: wit=m[1]; continue
        if wit!='rp': continue
        m=re.match(r'\[(\d+)\] (\S+) \|.*?\| strongs (\S+).*?\| (\S+) = ',l)
        if m and re.match(r'V-\S+-\d[SP]$',m[4]): o.append(m[2]+'/'+m[4])
        elif m and re.match(r'P-[12]',m[4]): o.append('('+m[2]+'/'+m[4]+')')
    print(c,v,' '.join(o))
