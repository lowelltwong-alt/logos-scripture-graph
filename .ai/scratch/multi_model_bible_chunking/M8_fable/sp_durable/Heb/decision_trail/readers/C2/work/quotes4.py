from lib import *
import re,json,sys
R=rows();rp=verses('Heb_rp.txt');sb=verses('Heb_sbl.txt')
ids=[x['decision_id'] for x in json.load(open(SP+'review/changes_for_confirm.v2.json'))['rows_to_check']]
ok=set(chr(c) for c in list(range(0x370,0x400))+list(range(0x1f00,0x2000)))|set(' ,.;·\u0387’ʼ\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05\u2e06\u2e07\u2e08\u2e09\u2e0a\u2e0b\u2e0c\u2e0d\u2e0e\u2e0f\u2e80')
ref=re.compile(r"(rp|sbl):(Heb\.\d+\.\d+)\s")
n=bad=0
for i in (sys.argv[1:] or ids):
    for k,v in R[i].items():
        t=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
        for m in ref.finditer(t):
            j=m.end()
            while j<len(t) and t[j] in ok: j+=1
            q=t[m.end():j].strip(' ,.;·\u0387')
            if not re.search(r'[\u0370-\u03ff\u1f00-\u1fff]',q): continue
            src=(rp if m.group(1)=='rp' else sb)[m.group(2)];n+=1
            if q not in src:
                # try trimming trailing word (run may include following Greek-adjacent text)
                bad+=1;print('MISS',i,k,m.group(1),m.group(2),repr(q),'|',src[:90])
print(n,bad)
