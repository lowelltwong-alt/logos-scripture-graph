import sys,re,unicodedata
sys.path.insert(0,'/tmp/hosw')
from parse import load
V=load()
def strip(s):
    s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return ' '.join(s.replace('־',' ').replace('׀',' ').split())
for pat in ['נאם יהוה','לכן','על כן','ביום ההוא','ריב','שמעו','אוי','הוי','כה אמר','תקעו','שפר','ועתה','עתה','איך','ואנכי יהוה אלהיך','זנח','הרבה','בלע','ירב','מלך ירב','וענה גאון','שובה','מושיע','כענן בקר','דעת','ארפא','רפא']:
    hits=[f"{v['mt'][0]}:{v['mt'][1]}" for v in V if re.search(r'(^| )'+pat, strip(v['heb']))]
    print(pat,len(hits),hits)
for pat in ['in that day','says Yahweh','Therefore','Hear','Woe']:
    print(pat,[f"{v['w'][0]}:{v['w'][1]}" for v in V if pat in v['web']])
