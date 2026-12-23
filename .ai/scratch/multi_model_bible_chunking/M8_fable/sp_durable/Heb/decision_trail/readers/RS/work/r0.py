from common import *
print(len(rows)); r=rows[0]
for k,v in r.items(): print(k, len(json.dumps(v,ensure_ascii=False)), str(v)[:120].replace('\n',' '))
import statistics
print([len(json.dumps(x,ensure_ascii=False)) for x in rows][:10])
rp=tx('Heb_rp.txt'); print(list(rp.items())[:2]); print(list(tx('Heb_web_clean.txt').items())[:2])
