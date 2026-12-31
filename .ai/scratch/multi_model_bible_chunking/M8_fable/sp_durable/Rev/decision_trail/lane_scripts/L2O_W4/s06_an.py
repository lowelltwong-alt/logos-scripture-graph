import sys, json, re, unicodedata
B = 'C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/'
sys.path.insert(0, B + 'tools')
import rev_lib as R
OUT = 'C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W4/work/'
W = R.load_witnesses(); P = R.load_pmarks()
rows = [json.loads(l) for l in open(OUT + 'W4_rows.copy.jsonl', encoding='utf-8')]
GR = r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05]"
SIG = '\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05'
REF = re.compile(r'\((web|rp|sbl):Rev\.(\d+)\.(\d+)\)')
def greek_spans(s):
    # a Greek run: starts and ends with a Greek char, contains Greek, spaces, punctuation, apostrophes
    return [m for m in re.finditer(GR + r"(?:[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u0300-\u036f \u2019\u02bc,.;\u00b7\u0387]*" + GR + r")?", s)]
def sbl_tokens(c, v):
    toks = []; inspan = False
    for t in W['sbl'][(c, v)].split():
        signed = False
        if '\u2e00' in t or '\u2e01' in t: signed = True
        if '\u2e02' in t or '\u2e04' in t: inspan = True
        if inspan: signed = True
        if '\u2e03' in t or '\u2e05' in t: inspan = False
        sk = R.skeleton(t).split()
        for x in sk: toks.append((x, signed, t))
    return toks
tot = 0; bad = []
for r in rows:
    quotes = []
    for f, val in r.items():
        items = val if isinstance(val, list) else [val]
        for i, s in enumerate(items):
            if not isinstance(s, str): continue
            for m in greek_spans(s):
                g = m.group(0)
                tail = s[m.end():]
                mm = re.match(r'[\u00b7.,;]?\s*\((web|rp|sbl):Rev\.(\d+)\.(\d+)\)', tail)
                if mm: face, c, v = mm.group(1), int(mm.group(2)), int(mm.group(3))
                elif f == 'boundary_evidence_refs':
                    h = re.match(r'(web|rp|sbl):Rev\.(\d+)\.(\d+)', s); face, c, v = h.group(1), int(h.group(2)), int(h.group(3))
                else: face, c, v = None, None, None
                ok = face is not None and g in W[face][(c, v)]
                quotes.append((f, i, g, face, c, v, ok)); tot += 1
                if not ok: bad.append((r['decision_id'], f, g, face, c, v))
    claimed = re.search(r'(\d+) Greek runs', r['device_notes']).group(1)
    print('##', r['decision_id'], r['span'], 'greek runs', len(quotes), 'claimed', claimed)
    webq = re.findall(r'\u201c([^\u201d]+)\u201d \(web:Rev\.(\d+)\.(\d+)\)', json.dumps(r, ensure_ascii=False))
    for q, c, v in webq: print('   WEBQ', q in W['web'][(int(c), int(v))], q, c, v)
    allq = re.findall(r'\u201c([^\u201d]+)\u201d', json.dumps(r, ensure_ascii=False)); print('   web quotes', len(allq))
    sblq = {}
    for q in quotes:
        if q[3] == 'sbl': sblq.setdefault((q[4], q[5]), []).append(q[2])
    seen = set()
    for f, i, g, face, c, v, ok in quotes:
        if face != 'rp' or (g, c, v) in seen: continue
        seen.add((g, c, v))
        if R.ref(c, v) not in P['rp_sbl_differences'] and R.ref(c, v) not in P['sbl_variant_sites']: continue
        qs = R.skeleton(g).split(); st = sbl_tokens(c, v); sk = [x[0] for x in st]
        pos = [k for k in range(len(sk) - len(qs) + 1) if sk[k:k + len(qs)] == qs]
        if not pos: why = 'NOT-CONTIGUOUS-IN-SBL'
        elif any(any(st[j][1] for j in range(k, k + len(qs))) for k in pos): why = 'ON-SIGN'
        else: continue
        print('   C6', why, R.ref(c, v), g, '| disclosed sbl at verse:', sblq.get((c, v)))
print('TOTAL', tot, 'bad', bad)
# measures
print('--- tribe offsets')
for v in (5, 6, 7, 8):
    t = W['rp'][(7, v)]
    heads = [m.start() for m in re.finditer('[\u1f10\u1f18]\u03ba \u03c6\u03c5\u03bb\u1fc6\u03c2', t)]
    print(v, 'heads', heads, 'offsets', P['rp_paragraph_midverse_offsets'][R.ref(7, v)])
sk = lambda c, v: R.skeleton(W['rp'][(c, v)]).split()
print('sealing stem', [x for x in sk(7, 3) if 'σφραγισ' in x], [x for x in sk(7, 4) if 'σφραγισ' in x], [x for x in sk(7, 5) if 'σφραγισ' in x], [x for x in sk(7, 8) if 'σφραγισ' in x])
for v in (14, 15, 16, 17):
    print('legein/eipon 7:%d' % v, [x for x in sk(7, v) if x.startswith(('λεγ', 'ειπ', 'ειρη', 'ερρ'))])
print('8:2/8:6', [x for x in sk(8, 2) if x.startswith(('αγγελ', 'σαλπι', 'επτα'))], [x for x in sk(8, 6) if x.startswith(('αγγελ', 'σαλπι', 'επτα'))])
print('robes', [x for x in sk(7, 9) if x.startswith(('περιβεβ', 'στολ', 'λευκ'))], [x for x in sk(7, 13) if x.startswith(('περιβεβ', 'στολ', 'λευκ'))])
print('verse ends', W['rp'][(6, 8)][-40:], '|', W['rp'][(8, 4)][-20:])
print('chapter-first pilcrows', [x for x in P['rp_paragraph_starts'] if x.endswith('.1')], 'starts 6-8', [x for x in P['rp_paragraph_starts'] if x.split('.')[1] in '678'])
# inventory formula hits
inv = json.load(open(B + 'rev_device_inventory.json', encoding='utf-8'))
F = inv['formulae']
it = F.items() if isinstance(F, dict) else [(x.get('key'), x) for x in F]
want = {'6:2', '6:4', '6:6', '6:8', '6:11', '6:15', '6:17', '7:11', '7:13', '7:17', '8:2', '8:6', '8:1', '6:1', '7:3', '7:4'}
hits = {}
first = True
for k, e in it:
    if first: print('FORMULA sample', k, json.dumps(e, ensure_ascii=False)[:700]); first = False
    if k and 'seal' in k.lower(): print('SEALKEY', k, json.dumps({a: b for a, b in e.items() if a in ('pattern', 'patterns', 'family', 'role', 'regex')}, ensure_ascii=False)[:500])
    s = json.dumps(e, ensure_ascii=False)
    for w in want:
        c, v = w.split(':')
        if re.search(r'\[%s, %s\]|Rev\.%s\.%s\b|"%s"' % (c, v, c, v, w), s): hits.setdefault(w, []).append(k)
for w in sorted(hits): print('HIT', w, hits[w])
print('closing families', inv['citation_sweep_constants'].get('family_role') and {k: v for k, v in inv['citation_sweep_constants']['family_role'].items() if 'clos' in str(v)})
dep = json.load(open(B + 'rev_web_departures.v1.json', encoding='utf-8')); print('dep tier', dep['provenance_tier'], '|', str(dep['departure_list_note'])[:600])
print('web verse', R.ref(7, 14) in P['web_footnote_verses'])
