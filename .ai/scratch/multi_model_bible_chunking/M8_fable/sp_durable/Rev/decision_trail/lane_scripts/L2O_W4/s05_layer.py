import json, collections
F = 'C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/review/extracts/W4_word_study.v1.jsonl'
rows = [json.loads(l) for l in open(F, encoding='utf-8')]
print('rows', len(rows))
print('HEADER', json.dumps(rows[0], ensure_ascii=False)[:2500])
kinds = collections.Counter()
samples = {}
for r in rows[1:]:
    k = tuple(sorted(r))
    kinds[k] += 1
    samples.setdefault(k, r)
for k, n in kinds.items():
    print('KIND', n, list(k))
def trunc(o, d=0):
    if isinstance(o, dict):
        return {k: trunc(v, d+1) for k, v in o.items()}
    if isinstance(o, list):
        return [trunc(x, d+1) for x in o[:2]] + (['...%d' % len(o)] if len(o) > 2 else [])
    if isinstance(o, str) and len(o) > 160: return o[:160] + '~'
    return o
for k, s in samples.items():
    print('SAMPLE', json.dumps(trunc(s), ensure_ascii=False)[:4500])
