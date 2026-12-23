import sys, json, re, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', newline='\n')
SP = r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable'
ROWS = SP + r'\Heb\review\Heb_rows.v1.jsonl'
def load(name):
    d = {}; order = []
    with open(SP + '\\Heb\\' + name, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n').rstrip('\r')
            if not line.strip(): continue
            k, _, t = line.partition('\t')
            d[k] = t; order.append(k)
    return d, order
def webd():
    d = {}; ch = 0; cur = None
    with open(SP + '\\Heb\\Heb_web_clean.txt', encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n').rstrip('\r')
            m = re.match(r'=+ HEBREWS (\d+) =+', line)
            if m: ch = int(m.group(1)); continue
            m = re.match(r'\[v\] (\d+) ?(.*)', line)
            if m: cur = '%d:%d' % (ch, int(m.group(1))); d[cur] = m.group(2); continue
            if cur and line.strip(): d[cur] += ' ' + re.sub(r'^\s*\|\w+\s*', '/ ', line) if line.strip() != '¶' else ' ¶'
    return d
def cv(k):
    m = re.search(r'(\d+)[.:](\d+)$', k)
    return (int(m.group(1)), int(m.group(2)))
def rows():
    with open(ROWS, encoding='utf-8') as f:
        return [json.loads(l) for l in f if l.strip()]
cmd = sys.argv[1]
if cmd == 'head':
    for n in ('Heb_rp.txt', 'Heb_sbl.txt'):
        d, o = load(n); print(n, len(o), repr(o[0]), repr(d[o[0]][:60]))
    r = rows(); print(len(r));
    for k, v in r[0].items():
        print(k, type(v).__name__, len(json.dumps(v, ensure_ascii=False)))
elif cmd == 'text':
    a = tuple(map(int, sys.argv[2].split(':'))); b = tuple(map(int, sys.argv[3].split(':')))
    which = sys.argv[4] if len(sys.argv) > 4 else 'rw'
    rp, o = load('Heb_rp.txt'); sb, _ = load('Heb_sbl.txt')
    for k in o:
        if a <= cv(k) <= b:
            c = '%d:%d' % cv(k)
            if 'r' in which: print(c, 'RP', rp[k])
            if 's' in which: print(c, 'SB', sb[k])
            if 'w' in which: print(c, 'WEB', webd().get(c, '?'))
elif cmd == 'row':
    r = rows()
    for i in sys.argv[2:]:
        x = r[int(i)]
        print('=' * 20, i)
        def show(k, v, ind=0):
            if isinstance(v, dict):
                print(' ' * ind + k + ':')
                for kk, vv in v.items(): show(kk, vv, ind + 2)
            elif isinstance(v, list) and v and isinstance(v[0], (dict, list)):
                print(' ' * ind + k + ':')
                for j, vv in enumerate(v): show('[%d]' % j, vv, ind + 2)
            else:
                print(' ' * ind + k + ': ' + (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)))
        for k, v in x.items(): show(k, v)
elif cmd == 'index':
    for i, x in enumerate(rows()):
        print(i, x.get('decision_id'), x.get('span'), x.get('unit_type'), x.get('confidence'))
