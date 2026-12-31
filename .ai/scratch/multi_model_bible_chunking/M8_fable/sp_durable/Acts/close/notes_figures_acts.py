"""Every figure in Acts' NOTES that a script can count, from the record's own files. Run from the folder that holds Acts/.
usage: notes_figures_acts.py OUT.json"""
import json, glob, hashlib, sys
from collections import Counter
A = 'Acts/'
J = lambda p: json.load(open(A + p, encoding='utf-8'))
L = lambda p: [json.loads(x) for x in open(A + p, encoding='utf-8') if x.strip()]
sha = lambda p: hashlib.sha256(open(A + p, 'rb').read()).hexdigest()
ROWS = 'fix_pass/applied/rows_after_fix_lanes.v3.jsonl'
rows = L(ROWS)
ref = lambda s: s.replace('Acts.', '').replace('.', ':')
span = {r['decision_id']: tuple(ref(x) for x in r['span'].split('-')) for r in rows}
starts = [span[r['decision_id']][0] for r in rows]
ends_final = [span[r['decision_id']][0] for r in rows[1:]]
o = {'rows_sha256': sha(ROWS), 'rows': len(rows), 'confidence': dict(Counter(r['confidence'] for r in rows))}
E = J('disputes.json')['entries']
o['hard_decisions'] = len(E)
o['no_entry'] = [r['decision_id'][-3:] for r in rows if r['decision_id'] not in {e['decision_id'] for e in E}]
o['would_change_it_UNAVAILABLE'] = sum('UNAVAILABLE' in json.dumps(e['would_change_it']) for e in E)
W = L('decision_trail/worker_runs.v3.jsonl')
o['worker_runs'] = len(W)
def ms(w):
    m = w.get('model_measured') or w.get('model') or '?'
    return m if isinstance(m, str) else json.dumps(m, sort_keys=True)
o['worker_runs_by_model'] = dict(Counter(ms(w) for w in W))
o['worker_run_keys'] = list(W[0])
C = J('decision_trail/readers/comparison.v1.json')
D = C['own_divisions']
old_neither = [b['at'] for b in D['breaks_neither_drew']]
o['first_divisions_before_fix'] = {'breaks': D['our_boundaries'], 'sonnet': D['sonnet_cut'], 'fable': D['fable_cut'], 'both': D['both_cut'], 'neither': len(old_neither)}
lack = D['cuts_we_do_not_have']
S = set(lack['sonnet']); F = set(lack['fable'])
only_s_not = set(D['only_sonnet_did_not_cut']); only_f_not = set(D['only_fable_did_not_cut']); nei = set(old_neither)
# breaks before the fix pass = the final ones with 7:1 put back to 7:2
old = [('7:2' if b == '7:1' else b) for b in ends_final]
assert '7:1' in ends_final and '7:2' not in ends_final and len(old) == D['our_boundaries'], (len(old))
sc = {b for b in old if b not in only_s_not and b not in nei} | S
fc = {b for b in old if b not in only_f_not and b not in nei} | F
assert len(sc & set(old)) == D['sonnet_cut'] and len(fc & set(old)) == D['fable_cut']
fin = set(ends_final)
o['first_divisions_final'] = {'breaks': len(fin), 'sonnet': len(sc & fin), 'fable': len(fc & fin), 'both': len(sc & fc & fin), 'neither': len(fin - sc - fc),
    'both_drew_we_lack': [b for b in lack['fable'] if b in S and b not in fin], 'one_drew_we_lack': sorted((S ^ F) - fin), 'neither_list': [b for b in ends_final if b not in sc and b not in fc]}
un = {b['at']: (b['sonnet_unsure'], b['fable_unsure']) for b in D['breaks_neither_drew']}
nl = o['first_divisions_final']['neither_list']
o['neither_unsure'] = {'both': sum(all(un[b]) for b in nl), 'one': sum(sum(un[b]) == 1 for b in nl), 'none': [b for b in nl if not any(un[b])]}
o['closeness_sonnet_fable'] = C['closeness_table']
n = 0; st = Counter()
for f in sorted(glob.glob(A + 'fable_end_review/routed_items.*.jsonl')):
    if '.pre_' in f: continue
    for l in open(f, encoding='utf-8'):
        if l.strip(): n += 1; st[str(json.loads(l).get('status'))] += 1
o['end_review_lines'] = n; o['end_review_status'] = dict(st)
o['end_review_listed_under_passages'] = sum(len(e.get('end_review_items') or []) for e in E)
T = J('decision_trail/trail_reader_test.v1.json')
o['record_readers'] = len(T['readers']); o['prose_readers'] = len(T['prose_readers'])
o['findings'] = len(T['findings']); o['not_followed'] = len(T['not_followed'])
o['find_tests'] = [{k: t.get(k) for k in ('steps', 'lookups', 'passed', 'unit')} for t in [*(T['earlier_find_tests'] if isinstance(T['earlier_find_tests'], list) else [T['earlier_find_tests']]), T['find_test']]]
P = J('decision_trail/acts_greek_parse_disagreements.v2.json')
o['parse_disagreements'] = len(P['pairs']); o['parse_boundary_rests'] = sum(not str(p['boundary_rests_on_it']).startswith('NO') for p in P['pairs'])
o['chapters_not_opened_by_a_passage'] = [c for c in range(1, 29) if f'{c}:1' not in starts]
o['row_statements_called_false_file'] = {k: (v if isinstance(v, (int, str)) else len(v)) for k, v in J('fix_pass/row_statements_called_false.v3.json').items()}
open(sys.argv[1], 'w', encoding='utf-8', newline='\n').write(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
for k, v in o.items(): print(k, ':', json.dumps(v, ensure_ascii=False)[:420])
