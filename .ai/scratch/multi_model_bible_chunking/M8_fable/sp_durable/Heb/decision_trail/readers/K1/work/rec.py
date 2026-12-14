import json,sys
# usage: python rec.py  (reads a python-literal-free JSON object from stdin) appends to decisions.jsonl; replaces same decision_id
d=json.loads(sys.stdin.read())
rows=[]
try: rows=[json.loads(l) for l in open('decisions.jsonl',encoding='utf-8')]
except FileNotFoundError: pass
rows=[r for r in rows if r['decision_id']!=d['decision_id']]+[d]
open('decisions.jsonl','w',encoding='utf-8',newline='\n').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
print(len(rows))
