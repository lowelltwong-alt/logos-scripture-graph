import re,sys
W=sys.argv[1]
for v in sys.argv[2:]:
    t=open(f'{W}/v_{v}.txt',encoding='utf-8').read().splitlines()
    wit=None; out={'rp':[],'sbl':[]}
    for l in t:
        m=re.match(r'== (\w+)',l)
        if m: wit=m[1]; continue
        m=re.match(r'\[(\d+)\] (\S+) \| .*?\| strongs (\S+).*?\| (\S+) = ',l)
        if m and wit in out: out[wit].append(f"{m[2]}/{m[3]}/{m[4]}")
        elif re.match(r'\[\d+\]',l) and wit in out: out[wit].append('??'+l[:140])
    print('#',v); print(' RP ',' '.join(out['rp']))
