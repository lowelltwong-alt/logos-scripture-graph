from lib import *
import re,sys
L=lemmas();R=rows()
for i in sys.argv[1:]:
    r=R[i]
    for k,v in r.items():
        if k=='strong_or_hebrew_tags_used':continue
        t=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
        for s in re.split(r'(?<=[).])\s+',t):
            gs=re.findall(r'G\d{4}',s)
            if gs and re.search(r'\d+ times?|\btimes\b|\bonce\b|stand|first',s):
                print('['+i,k+']',s[:260])
                for g in dict.fromkeys(gs):
                    o=L.get(g)
                    print('    ',g,(o['headwords']['value'][:1],o['book_occurrences']['rp']['count'],o['book_occurrences']['rp']['refs']) if o else None)
