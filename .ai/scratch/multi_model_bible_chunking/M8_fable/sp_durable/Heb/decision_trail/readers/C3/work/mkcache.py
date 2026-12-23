import subprocess,json,re
SP="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/"
vs=[l.split('\t')[0].replace('Heb.','') for l in open(SP+'Heb_rp.txt',encoding='utf8') if '\t' in l]
out={}
for v in vs:
    t=subprocess.run(['python','-B',SP+'lexical/lexical_layer.py','--book','Heb','verse',v],capture_output=True,text=True,encoding='utf8',env={**__import__('os').environ}).stdout
    cur=None; d={'rp':[],'sbl':[]}
    for line in t.splitlines():
        if line.startswith('== rp'): cur='rp'
        elif line.startswith('== sbl'): cur='sbl'
        m=re.match(r'^\[(\d+)\] (\S+) \| lemma (\S+) .*?\| strongs (\S+) .*?\| (.+?) = ',line)
        if m and cur: d[cur].append(list(m.groups())[1:])
    out[v]=d
json.dump(out,open('cache.json','w',encoding='utf8'),ensure_ascii=False)
print(len(out),sum(len(x['rp']) for x in out.values()),sum(len(x['sbl']) for x in out.values()))
