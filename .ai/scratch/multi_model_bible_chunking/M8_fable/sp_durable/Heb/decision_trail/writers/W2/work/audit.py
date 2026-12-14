"""Own check: (1) every Greek run is a byte substring of RP or SBLGNT and of the verse its adjacent ref names;
(2) the MEASURED claims of the rows re-derived from the layer output and the witnesses."""
import json,re,sys
sys.dont_write_bytecode=True
H='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb'
sys.path.insert(0,H+'/tools'); import heb_lib as L
W=sys.argv[1]; rows=[json.loads(x) for x in open(sys.argv[2],encoding='utf-8') if x.strip()]
def rd(f): return dict(l.split('\t',1) for l in open(f'{H}/{f}',encoding='utf-8',newline='').read().split('\n') if '\t' in l)
D={'rp':rd('Heb_rp.txt'),'sbl':rd('Heb_sbl.txt')}; ALL='\n'.join(D['rp'].values())+'\n'+'\n'.join(D['sbl'].values())
isg=lambda c:'\u0370'<=c<='\u03ff' or '\u1f00'<=c<='\u1fff'
runs=bound=bad=0
def strs(x,p=''):
    if isinstance(x,str): yield p,x
    elif isinstance(x,list):
        for i,y in enumerate(x): yield from strs(y,f'{p}[{i}]')
    elif isinstance(x,dict):
        for k,y in x.items(): yield from strs(y,p+'.'+k)
tok=re.compile(r'\S+')
for r in rows:
    for p,s in strs(r):
        # maximal sequences of space-separated tokens that hold a Greek letter
        seq=[];cur=None
        for m in tok.finditer(s):
            if any(isg(c) for c in m.group(0)): cur=[cur[0] if cur else m.start(),m.end()]
            else:
                if cur: seq.append(cur); cur=None
        if cur: seq.append(cur)
        for a,b in seq:
            q=s[a:b].strip(' ,.;()\u00b7\u0387'); runs+=1
            if q not in ALL: bad+=1; print('NOT IN WITNESS',r['decision_id'],p,q)
            m=re.match(r'\)?[,;]? ?\((rp|sbl):Heb\.(\d+\.\d+)\)',s[b:]) ; e=re.match(r'(rp|sbl):Heb\.(\d+\.\d+) ',s)
            m=m or (e if 'refs' in p else None)
            if m:
                bound+=1
                if q not in D[m.group(1)]['Heb.'+m.group(2)]: bad+=1; print('WRONG VERSE',r['decision_id'],p,q,m.groups())
            else: print('UNBOUND',r['decision_id'],p,q)
print('greek runs',runs,'bound to own verse',bound,'bad',bad)
def occ(g):
    t=open(f'{W}/lex/{g}.txt',encoding='utf-8').read().split('\n')
    l=[x for x in t if x.startswith('rp occurrences')][0]; nt=re.search(r'total (\d+)',[x for x in t if x.startswith('NT set A')][0]).group(1)
    return re.findall(r'Heb\.(\d+\.\d+)',l.split(': ',1)[1]),int(nt)
ck=lambda n,c: print('OK ' if c else 'FALSE',n)
o=lambda g:occ(g)[0]
ck('archiereus 2:17 3:1',{'2.17','3.1'}<=set(o('G0749')))
ck('pistos 2:17 3:2 3:5',o('G4103')[:3]==['2.17','3.2','3.5'])
ck('oikos 3:2-3:6 then 8:8',sorted(set(o('G3624')[:6]))==['3.2','3.3','3.4','3.5','3.6'] and o('G3624')[6]=='8.8')
ck('Moses 3:2 3:3 3:5',o('G3475')[:3]==['3.2','3.3','3.5'])
ck('therapon NT 1',occ('G2324')==(['3.5'],1)); ck('katanoeo',o('G2657')==['3.1','10.24'])
ck('prosochthizo',occ('G4360')==(['3.10','3.17'],2))
ck('katapausis 8',o('G2663')==['3.11','3.18','4.1','4.3','4.3','4.5','4.10','4.11'])
ck('apistia 2',o('G0570')==['3.12','3.19']); ck('blepo',{'3.12','3.19'}<=set(o('G0991')))
ck('eiserchomai 3:18 3:19 4:1 4:3 4:5 4:6 4:11',{'3.18','3.19','4.1','4.3','4.5','4.6','4.11'}<=set(o('G1525')))
ck('epangelia 14, first 4:1',len(o('G1860'))==14 and o('G1860')[0]=='4.1')
ck('apoleipo',o('G0620')==['4.6','4.9','10.26']); ck('apeitheia 2',o('G0543')==['4.6','4.11'])
ck('euangelizo',o('G2097')==['4.2','4.6']); ck('katapauo',o('G2664')==['4.4','4.8','4.10'])
ck('sabbatismos',occ('G4520')==(['4.9'],1)); ck('pipto',o('G4098')[:2]==['3.17','4.11'])
ck('logos 4:12 4:13',{'4.12','4.13'}<=set(o('G3056'))); ck('kardia',{'3.8','3.10','3.12','3.15','4.7','4.12'}<=set(o('G2588')))
ck('harden',o('G4645')==['3.8','3.13','3.15','4.7']); ck('today',{'3.7','3.13','3.15','4.7'}<=set(o('G4594')) and o('G4594').count('4.7')==2)
ck('zao',{'3.12','4.12'}<=set(o('G2198'))); ck('trachelizo NT1',occ('G5136')==(['4.13'],1)); ck('metochos',{'3.1','3.14'}<=set(o('G3353')))
ck('Iesous',{'3.1','4.8','4.14'}<=set(o('G2424')))
sk=lambda w,r:L.skeleton(D[w]['Heb.'+r])
for w in D:
    o11=' '.join(sk(w,'3.11').split()[6:]); f11=' '.join(sk(w,'3.11').split())
    ck(w+' oath 4:5 tail = 3:11 tail',sk(w,'4.5').split()[4:]==o11.split()); ck(w+' oath inside 4:3',f11 in ' '.join(sk(w,'4.3').split()))
    ck(w+' hemin ho logos 5:11',' '.join(sk(w,'4.13').split()[-3:]) in ' '.join(sk(w,'5.11').split()))
ck('oath letters same in RP and SBL',sk('rp','4.5').split()==sk('sbl','4.5').split())
ck('3:6 tail shared with 3:14 in RP',sk('rp','3.6').split()[-4:]==sk('rp','3.14').split()[-4:]); ck('SBL 3:6 lacks three',not set(sk('rp','3.6').split()[-4:-1])&set(sk('sbl','3.6').split()))
import os
for r in rows:
    for g in r['strong_or_hebrew_tags_used']: open(f'{W}/lex/{g}.txt').close()
print('tags all looked up')
