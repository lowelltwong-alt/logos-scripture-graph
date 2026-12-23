from common import *
for r in rows: print(r['decision_id'][-3:],r['span'][4:].replace('Heb.',''),r['unit_type'],r['confidence'],r['parent_collection'][:3])
