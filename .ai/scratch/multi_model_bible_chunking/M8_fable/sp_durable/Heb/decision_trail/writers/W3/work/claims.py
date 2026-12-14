# Re-measures the MEASURED and REPORTED claims the rows make, from the witnesses and the saved layer output.
import re,sys,json
W=sys.argv[1]; sys.path.insert(0,W); sys.path.insert(0,r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\tools")
import rowlib as L, heb_lib as h
def occ(g):
    t=open(f'{W}/l_{g}.txt',encoding='utf-8').read()
    m=re.search(r'rp occurrences in Heb \[.*?\]: (\d+)\s*(.*)',t); return int(m[1]),[x[4:].replace('.',':') for x in m[2].split()]
want={'G3056':None,'G2902':['4:14','6:18'],'G4334':['4:16','7:25','10:1','10:22','11:6','12:18','12:22'],'G2525':['5:1','7:28','8:3'],
'G4316':['5:10'],'G4731':['5:12','5:14'],'G3576':['5:11','6:12'],'G3341':['6:1','6:6','12:17'],'G0102':['6:4','6:18','10:4','11:6'],'G3895':None,
'G0027':['6:9'],'G0276':['6:17','6:18'],'G4876':['7:1','7:10'],'G1336':['7:3','10:1','10:12','10:14'],'G2334':['7:4']}
for g,w in want.items():
    if w is None: continue
    n,v=occ(g); print(g,n,v==w and n==len(w))
has=lambda g,*vs: all(x in occ(g)[1] for x in vs)
T=[('G3056 4:12 4:13 5:11',has('G3056','4:12','4:13','5:11')),('G0749',has('G0749','3:1','4:14','5:1','5:5','5:10')),('G3671',has('G3671','3:1','4:14')),
('G2983 5:1 5:4',has('G2983','5:1','5:4')),('G2983 not 5:2 5:3',not any(x in occ('G2983')[1] for x in('5:2','5:3'))),('G4374 5:1 5:3',has('G4374','5:1','5:3')),
('G5207 5:5 5:8',has('G5207','5:5','5:8')),('G0746 5:12 6:1',has('G0746','5:12','6:1')),('G3825',has('G3825','5:12','6:1','6:6')),('G3341 6:1 6:6',has('G3341','6:1','6:6')),
('G1860',has('G1860','6:12','6:15','6:17')),('G1861 6:13',has('G1861','6:13')),('G3115/G3114',has('G3115','6:12') and has('G3114','6:15')),
('G3660 6:13 6:16',has('G3660','6:13','6:16')),('G3727',has('G3727','6:16','6:17')),('G3173 6:13 6:16',has('G3173','6:13','6:16')),('G3198',has('G3198','6:20','7:1','7:10','7:11')),
('tithe',has('G1181','7:4','7:8','7:9') and has('G1183','7:6','7:9') and has('G0586','7:5')),('G2127 7:6 7:7',has('G2127','7:6','7:7')),('G3140 7:8 7:17',has('G3140','7:8','7:17')),('G1680 6:18',has('G1680','6:18'))]
for a,b in T: print(a,b)
def persons(a,b,wit):
    out=[]
    for c in range(a[0],b[0]+1):
        for v in range(1,40):
            if not a<=(c,v)<=b or f'Heb.{c}.{v}' not in L.RP: continue
            w=None
            for l in open(f'{W}/v_{c}.{v}.txt',encoding='utf-8'):
                m=re.match(r'== (\w+)',l)
                if m: w=m[1]; continue
                if w!=wit or not re.match(r'\[\d+\]',l): continue
                tok=re.match(r'\[\d+\] (\S+)',l)[1]
                if wit=='rp':
                    code=re.search(r'\| (\S+) = part',l); code=code[1] if code else ''
                    if re.match(r'V-\S+-[12][SP]$',code) or re.match(r'P-[12]',code): out.append(f'{c}:{v} {tok} {code}')
                elif 'person=1' in l or 'person=2' in l or re.search(r'lemma (ἐγώ|σύ|ἡμεῖς|ὑμεῖς) ',l): out.append(f'{c}:{v} {tok}')
    return out
for a,b in (((5,1),(5,10)),((5,11),(5,14)),((6,4),(6,8)),((6,13),(6,17)),((7,1),(7,3)),((7,4),(7,10))):
    print(a,b,'RP',persons(a,b,'rp')); print('      SBL',persons(a,b,'sbl'))
for c in (5,):
    for v in (11,12,13,14):
        t=open(f'{W}/v_{c}.{v}.txt',encoding='utf-8').read(); print(c,v,'imperative' in t.lower(),'subjunctive' in t.lower())
pm=json.load(open(L.SPH+r'\pmarks_Heb.json',encoding='utf-8'))
rp=set(pm['rp_paragraph_starts']); wb=set(pm['web_paragraph_starts'])
print('RP pilcrow',{k:(f'Heb.{k}' in rp) for k in('4.14','5.1','5.5','5.11','6.1','6.4','6.9','6.13','7.1','7.4','7.11')})
print('WEB',{k:(f'Heb.{k}' in wb) for k in('4.14','5.1','5.6','5.7','5.11','6.1','6.9','6.13','7.1','7.4','7.11')})
sk=lambda t:h.skeleton(t).split()
print('5:1/8:3 three words',sk(L.RP['Heb.5.1'])[:3]==sk(L.RP['Heb.8.3'])[:3])
print('cit between 6:14 and 7:17',[p for p in L.INV['citation_sweep_constants']['CITATION_PAIRS'] if (6,14)<=tuple(p)<=(7,17)])
for k in ('6.18','6.19','7.1'): print(k,'same words',sk(L.RP['Heb.'+k])==sk(L.SBL['Heb.'+k]))
