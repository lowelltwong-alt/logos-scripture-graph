#!/usr/bin/env python3
"""Zephaniah writer (zeph_writer_a1, claude-fable-5-2): mechanical check of every census, exclusivity,
count, position, layout and morphology claim made in the rows. Reads Zeph_work.txt (src.py), the
pinned OSHB XML (oshbsrc.py) and the raw WEB USFM zip (read-only). Hebrew compared on consonants
where stated (points and accents stripped, maqqef read as a space, paseq dropped), or on consonants
and vowel points (accents stripped). WEB and MT verse numbers are identical in Zephaniah. Lemma
censuses run over all 53 verses. Prints PASS/FAIL per claim; exits 1 on any failure."""
import re,sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from src import V,order
from oshbsrc import load, D
M8='/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/'
sys.path.insert(0,M8+'checks')
import lean_quality_check as q
O=load('Zeph'); W={c:O[c]['words'] for c in order}
def cons(s): return ' '.join(''.join(ch if ('א'<=ch<='ת') else (' ' if ch in ' ־' else '') for ch in s).split())
def noacc(s): return ''.join(ch for ch in s if not ('֑'<=ch<='֯' or ch in 'ֽ׀׃'))
def ref(c): return f"{c[0]}:{c[1]}"
def kk(s): return tuple(int(x) for x in s.split(':'))
def wv(p,fl=0): return [ref(c) for c in order if re.search(p,V[c]['web'],fl)]
def haslem(w,*ls): return bool(w['lemma']) and any(l in re.split(r'[/ ]',w['lemma']) for l in ls)
def lem(*ls): return {ref(c):n for c in order if (n:=sum(1 for w in W[c] if haslem(w,*ls)))}
def sub(l): return {ref(c):n for c in order if (n:=sum(1 for w in W[c] if l in (w['lemma'] or '').split('/')))}
def mor(p): return {ref(c):n for c in order if (n:=sum(1 for w in W[c] if re.search(p,w['morph'])))}
def rng(a,b): return [c for c in order if kk(a)<=c<=kk(b)]
def atn(c): return [i for i,t in enumerate(V[c]['tok']) if '֑' in t]
def nsent(c): return len(re.findall(r'[.?!](?=[”’]*( |$))',V[c]['web']))
def first(c): return W[c][0]
def both(a,b): return [r for r in lem(a) if r in lem(b)]
def fin(c): return [w['morph'] for w in W[c] if re.search(r'(^H|/)V.[pqiwjv]',w['morph'])]
def T(r,i): return V[kk(r)]['tok'][i]
P1='1c[sp]'; P2='2[mfc][sp]'
FAIL=[]; N=0
def chk(name,got,exp):
    global N; N+=1
    ok=(got==exp); print(('PASS ' if ok else 'FAIL ')+name+' -> '+str(got))
    if not ok: FAIL.append((name,got,exp))
L=lambda s:s.split()
# ---- sources and layers
chk("verses in book",len(order),53)
chk("WEB and MT numbering identical in every verse",[ref(c) for c in order if V[c]['mt']!=c],[])
chk("working-view MT line equals the line rebuilt from OSHB Zeph.xml, all verses",[ref(c) for c in order if O[c]['line']!=V[c]['heb']],[])
RAW=q.web_verses('ZEP')
chk("working-view WEB text equals the raw zip text (whitespace apart)",[ref(c) for c in order if RAW[c].replace(' ','')!=V[c]['web'].replace(' ','')],[])
chk("MT marks (verse followed, kind)",[(ref(c),V[c]['mark']) for c in order if V[c]['mark']],[('1:9','setuma'),('1:18','setuma'),('2:4','setuma'),('2:15','setuma'),('3:13','setuma')])
xml=open(D+'Zeph.xml',encoding='utf-8').read()
chk("OSHB pe/samekh segment counts",(xml.count('type="x-pe"'),xml.count('type="x-samekh"')),(0,5))
chk("ketiv/qere sites; ketiv tokens (unpointed) by verse; one read form each",([ref(c) for c in order if O[c]['qere']],{ref(c):[i for i,t in enumerate(V[c]['tok']) if not re.search('[ְ-ּ]',t) and t!='׀'] for c in order if O[c]['qere']},[len(O[c]['qere']) for c in order if O[c]['qere']]),(L("2:7 2:9"),{'2:7':[16],'2:9':[22]},[1,1]))
chk("2:9 qere carries a first-person suffix; WEB 2:9 has 'my nation'",(O[(2,9)]['qere'][0]['morph'],'my nation' in V[(2,9)]['web']),('HNcmsc/Sp1cs',True))
chk("WEB paragraph openings (\\p) before",[ref(c) for c in order if '¶p' in V[c]['layout']],L("1:1 1:2 1:7 1:10 1:14 2:1 2:12 2:13 3:1 3:3 3:6 3:8 3:9 3:14"))
chk("WEB has no poetry line mark, stanza break or inner paragraph mark",[ref(c) for c in order if '¶q' in V[c]['layout'] or '¶b' in V[c]['layout'] or re.search(r'/(q\d|p|b)/',V[c]['webraw'])],[])
chk("WEB chapter openings after 1:1",[ref(c) for c in order[1:] if '[chapter' in V[c]['layout']],L("2:1 3:1"))
chk("WEB opening double quotation marks, by verse",{r:V[kk(r)]['web'].count('“') for r in wv('“')},{'1:12':1,'2:15':1,'3:7':1,'3:8':2,'3:16':1})
chk("WEB closing double quotation marks, by verse",{r:V[kk(r)]['web'].count('”') for r in wv('”')},{'1:12':1,'2:15':1,'3:7':1,'3:8':1,'3:13':1,'3:16':1})
d=0; openat=[]
for c in order:
    d+=V[c]['web'].count('“')-V[c]['web'].count('”')
    if d: openat.append(ref(c))
chk("verses at whose end a WEB double quotation is open; 3:13 ends with the closing mark",(openat,V[(3,13)]['web'].endswith('”')),(L("3:8 3:9 3:10 3:11 3:12"),True))
chk("WEB has no single quotation mark used as a quotation opener",wv('‘'),[])
chk("WEB sentence-end marks per verse",{ref(c):nsent(c) for c in order},
    {'1:1':1,'1:2':1,'1:3':3,'1:4':1,'1:5':0,'1:6':1,'1:7':3,'1:8':1,'1:9':1,'1:10':1,'1:11':2,'1:12':1,'1:13':3,'1:14':3,'1:15':0,'1:16':1,'1:17':2,'1:18':1,'2:1':0,'2:2':1,'2:3':4,'2:4':2,'2:5':3,'2:6':1,'2:7':3,'2:8':1,'2:9':2,'2:10':1,'2:11':2,'2:12':1,'2:13':1,'2:14':4,'2:15':3,'3:1':1,'3:2':4,'3:3':3,'3:4':3,'3:5':4,'3:6':4,'3:7':3,'3:8':1,'3:9':1,'3:10':1,'3:11':1,'3:12':1,'3:13':1,'3:14':3,'3:15':4,'3:16':2,'3:17':4,'3:18':2,'3:19':2,'3:20':1})
chk("WEB verses that do not end a sentence (final character, closing marks apart)",{ref(c):V[c]['web'].rstrip(' ”’')[-1] for c in order if V[c]['web'].rstrip(' ”’')[-1] not in '.?!'},{'1:4':',','1:5':',','1:15':',','2:1':','})
chk("1:4: the full stop of its one sentence end stands inside the verse, and the verse ends with a comma",(V[(1,4)]['web'].count('.'),V[(1,4)]['web'][-1]),(1,','))
chk("utterance formula (lemma 5002) by verse; messenger adverb (lemma 3541) absent",(lem('5002'),lem('3541')),({'1:2':1,'1:3':1,'1:10':1,'2:9':1,'3:8':1},{}))
chk("lemma 5002 is the last-but-one word of 1:2 and of 1:3 (formula at the verse end)",[haslem(W[c][-2],'5002') and haslem(W[c][-1],'3068') for c in ((1,2),(1,3))],[True,True])
chk("last two words of the book: lemma 559 (3ms perfect) and lemma 3068; lemma 559 by verse",(W[(3,20)][-2]['lemma'],W[(3,20)][-2]['morph'],W[(3,20)][-1]['lemma'],lem('559')),('559','HVqp3ms','3068',{'1:12':1,'2:15':1,'3:7':1,'3:16':1,'3:20':1}))
# ---- person, imperative and first-word censuses (whole book)
C1=mor(P1)
chk("first-person forms by verse (whole book)",C1,{'1:2':1,'1:3':3,'1:4':3,'1:7':1,'1:8':1,'1:9':1,'1:12':2,'1:17':1,'2:5':1,'2:8':2,'2:9':2,'2:12':1,'2:15':2,'3:6':2,'3:7':3,'3:8':7,'3:9':1,'3:10':3,'3:11':3,'3:12':1,'3:18':1,'3:19':4,'3:20':4})
chk("the one first-person form of 1:7 is the suffix of the title (lemma 136); first-person verbs in 1:7, 1:8, 1:9",([w['lemma'] for w in W[(1,7)] if re.search(P1,w['morph'])],[sum(1 for w in W[c] if re.search(r'V[^/]*1c',w['morph'])) for c in ((1,7),(1,8),(1,9))]),(['136'],[0,1,1]))
chk("second-person plural forms by verse (whole book)",mor('2mp'),{'1:11':1,'2:1':2,'2:2':2,'2:3':4,'2:5':1,'2:12':1,'3:8':1,'3:14':1,'3:20':5})
chk("second-person feminine singular forms by verse (whole book)",mor('2fs'),{'3:7':2,'3:11':6,'3:12':1,'3:14':3,'3:15':4,'3:16':2,'3:17':4,'3:18':1,'3:19':1})
chk("no other second-person tag (2ms, 2fp, 2c)",(mor('2ms'),mor('2fp'),mor('2c')),({},{},{}))
chk("imperatives by verse (whole book)",mor(r'V.v'),{'1:11':1,'2:1':2,'2:3':3,'3:8':1,'3:14':4})
chk("first first-person form and first second-person form of the book",([ref(c) for c in order if any(re.search(P1,w['morph']) for w in W[c])][0],[ref(c) for c in order if any(re.search(P2,w['morph']) for w in W[c])][0]),('1:2','1:11'))
chk("verses whose first word is lemma 3588 alone",[ref(c) for c in order if first(c)['lemma']=='3588 a'],L("2:4 3:9"))
chk("verses whose first word is lemma 1961 with a conjunction",[ref(c) for c in order if first(c)['lemma']=='c/1961'],L("1:8 1:10 1:12 1:13 2:6 2:7"))
# ---- the draft's seams against the layers (rows.jsonl if present)
rp=M8+'sp_durable/Zeph/rows.jsonl'
if os.path.exists(rp):
    rows=[json.loads(l) for l in open(rp,encoding='utf-8')]
    ends=[tuple(int(x) for x in r['span'].split('-')[1].split('.')[1:]) for r in rows]
    ons=[tuple(int(x) for x in r['span'].split('-')[0].split('.')[1:]) for r in rows]
    pv=[c for c in order if '¶p' in V[c]['layout']]
    chk("rows: count",len(rows),14)
    chk("rows: spans",[r['span'].replace('Zeph.','') for r in rows],L("1.1-1.1 1.2-1.6 1.7-1.9 1.10-1.13 1.14-1.18 2.1-2.4 2.5-2.7 2.8-2.11 2.12-2.12 2.13-2.15 3.1-3.7 3.8-3.13 3.14-3.17 3.18-3.20"))
    chk("rows: unit ends that are not WEB sentence ends",[ref(c) for c in ends if V[c]['web'].rstrip(' ”’')[-1] not in '.?!'],[])
    chk("rows: unit ends that are not Hebrew verse ends (sof pasuq)",[ref(c) for c in ends if not V[c]['heb'].endswith('׃')],[])
    chk("rows: unit ends at which a WEB double quotation is open",[ref(c) for c in ends if ref(c) in openat],[])
    chk("rows: continuation flag set (a non-empty string) on no unit",[r['span'].split('-')[1].replace('Zeph.','').replace('.',':') for r in rows if isinstance(r['continuation'],str) and r['continuation']],[])
    chk("rows: every continuation value is false",[r['span'] for r in rows if not isinstance(r['continuation'],str) and r['continuation'] is not False],[])
    chk("rows: seams on a mark",[ref(c) for c in ends[:-1] if V[c]['mark']],L("1:9 1:18 2:4 2:15 3:13"))
    chk("rows: seams without a mark",[ref(c) for c in ends[:-1] if not V[c]['mark']],L("1:1 1:6 1:13 2:7 2:11 2:12 3:7 3:17"))
    chk("rows: marks inside a unit",[ref(c) for c in order if V[c]['mark'] and c not in ends],[])
    chk("rows: WEB paragraph openings after 1:1 at a unit onset",[ref(c) for c in pv[1:] if c in ons],L("1:2 1:7 1:10 1:14 2:1 2:12 2:13 3:1 3:8 3:14"))
    chk("rows: WEB paragraph openings inside a unit",[ref(c) for c in pv[1:] if c not in ons],L("3:3 3:6 3:9"))
    chk("rows: unit onsets with no WEB paragraph opening",[ref(c) for c in ons if c not in pv],L("2:5 2:8 3:18"))
    chk("rows: chapter openings after 1:1 not at an onset",[ref(c) for c in order[1:] if '[chapter' in V[c]['layout'] and c not in ons],[])
    chk("rows: parents by row",[r['parent_collection'][:2] for r in rows],['PA']*5+['PB']*5+['PC']*4)
    chk("rows: parent ranges from the rows assigned",[(p,min(o for o,r in zip(ons,rows) if r['parent_collection'][:2]==p),max(e for e,r in zip(ends,rows) if r['parent_collection'][:2]==p)) for p in ('PA','PB','PC')],[('PA',(1,1),(1,18)),('PB',(2,1),(2,15)),('PC',(3,1),(3,20))])
    chk("rows: parent text carries those ranges, one text per parent",[(bool(re.search(x,[r for r in rows if r['parent_collection'][:2]==p][0]['parent_collection'])),len({r['parent_collection'] for r in rows if r['parent_collection'][:2]==p})) for p,x in (('PA','1:1-1:18'),('PB','2:1-2:15'),('PC','3:1-3:20'))],[(True,1)]*3)
    chk("rows: confidence by row",[r['confidence'] for r in rows],L("high medium medium medium high medium_low medium_low medium medium_low medium medium_low medium medium medium_low"))
    chk("rows: fixed fields",sorted({(r['book'],r['model_id'],r['review_status'],r['writer_attempt_id'],r['writer_model'],r['language']) for r in rows}),[('Zeph','M8_fable','lean_v1_candidate (review record: review.json, confirm.json, receipts/Zeph_lean_close.json)','zeph_writer_a1','claude-fable-5-2','H')])
    hab=list(json.loads(open(M8+'sp_durable/Hab/rows.jsonl',encoding='utf-8').readline()))
    chk("rows: key order equals that of the Habakkuk rows",[list(r)==hab for r in rows],[True]*14)
# ---- lane precedents cited
chk("first span of Hos, Joel, Amos, Mic, Nah, Hab rows is the 1:1 title",[json.loads(open(M8+f'sp_durable/{b}/rows.jsonl',encoding='utf-8').readline())['span'] for b in L("Hos Joel Amos Mic Nah Hab")],[f"{b}.1.1-{b}.1.1" for b in L("Hos Joel Amos Mic Nah Hab")])
one=[]
for b in L("Hos Amos Nah"):
    for l in open(M8+f'sp_durable/{b}/rows.jsonl',encoding='utf-8'):
        s=json.loads(l)['span'].split('-')
        if s[0]==s[1] and not s[0].endswith('.1.1'): one.append(s[0])
chk("one-verse units that are not titles in Hos, Amos, Nah rows",one,L("Hos.14.9 Amos.1.2 Amos.3.12 Nah.1.15"))
# ---- row 1 (1:1)
chk("1:1: finite verbs; no first- or second-person form; name (lemma 6846) by verse",(fin((1,1)),[w['morph'] for w in W[(1,1)] if re.search(P1+'|'+P2,w['morph'])],lem('6846')),(['HVqp3ms'],[],{'1:1':1}))
chk("1:1: lemma 1121 five times; four fathers' names between the prophet and the date (words 7, 9, 11, 13 proper names)",(lem('1121').get('1:1'),[W[(1,1)][i]['morph'] for i in (7,9,11,13)],haslem(W[(1,1)][13],'2396'),'king' in V[(1,1)]['web'].split('Hezekiah')[0]),(5,['HNp']*4,True,False))
chk("1:1 tokens 9-13 are the date (lemma 3117 at token 9, Josiah at token 10)",(haslem(W[(1,1)][14],'3117'),cons(T('1:1',9)),haslem(W[(1,1)][15],'2977')),(True,'בימי',True))
chk("Cush words: lemmas 3570, 3569, 3568; 1:1 token 5 holds lemma 3570",(lem('3570'),lem('3569'),lem('3568'),haslem(W[(1,1)][7],'3570'),cons(T('1:1',5))),({'1:1':1},{'2:12':1},{'3:10':1},True,'בן כושי'))
chk("first two WEB paragraph openings; no mark after 1:1",([ref(c) for c in order if '¶p' in V[c]['layout']][:2],V[(1,1)]['mark']),(L("1:1 1:2"),None))
# ---- row 2 (1:2-6)
chk("lemma 127 by verse; 1:2 first word has no conjunction",(lem('127'),first((1,2))['morph']),({'1:2':1,'1:3':1},'HVqa'))
chk("1:3 token 9 and 1:4 token 6 identical in consonants and vowel points; both lemma 3772, 1cs",(noacc(T('1:3',9))==noacc(T('1:4',6)),W[(1,3)][11]['morph'],W[(1,4)][8]['morph'],haslem(W[(1,3)][11],'3772'),haslem(W[(1,4)][8],'3772')),(True,'HC/Vhq1cs','HC/Vhq1cs',True,True))
chk("first words of 1:4, 1:5, 1:6",[first(c)['morph'] for c in ((1,4),(1,5),(1,6))],['HC/Vqq1cs','HC/To','HC/To'])
chk("first-person forms in 1:2-1:6",{r:n for r,n in C1.items() if kk('1:2')<=kk(r)<=kk('1:6')},{'1:2':1,'1:3':3,'1:4':3})
chk("1:7: first word an interjection (lemma 2013, here only); finite verbs; divine name twice",(first((1,7))['morph'],lem('2013'),fin((1,7)),lem('3068').get('1:7')),('HTj',{'1:7':1},['HVhp3ms','HVhp3ms'],2))
D3=lem('3117')
chk("lemma 3117 (day) by verse",D3,{'1:1':1,'1:7':1,'1:8':1,'1:9':1,'1:10':1,'1:14':2,'1:15':6,'1:16':1,'1:18':1,'2:2':2,'2:3':1,'3:8':1,'3:11':1,'3:16':1})
chk("lemma 2077 (sacrifice) by verse",lem('2077'),{'1:7':1,'1:8':1})
chk("1:3 WEB order of the classes",[V[(1,3)]['web'].index(x) for x in ('man','animal','birds','fish')]==sorted(V[(1,3)]['web'].index(x) for x in ('man','animal','birds','fish')),True)
chk("1:2 words 0-1 and 1:3 word 0: lemma and tag; 1:2 token 1 and 1:3 token 0 identical in consonants and vowel points",([(W[(1,2)][i]['lemma'],W[(1,2)][i]['morph']) for i in (0,1)],(W[(1,3)][0]['lemma'],W[(1,3)][0]['morph']),noacc(T('1:2',1))==noacc(T('1:3',0))),([('622','HVqa'),('5486','HVhi1cs')],('622','HVhi1cs'),True))
chk("lemma 622 and lemma 5486 by verse; 3:8 token 8 and 3:18 token 2 hold lemma 622",(lem('622'),lem('5486'),haslem(W[(3,8)][10],'622'),cons(T('3:8',8)),haslem(W[(3,18)][2],'622')),({'1:2':1,'1:3':2,'3:8':1,'3:18':1},{'1:2':1},True,'לאסף',True))
chk("1:5 last word: tag and lemma; WEB has 'Malcam'",(W[(1,5)][-1]['morph'],W[(1,5)][-1]['lemma'],'Malcam' in V[(1,5)]['web']),('HR/Ncmsc/Sp3mp','b/4445 b',True))
chk("lemma 1245 (seek) by verse; lemmas 7605, 7611, 7604; lemma 5186",(lem('1245'),lem('7605'),lem('7611'),lem('7604'),lem('5186')),({'1:6':1,'2:3':3},{'1:4':1},{'2:7':1,'2:9':1,'3:13':1},{'3:12':1},{'1:4':1,'2:13':1}))
# ---- row 3 (1:7-9)
chk("1:8 token 4 and 1:9 token 0 identical in consonants and vowel points",noacc(T('1:8',4))==noacc(T('1:9',0)),True)
chk("lemma 6485 by verse; first-person at 1:8, 1:9, 1:12",(lem('6485'),[[w['morph'] for w in W[c] if haslem(w,'6485')] for c in ((1,8),(1,9),(1,12),(2,7),(3,7))]),({'1:8':1,'1:9':1,'1:12':1,'2:7':1,'3:7':1},[['HC/Vqq1cs'],['HC/Vqq1cs'],['HC/Vqq1cs'],['HVqi3ms/Sp3mp'],['HVqp1cs']]))
chk("1:8 names Yahweh (lemma 3068); first mark of the book follows 1:9",(lem('3068').get('1:8'),[ref(c) for c in order if V[c]['mark']][0]),(1,'1:9'))
chk("lemmas 136 and 3069 (double title) by verse; lemma 7138 by verse; 1:7 token 5",(lem('136'),lem('3069'),lem('7138'),haslem(W[(1,7)][5],'7138')),({'1:7':1},{'1:7':1},{'1:7':1,'1:14':2},True))
# ---- row 4 (1:10-13)
chk("1:13: third-person plural suffixes; 1:12 quotation opened and closed in the verse",(sum(1 for w in W[(1,13)] if 'Sp3mp' in w['morph']),re.findall(r'“[^”]*”',V[(1,12)]['web'])),(3,['“Yahweh will not do good, neither will he do evil.”']))
chk("1:14 first word has no conjunction and is lemma 7138; no mark from 1:10 to 1:17; no WEB paragraph opening at 1:11-1:13",(first((1,14))['morph'],haslem(first((1,14)),'7138'),[ref(c) for c in rng('1:10','1:17') if V[c]['mark']],[ref(c) for c in rng('1:11','1:13') if '¶p' in V[c]['layout']]),('HAamsa',True,[],[]))
chk("verses with lemma 559 and lemma 3824 together; lemma 3824 by verse",(both('559','3824'),lem('3824')),(L("1:12 2:15"),{'1:12':1,'2:15':1}))
chk("lemma 3701 (silver) by verse; lemma 6256 by verse",(lem('3701'),lem('6256')),({'1:11':1,'1:18':1},{'1:12':1,'3:19':1,'3:20':2}))
chk("of 1:8, 1:10, 1:12 only 1:10 has the utterance formula and a mark before it",[(r,r in lem('5002'),bool(V[order[order.index(kk(r))-1]]['mark'])) for r in L("1:8 1:10 1:12")],[('1:8',False,False),('1:10',True,True),('1:12',False,False)])
A=load('Amos')[(5,11)]
chk("Zeph 1:13 tokens 11-13 and Amos 5:11 tokens 14-16 share two of three words (consonants)",(cons(' '.join(V[(1,13)]['tok'][11:14])),cons(' '.join(A['tok'][14:17]))),('ולא ישתו את יינם','ולא תשתו את יינם'))
# ---- row 5 (1:14-18)
chk("no finite verb in 1:14-1:16; first-person forms in 1:14-1:18",([ref(c) for c in rng('1:14','1:16') if fin(c)],{r:n for r,n in C1.items() if kk('1:14')<=kk(r)<=kk('1:18')}),([],{'1:17':1}))
chk("1:17 first word; lemma 5678 by verse; no second-person form in 1:12-1:18",(first((1,17))['morph'],lem('5678'),[ref(c) for c in rng('1:12','1:18') if any(re.search(P2,w['morph']) for w in W[c])]),('HC/Vhq1cs',{'1:15':1,'1:18':1},[]))
chk("2:1 first two words plural imperatives of lemma 7197 (here only)",([w['morph'] for w in W[(2,1)][:2]],lem('7197')),(['HVrv2mp','HC/Vqv2mp'],{'2:1':2}))
chk("noun pairs joined by a conjunction in the litany: 1:15 and 1:16",[sum(1 for w in W[c] if w['morph'].startswith('HC/N')) for c in ((1,15),(1,16))],[4,1])
J=load('Joel')[(2,2)]
chk("Zeph 1:15 tokens 10-15 and Joel 2:2 tokens 0-5 identical in consonants",cons(' '.join(V[(1,15)]['tok'][10:16]))==cons(' '.join(J['tok'][0:6])),True)
chk("lemmas 784, 7068, 398 by verse; lemma 776 in 1:18 and 3:8; WEB 'the whole land' / 'all the earth'",(lem('784'),lem('7068'),lem('398'),lem('776').get('1:18'),lem('776').get('3:8'),'the whole land' in V[(1,18)]['web'],'all the earth' in V[(3,8)]['web']),({'1:18':1,'3:8':1},{'1:18':1,'3:8':1},{'1:18':1,'3:8':1},2,1,True,True))
chk("lemma 120 (man) and lemma 1368 (mighty) by verse",(lem('120'),lem('1368')),({'1:3':2,'1:17':1},{'1:14':1,'3:17':1}))
chk("1:18: the fire statement (tokens 7-10) ends on the atnah and six tokens follow; in 3:8 the fire statement (tokens 18-22) is the verse end",(atn((1,18)),len(V[(1,18)]['tok']),haslem(W[(1,18)][10],'784'),len(V[(3,8)]['tok']),haslem(W[(3,8)][21],'784'),cons(T('3:8',19))),([10],17,True,23,True,'באש'))
# ---- row 6 (2:1-4)
chk("lemma 2962 by verse; imperatives of lemma 1245 in 2:3; second-person forms in 2:4",(lem('2962'),[w['morph'] for w in W[(2,3)] if haslem(w,'1245')],[w['morph'] for w in W[(2,4)] if re.search(P2,w['morph'])]),({'2:2':3},['HVpv2mp']*3,[]))
chk("no mark from 2:1 to 2:3; setuma after 2:4; lemma 1945 by verse, each after a marked verse",([ref(c) for c in rng('2:1','2:3') if V[c]['mark']],V[(2,4)]['mark'],lem('1945'),[V[order[order.index(kk(r))-1]]['mark'] for r in lem('1945')],[first(kk(r))['lemma'] for r in lem('1945')]),([],'setuma',{'2:5':1,'3:1':1},['setuma','setuma'],['1945','1945']))
chk("no WEB paragraph opening from 2:2 to 2:11",[ref(c) for c in rng('2:2','2:11') if '¶p' in V[c]['layout']],[])
chk("Ashkelon (lemma 831), desolation (lemma 8077), Philistines (lemma 6430) by verse",(lem('831'),lem('8077'),lem('6430')),({'2:4':1,'2:7':1},{'1:13':1,'2:4':1,'2:9':1,'2:13':1},{'2:5':1}))
chk("lemmas 6035, 6038, 6041, 194 by verse; 2:3 token 10 is lemma 194",(lem('6035'),lem('6038'),lem('6041'),lem('194'),haslem(W[(2,3)][13],'194')),({'2:3':1},{'2:3':1},{'3:12':1},{'2:3':1},True))
chk("2:4 word play: tokens 1-2 share their first two consonants; token 10 contains the three root consonants of token 9",(cons(T('2:4',1))[:2]==cons(T('2:4',2))[:2],cons(T('2:4',9))[1:4],cons(T('2:4',9))[1:4] in cons(T('2:4',10))),(True,'עקר',True))
chk("2:2 word 1: infinitive of lemma 3205",(W[(2,2)][1]['morph'],W[(2,2)][1]['lemma']),('HVqc','3205'))
# ---- row 7 (2:5-7)
chk("related noun for shore (lemma 339) by verse; 2:11 word 14 is lemma 339; WEB 2:11 has 'shores' and no 'coast'",(lem('339'),haslem(W[(2,11)][14],'339'),'shores' in V[(2,11)]['web'],'coast' in V[(2,11)]['web']),({'2:11':1},True,True,False))
chk("lemma 2256 (coast) by verse; first words of 2:6, 2:7, 2:8",(lem('2256'),[first(c)['morph'] for c in ((2,6),(2,7),(2,8))]),({'2:5':1,'2:6':1,'2:7':1},['HC/Vqq3fs','HC/Vqq3ms','HVqp1cs']))
chk("2:7 ketiv is the last token; qere form; lemmas 7622 and 7725 by verse",(T('2:7',16)==V[(2,7)]['tok'][-1],O[(2,7)]['qere'][0]['lemma'],lem('7622'),lem('7725')),(True,'7622',{'2:7':1,'3:20':1},{'2:7':1,'3:20':1}))
chk("verses with lemma 7462 and lemma 7257 together; each by verse",(both('7462','7257'),lem('7462'),lem('7257')),(L("2:7 3:13"),{'2:6':1,'2:7':1,'3:13':1},{'2:7':1,'2:14':1,'3:13':1}))
chk("2:5 token 5 and 2:6 token 4 share their first three consonants; lemma 3667 sub-entries",(cons(T('2:5',5))[:3],cons(T('2:6',4))[:3],sub('3667 a'),sub('3667 b')),('כרת','כרת',{'2:5':1},{'1:11':1}))
chk("no mark after 2:7; 2:7 token 1 is the coast without 'sea' (lemma 3220 absent from 2:7)",(V[(2,7)]['mark'],haslem(W[(2,7)][1],'2256'),lem('3220')),(None,True,{'1:3':1,'2:5':1,'2:6':1}))
chk("2:5: word 8 (token 7) carries the 2mp suffix; word 12 (token 11) is a 1cs verb whose object suffix is tagged 3fs; WEB has 'I will destroy you'",(W[(2,5)][8]['morph'],cons(T('2:5',7)),W[(2,5)][12]['morph'],cons(T('2:5',11)),'I will destroy you' in V[(2,5)]['web']),('HR/Sp2mp','עליכם','HC/Vhq1cs/Sp3fs','והאבדתיך',True))
# ---- row 8 (2:8-11)
chk("related noun of reproach (lemma 2781) by verse, beside the verb (lemma 2778)",(lem('2781'),lem('2778')),({'2:8':1,'3:18':1},{'2:8':1,'2:10':1}))
chk("Moab (4124), Ammon (5983), lemmas 2778 and 1431 by verse",(lem('4124'),lem('5983'),lem('2778'),lem('1431')),({'2:8':1,'2:9':1},{'2:8':1,'2:9':1},{'2:8':1,'2:10':1},{'2:8':1,'2:10':1}))
chk("2:11 token 2 carries a 3mp suffix; 2:10 names Yahweh; no mark from 2:5 to 2:14",(W[(2,11)][2]['morph'],lem('3068').get('2:10'),[ref(c) for c in rng('2:5','2:14') if V[c]['mark']]),('HR/Sp3mp',1,[]))
chk("lemma 3651 by verse (first word each time); adjective 'living' (sub-entry 2416 a) by verse",(lem('3651'),[haslem(first(kk(r)),'3651') for r in lem('3651')],sub('2416 a')),({'2:9':1,'3:8':1},[True,True],{'2:9':1}))
chk("lemma 7812 (worship) and lemma 6635 by verse",(lem('7812'),lem('6635')),({'1:5':2,'2:11':1},{'1:5':1,'2:9':1,'2:10':1}))
# ---- row 9 (2:12)
chk("2:12: six OSHB words in five written forms (words 0-1 joined by a maqqef), no atnah, no verb tag; tags in order",(len(W[(2,12)]),len(V[(2,12)]['tok']),'־' in V[(2,12)]['tok'][0],atn((2,12)),[w['morph'] for w in W[(2,12)]]),(6,5,True,[],['HTa','HPp2mp','HNgmpa','HAampc','HNcfsc/Sp1cs','HPp3mp']))
chk("related verb of profaning (lemma 2490) by verse; WEB 3:4 has 'profaned'",(lem('2490'),'profaned' in V[(3,4)]['web']),({'3:4':1},True))
chk("verses from 2:6 to 3:6 with a second-person form; lemma 2491 by verse; WEB 2:12 has 'you' twice",([ref(c) for c in rng('2:6','3:6') if any(re.search(P2,w['morph']) for w in W[c])],lem('2491'),len(re.findall(r'\b[Yy]ou\b',V[(2,12)]['web']))),(['2:12'],{'2:12':1},2))
chk("divine name absent from 2:12 and 2:13, present in 2:11; 2:13 first word",(lem('3068').get('2:12'),lem('3068').get('2:13'),lem('3068').get('2:11'),first((2,13))['morph']),(None,None,1,'HC/Vqj3ms'))
# ---- row 10 (2:13-15)
chk("Assyria (804), Nineveh (5210) by verse; verbs of 2:13",(lem('804'),lem('5210'),[w['morph'] for w in W[(2,13)] if '/V' in w['morph']]),({'2:13':1},{'2:13':1},['HC/Vqj3ms','HC/Vpi3ms','HC/Vqj3ms']))
chk("2:14: 3fs suffixes; lemmas 8047 and 4769 by verse; lemma 5892 (city) by verse",(sum(1 for w in W[(2,14)] if 'Sp3fs' in w['morph']),lem('8047'),lem('4769'),lem('5892')),(2,{'2:15':1},{'2:15':1},{'1:16':1,'2:15':1,'3:1':1,'3:6':1}))
chk("2:15 quotation opened and closed in the verse; 3:2 'her God' (lemma 430 with 3fs suffix)",(re.findall(r'“[^”]*”',V[(2,15)]['web']),[w['morph'] for w in W[(3,2)] if haslem(w,'430')]),(['“I am, and there is no one besides me.”'],['HNcmpc/Sp3fs']))
I=load('Isa')[(47,8)]
chk("Zeph 2:15 and Isa 47:8: space-separated tokens 4-7 counting from 1 (slice 3:7) identical in consonants, then the three of the saying (slice 7:10)",(cons(' '.join(V[(2,15)]['tok'][3:7]))==cons(' '.join(I['tok'][3:7])),cons(' '.join(V[(2,15)]['tok'][7:10]))==cons(' '.join(I['tok'][7:10]))),(True,True))
chk("lemma 5947 by verse; 2:15 token 2 and 3:11 token 13",(lem('5947'),haslem(W[(2,15)][2],'5947'),cons(T('3:11',13))),({'2:15':1,'3:11':1},True,'עליזי'))
# ---- row 11 (3:1-7)
chk("3:1: three participles; 3:2: four negatives (lemma 3808)",(sum(1 for w in W[(3,1)] if re.search(r'V.[rs]',w['morph'])),lem('3808').get('3:2')),(3,4))
chk("four classes of 3:3-3:4 (lemmas 8269, 8199, 5030, 3548), each with a 3fs suffix",[w['morph'].endswith('Sp3fs') for c in ((3,3),(3,4)) for w in W[c] if haslem(w,'8269','8199','5030','3548')],[True]*4)
chk("first-person forms in 3:1-3:8",{r:n for r,n in C1.items() if kk('3:1')<=kk(r)<=kk('3:8')},{'3:6':2,'3:7':3,'3:8':7})
chk("3:7 ends with a WEB full stop, its quotation opened and closed inside it; 3:7 tokens 10-14 are its last clause (two 3cp verbs); no mark after 3:7; one 2mp form in 3:8 (the imperative) and none in 3:7",(V[(3,7)]['web'].endswith('.'),V[(3,7)]['web'].count('“'),V[(3,7)]['web'].count('”'),len(V[(3,7)]['tok']),[w['morph'] for w in W[(3,7)][14:16]],V[(3,7)]['mark'],mor('2mp').get('3:8'),mor('2mp').get('3:7')),(True,1,1,15,['HVhp3cp','HVhp3cp'],None,1,None))
chk("verses at whose start a WEB double quotation opens that runs over verses",[ref(c) for c in order if ref(c) in openat and (order.index(c)==0 or ref(order[order.index(c)-1]) not in openat)],['3:8'])
chk("nations at 3:8 (lemma 1471), peoples at 3:9 (lemma 5971)",(lem('1471').get('3:8'),lem('5971').get('3:9'),lem('5971').get('3:8'),lem('1471').get('3:9')),(1,1,None,None))
chk("verses with lemma 3947 and lemma 4148 together; 3:7: 3fs suffixes on words 8 and 12; two 2fs verbs",(both('3947','4148'),lem('4148'),[i for i,w in enumerate(W[(3,7)]) if 'Sp3fs' in w['morph']],[w['morph'] for w in W[(3,7)] if '2fs' in w['morph']]),(L("3:2 3:7"),{'3:2':1,'3:7':1},[8,12],['HVqi2fs','HVqi2fs']))
chk("3:8: plural imperative at word 1; formula at word 3; no mark after 3:8",(W[(3,8)][1]['morph'],haslem(W[(3,8)][3],'5002'),V[(3,8)]['mark']),('HVpv2mp',True,None))
chk("Zion (6726) and Jerusalem (3389) by verse",(lem('6726'),lem('3389')),({'3:14':1,'3:16':1},{'1:4':1,'1:12':1,'3:14':1,'3:16':1}))
chk("lemma 7130 by verse with the suffix of each",{ref(c):w['morph'].split('/')[-1] for c in order for w in W[c] if haslem(w,'7130')},{'3:3':'Sp3fs','3:5':'Sp3fs','3:11':'Sp2fs','3:12':'Sp2fs','3:15':'Sp2fs','3:17':'Sp2fs'})
chk("lemma 1242 (morning), lemma 6153 (evening), lemma 3772 (cut off) by verse",(lem('1242'),lem('6153'),lem('3772')),({'3:3':1,'3:5':2},{'2:7':1,'3:3':1},{'1:3':1,'1:4':1,'1:11':1,'3:6':1,'3:7':1}))
chk("3:11 'my holy mountain': lemmas 2022 and 6944 with 1cs suffix",(lem('2022'),W[(3,11)][-1]['morph']),({'3:11':1},'HNcmsc/Sp1cs'))
# ---- row 12 (3:8-13)
chk("lemma 227 by verse; each preceded by lemma 3588 and followed by a first-person imperfect",(lem('227'),[(W[c][i-1]['lemma'],W[c][i+1]['morph']) for c in ((3,9),(3,11)) for i,w in enumerate(W[c]) if haslem(w,'227')]),({'3:9':1,'3:11':1},[('3588 a','HVqi1cs'),('3588 a','HVhi1cs')]))
chk("first-person forms in every verse 3:8-3:12",[ref(c) for c in rng('3:8','3:13') if ref(c) in C1],L("3:8 3:9 3:10 3:11 3:12"))
chk("divine name in 3:8, 3:9, 3:12 within 3:8-3:13",[r for r in lem('3068') if kk('3:8')<=kk(r)<=kk('3:13')],L("3:8 3:9 3:12"))
chk("first-person forms in 3:9-3:13; 2fs forms in 3:9-3:13",({r:n for r,n in C1.items() if kk('3:9')<=kk(r)<=kk('3:13')},{r:n for r,n in mor('2fs').items() if kk('3:9')<=kk(r)<=kk('3:13')}),({'3:9':1,'3:10':3,'3:11':3,'3:12':1},{'3:11':6,'3:12':1}))
chk("lemma 8034 (name) by verse; at 3:9 and 3:12 it is followed by the divine name",(lem('8034'),[haslem(W[c][i+1],'3068') for c in ((3,9),(3,12)) for i,w in enumerate(W[c]) if haslem(w,'8034')]),({'1:4':1,'3:9':1,'3:12':1,'3:19':1,'3:20':1},[True,True]))
G=load('Gen')[(11,1)]
chk("lemmas 8193 and 259: Zeph by verse; both in Gen 11:1 at words 3-4 (tokens 2-3)",(lem('8193'),lem('259'),[w['lemma'] for w in G['words'][3:5]],cons(' '.join(G['tok'][2:4]))),({'3:9':1},{'3:9':1},['8193','259'],'שפה אחת'))
chk("3:9 tokens 3 and 10-11: lemma 8193 at word 5; lemmas 7926 and 259 at words 12-13",(haslem(W[(3,9)][5],'8193'),[w['lemma'] for w in W[(3,9)][12:14]]),(True,['7926','259']))
chk("verses with lemma 6213 and lemma 5766 together; lemma 5766 by verse",(both('6213','5766'),lem('5766')),(L("3:5 3:13"),{'3:5':1,'3:13':1}))
# ---- row 13 (3:14-17)
chk("3:14 imperatives; first-person forms in 3:13-3:17; 2fs forms in 3:14-3:17",([w['morph'] for w in W[(3,14)] if re.search('V.v',w['morph'])],{r:n for r,n in C1.items() if kk('3:13')<=kk(r)<=kk('3:17')},{r:n for r,n in mor('2fs').items() if kk('3:14')<=kk(r)<=kk('3:17')}),(['HVqv2fs','HVhv2mp','HVqv2fs','HC/Vqv2fs'],{},{'3:14':3,'3:15':4,'3:16':2,'3:17':4}))
chk("joy words: lemmas 7442, 7440, 8055, 8057 by verse",(lem('7442'),lem('7440'),lem('8055'),lem('8057')),({'3:14':1},{'3:17':1},{'3:14':1},{'3:17':1}))
chk("3:16 quotation opened and closed in the verse; 3:18 word 2 a 1cs perfect; no mark after 3:17; 3:15 token 9 and 3:17 token 2 identical in consonants",(len(re.findall(r'“[^”]*”',V[(3,16)]['web'])),W[(3,18)][2]['morph'],V[(3,17)]['mark'],cons(T('3:15',9))==cons(T('3:17',2))),(1,'HVqp1cs',None,True))
chk("lemma 4428 (king), lemma 5493, lemma 3372 (fear), lemma 2790 by verse",(lem('4428'),lem('5493'),lem('3372'),lem('2790')),({'1:1':1,'1:8':1,'3:15':1},{'3:11':1,'3:15':1},{'2:11':1,'3:7':1,'3:15':1,'3:16':1},{'3:17':1}))
chk("3:15: two perfects first; 3:17 token 3 is lemma 1368",([w['morph'] for w in W[(3,15)] if '/' not in w['morph'] and 'V' in w['morph']][:2],haslem(W[(3,17)][3],'1368')),(['HVhp3ms','HVpp3ms'],True))
# ---- row 14 (3:18-20)
chk("first-person forms in 3:18-3:20; 2fs and 2mp forms in 3:18-3:20",({r:n for r,n in C1.items() if kk(r)>=kk('3:18')},{r:n for r,n in mor('2fs').items() if kk(r)>=kk('3:18')},{r:n for r,n in mor('2mp').items() if kk(r)>=kk('3:18')}),({'3:18':1,'3:19':4,'3:20':4},{'3:18':1,'3:19':1},{'3:20':5}))
chk("3:19 first word: presentative (lemma 2005, here only) with 1cs suffix",(first((3,19))['morph'],lem('2005')),('HTm/Sp1cs',{'3:19':1}))
chk("lemma 6908 (gather) by verse; verses with lemmas 8416 and 8034 together; their order in 3:19 and 3:20",(lem('6908'),both('8416','8034'),lem('8416'),[[('praise' if haslem(w,'8416') else 'name') for w in W[c] if haslem(w,'8416','8034')] for c in ((3,19),(3,20))]),({'3:8':1,'3:19':1,'3:20':1},L("3:19 3:20"),{'3:19':1,'3:20':1},[['praise','name'],['name','praise']]))
M=load('Mic')[(4,6)]
chk("Zeph 3:19 tokens 6-8 and Mic 4:6 tokens 4-6 (consonants)",(cons(' '.join(V[(3,19)]['tok'][6:9])),cons(' '.join(M['tok'][4:7]))),('את הצלעה והנדחה אקבץ','הצלעה והנדחה אקבצה'))
chk("3:18: word 2 lemma 622, 1cs perfect; word 3 has a 2fs suffix, word 6 a 3fs suffix; WEB 3:18 has 'will remove' and ends 'to you.'",(haslem(W[(3,18)][2],'622'),W[(3,18)][3]['morph'],W[(3,18)][6]['morph'],'I will remove' in V[(3,18)]['web'],V[(3,18)]['web'].endswith('to you.')),(True,'HR/Sp2fs','HR/Sp3fs',True,True))
chk("related verb of being put to shame (lemma 954) by verse; WEB 3:11 has 'disappointed'",(lem('954'),'disappointed' in V[(3,11)]['web']),({'3:11':1},True))
chk("lemma 2781 (reproach), lemma 1322 (shame) by verse",(lem('2781'),lem('1322')),({'2:8':1,'3:18':1},{'3:5':1,'3:19':1}))
chk("WEB has no paragraph opening after 3:14",[ref(c) for c in order if c>(3,14) and '¶p' in V[c]['layout']],[])
print(f"{N} claims checked, {len(FAIL)} failed")
for f in FAIL: print('FAILED:',f)
sys.exit(1 if FAIL else 0)
