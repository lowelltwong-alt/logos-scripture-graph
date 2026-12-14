import json, sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', newline='\n')
SP = r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb'
inv = json.load(open(SP + '\\heb_device_inventory.json', encoding='utf-8'))
F = inv['formulae']
if sys.argv[1] == 'peek':
    k = sys.argv[2]; print(json.dumps(F[k], ensure_ascii=False)[:1200])
elif sys.argv[1] == 'at':
    # formulas hitting verses in range
    def cv(s): c, v = s.split(':'); return (int(c), int(v))
    a, b = cv(sys.argv[2]), cv(sys.argv[3])
    for k, e in F.items():
        blob = json.dumps(e, ensure_ascii=False)
        hits = set()
        for m in re.finditer(r'Heb\.(\d+)\.(\d+)', blob):
            t = (int(m.group(1)), int(m.group(2)))
            if a <= t <= b: hits.add(t)
        if hits: print(k, ' '.join('%d:%d' % h for h in sorted(hits)))
