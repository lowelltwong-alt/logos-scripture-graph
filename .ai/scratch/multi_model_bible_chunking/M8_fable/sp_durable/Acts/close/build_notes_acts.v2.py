"""Fills the tables, lists and figures of Acts' NOTES from the record's own files. Run from the folder that holds Acts/.
usage: build_notes_acts.v2.py TEMPLATE.md FIGURES.json OUT.md   (OUT must not exist)"""
import json, sys, glob
from collections import Counter
A = 'Acts/'
J = lambda p: json.load(open(p, encoding='utf-8'))
t = open(sys.argv[1], encoding='utf-8', newline='').read(); f = J(sys.argv[2])
rows = {r['decision_id']: r['span'].replace('Acts.', '').replace('.', ':') for r in map(json.loads, open(A + 'fix_pass/applied/rows_after_fix_lanes.v3.jsonl', encoding='utf-8'))}
def short(s):
    a, b = s.split('-'); return a if a == b else (a + '-' + (b.split(':')[1] if a.split(':')[0] == b.split(':')[0] else b))
S = lambda n: short(rows['M8-Acts-' + n])
key = lambda v: tuple(map(int, v.split(':')))
NUM = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()
j = J(A + 'fix_pass/row_statements_called_false.v4.json')
seen, table = {}, []
for i in j['items'] + j['also_called_false_in_a_finding']:
    seen.setdefault((i['decision_id'], i['statement']), i['why_the_reader_calls_it_false'])
for (d, s), w in sorted(seen.items(), key=lambda x: x[0][0]):
    assert '|' not in s + w
    table.append(f'| {short(rows[d])} ({d[-3:]}) | {s} | {w} |')
nf, pf = len(table), len({d for d, _ in seen})
assert nf == j['statements_with_those_in_findings'] == 22 and pf == j['passages_with_those_in_findings'] == 18
# the confirm record must give the same count and the same three kinds of reading as the text says
c = J(A + 'close/confirm.final.v2.json')
assert c['rows_sha256'] == f['rows_sha256'] == j['rows_sha256'] and c['verdict'] == 'pass' and len(c['checked_decision_ids']) == 150
assert nf in c['statements_called_false_count'].values() and pf in c['statements_called_false_count'].values() and len(c['false_and_left_for_the_end_review']) == nf
assert len(c['step_4']['rest_on_steps_1_and_3_with_no_confirm_reader']) == 19 and len(J(A + 'review/confirm.json')['checked_decision_ids']) == 129
# grades and later answers
rt = J(A + 'decision_trail/trail_reader_test.v1.json')
g, first = Counter(), {}
for x in rt['grades']:
    first.setdefault(x['decision_id'], []).append(x['grade'])
assert all(len(v) == 1 for v in first.values())
worst = lambda v: 'false' if 'false' in v else ('thin' if 'thin' in v else 'real')
g = Counter(worst(v) for v in first.values())
bad = {p for p, v in first.items() if worst(v) != 'real'}
BY_WORDS = next(d for d, s in rows.items() if short(s) == '2:42-47')
again, who = {}, set()
for p in glob.glob(A + 'decision_trail/readers/K*/later_answer_K*.json'):
    q = J(p); who.add(p.replace('\\', '/').split('/')[-2])
    for x in q['answers']:
        again.setdefault(x['decision_id'], []).append(x['grade'])
assert set(again) < bad, set(again) - bad
now_real = [p for p, v in again.items() if set(v) == {'real'}]
assert set(again) - set(now_real) == {'M8-Acts-132'} and S('132') == '24:10-21', set(again) - set(now_real)
assert bad - set(again) == {BY_WORDS}, bad - set(again)
ours = sum(1 for x in rt['findings'] if str(x.get('reader', '')).startswith('not a reader'))
D = f['first_divisions_final']; C = f['closeness_sonnet_fable']
put = {'ROWS_SHA': f['rows_sha256'], 'NO_ENTRY': ', '.join(S(n) for n in f['no_entry']),
       'NONE': ', '.join(f['neither_unsure']['none']), 'NEITHER': ', '.join(D['neither_list']), 'ONE': ', '.join(sorted(D['one_drew_we_lack'], key=key)),
       'CLOSE': ', '.join(f'{k} {v}' for k, v in C.items()), 'FALSE': '\n'.join(table),
       'S024': S('024'), 'S035': S('035'), 'S083': S('083'), 'S052': S('052'), 'NFALSE': str(nf), 'PFALSE': str(pf), 'PFALSE2': str(pf),
       'RUNS': str(f['worker_runs']), 'LINES': str(f['end_review_lines']), 'GRADERS': str(f['record_readers']), 'GRADED': str(len(first)),
       'REAL': str(g['real']), 'THIN': str(g['thin']), 'FALSEG': str(g['false']), 'FINDINGS': str(f['findings'] - ours), 'NOTF': str(f['not_followed']), 'OURS': NUM[ours],
       'AGAIN_R': str(len(who)), 'AGAIN_P': str(len(again)), 'TF': str(len(bad)), 'TF2': str(len(bad)), 'NOWREAL': str(len(now_real))}
assert len(f['no_entry']) == 13 and f['hard_decisions'] == 141 and len(first) == 143
for k, v in put.items():
    assert t.count(f'@@{k}@@') >= 1 and (k in ('S083',) or t.count(f'@@{k}@@') == 1), k
    t = t.replace(f'@@{k}@@', v)
assert '@@' not in t
open(sys.argv[3], 'x', encoding='utf-8', newline='').write(t)
print(len(t.encode()), 'bytes', {k: v for k, v in put.items() if len(v) < 30})
