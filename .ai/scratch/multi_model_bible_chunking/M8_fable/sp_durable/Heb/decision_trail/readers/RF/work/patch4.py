p='c.py'; s=open(p,encoding='utf-8').read()
old="""        print('  quotes', n, 'miss', bad)"""
new="""        for m in re.finditer(r'(?<!\\()(rp|sbl):Heb\\.(\\d+)\\.(\\d+) "([^"]+)"', blob):
            q = m.group(4); n += 1; src = RP if m.group(1) == 'rp' else SB
            v = src.get(key(int(m.group(2)), int(m.group(3))), '')
            if q not in v:
                bad += 1; print('  QUOTE-MISS', m.group(1), m.group(2) + ':' + m.group(3), q)
        print('  quotes', n, 'miss', bad)"""
assert s.count(old)==1; s=s.replace(old,new)
open(p,'w',encoding='utf-8',newline='\n').write(s)
