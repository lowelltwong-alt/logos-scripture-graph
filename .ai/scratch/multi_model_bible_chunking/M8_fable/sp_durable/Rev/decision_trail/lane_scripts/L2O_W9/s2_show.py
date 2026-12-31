import json, sys
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W9\work"
rows = [json.loads(l) for l in open(W + r"\W9_rows.jsonl", encoding='utf-8')]
sel = sys.argv[1:] or None
for r in rows:
    if sel and r['decision_id'] not in sel: continue
    print("=" * 20, r['decision_id'])
    for k, v in r.items():
        if k in ('book', 'model_id', 'non_authorizing', 'review_status', 'writer_part', 'writer_attempt_id', 'language'):
            continue
        print(f"[{k}] " + (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)))
