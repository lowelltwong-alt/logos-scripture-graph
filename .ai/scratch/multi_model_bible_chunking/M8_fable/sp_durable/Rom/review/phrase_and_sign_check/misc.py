import re,sys,json
src=open('chk.py',encoding='utf-8').read().split('def pv(')[0]
exec(src)
R,S=ED['RP'],ED['SBL']
def T(D,c,v): return D[(c,v)][0].split() if (c,v) in D else None
def raw(D,c,v): return D[(c,v)][1] if (c,v) in D else None
for n,D in ED.items():
    print('==',n)
    print('? marks 1:1-2:16',[k for k in sorted(D) if (1,1)<=k<=(2,16) and re.search('[;\u037e]',D[k][1])])
    print('8:2-7 first two',[T(D,8,v)[:2] for v in range(2,8)])
    print('10:2-5,11-13',[(v,T(D,10,v)[:2]) for v in(2,3,4,5,11,12,13)])
    print('12:9-13 first',[raw(D,12,v).split()[0:2] for v in range(9,14)])
    print('part. ends 12:9-16',[(v,[w for w in T(D,12,v) if re.search('(οντεσ|ουντεσ|ωντεσ|μενοι|εντεσ|αντεσ)$',w)]) for v in range(9,17)])
    print('2nd pl finite 12:9-13',[(v,[w for w in T(D,12,v) if re.search('(ετε|ειτε|εσθε|εισθε|ασθε|ατε)$',w)]) for v in range(9,17)])
    print('ina 15:30-33',[(v,T(D,15,v).count('ινα')) for v in range(30,34)])
    print('pos 10:14,15',[T(D,10,v).count('πωσ') for v in(14,15)])
    print('mou 16:21-23',[T(D,16,v).count('μου') for v in(21,22,23)],'aspa 16:16',sum('ασπα' in w for w in T(D,16,16)))
    print('has 16:24',(16,24) in D, raw(D,16,24)); print('14:24-26',[(14,v) in D for v in(24,25,26)],'16:25-27',[(16,v) in D for v in(25,26,27)])
    print('4:3/4:22 last4',T(D,4,3)[-4:],T(D,4,22)[-4:])
    print('5:6',raw(D,5,6)); print('ara oun 9:16 9:18',T(D,9,16)[:2],T(D,9,18)[:3])
    print('amen',[f'{c}:{v}' for (c,v),t in sorted(D.items()) if 'αμην' in t[0].split()])
    print('epimen 11',[k for k in D if k[0]==11 and 'επιμ' in D[k][0]],'sark 8:8,9',['σαρκ' in D[(8,v)][0] for v in(8,9)])
    print('imper 6:15-23',[(v,[w for w in T(D,6,v) if re.search('(ατε|εσθε|ετε)$',w)]) for v in range(15,24)])
    print('7:18',raw(D,7,18)[-60:])
    print('doxa 15:6/7',[re.findall(r'\S*δοξ\S*',D[(15,v)][0]) for v in(6,7,8,9)],'hypom/parak 15:4-5',[re.findall(r'(?:υπομον|παρακλ)\S*',D[(15,v)][0]) for v in(4,5)])
    print('11:22-24 raw'); [print('  ',v,raw(D,11,v)) for v in(17,18,19,22,23,24)]
    print('krim/katakr etc 14:1-9',re.findall(r'\S*κριν\S*|\S*κρισ\S*|\S*κριμ\S*',' '.join(D[(14,v)][0] for v in range(1,10))))
    print('3w 4:17/18',set(T(D,4,17))&set(T(D,4,18)))
