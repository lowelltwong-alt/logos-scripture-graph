"""Packet for the fresh reader of Acts' NOTES draft: the records behind each statement, cut by script, never typed.
usage: mk_packet_N1.py DRAFT.md FIGURES.json OUT_STEM   (writes OUT_STEM_1.md and OUT_STEM_2.md; from the folder that holds Acts/)"""
import json, sys, re, hashlib
A = 'Acts/'
J = lambda p: json.load(open(A + p, encoding='utf-8'))
L = lambda p: [json.loads(x) for x in open(A + p, encoding='utf-8') if x.strip()]
one = lambda v: json.dumps(v, ensure_ascii=False)
out = []
def sec(letter, title, src): out.append(f'\n## {letter}. {title}\n\nFrom: {src}\n')
draft = open(sys.argv[1], encoding='utf-8').read().split('\n')
out.append('# Packet N1: the notes for Acts, and the records they speak of\n\n# PART 1: THE NOTES, line by line\n\nThe number at the start of each line is the line number in the notes. It is not part of the text.\n')
out += [f'{i}| {x}' for i, x in enumerate(draft, 1) if x.strip()]
out.append('\n# PART 2: THE RECORDS\n\nLetters A to D are in this file, E to Q in the second. Every letter is cut from the record by a script. "001" to "154" are the passages.')

sec('A', 'Figures counted by a script', 'the files of the record; script close/notes_figures_acts.py')
F = json.load(open(sys.argv[2], encoding='utf-8'))
for k, v in F.items():
    if k not in ('worker_run_keys', 'row_statements_called_false_file', 'end_review_listed_under_passages'): out.append(f'- {k}: {one(v)}')

rows = L('fix_pass/applied/rows_after_fix_lanes.v3.jsonl')
rid = lambda r: r['decision_id'][-3:]
sec('B', 'The 154 passages: number, verses, confidence', 'fix_pass/applied/rows_after_fix_lanes.v3.jsonl')
out.append('; '.join(f"{rid(r)} {r['span'].replace('Acts.', '').replace('.', ':')} {r['confidence']}" for r in rows))
sec('C', 'The reasons in five rows, whole', 'the same file, field boundary_rationale')
for r in rows:
    if rid(r) in ('027', '028', '131', '153', '121'): out.append(f"- {rid(r)}: {r['boundary_rationale']}\n")

E = {e['decision_id'][-3:]: e for e in J('disputes.json')['entries']}
sec('D', 'What the record says of the two disputed places', 'disputes.json, entries 027, 028, 120, 121')
for i in ('027', '028', '120', '121'):
    e = E[i]
    for k in ('escalation', 'ruling', 'before_after', 'outcome', 'still_open'): out.append(f'- {i} {k}: {one(e.get(k))}')
sec('E', 'What the two full readers asked for', 'decision_trail/readers/places_for_the_parent.v1.json, verdicts')
P = J('decision_trail/readers/places_for_the_parent.v1.json')
for k, v in P['verdicts'].items():
    for x in (v if isinstance(v, list) else [v]): out.append(f'- {k}: {one(x)}')
sec('F', 'Capitals, and the edges of the readers\' text files', 'the same file; "cut" means the reader drew a break there before it saw our rows')
out.append(one(P['capitals'])); out.append(one(P['text_file_edges']))
S = J('decision_trail/readers/seven_one_not_shown.v1.json')
sec('G', 'Was 7:1 shown to the readers before they divided the text?', 'decision_trail/readers/seven_one_not_shown.v1.json (all but the list of places looked through)')
out.append(one({k: v for k, v in S.items() if k != 'lanes'})); out.append('lanes looked at: ' + ', '.join(S['lanes']))
C = J('decision_trail/readers/comparison.v1.json')
sec('H', 'Where each reader had no break of ours, and breaks of theirs that we do not have (rows before the fix pass)', 'decision_trail/readers/comparison.v1.json, own_divisions')
out.append(one(C['own_divisions']))
c = J('review/confirm.json')
sec('I', 'The confirm pass', 'review/confirm.json')
for k, v in c.items():
    if k in ('checks', 'items', 'verdicts', 'rows'): continue
    s = one(v); out.append(f'- {k}: ' + (s if len(s) < 3500 else s[:1500] + f' … (cut here by the script: {len(s)} characters)'))
log = open(A + 'freeze/CYCLE_STATE.md', encoding='utf-8').read().split('\n')
sec('J', 'The script that damaged sentences', 'freeze/CYCLE_STATE.md, the section of 2026-12-22T06:56:56Z')
out += [x for x in log if x.startswith('MISTAKE (orchestrator, third today, the scripted sign rewrite)')]
x = J('fix_pass/landing/FX3/e2/compare_FX3_e1_e2.json')
sec('K', 'The two runs of the third fix lane', 'fix_pass/landing/FX3/e2/compare_FX3_e1_e2.json')
out.append(one(x['kinds'])); out += [f"- item {d['n']}, row {d['e1']['row'][-3:]}: first run {d['e1']['way']}; second run {d['e2']['way']}" for d in x['diffs']]
out += ['- from freeze/CYCLE_STATE.md: ' + x for x in log if x.startswith('Verdicts, 170 items:')]
W = L('decision_trail/worker_runs.v3.jsonl')
sec('L', 'Every worker run: name, model measured, result', 'decision_trail/worker_runs.v3.jsonl')
out.append('; '.join(f"{w['run']} {'+'.join(w['model_measured']) if isinstance(w['model_measured'], list) else w['model_measured']} [{str(w['result'])[:42]}]" for w in W))
T = J('decision_trail/trail_reader_test.v1.json')
sec('M', 'The readers of the write-up', 'decision_trail/trail_reader_test.v1.json, and each reader\'s own report')
for r in T['readers'] + T['earlier_readers']:
    rep = json.load(open(r['record'], encoding='utf-8'))
    out.append(f"- {r['reader']} ({r['run']}, {r['version_read']}): verdict {r['own_verdict']}; counts {one(r['counts'])}; boundary_wrong in its report: {one(rep.get('boundary_wrong'))}; parts: " + ', '.join(f"{p['part']} {'stands' if p['stands'] else 'DOES NOT STAND'}" for p in r['measured_reading'].get('parts', [])))
for r in T['prose_readers']:
    out.append(f"- prose reader {r['reader']} ({r['run']}, {r['version_read']}): parts: " + ', '.join(f"{p['part']} {'stands' if p['stands'] else 'DOES NOT STAND'}" for p in r['parts']) + f"; findings that stand: {r.get('findings_that_stand')}")
for g in ('thin', 'false'): out.append(f'- first grade {g}: ' + ', '.join(m['decision_id'][-3:] for m in T['grades'] if any(k.get('grade') == g for k in (m.get('earlier_marks') or m.get('marks') or [m]))) )
from collections import Counter
out.append('- grades now: ' + one(Counter(m['grade'] for m in T['grades'])) + '; not real now: ' + ', '.join(f"{m['decision_id'][-3:]} {m['grade']}" for m in T['grades'] if m['grade'] != 'real'))
out.append('- findings by who made them: ' + one(Counter('ruling or our own step, not a reader' if f['reader'].startswith('not a reader') else f['id'].split('-')[0] for f in T['findings'])) + '; answers: ' + one(Counter(f['answer'] for f in T['findings'])))
out.append('- later answers: ' + ', '.join(re.search(r'later_answer_(K\d+)', a['record'])[1] for a in T['later_answers']))
out += ['- limit: ' + (l if isinstance(l, str) else one(l)) for l in T['limits']]
sec('N', 'The two newcomers\' tests', 'the same file, find_test and earlier_find_tests')
out.append(one({k: v for k, v in T['find_test'].items() if k not in ('answer', 'given')})); out.append(one(T['earlier_find_tests']))
sec('O', 'The statements in the rows that a reader called false', 'fix_pass/row_statements_called_false.v3.json')
d = J('fix_pass/row_statements_called_false.v3.json')
for i in d['items'] + d['also_called_false_in_a_finding']: out.append(f"- {i['decision_id'][-3:]} ({i['reader']}): row: {one(i['statement'])}; reader: {one(i['why_the_reader_calls_it_false'])}")
sec('P', 'Verses that the texts print differently', 'Acts_rp.txt (RP), Acts_sbl.txt (SBLGNT), Acts_web_clean.txt (WEB)')
want = ['8.36', '8.37', '8.38', '15.33', '15.34', '15.35', '19.40', '19.41', '24.6', '24.7', '24.8', '28.28', '28.29', '28.30']
for f, n in (('Acts_rp.txt', 'RP'), ('Acts_sbl.txt', 'SBLGNT')):
    m = dict(l.rstrip('\n').split('\t', 1) for l in open(A + f, encoding='utf-8') if '\t' in l)
    out += [f"- {n} {w}: {m.get('Acts.' + w, 'NO SUCH VERSE')}" for w in want]
web = open(A + 'Acts_web_clean.txt', encoding='utf-8').read()
WEBV = {}; ch = None
for l in web.split('\n'):
    h = re.match(r'===== ACTS (\d+) =====', l)
    if h: ch = h[1]; continue
    m = re.match(r'\[v\] (\d+)\s?(.*)', l)
    if m and ch: WEBV[f'{ch}.{m[1]}'] = m[2] or '(an empty marker)'
out += [f"- WEB {w}: {WEBV.get(w, 'NO SUCH VERSE')}" for w in want]
D = J('decision_trail/acts_greek_parse_disagreements.v2.json')
sec('Q', 'Words that RP and SBLGNT parse differently', 'decision_trail/acts_greek_parse_disagreements.v2.json')
out += [f"- {p.get('ref') or p.get('verse') or p.get('where')}: boundary rests on it: {str(p['boundary_rests_on_it'])[:140]}" for p in D['pairs']]
cut = next(i for i, x in enumerate(out) if x.startswith('\n## E. '))
files = [out[:cut], ['# Packet N1, second file: the records, letters E to Q'] + out[cut:]]
for n, part in enumerate(files, 1):
    p = f'{sys.argv[3]}_{n}.md'; b = ('\n'.join(part) + '\n').encode('utf-8'); open(p, 'wb').write(b)
    print(p[-16:], len(b), 'bytes', hashlib.sha256(b).hexdigest()[:12])
