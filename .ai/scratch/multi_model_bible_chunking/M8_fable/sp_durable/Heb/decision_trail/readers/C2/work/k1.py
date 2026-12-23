from lib import *
import re,json,sys
R=rows()
pat=re.compile(sys.argv[1],re.I);tier=sys.argv[2]
for i,r in R.items():
    for k,v in r.items():
        if k in('strong_or_hebrew_tags_used','parent_collection','literature_type_guess'):continue
        parts=v if isinstance(v,list) else re.split(r'(?<=\))\s*[.]?\s+(?=[A-ZΑ-Ω"“⸀]|rp:|sbl:|web:)',v) if isinstance(v,str) else []
        for s in parts:
            if isinstance(s,str) and f'({tier})' in s and pat.search(s):
                print(i[-3:],k[:10],'::',s.strip()[:300])
