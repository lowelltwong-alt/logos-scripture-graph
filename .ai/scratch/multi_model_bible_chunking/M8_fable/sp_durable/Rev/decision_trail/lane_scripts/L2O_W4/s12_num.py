import json, sys
B='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/'
sys.path.insert(0,B+'tools'); import rev_lib as R
P=R.load_pmarks(); W=R.load_witnesses(); st=P['rp_paragraph_starts']
print('starts',len(st),'verse-1',[x for x in st if x.endswith('.1')])
print('7.9',P['sbl_variant_sites']['Rev.7.9'],'| 7.14-17',[ (v,sum(W['sbl'][(7,v)].count(z) for z in '\u2e00\u2e01\u2e02')) for v in (14,15,16,17)])
ext=[json.loads(l) for l in open(B+'review/extracts/W4_word_study.v1.jsonl',encoding='utf-8')]
WD={r['id']:r for r in ext[1:] if 'token' in r}; LM={r['key']:r for r in ext[1:] if 'headwords' in r}
for i in ('rp:Rev.6.4:4','sbl:Rev.6.4:4','sbl:Rev.8.1:1'):
    print(i,{k:WD[i][k] for k in WD[i] if k not in('token',)} if i!='x' else '')
for i in ('sbl:Rev.7.15:2','sbl:Rev.7.15:9','sbl:Rev.7.17:8','sbl:Rev.7.17:11'): print(i,WD[i]['parse_code']['value'])
o=LM['G4450']['book_occurrences']; print({k:(v if not isinstance(v,dict) else {'count':v['count'],'refs':v.get('refs')}) for k,v in o.items()})
