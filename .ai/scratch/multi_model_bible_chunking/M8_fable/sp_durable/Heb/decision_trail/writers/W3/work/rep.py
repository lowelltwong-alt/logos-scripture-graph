import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
for k,v in d.items():
    if not isinstance(v,dict) or k=='summary': continue
    st=v.get('status') or v.get('verdict')
    print('##',k,st,{a:b for a,b in v.items() if isinstance(b,(int,str)) and len(str(b))<60})
    if st not in('GREEN','PASS',None) or k in('citation_sweep','web_quotes'):
        for a,b in v.items():
            if isinstance(b,list) and b:
                print('  -',a,len(b))
                for x in b[:30]: print('     ',json.dumps(x,ensure_ascii=False)[:330])
