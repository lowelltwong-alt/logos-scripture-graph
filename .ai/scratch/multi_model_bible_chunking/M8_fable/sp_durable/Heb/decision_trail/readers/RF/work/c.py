import json, re, sys, io, collections
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', newline='\n')
SP = r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb'
C = json.load(open('cache.json', encoding='utf-8'))
W = C['words']; L = C['lem']
def load(name):
    d = {}
    for line in open(SP + '\\' + name, encoding='utf-8'):
        line = line.rstrip('\r\n')
        if line.strip():
            k, _, t = line.partition('\t'); d[k] = t
    return d
RP = load('Heb_rp.txt'); SB = load('Heb_sbl.txt')
def key(c, v): return 'Heb.%d.%d' % (c, v)
def cv(k): m = re.search(r'(\d+)[.:](\d+)$', k); return (int(m.group(1)), int(m.group(2)))
ORDER = sorted(RP.keys(), key=cv)
def short(k): return '%d:%d' % cv(k)
def gcount(g):
    cnt = collections.Counter()
    for r in ORDER:
        for w in W['rp'].get(r, []):
            if w[2] and g in w[2]: cnt[r] += 1
    return cnt
def ginfo(g):
    cnt = gcount(g); e = L.get(g)
    refs = ' '.join(short(r) + ('x%d' % n if n > 1 else '') for r, n in sorted(cnt.items(), key=lambda x: cv(x[0])))
    hw = e['hw'] if e else None
    return '%s %s n=%d [%s] NT=%s%s' % (g, hw[0] if hw else None, sum(cnt.values()), refs, e['nt_total'] if e else '?', (' ' + ' '.join(r for rr in e['nt_refs'].values() for r in rr if not r.startswith('HEB'))) if e and e.get('nt_refs') and e['nt_total'] <= 6 else '')
cmd = sys.argv[1]
if cmd == 'chk':
    rows = [json.loads(l) for l in open(SP + r'\review\Heb_rows.v1.jsonl', encoding='utf-8') if l.strip()]
    pm = json.load(open(SP + '\\pmarks_Heb.json', encoding='utf-8'))
    inv = json.load(open(SP + '\\heb_device_inventory.json', encoding='utf-8'))['citation_sweep_constants']
    for i in sys.argv[2:]:
        x = rows[int(i)]; blob = json.dumps(x, ensure_ascii=False)
        print('=== row', i, x['span'])
        n = 0; bad = 0
        for m in re.finditer(r'\\"([^"\\]+)\\" \((rp|sbl):Heb\.(\d+)\.(\d+)\)', blob):
            n += 1; q = m.group(1); src = RP if m.group(2) == 'rp' else SB
            v = src.get(key(int(m.group(3)), int(m.group(4))), '')
            if q not in v:
                bad += 1; print('  QUOTE-MISS', m.group(2), m.group(3) + ':' + m.group(4), q)
        # untagged quotes containing Greek
        GK = r'[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f\u2019\u02bc,\u00b7;.\- ]'
        for m in re.finditer(r'(?<!\\")(' + GK + r'*[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f])(?:\\")? \((rp|sbl):Heb\.(\d+)\.(\d+)\)', blob):
            q = m.group(1).strip(' ,.;'); 
            if not q or blob[m.start()-2:m.start()] == '\\"' : pass
            n += 1; src = RP if m.group(2) == 'rp' else SB
            v = src.get(key(int(m.group(3)), int(m.group(4))), '')
            if q not in v:
                bad += 1; print('  QUOTE-MISS', m.group(2), m.group(3) + ':' + m.group(4), q)
        for m in re.finditer(r'(?<!\()(rp|sbl):Heb\.(\d+)\.(\d+) (' + GK + r'*[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f])', blob):
            q = m.group(4).strip(' ,.;'); n += 1; src = RP if m.group(1) == 'rp' else SB
            v = src.get(key(int(m.group(2)), int(m.group(3))), '')
            if q not in v:
                bad += 1; print('  QUOTE-MISS', m.group(1), m.group(2) + ':' + m.group(3), q)
        for m in re.finditer(r'(?<!\()(rp|sbl):Heb\.(\d+)\.(\d+) \\"([^"\\]+)\\"', blob):
            q = m.group(4); n += 1; src = RP if m.group(1) == 'rp' else SB
            v = src.get(key(int(m.group(2)), int(m.group(3))), '')
            if q not in v:
                bad += 1; print('  QUOTE-MISS', m.group(1), m.group(2) + ':' + m.group(3), q)
        print('  quotes', n, 'miss', bad)
        a, b = [cv(s) for s in x['span'].split('-')]
        idx = [k for k in ORDER if a <= cv(k) <= b]
        nxt = ORDER[ORDER.index(idx[-1]) + 1] if ORDER.index(idx[-1]) + 1 < len(ORDER) else None
        sp2 = idx + ([nxt] if nxt else [])
        print('  pilcrow:', [short(k) for k in sp2 if k in pm['rp_paragraph_starts']], '| signs:', [short(k) for k in sp2 if k in pm['sbl_variant_sites']], '| diff:', [short(k) for k in sp2 if k in pm['rp_sbl_differences']], '(incl. next verse', short(nxt) if nxt else '-', ')')
        fam = []
        for kk, v in inv.items():
            if kk.endswith('_PAIRS') and isinstance(v, list):
                hits = [('%d:%d' % tuple(p)) for p in v if key(*p) in sp2]
                if hits: fam.append(kk.replace('_PAIRS', '') + ' ' + ','.join(hits))
        print('  devices:', '; '.join(fam))
        y = dict(x); y.pop('strong_or_hebrew_tags_used', None); blob2 = json.dumps(y, ensure_ascii=False)
        for g in sorted(set(re.findall(r'G\d{4}', blob2))): print('  ', ginfo(g))
elif cmd == 'g':
    for g in sys.argv[2:]: print(ginfo(g))
elif cmd == 'w':
    wit = sys.argv[4] if len(sys.argv) > 4 else 'rp'
    a = cv(sys.argv[2]); b = cv(sys.argv[3])
    for k in ORDER:
        if a <= cv(k) <= b:
            print(short(k), wit, ' | '.join('%s %s %s%s' % (w[1], ','.join(w[2]) if w[2] else ('?' + ','.join(w[4] or [])), w[5], ' EPD' + str(w[8]) if w[8] else '') for w in W[wit][k]))
elif cmd == 'parse':
    wit = sys.argv[5] if len(sys.argv) > 5 else 'rp'
    a = cv(sys.argv[2]); b = cv(sys.argv[3]); rx = re.compile(sys.argv[4])
    for k in ORDER:
        if a <= cv(k) <= b:
            h = ['%s(%s)' % (w[1], w[5]) for w in W[wit][k] if w[5] and rx.search(w[5])]
            if h: print(short(k), ' '.join(h))
elif cmd == 'lex':
    g = sys.argv[2]; which = sys.argv[3] if len(sys.argv) > 3 else 'abbott_smith'; cap = int(sys.argv[4]) if len(sys.argv) > 4 else 1500
    e = L.get(g); print(g, e['hw'] if e else None)
    for t in (e['lex'].get(which) or []) if e else []: print(t[:cap] if isinstance(t, str) else t)
elif cmd == 'pd':
    for x in C['pd']: print(json.dumps(x, ensure_ascii=False))
elif cmd == 'find':
    rx = re.compile(sys.argv[2]); src = SB if len(sys.argv) > 3 and sys.argv[3] == 'sbl' else RP
    for k in ORDER:
        n = len(rx.findall(src[k]))
        if n: print(short(k) + ('x%d' % n if n > 1 else ''), end=' ')
    print()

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
