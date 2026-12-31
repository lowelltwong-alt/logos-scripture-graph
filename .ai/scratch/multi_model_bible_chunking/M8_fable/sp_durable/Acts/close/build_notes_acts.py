"""Fills the tables and lists of Acts' NOTES from the record's own files. Run from the folder that holds Acts/.
usage: build_notes_acts.py TEMPLATE.md FIGURES.json OUT.md"""
import json, sys
t = open(sys.argv[1], encoding='utf-8').read(); f = json.load(open(sys.argv[2], encoding='utf-8'))
rows = {r['decision_id']: r['span'].replace('Acts.', '').replace('.', ':') for r in map(json.loads, open('Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl', encoding='utf-8'))}
def short(s):
    a, b = s.split('-'); return a if a == b else (a + '-' + (b.split(':')[1] if a.split(':')[0] == b.split(':')[0] else b))
key = lambda v: tuple(map(int, v.split(':')))
j = json.load(open('Acts/fix_pass/row_statements_called_false.v3.json', encoding='utf-8'))
seen, table = {}, []
for i in j['items'] + j['also_called_false_in_a_finding']:
    seen.setdefault((i['decision_id'], i['statement']), i['why_the_reader_calls_it_false'])
for (d, s), w in sorted(seen.items(), key=lambda x: x[0][0]):
    assert '|' not in s + w
    table.append(f'| {short(rows[d])} ({d[-3:]}) | {s} | {w} |')
assert len(table) == j['statements_with_those_in_findings'] == 20 and len({d for d, _ in seen}) == j['passages_with_those_in_findings'] == 17
D = f['first_divisions_final']
C = f['closeness_sonnet_fable']
put = {'ROWS_SHA': f['rows_sha256'], 'NO_ENTRY': ', '.join(short(rows['M8-Acts-' + n]) for n in f['no_entry']),
       'NONE': ', '.join(f['neither_unsure']['none']), 'NEITHER': ', '.join(D['neither_list']), 'ONE': ', '.join(sorted(D['one_drew_we_lack'], key=key)),
       'CLOSE': ', '.join(f'{k} {v}' for k, v in C.items()), 'FALSE': '\n'.join(table)}
for k, v in put.items():
    assert t.count(f'@@{k}@@') == 1, k
    t = t.replace(f'@@{k}@@', v)
assert '@@' not in t
open(sys.argv[3], 'w', encoding='utf-8', newline='\n').write(t)
print(len(t.encode()), 'bytes')
