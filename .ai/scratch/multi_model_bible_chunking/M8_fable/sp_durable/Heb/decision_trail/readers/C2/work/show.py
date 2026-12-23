import json,sys
ids=sys.argv[1:]
rows={}
for l in open('review/Heb_rows.v3.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['decision_id']]=r
for i in ids:
    r=rows[i]
    print('=====',i,r['span'],r['unit_type'],r['confidence'],r['parent_collection'])
    for k in ['boundary_rationale','boundary_evidence_refs','strongest_rejected_alternative','device_notes','lxx_vs_mt','confidence_reason','observed_substrate_signals','literature_type_guess','strong_or_hebrew_tags_used']:
        v=r[k]
        print('--',k,':',json.dumps(v,ensure_ascii=False) if not isinstance(v,str) else v)
