# For every Strong's tag in the rows: run the permitted lemma look-up and test that the lemma stands in the row's span or a cited verse.
import json,re,subprocess,sys
W,F=sys.argv[1:3]
LL=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\lexical\lexical_layer.py"
cache={}
def occ(g):
    if g not in cache:
        o=subprocess.run([sys.executable,'-I','-X','utf8','-B',LL,'lemma','--book','Heb',g],capture_output=True,text=True,encoding='utf-8')
        m=re.search(r'rp occurrences in Heb \[.*?\]: (\d+)\s*(.*)',o.stdout)
        cache[g]=(o.returncode,[tuple(map(int,x.split('.')[1:])) for x in m[2].split()] if m else None)
    return cache[g]
bad=0
for l in open(f'{W}/{F}',encoding='utf-8'):
    d=json.loads(l); a,b=[tuple(map(int,x.split('.')[1:])) for x in d['span'].split('-')]
    txt=json.dumps(d,ensure_ascii=False)
    cited={(int(c),int(v)) for c,v in re.findall(r'(?<![\d:.])(\d+)[:.](\d+)',txt)}
    used=set(re.findall(r'G\d{4}',' '.join([d['boundary_rationale'],d['strongest_rejected_alternative'],d['device_notes'],d['confidence_reason']])))
    tags=set(re.findall(r'G\d{4}',' '.join(map(str,d['strong_or_hebrew_tags_used']))))
    for g in sorted(tags|used):
        rc,o=occ(g)
        ok=o and any(a<=x<=b for x in o); near=o and any(x in cited for x in o)
        if not ok and not near: bad+=1
        if not ok or g not in tags: print(d['decision_id'],g,'rc',rc,'in span',bool(ok),'cited',bool(near),'tagged',g in tags)
print('lemmas run',len(cache),'bad',bad,'nonzero rc',[g for g,v in cache.items() if v[0]])
