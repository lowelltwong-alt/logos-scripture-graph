import json, sys
OUT = 'C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W4/'
rows = [json.loads(l) for l in open(OUT + 'work/W4_rows.copy.jsonl', encoding='utf-8')]
a, b = int(sys.argv[1]), int(sys.argv[2])
skip = {'book', 'model_id', 'writer_part', 'writer_attempt_id', 'language', 'non_authorizing', 'review_status', 'wj_or_red_letter_considered', 'frontier_flag_considered'}
if a == 1:
    print('fields', len(rows[0]), list(rows[0]))
    for k in skip:
        print(k, sorted({str(r[k]) for r in rows}))
for r in rows[a-1:b]:
    print('=' * 30, r['decision_id'])
    for k, v in r.items():
        if k in skip or k == 'decision_id': continue
        if isinstance(v, list):
            print(f'[{k}]')
            for i, x in enumerate(v): print(f'  {i}: {x}')
        else:
            print(f'[{k}] {v}')
