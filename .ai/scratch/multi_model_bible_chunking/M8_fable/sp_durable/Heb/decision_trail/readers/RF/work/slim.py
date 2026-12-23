import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', newline='\n')
SP = r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb'
rows = [json.loads(l) for l in open(SP + r'\review\Heb_rows.v1.jsonl', encoding='utf-8') if l.strip()]
DROP = {'book', 'model_id', 'chunk_index_in_book', 'wj_or_red_letter_considered', 'frontier_flag_considered', 'non_authorizing', 'review_status', 'writer_part', 'writer_decision_id', 'writer_attempt_id', 'language', 'writer_model', 'continuation'}
TAIL = ' Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation'
odd = []
for i, x in enumerate(rows):
    for k in ('wj_or_red_letter_considered', 'non_authorizing', 'continuation', 'language', 'review_status', 'writer_model', 'model_id'):
        odd.append((k, json.dumps(x.get(k))))
    if TAIL.strip() not in x['device_notes']: print('NO-ATTRIBUTION', i)
import collections
print({k: dict(collections.Counter(v for kk, v in odd if kk == k)) for k in set(k for k, _ in odd)})
for b in range(2, 13):
    with open('slim_b%d.txt' % b, 'w', encoding='utf-8', newline='\n') as f:
        for i in range(b * 5, min(63, b * 5 + 5)):
            x = rows[i]; f.write('==================== %d\n' % i)
            for k, v in x.items():
                if k in DROP: continue
                if k == 'device_notes': v = v.replace(TAIL, ' [ATTR]')
                f.write(k + ': ' + (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)) + '\n')
