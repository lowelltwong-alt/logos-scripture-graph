p='c.py'; s=open(p,encoding='utf-8').read()
old="""        print('  quotes', n, 'miss', bad)"""
new="""        GK = r'[\\u0370-\\u03ff\\u1f00-\\u1fff\\u2e00-\\u2e0f\\u2019\\u02bc,\\u00b7;.\\- ]'
        for m in re.finditer(r'(?<!\\\\")(' + GK + r'*[\\u0370-\\u03ff\\u1f00-\\u1fff\\u2e00-\\u2e0f])(?:\\\\")? \\((rp|sbl):Heb\\.(\\d+)\\.(\\d+)\\)', blob):
            q = m.group(1).strip(' ,.;'); 
            if not q or blob[m.start()-2:m.start()] == '\\\\"' : pass
            n += 1; src = RP if m.group(2) == 'rp' else SB
            v = src.get(key(int(m.group(3)), int(m.group(4))), '')
            if q not in v:
                bad += 1; print('  QUOTE-MISS', m.group(2), m.group(3) + ':' + m.group(4), q)
        print('  quotes', n, 'miss', bad)"""
assert s.count(old)==1; s=s.replace(old,new)
old="""        for g in sorted(set(re.findall(r'G\\d{4}', blob))): print('  ', ginfo(g))"""
new="""        y = dict(x); y.pop('strong_or_hebrew_tags_used', None); blob2 = json.dumps(y, ensure_ascii=False)
        for g in sorted(set(re.findall(r'G\\d{4}', blob2))): print('  ', ginfo(g))"""
assert s.count(old)==1; s=s.replace(old,new)
old="""    return '%s %s RPbook=%d [%s] NT_A=%s%s' % (g, hw, sum(cnt.values()), refs, e['nt_total'] if e else '?', (' ' + json.dumps(e['nt_refs'], ensure_ascii=False)) if e and e.get('nt_refs') and e['nt_total'] <= 6 else '')"""
new="""    return '%s %s n=%d [%s] NT=%s%s' % (g, hw[0] if hw else None, sum(cnt.values()), refs, e['nt_total'] if e else '?', (' ' + ' '.join(r for rr in e['nt_refs'].values() for r in rr if not r.startswith('HEB'))) if e and e.get('nt_refs') and e['nt_total'] <= 6 else '')"""
assert s.count(old)==1; s=s.replace(old,new)
s=s.replace("""        for m in re.finditer(r'\\\\"([^"\\\\]*[\\u0370-\\u03ff\\u1f00-\\u1fff][^"\\\\]*)\\\\"(?! \\((rp|sbl):)', blob):
            print('  UNTAGGED-GREEK', m.group(1)[:60])
""","")
open(p,'w',encoding='utf-8',newline='\n').write(s)
