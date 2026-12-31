import json
SPR = 'C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/'
def J(p): return json.load(open(SPR + p, encoding='utf-8'))
for p, k in (('phase0_landed/T1B/t1_ruling_t1b.json', 'writer_brief_rules'), ('phase0_landed/T3B/t3_ruling_t3b.json', 'writer_brief_bindings'), ('phase0_landed/FXB/fx_ruling_fxb.json', 'writer_brief_bindings')):
    print('=====', p, k)
    v = J(p)[k]
    for i, x in enumerate(v if isinstance(v, list) else v.items()):
        print(i, json.dumps(x, ensure_ascii=False) if not isinstance(x, str) else x)
plan = J('strategy_plan_Rev.json')
print('===== PLAN keys', {k: (type(v).__name__, len(v) if hasattr(v, '__len__') else v) for k, v in plan.items()})
print('cal_no_onset', json.dumps(plan.get('cal_no_onset'), ensure_ascii=False)[:1800])
fe = plan.get('for_fable_end_review')
for x in (fe or []):
    s = json.dumps(x, ensure_ascii=False)
    if any(t in s for t in ('6:', '7:', '8:')): print('FFE', s[:600])
inv = J('rev_device_inventory.json')
print('===== INV keys', list(inv))
C = inv['citation_sweep_constants']
for k, v in sorted(C.items()):
    if isinstance(v, list) and v and isinstance(v[0], list):
        hit = [x for x in v if (x[0] in (6, 7) or (x[0] == 8 and x[1] <= 8) or (x[0] == 5 and x[1] >= 13))]
        if hit: print(k, hit)
for k in inv:
    if 'usage' in k or 'how' in k.lower(): print(k, json.dumps(inv[k], ensure_ascii=False)[:2500])
fk = inv.get('formulas') or inv.get('formula_keys') or inv.get('families')
print(type(fk).__name__, (list(fk)[:8] if fk else None))
