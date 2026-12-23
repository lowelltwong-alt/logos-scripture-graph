import json, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', newline='\n')
EX = r'C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P%d.v1.jsonl'
SP = r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb'
words = {'rp': {}, 'sbl': {}}; lem = {}; seen = set(); pd = []
lexkeys = set()
for p in range(1, 9):
    with open(EX % p, encoding='utf-8') as f:
        for n, line in enumerate(f):
            o = json.loads(line)
            if n == 0:
                for x in o.get('parsed_differently', []):
                    if x not in pd: pd.append(x)
                continue
            if 'witness' in o:
                if o['id'] in seen: continue
                seen.add(o['id'])
                s = o.get('strongs') or {}
                words[o['witness']].setdefault(o['ref'], []).append([o['index'], o['token'], s.get('value'), s.get('tier'), o.get('contested_keys'), (o.get('parse_code') or {}).get('value'), (o.get('parse_decoded') or {}).get('summary') or json.dumps((o.get('parse_decoded') or {}).get('value'), ensure_ascii=False), (o.get('lemma') or {}).get('value'), o.get('editions_parse_differently')])
            elif 'key' in o:
                k = o['key']
                if k in lem: continue
                bo = o.get('book_occurrences') or {}; nt = (o.get('nt_occurrences') or {}).get('A') or {}
                lx = o.get('lexicon') or {}
                for kk in lx: lexkeys.add(kk)
                def txt(lst):
                    out = []
                    for e in (lst or []):
                        if isinstance(e, dict):
                            t = e.get('text') or e.get('gloss') or e.get('value') or ''
                            if not isinstance(t, str): t = json.dumps(t, ensure_ascii=False)
                            out.append('[%s %s %s] ' % (e.get('key'), e.get('tier'), e.get('link_tier', '')) + re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)))
                    return out
                lem[k] = {'hw': (o.get('headwords') or {}).get('value'), 'rp': (bo.get('rp') or {}), 'sbl': (bo.get('sbl') or {}).get('count'),
                          'nt_total': nt.get('total'), 'nt_books': {b: v.get('count') for b, v in (nt.get('by_book') or {}).items()},
                          'nt_refs': {b: v.get('refs') for b, v in (nt.get('by_book') or {}).items()} if (nt.get('total') or 99) <= 12 else None,
                          'lex': {kk: txt(v) if isinstance(v, list) else (json.dumps(v, ensure_ascii=False)[:300]) for kk, v in lx.items()}}
for w in words:
    for r in words[w]: words[w][r].sort()
json.dump({'words': words, 'lem': lem, 'pd': pd}, open('cache.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(seen), len(lem), len(pd), sorted(lexkeys), len(words['rp']), len(words['sbl']))
inv = json.load(open(SP + '\\heb_device_inventory.json', encoding='utf-8'))
c = inv['citation_sweep_constants']
print([k for k in c.keys()])
print(json.dumps(c['CITATION_PAIRS'], ensure_ascii=False)[:300])
print(json.dumps(c['family_role'], ensure_ascii=False)[:600])
