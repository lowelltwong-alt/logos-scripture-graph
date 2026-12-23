from common import *
a,b=int(sys.argv[1]),int(sys.argv[2])
F=['span','unit_type','confidence','parent_collection','boundary_rationale','boundary_evidence_refs','strongest_rejected_alternative','observed_substrate_signals','device_notes','lxx_vs_mt','confidence_reason','strong_or_hebrew_tags_used','literature_type_guess']
for i in range(a-1,b):
    r=rows[i]; print('=====',r['decision_id'])
    for k in F:
        v=r[k]
        if isinstance(v,list): v=' || '.join(map(str,v))
        print('['+k+']',v)
