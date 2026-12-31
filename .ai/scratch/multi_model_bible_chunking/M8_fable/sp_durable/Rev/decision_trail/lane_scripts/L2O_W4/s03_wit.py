import sys, json
sys.path.insert(0, 'C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/tools')
import rev_lib as R
SPR = 'C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/'
W = R.load_witnesses(); P = R.load_pmarks()
print('PMARK KEYS', {k: (type(v).__name__, len(v) if hasattr(v, '__len__') else v) for k, v in P.items()})
span = [(5, 13), (5, 14)] + [(6, v) for v in range(1, 18)] + [(7, v) for v in range(1, 18)] + [(8, v) for v in range(1, 9)]
def has(key, r):
    v = P.get(key)
    return v is not None and r in v
for c, v in span:
    r = 'Rev.%d.%d' % (c, v)
    fl = []
    for k, val in P.items():
        if isinstance(val, (list, dict)) and r in val:
            fl.append(k + ('=' + json.dumps(val[r], ensure_ascii=False)[:160] if isinstance(val, dict) else ''))
    print('##', r, '|'.join(fl))
    print(' RP ', W['rp'][(c, v)])
    print(' SBL', W['sbl'][(c, v)])
    print(' WEB', W['web'][(c, v)])
    print(' skel_equal', R.skeleton(W['rp'][(c, v)]) == R.skeleton(W['sbl'][(c, v)]))
d = json.load(open(SPR + 'rev_web_departures.v1.json', encoding='utf-8'))
print('DEP keys', list(d))
def walk(o):
    if isinstance(o, dict):
        s = json.dumps(o, ensure_ascii=False)
        rs = [x for x in (o.get('ref'), o.get('verse'), o.get('verse_web'), o.get('web_ref')) if x]
        if rs and any(str(x).split('.')[-2:][0] in ('5', '6', '7', '8') or str(x).startswith(('6:', '7:', '8:')) for x in rs):
            print('DEP', s[:900])
        else:
            for x in o.values(): walk(x)
    elif isinstance(o, list):
        for x in o: walk(x)
walk(d)
