"""Packet for the second reader of Acts' notes. Every statement and all evidence is cut by this script, never typed.
usage: mk_packet_N2.py SP DRAFT1 DRAFT4 V_CARRY N_FOLDER LIST.json OUT.md MAP.json"""
import json, sys, re, hashlib, difflib
from collections import Counter
from pathlib import Path
SP, D1, D4, V, N, LST, OUT, MAP = map(Path, sys.argv[1:9]); S = SP / 'Acts'; M8 = SP.parent
T = lambda p: Path(p).read_bytes().replace(b'\r\n', b'\n').decode('utf-8')
used = {}
def dg(p):
    p = Path(p); used[p] = hashlib.sha256(p.read_bytes().replace(b'\r\n', b'\n')).hexdigest(); return used[p][:16]
def full(p): return p if Path(p).is_absolute() else S / p
J = lambda p: json.loads(T(full(p)))
L = lambda p: [json.loads(x) for x in T(full(p)).split('\n') if x.strip()]
one = lambda v: json.dumps(v, ensure_ascii=False)
def cut(v, n):
    s = v if isinstance(v, str) else one(v); return s if len(s) <= n else s[:n] + f' … (cut here by the script; {len(s)} characters in the file)'
i3 = lambda x: x['decision_id'][-3:]
ev, secs = [], []
def sec(k, title, *src):
    secs.append(k); ev.append(f'\n## {k}. {title}'); [ev.append(f'From: {("sp_durable/Acts/" + str(s)) if not Path(s).is_absolute() else str(s).replace(chr(92), "/")} (sha256 {dg(full(s))}…)') for s in src]
a = ev.append

# ---- statements
TAG = {3: '1 16 21', 5: '2 16', 6: '3 4', 8: '5 6', 9: '5 6', 10: '5 7', 11: '5', 12: '5 6 12 14 24', 22: '5 6 7', 23: '13 14 17', 24: '2', 25: '4 16', 26: '16', 28: '1 11 17 24', 52: '9', 53: '9', 56: '11', 64: '8 24', 69: '10', 74: '12', 76: '12 7', 82: '12 7', 83: '12 7',
       105: '13 24', 106: '14 11', 107: '14 24', 109: '14 15', 110: '14 15', 117: '18', 122: '19', 124: '19', 125: '19 21', 126: '19 22', 127: '19', 128: '19', 130: '20', 132: '20 21', 133: '20', 134: '20', 135: '20', 136: '20 21', 137: '20 16', 138: '20 2', 139: '20', 140: '20', 141: '20', 147: '22', 149: '22'}
d1, d4 = T(D1).split('\n'), T(D4).split('\n'); old = set(d1)
chg = [n for n, x in enumerate(d4, 1) if x.strip() and x not in old]
SPLIT = re.compile(r'(?<=[.?!])(?:\*\*|”)?(?= +["“*`A-Z0-9])')
def parts(line):
    if line.startswith('|'):
        return [line]
    out, last = [], 0
    for m in SPLIT.finditer(line):
        e = m.end(); w = line[last:e]
        if re.search(r'(?:\bv|\bJ|\bG|\bK|\bed|\bvs)\.$', w) or re.search(r'\d\.$', w) and len(w) < 5: continue
        out.append(line[last:e]); last = e
    out.append(line[last:]); r = []
    for p in out:  # very short pieces stay with their neighbour
        if r and len(p.strip()) < 25: r[-1] += p
        else: r.append(p)
    return r
st, mp = [], []
def number(doc, n, line, tags):
    for p in parts(line):
        k = f'S{len(mp) + 1:03d}'; mp.append({'id': k, 'file': doc, 'line': n, 'text': p, 'evidence': tags.split()}); st.append(f'{k} [{" ".join("E" + t for t in tags.split())}] {p.strip()}')
st.append('# PART 1: THE NOTES (NOTES.md, draft v4), whole and in order\n\nLines with an S-number changed since the first draft and are yours to judge. Lines that begin with "same" did not change; they are here for the context.\n')
for n, x in enumerate(d4, 1):
    if not x.strip(): continue
    if n in chg: st.append(f'-- line {n}:'); number('NOTES', n, x, TAG[n])
    elif x.startswith('|') and 84 <= n <= 101: st.append(f'same {n}| {x.split("|")[1].strip()}: (a row of the same table, unchanged; its two texts are in E12)')
    else: st.append(f'same {n}| {x}')
dl = T(S / 'DISPUTES_Acts.md').split('\n'); h = next(i for i, x in enumerate(dl) if x.startswith('## '))
DT = ['1', '1 2 11 14 17', '1', '5 9 8', '8 9', '5 8', '9 11', '12 5', '24 11', '2 3', '12']
st.append('\n# PART 2: DISPUTES_Acts.md, everything above its first passage\n'); q = 0
for n, x in enumerate(dl[:h], 1):
    if not x.strip(): continue
    st.append(f'-- line {n}:'); number('DISPUTES', n, x, DT[q] if q < len(DT) else '1'); q += 1

# ---- evidence
ROWS = 'fix_pass/applied/rows_after_fix_lanes.v3.jsonl'; rows = L(ROWS); R = {i3(r): r for r in rows}
sec('E1', 'The 154 rows, the verse count, the strategy', ROWS, 'verse_inventory.json')
a(f'counted: rows {len(rows)}; whole sha256 of the file {used[S / ROWS]}; confidence {one(Counter(r["confidence"] for r in rows))}')
vi = J('verse_inventory.json'); a('verse_inventory.json, top: ' + cut({k: v for k, v in vi.items() if not isinstance(v, (list, dict))} if isinstance(vi, dict) else {'verses': len(vi)}, 900)); a('strategy file, first lines: ' + cut(' / '.join(x for x in T(S / 'book_strategy_Acts.md').split('\n')[:8] if x), 700))
a('passages: ' + '; '.join(f"{i3(r)} {r['span'].replace('Acts.', '').replace('.', ':')}" for r in rows))
for t in ('FT1', 'FT2'):
    f, v = f'decision_trail/find_tests/{t}/find_test_{t}.json', f'decision_trail/find_tests/{t}/verify_{t}.json'
    if t == 'FT1': sec('E2', "The two newcomers' tests", f, v, f.replace('FT1', 'FT2'), v.replace('FT1', 'FT2'), 'decision_trail/index/decision_index_Acts.v1.jsonl')
    F, G = J(f), J(v)
    a(f'- {t} report: ' + one({k: F[k] for k in ('reviewer_model', 'index_sha256', 'disputes_sha256', 'answer_decision_id', 'span', 'who_decided')}) + ' steps: ' + cut([s.get('command', '')[-120:] for s in F['steps']], 560) + ' answer: ' + cut(F['answer'], 330))
    a(f'- {t} check by script: ' + one({k: G[k] for k in ('three_hardest', 'steps_as_the_standard_counts', 'steps_by_its_own_report', 'limit', 'fits', 'passed', 'models', 'index_sha256_named')}))
a('- the index as it is now (listed for publishing): sha256 ' + used[S / 'decision_trail/index/decision_index_Acts.v1.jsonl'] + '; earlier copies in the same folder: ' + ', '.join(sorted(p.name for p in (S / 'decision_trail/index').glob('*.pre_*'))))
SD = SP / 'campaign/decision_index/STANDARD_DRAFT.v1.md'; a(f'- the standard ({SD.as_posix()[-60:]}, {dg(SD)}…): ' + cut(next(x for x in T(SD).split('\n') if 'trail_reader_test.v<N>.json' in x and x.startswith('|')), 900))
a('- the first five headings of the page DISPUTES_Acts.md, in order: ' + one(re.findall(r'(?m)^## .*$', T(S / 'DISPUTES_Acts.md'))[:5]) + '; the five hardest the index program named when it built the index listed for publishing: ' + re.search(r'"hardest": (\[[^\]]*\])', T(V / 'hide1/o.txt'))[1])
sec('E3', 'The permission to close with the find test not met, whole', 'fable_end_review/routed_items.find_test.v1.jsonl'); a(T(S / 'fable_end_review/routed_items.find_test.v1.jsonl').strip())
sec('E4', 'The receipt sidecar, whole; and does the closing script name the find test?', 'close/receipt_sidecar.v1.json', 'close/run_closer_acts.py'); rs = J('close/receipt_sidecar.v1.json'); f3 = L('fable_end_review/routed_items.find_test.v1.jsonl')[0]
for k_, w_, v_ in (('attempts', rs['find_test'], f3['runs']), ('words', rs['find_test']['owner_authorization'], f3['owner_words']['words'])):
    if w_[k_] == v_: w_[k_] = 'THE SAME, word for word, as in E3 (compared by the script)'
a(cut(one(rs), 3600))
for p in (S / 'close/run_closer_acts.py', S / 'close/closer_dry_run.v3.out'): a(f'counted: "find_test" or "find test" stands {len(re.findall(r"(?i)find[_ ]test", T(p)))} times in {p.name}')
CF = 'close/confirm.final.v2.json'; c = J(CF); sec('E5', 'The joined confirm record (without its long list of rows, which is counted instead)', CF)
a('- verdict: ' + c['verdict'] + '; reviewer_model: ' + c['reviewer_model']); a('- verdict_rests_on: ' + cut(c['verdict_rests_on'], 700)); a('- note: ' + cut(c['note'], 1700))
w = c['which_reader_checked_which_row']; g = {}
for x in w: g.setdefault((x['rests_on'], 'changed' if x['changed_fields'] else 'unchanged', '+'.join(sorted({str(q['lane']) for q in (x['confirm_readers'] or [])}))), []).append(i3(x))
for k, v in g.items(): a(f'- counted: {len(v)} rows, {k[1]}, confirm readers {k[2] or "none"}, rests_on {cut(k[0], 150)}' + (': ' + ' '.join(v) if len(v) < 30 else ''))
a('- step_1: ' + cut(c['step_1'], 400)); a('- step_2 sittings: ' + one([[z['lane'], z['reader_model']] for z in c['step_2']['sittings']])); a('- step_2 flags: ' + one([{k: cut(z.get(k), 120) for k in ('item', 'decision_id', 'field', 'what_the_reader_said')} for z in c['step_2']['flags']])); s4 = c['step_4']
for k in s4:
    if k not in ('rows_sha256', 'ranges_beside_them', 'name_a_changed_neighbour', 'rest_on_steps_1_and_3_with_no_confirm_reader', 'the_same_and_one_statement_tested_by_a_confirm_reader'): a(f'- step_4 {k}: ' + (cut(s4[k], 330) if k != 'unchanged_neighbours' else f"{len(s4[k])} rows: " + ' '.join(x[-3:] for x in s4[k])))
a('- step_3 what_these_readers_had_of_each_row: ' + cut(c['step_3']['what_these_readers_had_of_each_row'], 700)); a('- statements_called_false_count: ' + one(c['statements_called_false_count'])); a('- declined: ' + cut(c['declined'], 700))
c = J('review/confirm.json'); sec('E6', 'The first confirm pass, as joined', 'review/confirm.json')
for k in ('reviewer_model', 'pass_means', 'counts_as_written', 'edges_asked', 'sources', 'left_behind'): a(f'- {k}: ' + cut([[z.get('lane'), z.get('execution_id')] for z in c[k]] if k == 'sources' else c[k], 1000))
a(f'- counted: checked_decision_ids {len(c["checked_decision_ids"])}')
f = 'fix_pass/confirm/v5_neighbours/CR5/confirm_CR5.json'; c = J(f); sec('E7', 'The fifth confirm reader', f); a('- top: ' + cut({k: v for k, v in c.items() if not isinstance(v, (list, dict))}, 700))
def movers(A, B):
    r = {x: i for i, x in enumerate(B)}; v = [r[x] for x in A]; n = len(v); best = [1] * n; prev = [-1] * n
    for i in range(n):
        for j in range(i):
            if v[j] < v[i] and best[j] + 1 > best[i]: best[i], prev[i] = best[j] + 1, j
    i = max(range(n), key=lambda q: best[q]) if n else -1; keep = set()
    while i >= 0: keep.add(i); i = prev[i]
    return [x for i, x in enumerate(A) if i not in keep]
def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
vs = [x for x in walk(c) if isinstance(x.get('verdict'), str)]; a('- counted verdicts: ' + one(Counter(x['verdict'] for x in vs)))
for x in vs:
    if x['verdict'].lower() not in ('true', 'stands', 'holds', 'right'): a('- ' + cut(x, 900))
for x in vs:
    if any(s in one(x) for s in ('same unnamed subject', 'what 15:36 had proposed')) : a('- one of the two sentences in 15:36-41: ' + cut(x, 900))
a('- edges: ' + cut(c.get('edges') or [x for x in vs if 'edge' in one(x)[:120]], 1700))
r = J('decision_trail/ruling/ruling.json'); f1 = J('decision_trail/ruling/FIRST.json'); sec('E8', 'The judge', 'decision_trail/ruling/ruling.json', 'decision_trail/ruling/FIRST.json')
a('- judge_model ' + r['judge_model'] + '; first_division_cuts_the_seam ' + one(r['first_division_cuts_the_seam']) + '; final_cuts ' + one(r['final_cuts'])); a('- FIRST seams: ' + one(f1['seams']) + '; unsure: ' + one(f1['unsure'])); a('- FIRST why, on 21:36-22:6: ' + cut({k: v for k, v in f1['why'].items() if k.startswith(('21:3', '22:5'))}, 700)); a('- ruling before it saw the rows: ' + one([{k: (cut(v, 330) if isinstance(v, str) else v) for k, v in z.items() if isinstance(v, (str, bool))} for z in r['ruling_before_the_rows']['rulings']])[:4200]); a('- after the rows: ' + cut(r['after_the_rows'], 500))
P = 'decision_trail/readers/places_for_the_parent.v1.json'; p = J(P); S7 = 'decision_trail/readers/seven_one_not_shown.v1.json'; s = J(S7)
sec('E9', "What the two full readers asked for; the edges of their text files; was 7:1 shown?", P, S7)
for k, v in p['verdicts'].items(): a(f'- verdicts, {k}: ' + cut(v, 850))
a('- text_file_edges: ' + cut(p['text_file_edges'], 900)); a('- capitals: ' + cut(p['capitals'], 800)); a('- 7:1 not shown: ' + cut({k: v for k, v in s.items() if k != 'lanes'}, 1500)); a('- 7:1, lanes looked at: ' + ', '.join(s['lanes']))
e28 = next(e for e in J('disputes.json')['entries'] if i3(e) == '028'); a('- 7:1, who ruled it (disputes.json, entry 028): ' + cut({k: e28.get(k) for k in ('escalation', 'ruling')}, 900))
sec('E10', '24:7 in the three texts, in the row and in the word data', 'Acts_rp.txt', 'Acts_sbl.txt', 'Acts_web_clean.txt', 'decision_trail/acts_24_7_word_data.v1.md')
for f, n in (('Acts_rp.txt', 'RP working copy'), ('Acts_sbl.txt', 'SBLGNT')):
    m = dict(l.split('\t', 1) for l in T(S / f).split('\n') if '\t' in l); a(f"- {n} 24:7: {m.get('Acts.24.7', 'NO SUCH VERSE')}")
x = T(S / 'Acts_web_clean.txt').split('===== ACTS 24 =====')[1]; a('- WEB, 24:6 to 24:8: ' + one([l for l in x.split('\n') if re.match(r'\[v\] [678]\b', l)][:3])); a('- word data note, whole: ' + cut(T(S / 'decision_trail/acts_24_7_word_data.v1.md'), 1300))
for k, v in R['131'].items():
    if '24:7' in one(v): a(f'- row 131 field {k}, around 24:7: ' + ' … '.join(one(v)[max(0, m.start() - 160):m.end() + 160] for m in list(re.finditer('24:7', one(v)))[:3]))
F = J('close/notes_figures.v2.json'); sec('E11', 'Figures counted by a script', 'close/notes_figures.v2.json')
for k, v in F.items():
    if k not in ('worker_run_keys', 'row_statements_called_false_file', 'end_review_listed_under_passages'): a(f'- {k}: {cut(v, 800)}')
FF = 'fix_pass/row_statements_called_false.v4.json'; d = J(FF); D = J('disputes.json'); E = {i3(e): e for e in D['entries']}
_pg = {re.sub(r'^[0-9]+[.] Acts ', '', x.split('\n')[0]).strip(): x for x in re.split(r'(?m)^## ', T(S / 'DISPUTES_Acts.md'))[1:]}
def _sp(r):
    m = re.match(r'Acts[.]([0-9]+)[.]([0-9]+)-Acts[.]([0-9]+)[.]([0-9]+)$', r['span']); return f'{m[1]}:{m[2]}-{m[4]}' if m[1] == m[3] else f'{m[1]}:{m[2]}-{m[3]}:{m[4]}'
PG = {i3(r): _pg[_sp(r)] for r in rows if _sp(r) in _pg}; ERL = [x for q in sorted((S / 'fable_end_review').glob('*.jsonl')) for x in T(q).split('\n') if x.strip()]; CK = {}
sec('E12', 'The statements in the rows that a reader called false', FF, 'disputes.json'); a('- what: ' + cut(d['what'], 700)); a('- ' + one({k: v for k, v in d.items() if isinstance(v, int)}))
for i in d['items'] + d['also_called_false_in_a_finding']:
    e = E[i3(i)]; a(f"- {i3(i)} ({i['reader']}): row: {one(i['statement'])}; reader: {one(cut(i['why_the_reader_calls_it_false'], 110).replace(' (cut here by the script; ', ' ('))}"); q_ = one(i['statement'])[1:-1]; n_c = {'word for word in the row': i['statement'] in ' '.join(v for v in R[i3(i)].values() if isinstance(v, str)), 'at its passage on the page DISPUTES_Acts.md': i['statement'] in PG[i3(i)], 'the reader\'s own words against it there too': i['why_the_reader_calls_it_false'][:40] in PG[i3(i)], 'in a line of the end-review list that names the passage': any(q_ in x and i['decision_id'] in x for x in ERL)}; [CK.setdefault(k_, []).append(f"{i3(i)} ({i['reader']})") for k_, v_ in n_c.items() if not v_]; CK.setdefault('n', []).append(1)
a(f"- counted over the {len(CK.pop('n'))} marks above, does the statement stand there? " + '; '.join(f"{k_}: {'all' if k_ not in CK else 'all but ' + ', '.join(CK[k_])}" for k_ in ('word for word in the row', 'at its passage on the page DISPUTES_Acts.md', 'the reader\'s own words against it there too', 'in a line of the end-review list that names the passage'))); a('- entry 083, still_open: ' + cut(E['083']['still_open'], 700)); a('- entry 083, end_review_items: ' + cut(E['083']['end_review_items'], 800))
CD = {'CD1': 'v1/landed/CD1', 'CD2': 'v1/landed/CD2', 'CD3': 'v1/landed/CD3', 'CD4': 'v2/landed/CD4_e2', 'CD5': 'f1/landed/CD5', 'CD6': 'f2/landed/CD6'}
fs = {k: next(x for q in sorted((S / 'decision_trail/confirm').glob(v.rsplit('/', 1)[0] + '/' + v.rsplit('/', 1)[1] + '*')) for x in sorted(q.glob('verdicts_*.jsonl')) if '.pre_' not in x.name) for k, v in CD.items()}
sec('E13', 'The six runs that compared the write-up with its sources (CD1 to CD6)', *[x.relative_to(S).as_posix() for x in fs.values()]); tot = Counter()
for k, x in fs.items():
    v = L(x.relative_to(S).as_posix()); q = Counter(y['verdict'] for y in v); a(f'- counted, {k}: {len(v)} fields, {one(q)}')
    if k in ('CD1', 'CD2', 'CD3', 'CD4'): tot.update(q)
    if k in ('CD5', 'CD6'): [a(f'  - {k} not accepted: ' + cut({z: y.get(z) for z in ('entry', 'field', 'verdict', 'reason')}, 300)) for y in v if y['verdict'] not in ('ACCEPT', 'TRUE', 'accept', 'BORNE_OUT', 'SUPPORTED')]
a('- counted, CD1 to CD4 together: ' + one(tot)); tr = 'decision_trail/confirm/v1/triage/'
for x in ('triage_E1.v1.md', 'triage_E1b.v1.md', 'pattern_u.v1.summary.txt'): a(f'- {tr}{x} ({dg(S / tr / x)}…): ' + cut(re.sub(r'\s+', ' ', T(S / tr / x)), 150))
x = J(tr + 'fixes_after_CD5.v1.json'); a(f'- {tr}fixes_after_CD5.v1.json ({dg(S / tr / "fixes_after_CD5.v1.json")}…): ' + cut(x, 420)); a('- fable_end_review/routed_items.disputes_after_confirm.v1.jsonl: ' + cut(T(S / 'fable_end_review/routed_items.disputes_after_confirm.v1.jsonl'), 480))
TR = 'decision_trail/trail_reader_test.v1.json'; t = J(TR); sec('E14', 'The readers of the write-up', TR)
a('- readers of the record: name (model, version read): own verdict; passages graded (deci), real, thin, false, findings (find)')
for r in t['readers'] + t['earlier_readers']: a(f"- {r['reader']} ({r['model_ordered'].replace('claude-', '')}, {r['version_read'].replace('record version', 'v')}): {r['own_verdict']}; " + ' '.join(f'{k[:4]} {v}' for k, v in r['counts'].items()))
for r in t['prose_readers']: a(f"- prose reader {r['reader']} ({r['model_ordered']}, {r['version_read']}): parts " + ', '.join(f"{q['part']} {'stands' if q['stands'] else 'DOES NOT STAND'}" for q in r['parts']))
first = {}
for m in t['grades']: k = [z.get('grade') for z in (m.get('earlier_marks') or m.get('marks') or [m])]; first[i3(m)] = 'false' if 'false' in k else 'thin' if 'thin' in k else 'real'
a(f"- counted: passages graded {len(t['grades'])}; without an entry: {[i3(m) for m in t['grades'] if i3(m) not in E]}; the grade this record keeps for each (it does not take in the later answers below) {one(Counter(m['grade'] for m in t['grades']))}, not real {[(i3(m), m['grade']) for m in t['grades'] if m['grade'] != 'real']}")
a('- counted, marks per passage with earlier marks: ' + '; '.join(f"{i3(m)}: earlier {'/'.join(z['reader'] + ' ' + str(z['grade']) for z in m['earlier_marks'])}, now {'/'.join(z['reader'] + ' ' + str(z['grade']) for z in m['marks'])}" for m in t['grades'] if m.get('earlier_marks')))
a('- counted, findings: ' + one(Counter('from a ruling or our own step' if x['reader'].startswith('not a reader') else 'a reader' for x in t['findings'])) + '; answers ' + one(Counter(x['answer'] for x in t['findings'])) + f"; not_followed {len(t['not_followed'])}, each with why_not: {all(x.get('why_not') for x in t['not_followed'])}")
la = [(re.search(r'later_answer_(K[0-9]+)', x['record'])[1], J(SP / x['record'])) for x in t['later_answers']]; a(f"- counted, later answers, asked for after the entry was corrected: {len(la)} readers; {sum(len(y['answers']) for _, y in la)} answers on {len({i3(z) for _, y in la for z in y['answers']})} passages; reader, passage, first mark > later mark: " + '; '.join(k + ' ' + ', '.join(f"{i3(z)} {next((w['grade'] for w in y['first'] if w['decision_id'] == z['decision_id']), '?')}>{z['grade']}" for z in y['answers']) for k, y in la)); a('- readers_note: ' + t['readers_note']); [a('- limit: ' + (x if x.startswith('The record was corrected') else cut(x, 340))) for x in t['limits'] if not x.startswith(('K1 and P1', 'K4, K5', 'K25 opened', 'The prose readers V1', 'The find test'))]
a('- 2:42-47, how its findings were answered: ' + cut([{k: x[k] for k in ('id', 'answer', 'how')} for x in t['findings'] if x.get('decision_id') == next(r['decision_id'] for r in rows if r['span'].startswith('Acts.2.42'))], 1400))
e1, e2 = 'review/record_check/edit_v1/E1/edit_check_E1.json', 'review/record_check/edit_v2/E2/edit_check_E2.json'; sec('E15', 'The two wording checks', e1, e2)
x = J(e1); a('- E1: ' + one({k: v for k, v in x.items() if isinstance(v, (str, int)) and 'sha' not in k})); [a('  - fault: ' + cut(y, 230)) for y in x['faults']]; a('- E2: ' + cut({k: v for k, v in J(e2).items() if 'sha' not in k}, 620))
for pat in ('record_answers.v2.json',):
    for q in sorted(S.rglob(pat))[:1]:
        z = json.loads(T(q)); u = [y for y in walk(z) if any(isinstance(v, str) and re.search(r'edit_check|wording|acts_edit', v) for v in y.values())]; a(f'- {q.relative_to(S).as_posix()} ({dg(q)}…), parts that name the wording checks: ' + cut(u, 420))
sec('E16', 'The checks before the close', 'close/trail_check.v1.out', 'close/suite_report.v1.out', 'close/closer_dry_run.v3.out'); a('- trail check: ' + cut(T(S / 'close/trail_check.v1.out'), 700)); a('- suite: ' + cut(T(S / 'close/suite_report.v1.out').replace(' ' * 2, '').replace(chr(10), ' '), 420)); a('- dry run, end: ' + T(S / 'close/closer_dry_run.v3.out')[-260:])
a('- files in the book folder or in close/ that look like a closing receipt: ' + one([p.name for q in (S, S / 'close') for p in q.iterdir() if re.search(r'(?i)clos.*receipt|receipt.*clos|gate_report', p.name)]))
WR = 'decision_trail/worker_runs.v4.jsonl'; sec('E17', 'Every worker run', WR); wr = L(WR); a(f'counted: {len(wr)} runs; without instructions or launch message: {sum(not (y.get("instructions") and y.get("launch_message")) for y in wr)}')
a('; '.join(f"{y['run'].replace('acts_', '')} {'+'.join(y['model_measured']) if isinstance(y['model_measured'], list) else y['model_measured']}".replace('claude-', '') for y in wr))
n1, n1b = 'review/record_check/notes_v1/N1/notes_check_N1.json', 'review/record_check/notes_v1/N1/notes_check_N1.what_was_done.json'; sec('E18', 'The first reader of these notes', n1, n1b, 'close/NOTES.draft.v1.md'); x, y = J(n1), J(n1b)
a('- reader: ' + one({k: x[k] for k in ('attempt_id', 'reviewer_model', 'last_line_read')})); a(f"- faults {len(x.get('faults', []))}; followed {y['faults_followed']}, not followed {y['faults_not_followed']}; reader's model measured {y['reader_model_measured']}"); a('- keys and sizes of the answer: ' + one({k: len(v) for k, v in x.items() if isinstance(v, list)}))
o = json.loads(T(LST)); dg(LST); pt = [q['path'] for q in o['files']]; sec('E19', 'The list of files to publish (a trial run of the script; the real one is made after you)', LST)
a(f"- count {o['count']}, bytes {o['bytes']}"); 
for k in ('left_out_of_the_book_folder', 'left_out_other', 'named_but_not_a_file_of_this_book', 'files_with_the_local_account_name'): a(f'- {k}: ' + cut(o[k], 560))
a('- cited_and_left_out: ' + '; '.join(f"{q['path'].replace('sp_durable/', '')} [{q['reason'][:34]}]" for q in o['cited_and_left_out'])[:5200])
a('- counted on the list: whole texts of Acts: ' + one([q for q in pt if re.search(r'Acts_(rp|sbl|web)', q)]) + '; names with "transcript": ' + str(sum('transcript' in q for q in pt)) + '; with "mirror": ' + str(sum('mirror' in q for q in pt)) + '; with ".pre_": ' + one([q for q in pt if '.pre_' in q]) + '; "packet" or "pack": ' + str(sum('pack' in q for q in pt)))
a('- scan of all listed files (scan4.out, last line): ' + T(V / 'scan4.out').strip().split('\n')[-1][:300]); a('- counted: verses in Acts_rp.txt ' + str(sum(l.startswith('Acts.') for l in T(S / 'Acts_rp.txt').split('\n'))) + ', in Acts_sbl.txt ' + str(sum(l.startswith('Acts.') for l in T(S / 'Acts_sbl.txt').split('\n'))))
sec('E20', 'The trial in a copy of main', V / 'ct3.out', V / 'ps4.out', V / 'run_checks.py')
a('The copy was main plus the listed files (an earlier trial run of the list, same files and digests), plus campaign/decision_index for the last checks. "rc" 0 means the script passed; "last" is the end of what it printed.')
sc = T(V / 'run_checks.py')
for l in T(V / 'ct3.out').split('\n'):
    if l.strip():
        x = json.loads(l) if l.startswith('{') else {'line': l}; m = re.search(r'\("' + re.escape(str(x.get('check'))) + r'", \[(?:"-m", )?([^,\]]+(?:"[^"]*")?)', sc); x['last'] = x.get('last', '')[-60:]; x = {k_: v_ for k_, v_ in x.items() if not (k_ in ('last', 'err') and str(v_).strip() in ('', '}'))}; x.pop('s', 0); x.pop('check', 0) if m else 0; a('- ' + (m[1][:60] + ': ' if m else '') + cut(x, 420))
for n_ in ('marks', 'register', 'universals', 'mark_claims'): a(f'- {n_}.log begins: ' + T(V / f'ct3/{n_}.log')[:90].replace('\n', ' '))
a('- trail_check.log, what is not met in the copy: ' + ' | '.join(x.replace('sp_durable/Acts/', '')[:170] for x in T(V / 'ct3/trail_check.log').split('\n') if x.startswith('UNMET')))
x = [T(S / 'decision_trail/index/unplaced_records_Acts.v1.jsonl'), T(V / 'ct3/idx/unplaced_records_Acts.v1.jsonl')]; k = [{one([json.loads(l)['file'], json.loads(l)['at']]) for l in z.split('\n') if l.strip()} for z in x]; a(f'- counted, unplaced records: filed {len(k[0])}, copy {len(k[1])}; only in the filed one: ' + one(Counter(z.split('"')[1].rsplit('/', 1)[1] for z in sorted(k[0] - k[1]))))
ix = [[json.loads(l) for l in T(z).split('\n') if l.strip()] for z in (S / 'decision_trail/index/decision_index_Acts.v1.jsonl', V / 'ct3/idx/decision_index_Acts.v1.jsonl')]; a('- counted, index lines whose uncertain_records differ (passage, filed, copy): ' + one([(y.get('span'), len(y.get('uncertain_records') or []), len(z.get('uncertain_records') or [])) for y, z in zip(*ix) if y.get('uncertain_records') != z.get('uncertain_records')])); a('- index built in the working folder with files of the scratch folder saved_2026-12-21 hidden: ' + T(V / 'hide2/o.txt')[-330:].replace('\n', ' '))
a(f"- made-up test files: counted in the working folder under Acts/orchestrator_scratch/saved_2026-12-21: {sum(1 for q in (S / 'orchestrator_scratch/saved_2026-12-21').rglob('*') if q.is_file() and re.search(r'json', q.suffix))} json or jsonl files in all, by name {one(dict(Counter(q.name for q in (S / 'orchestrator_scratch/saved_2026-12-21').rglob('*') if q.is_file() and re.search(r'json', q.suffix)).most_common(7)))}; the run above hid all of them, so this packet does not show which of them the program took for versions of the book")
pz = [re.sub(r'(?m)^## [0-9]+[.] ', '## ', T(z)) for z in (S / 'DISPUTES_Acts.md', V / 'ct3/page.md')]; pg = [re.findall(r'(?m)^## .*$', z) for z in pz]; a(f'- the page, its running numbers in the headings left aside: passage headings filed {len(pg[0])}, copy {len(pg[1])}, same set {sorted(pg[0]) == sorted(pg[1])}, same lines in any order {sorted(pz[0].split(chr(10))) == sorted(pz[1].split(chr(10)))}; the fewest headings that must move to turn one order into the other: ' + one(movers(*pg)))
for n_ in ('integrity', 'confirm', 'toolkit_selfcheck'): a(f'- {n_}.log: ' + re.sub(r'\s+', ' ', T(V / f'ct3/{n_}.log')).replace('C:\\tmp\\logos-scripture-graph\\m8-lean-close\\acts_clean_test1\\tree\\', '<copy>\\')[-240 if n_ != 'toolkit_selfcheck' else 0:][:420])
a('- the same selfcheck in the working folder (self_live.out): ' + re.sub(r'\s+', ' ', T(V / 'self_live.out'))[:180]); a('- scripts on the list, and how many name a fixed place on one computer (ps4.out): ' + T(V / 'ps4.out').split('\n')[0]); a(f"- counted on the list: .py files {sum(q.endswith('.py') for q in pt)}")
BT = Path('C:/tmp/logos-scripture-graph/m8-lean-close/acts_clean_test1/base_tree.json'); sec('E21', 'What main held on the day of the trial', BT); b = json.loads(T(BT)); pp = [x['path'] for x in b['tree']]; ac = sorted({q for q in pp if re.search(r'(^|/)Acts/chunks\.jsonl$', q)})
a(f"- main at {b['sha']}: {len(pp)} paths; under campaign/decision_index: {sum('campaign/decision_index' in q for q in pp)}; under M8_fable/sp_durable/Acts: {sum('sp_durable/Acts/' in q for q in pp)}"); a('- other divisions of Acts on main (files named Acts/chunks.jsonl): ' + one([q.replace('.ai/scratch/multi_model_bible_chunking/', '') for q in ac])[:1500]); a('- whole Greek texts on main under M8_fable/greek_substrate: ' + one(sorted({'/'.join(q.split('/')[4:6]) for q in pp if 'M8_fable/greek_substrate/' in q}))[:700])
RI = M8 / 'lexical_substrate/RESOURCE_INDEX.md'; SR = M8 / 'lexical_substrate/STAGING_RECEIPT.v1.json'; AS = M8 / 'lexical_substrate/C_greek_lexicons/abbott-smith.tei.xml'; sec('E22', 'The dictionary', ROWS, 'disputes.json', RI, SR, N / 'T976/SOURCE_TEXT_ATTRIBUTION.proposed.md')
a(f"- counted: rows that name Abbott {sum('Abbott' in one(r) for r in rows)} of {len(rows)}; entries of disputes.json {sum('Abbott' in one(e) for e in D['entries'])} of {len(D['entries'])}"); OT = re.compile(r'\b(BDAG|BAGD|LSJ|Liddell|Thayer|Louw|TBESG|TEGMC|STEPBible|Moulton|Milligan|Danker|Strong)\w*')
a('- counted, other dictionary names: rows ' + one(Counter(m for r in rows for m in set(OT.findall(one(r))))) + '; entries ' + one(Counter(m for e in D['entries'] for m in set(OT.findall(one(e))))) + '; "lexicon" in rows ' + str(sum('exicon' in one(r) for r in rows)))
a('- receipt for the file: ' + cut(re.search(r'\{[^{}]*translatable-exegetical-tools/Abbott-Smith[^{}]*\}', T(SR))[0], 520)); x = T(RI).split('\n'); a('- resource index, lines on it: ' + cut(' / '.join(l for l in x if 'Abbott' in l or 'C_greek_lexicons' in l), 900))
x = T(AS); a('- the file itself, its head: ' + cut(re.sub(r'\s+', ' ', x[:x.find('<body')]), 420)); a('- the file itself: "licen[cs]e", "public domain" or "copyright" in its head: ' + str(len(re.findall(r'(?i)licen[cs]e|public domain|copyright', x[:x.find('<body')])))); x = T(N / 'T976/SOURCE_TEXT_ATTRIBUTION.proposed.md'); a('- the credit file proposed for main: ' + cut(x[x.find('## Abbott-Smith'):], 980))
sec('E24', 'The list for the end review', 'fable_end_review/routed_items.r178.v1.jsonl'); al = [(p.name, x) for p in sorted((S / 'fable_end_review').glob('*.jsonl')) for x in L('fable_end_review/' + p.name)]
a(f"- counted: {len(al)} lines in {len({n_ for n_, _ in al})} files; status {one(Counter(str(x.get('status')) for _, x in al))}; settled: {one([x['id'] for _, x in al if x.get('status') == 'settled_in_the_fix_pass'])}"); a(f"- counted: entries of disputes.json with end_review_items {sum(bool(e.get('end_review_items')) for e in D['entries'])} of {len(D['entries'])}; would_change_it that begins UNAVAILABLE {sum(one(e.get('would_change_it')).strip(chr(34)).startswith('UNAVAILABLE') or 'UNAVAILABLE' in one(e.get('would_change_it')) for e in D['entries'])}"); a('- passages without an entry: ' + '; '.join(f"{i3(r)} {r['span'].replace('Acts.', '').replace('.', ':')}" for r in rows if i3(r) not in E))
for n_, x in al:
    tx = one(x)
    if n_ == 'routed_items.confirm.v1.jsonl' or x.get('id') in ('Acts-THIN-K4-132', 'Acts-ROWS-083') : a(f'- {n_[13:-6]}: ' + cut({k: v for k, v in x.items() if k not in ('book', 'schema') and 'sha' not in k}, 1100 if x.get('id') == 'Acts-THIN-K4-132' else 480))
    elif '21:40' in tx and n_ == 'routed_items.ruling_and_readers.v1.jsonl' and '21:39' in tx: a(f'- {n_[13:-6]}: ' + cut(x, 900))
bad = [m for m in mp for t_ in m['evidence'] if 'E' + t_ not in secs]; assert not bad, bad[:3]
head = ['# Packet N2: the changed lines of the notes for Acts, the opening of its page of hard decisions, and the records behind them\n', 'Read BRIEF.md first. "001" to "154" are the passages. "counted" means that the script that made this packet counted it in the file named. "[E5 E7]" after a number says where to look first; other letters may matter too. File digests are of the text with plain line endings, and long ones are cut to 12 or 16 characters.\n']
told = '\n'.join(st); ev = [re.sub(r'\b[0-9a-f]{64}\b', lambda m: m[0] if m[0] in told else m[0][:12] + '…', re.sub(r'"schema": "[^"]*", ', '', x)) for x in ev]; body = '\n'.join(head + st + ['\n# PART 3: THE EVIDENCE'] + ev) + '\n'; body = body.replace('C:/Users/lowel/', '<home>/').replace('C:\\Users\\lowel\\', '<home>\\').replace('C:\\\\Users\\\\lowel\\\\', '<home>\\\\')
body = body.replace('\r', ''); OUT.write_bytes(body.encode('utf-8')); MAP.write_bytes((json.dumps({'changed_lines': chg, 'statements': mp, 'evidence': secs, 'files': {str(k).replace('\\', '/'): v for k, v in used.items()}}, ensure_ascii=False, indent=1) + '\n').encode('utf-8'))
sz = {}; k = None
for l in body.split('\n'):
    if l.startswith('## E'): k = l.split('.')[0][3:]
    sz[k] = sz.get(k, 0) + len(l.encode()) + 1
print(len(body.encode()), 'bytes', hashlib.sha256(body.encode()).hexdigest(), 'statements', len(mp), Counter(m['file'] for m in mp), 'changed', len(chg)); print(sz)
