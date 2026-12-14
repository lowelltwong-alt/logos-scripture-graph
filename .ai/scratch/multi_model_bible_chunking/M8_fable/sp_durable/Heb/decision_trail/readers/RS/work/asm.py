import json,hashlib,sys
from common import *
d=json.load(open('judg.json',encoding='utf-8'))
extra=json.load(open('extra.json',encoding='utf-8')) if __import__('os').path.exists('extra.json') else {"open_end_rulings":[],"end_review":[],"book_level":[]}
rs=[d[r['decision_id']] for r in rows if r['decision_id'] in d]
out={"schema":"m8_heb_full_read.v1","book":"Heb","lane":"RS","reviewer_model":"claude-sonnet-5-5","rows_sha256":"d4022e5dbe1fb24764883a5b63ba37a2356222e17dd96d76e5cec20a24380cea","rows":rs,"open_end_rulings":extra["open_end_rulings"],"end_review":extra["end_review"],"book_level":extra["book_level"]}
OUT=r'C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_RS'
fn=OUT+r'\review_RS.json'
open(fn,'w',encoding='utf-8',newline='\n').write(json.dumps(out,ensure_ascii=False,indent=1)+'\n')
json.dump({"done_rows":len(rs),"next_row":len(rs)+1,"status":"partial" if len(rs)<63 else "ready_for_final_check","execution":"heb_RS_e1"},open(OUT+r'\work\cursor.json','w'))
print(len(rs),hashlib.sha256(open(fn,'rb').read()).hexdigest())
