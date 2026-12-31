import sys, json, re, difflib, collections
B = 'C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/'
sys.path.insert(0, B + 'tools')
import rev_lib as R
OUT = 'C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W4/work/'
W = R.load_witnesses(); P = R.load_pmarks()
ext = [json.loads(l) for l in open(B + 'review/extracts/W4_word_study.v1.jsonl', encoding='utf-8')]
words = {r['id']: r for r in ext[1:] if 'token' in r}
lem = {r['key']: r for r in ext[1:] if 'headwords' in r}
print('--- signs that meet no RP/SBLGNT token difference, 6:1-8:5')
tot = with_diff = 0
for c in (6, 7, 8):
    for v in range(1, R.LAST_VERSE[c] + 1):
        if (c, v) > (8, 5): break
        rp = R.skeleton(W['rp'][(c, v)]).split()
        toks, sites, inspan, cur = [], [], False, None
        for t in W['sbl'][(c, v)].split():
            if '\u2e02' in t: cur = []; inspan = True
            sk = R.skeleton(t).split()
            for x in sk:
                i = len(toks); toks.append(x)
                if '\u2e00' in t or '\u2e01' in t: sites.append([i])
                if inspan: cur.append(i)
            if '\u2e03' in t: sites.append(cur); inspan = False
        sm = difflib.SequenceMatcher(None, rp, toks, autojunk=False)
        ch = [(a, b, c1, d) for tag, a, b, c1, d in sm.get_opcodes() if tag != 'equal']
        for s in sites:
            tot += 1
            lo, hi = min(s), max(s) + 1
            hit = any((d > c1 and c1 < hi and d > lo) or (d == c1 and lo <= c1 <= hi) for a, b, c1, d in ch)
            if hit: with_diff += 1
            else: print('NO-DIFF site', R.ref(c, v), toks[lo:hi])
print('sites', tot, 'meeting a difference', with_diff)
print('--- pyrros/pyr', {k: (lem[k]['book_occurrences']['rp'], lem[k]['book_occurrences']['sbl']['refs']) for k in ('G4442', 'G4450') if k in lem})
print('RP 12:3', [x for x in W['rp'][(12, 3)].split() if x.startswith('πυ')], 'SBL 12:3', [x for x in W['sbl'][(12, 3)].split() if 'πυ' in x])
print('nt G4450 A', lem['G4450']['nt_occurrences']['A']['total'], lem['G4450']['nt_occurrences']['A']['by_book'])
for w in words.values():
    if w['ref'] == 'Rev.6.6' and 'οῖνιξ' in w['token'] and w['witness'] == 'rp':
        k = w['lexeme_keys'][0]; print(w['id'], k, [x['columns']['gloss'] for x in lem[k]['lexicon']['tbesg']], [re.sub(r'\s+', ' ', x['text_plain'])[:250] for x in lem[k]['lexicon']['abbott_smith']], [x['key'] for x in lem[k]['lexicon']['abbott_smith']])
print('G3004/G2046 in 7:15-7:17', [w['id'] for w in words.values() if w['ref'] in ('Rev.7.15', 'Rev.7.16', 'Rev.7.17') and set(w['lexeme_keys'] + w.get('contested_keys', [])) & {'G3004', 'G2046', 'G2036'}])
for k in ('G1909', 'G1223', 'G4749', 'G4735', 'G3162', 'G0373', 'G4536', 'G0243', 'G4578', 'G2379'):
    if k in lem:
        a = lem[k]['lexicon']['abbott_smith']; print(k, lem[k]['headwords']['value'][0], '| gloss', [x['columns']['gloss'] for x in lem[k]['lexicon']['tbesg']][:2], '|', [x['key'] for x in a], re.sub(r'\s+', ' ', a[0]['text_plain'])[:260] if a else None)
print('AS keys used in extract', collections.Counter(x['key'] for r in lem.values() for x in r['lexicon']['abbott_smith']))
print('unnumbered AS lemmas', [k for k, r in lem.items() if any(x['key'] == 'K_AS_LEMMA_UNNUMBERED' for x in r['lexicon']['abbott_smith'])])
rep = json.load(open(OUT + 'W4_rows.copy.jsonl.validator_report.json', encoding='utf-8'))
print('--- report keys', list(rep))
def find(o, name):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == name: yield v
            yield from find(v, name)
    elif isinstance(o, list):
        for x in o: yield from find(x, name)
for nm in ('register', 'universals'):
    for x in find(rep, nm):
        if isinstance(x, (dict, list)): print(nm, json.dumps(x, ensure_ascii=False)[:2500]); break
rows = [json.loads(l) for l in open(OUT + 'W4_rows.copy.jsonl', encoding='utf-8')]
for r in rows:
    s = json.dumps(r, ensure_ascii=False)
    print(r['decision_id'], 'register', 'series register' in s.lower(), 'king', re.findall(r".{25}kings?'?s? .{20}", s), 'participle', s.count('participle'))
