import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', newline='\n')
SP = r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb'
def sk(v, d=0, mx=3):
    if isinstance(v, dict):
        if d >= mx: return '{%d keys: %s}' % (len(v), ','.join(list(v.keys())[:8]))
        return {k: sk(x, d+1, mx) for k, x in list(v.items())[:40]}
    if isinstance(v, list):
        return ['len %d' % len(v)] + [sk(x, d+1, mx) for x in v[:2]]
    if isinstance(v, str): return v[:60]
    return v
for n, mx in (('pmarks_Heb.json', 2), ('heb_device_inventory.json', 2), ('strategy_plan_Heb.json', 2)):
    o = json.load(open(SP + '\\' + n, encoding='utf-8'))
    print('#####', n); print(json.dumps(sk(o, 0, mx), ensure_ascii=False)[:3500])
