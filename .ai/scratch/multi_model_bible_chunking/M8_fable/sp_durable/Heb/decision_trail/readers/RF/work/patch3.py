p='c.py'; s=open(p,encoding='utf-8').read()
old="""        print('  quotes', n, 'miss', bad)"""
new="""        for m in re.finditer(r'(?<!\\()(rp|sbl):Heb\\.(\\d+)\\.(\\d+) (' + GK + r'*[\\u0370-\\u03ff\\u1f00-\\u1fff\\u2e00-\\u2e0f])', blob):
            q = m.group(4).strip(' ,.;'); n += 1; src = RP if m.group(1) == 'rp' else SB
            v = src.get(key(int(m.group(2)), int(m.group(3))), '')
            if q not in v:
                bad += 1; print('  QUOTE-MISS', m.group(1), m.group(2) + ':' + m.group(3), q)
        print('  quotes', n, 'miss', bad)"""
assert s.count(old)==1; s=s.replace(old,new)
# shared 4-gram command
s += '''
elif cmd == 'ngram':
    import unicodedata
    def skel(t):
        t = unicodedata.normalize('NFD', t.lower()); t = ''.join(ch for ch in t if not unicodedata.combining(ch))
        t = t.replace('ς', 'σ'); return re.findall(r'[α-ω]+', t)
    n = int(sys.argv[2]); a = sys.argv[3]; b0, b1 = cv(sys.argv[4]), cv(sys.argv[5])
    src = SB if len(sys.argv) > 6 and sys.argv[6] == 'sbl' else RP
    A = skel(src[key(*cv(a))]); B = []
    for k in ORDER:
        if b0 <= cv(k) <= b1: B += skel(src[k]) + ['|']
    gb = set(tuple(B[i:i+n]) for i in range(len(B)-n+1))
    print(a, 'shared %d-grams:' % n, sum(1 for i in range(len(A)-n+1) if tuple(A[i:i+n]) in gb), 'of', len(A)-n+1)
'''
open(p,'w',encoding='utf-8',newline='\n').write(s)
