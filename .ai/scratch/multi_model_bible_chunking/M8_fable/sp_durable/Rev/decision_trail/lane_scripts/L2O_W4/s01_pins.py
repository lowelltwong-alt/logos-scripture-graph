import hashlib, json, re
MF = 'C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/'
SP = MF + 'sp_durable/'
OUT = 'C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W4/'
brief = open(SP + 'Rev/review/BRIEF_L2O_W4.md', 'rb').read().decode('utf-8')
pins = re.findall(r'^\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|', brief, re.M)
res = []
for p, d in pins:
    rel = p.replace('SP\\', '', 1).replace('\\', '/')
    path = SP + rel
    b = open(path, 'rb').read()
    h = hashlib.sha256(b).hexdigest()
    res.append({'path': p, 'sha256': h, 'match': h == d, 'bytes': len(b), 'cr': b.count(b'\r')})
    if p.endswith('W4_rows.jsonl'):
        open(OUT + 'work/W4_rows.copy.jsonl', 'wb').write(b)
print(len(res), 'pins; mismatches:', [r['path'] for r in res if not r['match']])
open(OUT + 'work/pins.json', 'wb').write(json.dumps(res, indent=1).encode())
