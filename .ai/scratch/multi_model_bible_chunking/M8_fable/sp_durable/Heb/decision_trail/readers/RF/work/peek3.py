import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', newline='\n')
SP = r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb'
for n in ('pmarks_Heb.json', 'heb_device_inventory.json', 'strategy_plan_Heb.json'):
    o = json.load(open(SP + '\\' + n, encoding='utf-8'))
    print('#####', n)
    for k, v in o.items():
        t = type(v).__name__; l = len(v) if hasattr(v, '__len__') else ''
        sub = ''
        if isinstance(v, dict): sub = ','.join(list(v.keys())[:14])[:230]
        elif isinstance(v, list) and v: sub = json.dumps(v[0], ensure_ascii=False)[:150]
        print(' ', k, t, l, sub)
