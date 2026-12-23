from lib import *
import re,json
R=rows()
pat=re.compile(r"(Ps(?:alms?)?\.?\s*\d+|Jer(?:emiah)?\.?\s*\d+|Isa(?:iah)?\.?\s*\d+|Hab(?:akkuk)?\.?\s*\d+|Gen(?:esis)?\.?\s*\d+|Prov(?:erbs)?\.?\s*\d+|Deut(?:eronomy)?\.?\s*\d+|Exod(?:us)?\.?\s*\d+|Num(?:bers)?\.?\s*\d+|Lev(?:iticus)?\.?\s*\d+|Hag(?:gai)?\.?\s*\d+|Sam(?:uel)?\.?\s*\d+|Kings?\s*\d+|Chron\w*\s*\d+|Job\s*\d+|Proverbs|Psalm|Jeremiah|Isaiah|Habakkuk|Genesis|Deuteronomy|Exodus|Haggai|Septuagint|Hebrew text)")
for i,r in R.items():
    for k,v in r.items():
        if k in('strong_or_hebrew_tags_used',):continue
        t=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
        for s in re.split(r'(?<=\))\s*[.]\s+|(?<=[.])\s+(?=[A-Z])',t):
            if pat.search(s) and k!='lxx_vs_mt':
                print(i,k,'::',s.strip()[:300])
