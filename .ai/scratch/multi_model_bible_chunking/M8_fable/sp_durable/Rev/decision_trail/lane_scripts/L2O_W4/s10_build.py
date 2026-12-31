"""Builds the deliverable. Greek is only sliced from the witnesses or cut from row fields (s09 helpers)."""
import json, re, hashlib, sys
sys.path.insert(0, 'C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W4/work')
from s09_findings import F, ID, S, cut, ROWS, W, R, B, OUT
P = R.load_pmarks()
ext = [json.loads(l) for l in open(B + 'review/extracts/W4_word_study.v1.jsonl', encoding='utf-8')]
WD = {r['id']: r for r in ext[1:] if 'token' in r}; LM = {r['key']: r for r in ext[1:] if 'headwords' in r}
PC, AS, GL, LE, OC = 'parse_code', 'lexicon.abbott_smith', 'lexicon.tbesg', 'lemma', 'book_occurrences'
def lr(row, field):
    if row in WD:
        e = WD[row][field]; return {'row': row, 'field': field, 'tier': e['tier'], 'src': e['src']}
    x = LM[row]
    if field == OC: return {'row': row, 'field': field, 'tier': x[OC]['tier'], 'src': x[OC]['how']}
    e = x['lexicon'][field.split('.')[1]][0]
    val = e['columns']['gloss'] if field == GL else e['key'] + ', matched ' + e['matched']
    return {'row': row, 'field': field, 'tier': e['tier'], 'src': e['src']}
LR = {}
def rc(row, field, a, b, toks, rows, verdict, fid=None, idx=None):
    cur = ROWS[row][field]; txt = cut(cur if idx is None else cur[idx], a, b)
    ids = []
    for t in toks:
        assert t in WD, t; ids.append(t)
    out = []
    for t in toks: out.append(lr(t, PC))
    for k in rows:
        if isinstance(k, tuple): out.append(lr(*k))
        else: out.append(lr(k, GL))
    LR.setdefault(row, []).append({'claim': {'field': field, 'text': txt}, 'tokens': ids, 'layer_rows': out, 'verdict': verdict, 'finding_id': ID[fid] if fid else None})
def r_(ref, *ix): return ['rp:Rev.%s:%d' % (ref, i) for i in ix]
def s_(ref, *ix): return ['sbl:Rev.%s:%d' % (ref, i) for i in ix]
BR, BE, SR, DN, LT = 'boundary_rationale', 'boundary_evidence_refs', 'strongest_rejected_alternative', 'device_notes', 'literature_type_guess'
H, C, U = 'HOLDS', 'CONFLICTS', 'UNAVAILABLE'
# W4-001
rc('W4-001', BR, 'narrative verbs with the elders as subject follow', None, [], [], U)
rc('W4-001', BR, 'the first rider is crowned and goes out', None, r_('6.2', 12, 14, 16), ['G4735'], H)
rc('W4-001', SR, "a creature's summons,", '(rp:Rev.6.1)', r_('6.1', 22, 24) + s_('6.1', 22), ['G2064'], H)
rc('W4-001', DN, 'this row holds the first, which the text gives as', '(rp:Rev.6.1)', r_('6.1', 6), [('G1520', AS)], H)
rc('W4-001', LT, 'the white horse', None, r_('6.2', 3), ['G3022'], H)
# W4-002
rc('W4-002', BR, 'the red horse,', '(rp:Rev.6.4)', r_('6.4', 4) + s_('6.4', 4), [('sbl:Rev.6.4:4', 'strongs'), 'G4442', 'G4450', ('G4442', AS), ('G4450', AS), ('G4450', OC)], C, 'red')
rc('W4-002', LT, 'the red horse', None, r_('6.4', 4) + s_('6.4', 4), [('sbl:Rev.6.4:4', 'strongs'), 'G4442', 'G4450'], C, 'red2')
rc('W4-002', BR, 'the second rider receives a great sword', None, r_('6.4', 22, 23, 24), ['G3162'], H)
rc('W4-002', SR, 'on the summons', '(rp:Rev.6.3)', r_('6.3', 11), ['G2064'], H)
rc('W4-002', DN, 'this row holds the second, given in the text as', '(rp:Rev.6.3)', r_('6.3', 4), ['G1208'], H)
# W4-003
rc('W4-003', BR, 'a voice speaks from among the creatures', None, r_('6.6', 2, 4, 8), ['G5456'], H)
rc('W4-003', BR, 'the balance of 6:5', None, r_('6.5', 25), ['G2218', ('G2218', AS)], H)
rc('W4-003', DN, 'the third seal, whose ordinal the text gives as', '(rp:Rev.6.5)', r_('6.5', 6), ['G5154'], H)
rc('W4-003', LT, 'the black horse', None, r_('6.5', 18), ['G3189'], H)
# W4-004
rc('W4-004', BR, 'the fourth rider is given authority', '(rp:Rev.6.8)', r_('6.8', 19, 20, 21, 24) + s_('6.8', 23), ['G1849', 'G5067'], H, 'them')
rc('W4-004', SR, 'on the summons SEAL_ERCHOU lists', '(rp:Rev.6.7)', r_('6.7', 12, 14), ['G2064'], H)
rc('W4-004', DN, 'the fourth stands here,', 'in the text', r_('6.7', 6), ['G5067'], H)
rc('W4-004', LT, 'Death and Hades', None, r_('6.8', 12, 15), [WD['rp:Rev.6.8:12']['lexeme_keys'][0], WD['rp:Rev.6.8:15']['lexeme_keys'][0]], H)
# W4-005
rc('W4-005', BR, 'the seer reports what he saw,', '(rp:Rev.6.9)', r_('6.9', 6, 9), ['G3708', 'G2379'], H)
rc('W4-005', BR, 'the souls cry out,', '(rp:Rev.6.10)', r_('6.9', 11) + r_('6.10', 1, 4), ['G2896'], H)
rc('W4-005', BR, 'and receive an answer,', 'and', r_('6.11', 1, 2, 7, 8), ['G1325'], H)
rc('W4-005', BE, 'the souls are answered and told to rest', None, r_('6.11', 7, 10) + s_('6.11', 10), ['G0373', ('G0373', AS)], H, None, 2)
rc('W4-005', DN, "The fifth seal, the text's", '(rp:Rev.6.9)', r_('6.9', 4), ['G3991'], H)
# W4-006
rc('W4-006', BR, 'and an earthquake follows,', '(rp:Rev.6.12)', r_('6.12', 9), ['G4578'], H)
rc('W4-006', BR, 'the kings speak,', '(rp:Rev.6.16)', r_('6.15', 2, 19, 22) + r_('6.16', 1), [], U, 'kings')
rc('W4-006', SR, 'where a new subject heads 6:15', None, r_('6.15', 2), [], H)
rc('W4-006', DN, "RP and SBLGNT have a 3pl verb and a 3pl possessive after the paired subject with 'every'", None, r_('6.14', 15, 16) + s_('6.14', 15, 16), [], H, 'depline')
rc('W4-006', DN, 'the plural verb and plural pronoun of RP are my reading of the bytes (INFERRED)', None, r_('6.14', 15, 16), [], H)
rc('W4-006', BE, 'the departure verse with its plural verb and pronoun, in Rev_rp.txt (EXTRACTED)', None, r_('6.14', 15, 16), [], H, 'plural', 6)
rc('W4-006', DN, 'The sixth seal,', '(rp:Rev.6.12)', r_('6.12', 7), ['G1623'], H)
# W4-007
rc('W4-007', BR, 'the four angels of 7:1 continue as the ones addressed,', '(rp:Rev.7.2)', r_('7.2', 13, 18), ['G0032'], H)
rc('W4-007', BR, 'The command ', '(rp:Rev.7.3)', r_('7.3', 2, 11, 12, 13) + s_('7.3', 11, 12), ['G4972', 'G0891'], C, 'cmd')
rc('W4-007', SR, '7:4 counts the sealed whom 7:3 orders to be sealed', None, r_('7.3', 2, 13) + r_('7.4', 5), ['G4972'], C, 'cmd2')
rc('W4-007', BR, 'gen_w4_rows.py finds the sealing stem in both verses on the RP skeleton (MEASURED)', None, r_('7.3', 13) + r_('7.4', 5, 11), [('rp:Rev.7.3:13', LE), ('rp:Rev.7.4:5', LE)], H)
rc('W4-007', BR, 'The tribe list opens and closes on the same participle', None, r_('7.5', 5) + r_('7.8', 15) + s_('7.5', 5) + s_('7.8', 15), [('rp:Rev.7.5:5', LE), ('rp:Rev.7.8:15', LE)], H, 'part')
rc('W4-007', BE, 'the list ends on its framing participle', None, r_('7.8', 15), [], H, 'part', 2)
rc('W4-007', BE, 'the command to wait for the sealing', None, r_('7.3', 2, 13), [], H, None, 6)
# W4-008
rc('W4-008', BR, 'the multitude cries out,', '(rp:Rev.7.10)', r_('7.10', 1), ['G2896'], H)
rc('W4-008', BR, 'the angels respond as another group with narrative verbs of a new subject,', 'and', r_('7.11', 3, 4, 16, 25), [], H)
rc('W4-008', BR, 'a speech formula addressed to the seer,', '(rp:Rev.7.13)', r_('7.13', 1, 6, 7), ['G0611'], H)
rc('W4-008', SR, 'whose robe words gen_w4_rows.py finds in both verses (MEASURED)', None, r_('7.9', 28, 29, 30) + r_('7.13', 10, 12, 14), [(i, LE) for i in r_('7.9', 28, 29, 30) + r_('7.13', 10, 12, 14)], H)
rc('W4-008', BE, 'the tribe list ends on its framing participle', None, r_('7.8', 15), [], H, 'part', 1)
# W4-009
rc('W4-009', BR, '7:13 opens with a narrative verb whose subject is new, an elder, and a speech formula with the seer as addressee', None, r_('7.13', 1, 5, 6, 7), ['G0611', 'G4245'], H)
rc('W4-009', BR, 'the seer answers,', 'and the elder speaks again,', r_('7.14', 1, 2, 8, 9) + s_('7.14', 1), ['G3004'], H)
rc('W4-009', BR, 'gen_w4_rows.py finds no legein-pattern form and no form of the speech verb of 7:14 in 7:15-7:17 (MEASURED)', None, r_('7.14', 1, 8), [('G3004', OC)], H)
rc('W4-009', BR, '7:15 is tied to 7:14 by', '(rp:Rev.7.15)', r_('7.15', 0, 1), ['G1223', ('G1223', AS)], H)
rc('W4-009', BR, 'a clause about God in the third person', None, r_('7.17', 18, 20), [], H)
rc('W4-009', BR, 'a narrative verb with a new subject, one of the speech-ending signals', None, r_('8.1', 2, 7, 8) + r_('7.17', 8), ['G4602'], H, 'subj')
rc('W4-009', SR, '7:15-7:17 stand as a row of their own about the robed ones in the third person, with verbs I read as future,', '(rp:Rev.7.16)', r_('7.15', 2, 9, 24) + r_('7.16', 1, 4, 9) + r_('7.17', 8, 11, 18) + s_('7.17', 8, 11), [], C, 'fut')
rc('W4-009', BE, 'verbs I read as future, cited for the rival', None, r_('7.16', 1, 4), [], H, None, 7)
rc('W4-009', DN, 'At 7:17 RP reads', 'a tense difference by my reading', r_('7.17', 8) + s_('7.17', 8), [], H)
# W4-010
rc('W4-010', BR, '8:1 heads with the SEAL formula and its ordinal', None, r_('8.1', 1, 2, 6) + s_('8.1', 1), ['G1442'], H)
rc('W4-010', BR, 'in the WEB \u201cthere was silence in heaven for about half an hour\u201d', None, r_('8.1', 8, 13), ['G4602', 'G2256'], H)
rc('W4-010', BR, 'and seven angels enter as new participants', None, r_('8.2', 1, 4), ['G0032'], H)
rc('W4-010', SR, 'the trumpets given at 8:2,', '(rp:Rev.8.2)', r_('8.2', 11, 14), ['G4536'], H)
# W4-011
rc('W4-011', BR, 'they receive', '(rp:Rev.8.2)', r_('8.2', 11, 12, 14), ['G4536'], H)
rc('W4-011', BR, 'another angel comes,', '(rp:Rev.8.3)', r_('8.3', 1, 3), ['G0243'], H)
rc('W4-011', BR, 'and stands at the altar,', '(rp:Rev.8.3)', r_('8.3', 5, 8), ['G2379'], H)
rc('W4-011', BR, 'the angel casts the censer down,', '(rp:Rev.8.5)', r_('8.5', 5, 8, 15), ['G3031', ('G3031', AS), 'G0906'], U)
rc('W4-011', BR, 'gen_w4_rows.py finds the angel and trumpet words of 8:2 again in 8:6 (MEASURED)', None, r_('8.2', 4, 14), [], U)
rc('W4-011', LT, 'the altar angel and the censer', None, r_('8.3', 10), ['G3031', ('G3031', AS)], H)

# ---- generated checks (steps 1, 2, 3, 5)
GR = r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05]"
RUN = re.compile(GR + r"(?:[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u0300-\u036f \u2019\u02bc,.;\u00b7\u0387]*" + GR + r")?")
def quotes(r):
    for f, val in r.items():
        for s in (val if isinstance(val, list) else [val]):
            if not isinstance(s, str): continue
            for m in RUN.finditer(s):
                mm = re.match(r'[\u00b7.,;]?\s*\((web|rp|sbl):Rev\.(\d+)\.(\d+)\)', s[m.end():]) or re.match(r'(web|rp|sbl):Rev\.(\d+)\.(\d+)', s)
                yield f, m.group(0), mm.group(1), int(mm.group(2)), int(mm.group(3))
def sbltok(c, v):
    out, ins = [], False
    for t in W['sbl'][(c, v)].split():
        if '\u2e02' in t: ins = True
        sg = ins or '\u2e00' in t or '\u2e01' in t
        if '\u2e03' in t: ins = False
        out += [(x, sg) for x in R.skeleton(t).split()]
    return out
def gen(r):
    q = list(quotes(r)); bad = [x for x in q if x[1] not in W[x[2]][(x[3], x[4])]]
    vs = sorted({'%s:Rev.%d.%d' % (x[2], x[3], x[4]) for x in q}, key=lambda z: (z.split(':')[0], [int(n) for n in z.split('.')[1:]]))
    g = len([1 for f, v in r.items() for s in (v if isinstance(v, list) else [v]) if isinstance(s, str) for m in R.GREEK_RUN.finditer(s) if re.search('[\u0370-\u03ff\u1f00-\u1fff]', m.group(0))])
    cl = int(re.search(r'(\d+) Greek runs', r['device_notes']).group(1))
    one = '%d quoted Greek strings (%d runs by rev_lib GREEK_RUN, the row claims %d), each an exact substring of the verse it cites: %s; misses: %d (s06_an.py)' % (len(q), g, cl, ', '.join(vs), len(bad))
    assert not bad and g == cl
    a, b = [tuple(int(n) for n in x.split('.')[1:]) for x in r['span'].split('-')]
    inside = [(a[0], v) for v in range(a[1], b[1] + 1)]
    sig = ['%d:%d (%d)' % (c, v, sum(W['sbl'][(c, v)].count(z) for z in '\u2e00\u2e01\u2e02')) for c, v in inside if R.ref(c, v) in P['sbl_variant_sites']]
    met, seen = [], set()
    for f, s, face, c, v in q:
        if face != 'rp' or (s, c, v) in seen or R.ref(c, v) not in set(P['rp_sbl_differences']) | set(P['sbl_variant_sites']): continue
        seen.add((s, c, v)); st = sbltok(c, v); sk = [x[0] for x in st]; qs = R.skeleton(s).split()
        pos = [k for k in range(len(sk) - len(qs) + 1) if sk[k:k + len(qs)] == qs]
        if not pos or any(st[j][1] for k in pos for j in range(k, k + len(qs))):
            dis = any(y[2] == 'sbl' and (y[3], y[4]) == (c, v) for y in q); assert dis, (s, c, v); met.append('%d:%d' % (c, v))
    two = 'sign verses in the span, with the number of signs: %s; the row lists the same verses. RP quotations that meet a sign or are not contiguous in SBLGNT stand at %s, and SBLGNT\'s wording is disclosed at each (s06_an.py)' % (', '.join(sig) or 'none', ', '.join(sorted(set(met), key=lambda z: [int(n) for n in z.split(':')])) or 'no verse')
    two = two.replace("stand at no verse, and SBLGNT\'s wording is disclosed at each (s06_an.py)", 'stand at no verse of the row (s06_an.py).')
    nxt = (b[0], b[1] + 1) if b[1] < R.LAST_VERSE[b[0]] else (b[0] + 1, 1)
    st = P['rp_paragraph_starts']; mid = P['rp_paragraph_midverse_offsets']
    five = 'pmarks_Rev.json: RP pilcrow on the first verse %d:%d: %s; interior starts: %s; mid-verse: %s; on the verse after the span, %d:%d: %s' % (a + (('yes' if R.ref(*a) in st else 'no' + (' (a chapter\'s first verse, so nothing follows)' if a[1] == 1 else '')), ', '.join('%d:%d' % x for x in inside[1:] if R.ref(*x) in st) or 'none', ', '.join('%d:%d at %s' % (c, v, mid[R.ref(c, v)]) for c, v in inside if R.ref(c, v) in mid) or 'none') + nxt + ('yes' if R.ref(*nxt) in st else 'no' + (' (a chapter\'s first verse, so nothing follows)' if nxt[1] == 1 else ''),))
    three = 'span %s is on the WEB face at offset zero; every web:, rp: and sbl: token names a verse of its face (citation_sweep.py GREEN on the copy); the part holds neither 12:17, 12:18 nor 13:1, so §8 rule 11 does not arise' % r['span']
    return one, two, three, five
HAND = json.load(open(OUT + 'work/hand_checks.json', encoding='utf-8'))
NAMES = ['1 splices', '2 witness differences (§8 rule 10; C6)', '3 numbering and the standing clause', '4 the seam in Greek, from both sides', '5 marks in both directions', '6 the versional face', '7 tiers on Greek claims', '8 layer re-check (F-03)']
def sub(s):  # {rp 6 4 0 5} -> slice
    return re.sub(r'\{(rp|sbl) (\d+) (\d+) (\d+) (\d+)\}', lambda m: S(m.group(1), *[int(x) for x in m.groups()[1:]]) + ' (%s:Rev.%s.%s)' % m.groups()[:3], s)
checked = []
items = open(OUT + 'work/items.jsonl', 'wb'); n = 0; ids = list(ROWS)
for k, rid in enumerate(ids):
    one, two, three, five = gen(ROWS[rid]); h = {x: sub(y) for x, y in HAND[rid].items()}
    recs = LR.get(rid, []); cnt = {v: sum(1 for x in recs if x['verdict'] == v) for v in (H, C, U)}
    eight = '%d grammar, lemma or meaning claims re-checked against the extract: HOLDS %d, CONFLICTS %d, UNAVAILABLE %d. ' % (len(recs), cnt[H], cnt[C], cnt[U]) + h['8']
    res = [one, two + (' ' + h['2'] if '2' in h else ''), three, h['4'], five + '. ' + h['5'], h['6'], h['7'], eight]
    e = {'row_id': rid, 'checks': [{'step': a, 'result': b} for a, b in zip(NAMES, res)], 'layer_recheck': recs}
    checked.append(e)
    items.write((json.dumps({'row_id': rid, 'findings': [f for f in F if f['row_id'] == rid], 'rows_checked': e}, ensure_ascii=False) + '\n').encode('utf-8')); n += 1
    open(OUT + 'work/cursor.json', 'wb').write(json.dumps({'next': ids[k + 1] if k + 1 < len(ids) else 'DONE', 'saved': n}).encode())
items.close()
pins = json.load(open(OUT + 'work/pins.json', encoding='utf-8')); assert all(p['match'] for p in pins)
tiers = {t: sum(1 for f in F if f['tier'] == t) for t in ('byte', 'row', 'tier', 'wording')}
D = {'attempt_id': 'rev_review_l2o_w4_a1', 'execution_id': 'rev_review_l2o_w4_a1#e1', 'book': 'Rev', 'lane': 'L2O', 'part': 'W4', 'model_ordered': 'claude-opus-5-5',
     'rows_file': {'path': 'Rev/writer_landed/W4/W4_rows.jsonl', 'sha256': next(p['sha256'] for p in pins if p['path'].endswith('W4_rows.jsonl'))},
     'rows_reviewed': ids, 'findings': F, 'rows_checked': checked,
     'target_answers': json.loads(sub(json.dumps(HAND['targets'], ensure_ascii=False))),
     'tool_runs': HAND['tool_runs'],
     'greek_collation': {'strings_checked': 0, 'all_found': False, 'method': ''},
     'end_review': [],
     'summary': {'defects': sum(1 for f in F if f['kind'] == 'DEFECT'), 'concerns': sum(1 for f in F if f['kind'] == 'CONCERN'), 'by_tier': tiers},
     'unresolved_uncertainty': HAND['uncertainty'],
     'e19_selfreport': HAND['e19'], 'limit': 'one lens; candidate-only, non-authorizing research review'}
# ---- collation of every Greek run of the deliverable
allrp = list(W['rp'].items()); allsbl = list(W['sbl'].items()); miss = []; tot = bound = 0
def walk(o):
    global tot, bound
    if isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, str):
        for m in RUN.finditer(o):
            s = m.group(0); tot += 1
            post = re.match(r'[\u00b7.,;]?\s*\((?:Rev_)?(rp|sbl)(?:\.txt )?:?Rev\.(\d+)\.(\d+)', o[m.end():])
            pre = re.search(r'Rev_(rp|sbl)\.txt Rev\.(\d+)\.(\d+): $', o[:m.start()]) or (re.match(r'(rp|sbl):Rev\.(\d+)\.(\d+) \[', o))
            b = post or pre
            if b:
                bound += 1; ok = s in W[b.group(1)][(int(b.group(2)), int(b.group(3)))]
            else: ok = any(s in t for _, t in allrp) or any(s in t for _, t in allsbl)
            if not ok: miss.append((s, b and b.group(0)))
walk(D)
D['greek_collation'] = {'strings_checked': tot, 'all_found': not miss, 'method': 's10_build.py: every Greek-script run of the deliverable, signs kept, tested as an exact substring with no normalisation; %d runs that carry a reference are tested against that verse of Rev_rp.txt or Rev_sbl.txt, the other %d (claim texts cut short of their reference, and pairs set side by side) against every verse of the two files' % (bound, tot - bound)}
b = (json.dumps(D, ensure_ascii=False, indent=1) + '\n').encode('utf-8')
assert b'\r' not in b
open(OUT + 'lens_L2O_W4.json', 'wb').write(b)
print('findings', len(F), D['summary'], '| layer records', sum(len(x['layer_recheck']) for x in checked), '| greek', tot, 'bound', bound, 'miss', miss[:6])
print('sha256', hashlib.sha256(b).hexdigest(), len(b))
