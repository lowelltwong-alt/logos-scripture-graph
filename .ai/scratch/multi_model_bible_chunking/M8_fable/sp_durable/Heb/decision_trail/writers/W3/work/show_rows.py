import json,sys
for l in open(sys.argv[1],encoding='utf-8'):
    d=json.loads(l)
    if d['decision_id'] not in sys.argv[2:]: continue
    print('=====',d['decision_id'],d['span'],d['unit_type'],d['confidence'],d['frontier_flag_considered'])
    print('R:',d['boundary_rationale']); print('A:',d['strongest_rejected_alternative']); print('N:',d['device_notes'].replace('Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation','[AG]')); print('C:',d['confidence_reason'])
