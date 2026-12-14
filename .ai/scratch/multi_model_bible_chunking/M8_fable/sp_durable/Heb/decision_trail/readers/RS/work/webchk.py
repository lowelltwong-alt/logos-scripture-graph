from common import *
p=json.load(open(SP+r'\Heb\pmarks_Heb.json',encoding='utf-8'))
ws=set(x[4:].replace('.',':') for x in p['web_paragraph_starts'])|set(x[4:].replace('.',':') for x in p['web_paragraph_midverse'])
pil=set(x[4:].replace('.',':') for x in p['rp_paragraph_starts'])
fn=set(x[4:].replace('.',':') for x in p['web_footnote_verses'])
def refs(s): return set(re.findall(r'(\d+:\d+)',s))
for i,r in enumerate(rows):
    s,e=vs(r['span']); lo=VL[max(0,s-4)]; hi=VL[min(len(VL)-1,e+4)]
    rng=set(v[4:].replace('.',':') for v in VL[max(0,s-4):e+5])
    txt=r['observed_substrate_signals'] if isinstance(r['observed_substrate_signals'],list) else [r['observed_substrate_signals']]
    for t in txt:
        if re.search(r'WEB paragraph',t) and 'footnote' not in t:
            c=refs(t.split('formatting')[0]) if 'start' in t else set()
            bad=[x for x in c if x not in ws]
            miss=[x for x in rng if x in ws and False]
            if bad: print(i+1,'WEB start claim not a start:',bad,'|',t[:100])
            else:
                # claimed set vs actual in [span start-?.. end+1]
                pass
        if re.search(r'RP pilcrow at',t):
            c=refs(t.split('(')[0]); bad=[x for x in c if x not in pil]
            if bad: print(i+1,'pilcrow claim not a pilcrow:',bad,'|',t[:100])
        if re.search(r'WEB footnote',t):
            c=refs(t.split(',')[0]); bad=[x for x in c if x not in fn]
            if bad: print(i+1,'footnote claim wrong:',bad,'|',t[:100])
print('done')
