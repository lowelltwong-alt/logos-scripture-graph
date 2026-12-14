import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', newline='\n')
EX = r'C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P1.v1.jsonl'
def trunc(v, d=0):
    if isinstance(v, dict): return {k: trunc(x, d+1) for k, x in list(v.items())[:25]}
    if isinstance(v, list): return [trunc(x, d+1) for x in v[:2]] + (['...%d' % len(v)] if len(v) > 2 else [])
    if isinstance(v, str): return v[:70]
    return v
n = 0; kinds = {}
with open(EX, encoding='utf-8') as f:
    for line in f:
        o = json.loads(line); n += 1
        k = o.get('kind') or o.get('type') or o.get('record') or ','.join(sorted(o.keys()))[:60]
        if k not in kinds:
            kinds[k] = 1
            print('LINE', n, json.dumps(trunc(o), ensure_ascii=False)[:1800])
        else: kinds[k] += 1
print(n, kinds)
