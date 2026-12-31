import json,hashlib,sys,collections
from pathlib import Path
p=Path(sys.argv[1]); b=p.read_bytes(); d=json.loads(b.decode('utf-8')); view=Path('Acts/fix_pass/confirm/v5_neighbours/view_CR5.md').read_bytes()
it=json.loads(Path('Acts/fix_pass/confirm/v5_neighbours/items_CR5.json').read_text(encoding='utf-8'))
print('keys',list(d)); print('CR',b.count(b'\r'),'sha',hashlib.sha256(b).hexdigest(),'schema',d['schema'],d['attempt_id'],d['reviewer_model'])
print('view sha ok',d['view_sha256']==hashlib.sha256(view).hexdigest(),'last',d['last_line_read'])
s=d['statements']; print('n',len(s),'in order',[x['n'] for x in s]==['S%03d'%i for i in range(1,92)] or [x['n'] for x in s][:3],collections.Counter(x['verdict'] for x in s))
print('edges',json.dumps(d['edges'],ensure_ascii=False)[:700]); print('else',json.dumps(d['anything_else'],ensure_ascii=False)[:1500])
txt=view.decode('utf-8'); noq=[x['n'] for x in s if not (x.get('words') and x['words'].strip())]; print('no words',noq[:20])
norm=lambda t:' '.join(t.split()); bad=[(x['n'],x['words'][:80]) for x in s if x.get('words') and norm(x['words']) not in norm(txt)]; print('words not in the view',len(bad),bad[:12])
for x in s:
    if x['verdict']!='TRUE': print(json.dumps(x,ensure_ascii=False))
I=it if isinstance(it,list) else it.get('items') or it
print(type(I).__name__, json.dumps((I[56] if isinstance(I,list) else {}),ensure_ascii=False)[:600])
