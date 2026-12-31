import json,re
D=json.load(open('C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W4/lens_L2O_W4.json',encoding='utf-8'))
n=0
for x in D['rows_checked']:
    n+=int(x['checks'][0]['result'].split()[0])
    print(x['row_id'],'|',x['checks'][1]['result'][:420],'|',x['checks'][4]['result'][:230])
print('quoted total',n)
for f in D['findings'][:2]: print(json.dumps(f,ensure_ascii=False)[:1300])
print(json.dumps(D['target_answers'],ensure_ascii=False)[:600]); print(D['greek_collation'])
