from lib import *
import re,json,sys
R=rows()
gram=re.compile(r"\b(nominative|accusative|genitive|dative|vocative|participle|infinitive|indicative|subjunctive|imperative|optative|aorist|imperfect|perfect tense|present tense|first person|second person|third person|plural|singular|passive|active|middle voice|parsed|parsing|verb forms?)\b",re.I)
tier=sys.argv[1]
for i,r in R.items():
    for k,v in r.items():
        if k in('strong_or_hebrew_tags_used','parent_collection','literature_type_guess'):continue
        parts=v if isinstance(v,list) else re.split(r'(?<=\))\s*[.]?\s+(?=[A-ZΑ-Ω"“⸀]|rp:|sbl:|web:)',v) if isinstance(v,str) else []
        for s in parts:
            if isinstance(s,str) and f'({tier})' in s and gram.search(s):
                print(i,k,'::',s.strip()[:260])
