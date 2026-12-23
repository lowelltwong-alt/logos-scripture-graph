#!/usr/bin/env python3
"""Haggai writer (hag_writer_a1, claude-opus-5-5): mechanical check of every census, exclusivity,
count, position, layout and morphology claim made in the rows. Reads Hag_work.txt (src.py), the
pinned OSHB XML (oshbsrc.py) and the raw WEB USFM zip (read-only). Hebrew compared on consonants
where stated (points and accents stripped, maqqef read as a space, paseq dropped), or on consonants
and vowel points (accents stripped). WEB and MT verse numbers are identical in Haggai. Lemma
censuses run over all 38 verses. Prints PASS/FAIL per claim; exits 1 on any failure."""
import re,sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from src import V,order
from oshbsrc import load, D
M8='/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/'
sys.path.insert(0,M8+'checks')
import lean_quality_check as q
O=load('Hag'); W={c:O[c]['words'] for c in order}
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

def P2any(c): return any(re.search(P2,w['morph']) for w in W[c])
def P1any(c): return any(re.search(P1,w['morph']) for w in W[c])
def seq(a,b): return [ref(c) for c in order if any(haslem(W[c][i],a) and haslem(W[c][i+1],b) for i in range(len(W[c])-1))]
def words(r1,r2): return sum(len(V[c]['web'].split()) for c in rng(r1,r2))
def tailok(c): return V[c]['web'].rstrip(' ”’')[-1] in '.?!'
# ---- sources and layers
chk("verses in book",len(order),38)
chk("WEB and MT numbering identical in every verse",[ref(c) for c in order if V[c]['mt']!=c],[])
chk("working-view MT line equals the line rebuilt from OSHB Hag.xml, all verses",[ref(c) for c in order if O[c]['line']!=V[c]['heb']],[])
RAW=q.web_verses('HAG')
chk("working-view WEB text equals the raw zip text (whitespace apart)",[ref(c) for c in order if RAW[c].replace(' ','')!=V[c]['web'].replace(' ','')],[])
chk("MT marks (verse followed, kind)",[(ref(c),V[c]['mark']) for c in order if V[c]['mark']],[('1:2','petuha'),('1:6','petuha'),('1:11','setuma'),('1:14','petuha'),('2:5','setuma'),('2:9','petuha'),('2:19','setuma')])
xml=open(D+'Hag.xml',encoding='utf-8').read()
chk("OSHB pe/samekh segment counts",(xml.count('type="x-pe"'),xml.count('type="x-samekh"')),(4,3))
chk("ketiv/qere sites; ketiv token (unpointed) of 1:8; one read form, lemma 3513, tagged as a 1cs cohortative",([ref(c) for c in order if O[c]['qere']],[i for i,t in enumerate(V[(1,8)]['tok']) if not re.search('[ְ-ּ]',t)],[(x['lemma'],x['morph']) for x in O[(1,8)]['qere']]),(['1:8'],[7],[('c/3513','HC/VNh1cs')]))
PV=[c for c in order if '¶p' in V[c]['layout']]
chk("WEB paragraph openings (\\p) at a verse onset",[ref(c) for c in PV],L("1:1 1:3 1:7 1:12 1:13 1:14 2:1 2:10 2:13 2:14 2:20"))
chk("WEB paragraph openings inside a verse, each before the priests' answer",([ref(c) for c in order if '/p/' in V[c]['webraw']],[V[c]['webraw'].split('/p/')[1].strip()[:21] for c in order if '/p/' in V[c]['webraw']]),(L("2:12 2:13"),['The priests answered,']*2))
chk("WEB has no poetry line mark or stanza break",[ref(c) for c in order if '¶q' in V[c]['layout'] or '¶b' in V[c]['layout'] or re.search(r'/(q\d|b)/',V[c]['webraw'])],[])
chk("WEB chapter openings after 1:1",[ref(c) for c in order[1:] if '[chapter' in V[c]['layout']],['2:1'])
d=0; OPEN=[]
for c in order:
    w=V[c]['web']
    if '¶p' in V[c]['layout'] and w.startswith('“') and d>0: d-=1
    d+=w.count('“')-w.count('”')
    if d: OPEN.append(ref(c))
chk("verses at whose end a WEB double quotation is open (a fresh opening mark at a paragraph onset continues an open speech)",OPEN,L("1:4 1:5 1:6 1:7 1:9 1:10 2:2 2:3 2:4 2:5 2:6 2:7 2:8 2:11 2:14 2:15 2:16 2:17 2:18 2:21 2:22"))
chk("WEB opening double marks: 1:2, 1:4, 1:7 (paragraph onset, verse-initial), 1:9 (two), 2:2, 2:21; verses that end with a closing double mark",({r:V[kk(r)]['web'].count('“') for r in wv('“')},V[(1,7)]['web'][0],[ref(c) for c in order if V[c]['web'].endswith('”')]),({'1:2':1,'1:4':1,'1:7':1,'1:9':2,'1:13':1,'2:2':1,'2:11':1,'2:12':1,'2:13':2,'2:14':1,'2:21':1},'“',L("1:2 1:11 2:9 2:12 2:13 2:19 2:23")))
chk("WEB 1:2 and 1:13: the quotation opened in the verse is closed in it",[len(re.findall(r'“[^”]*”',V[c]['web'])) for c in [(1,2),(1,13)]],[1,1])
chk("WEB verses that do not end a sentence (final character, closing marks apart)",{ref(c):V[c]['web'].rstrip(' ”’')[-1] for c in order if not tailok(c)},{'1:1':',','1:3':',','1:14':',','2:1':',','2:2':',','2:6':';','2:10':',','2:11':',','2:20':','})
chk("WEB sentence-end marks in 1:6",nsent((1,6)),4)
chk("WEB first words: 1:3, 1:12 'Then'; 2:6 'For'; 2:5 'This is'",[V[c]['web'].split()[0] for c in [(1,3),(1,12),(2,6)]]+[V[(2,5)]['web'][:7]],['Then','Then','For','This is'])
chk("messenger adverb (lemma 3541) by verse",lem('3541'),{'1:2':1,'1:5':1,'1:7':1,'2:6':1,'2:11':1})
chk("utterance formula (lemma 5002) by verse",lem('5002'),{'1:9':1,'1:13':1,'2:4':3,'2:8':1,'2:9':1,'2:14':1,'2:17':1,'2:23':3})
WF=seq('1697','3068')
chk("word-event phrase: lemma 1697 followed by the divine name",WF,L("1:1 1:3 2:1 2:10 2:20"))
chk("each of those verses has lemma 1961 and ends with the speech infinitive (lemma 559)",[(any(haslem(w,'1961') for w in W[kk(r)]),W[kk(r)][-1]['morph'],haslem(W[kk(r)][-1],'559')) for r in WF],[(True,'HR/Vqc',True)]*5)
chk("second-person forms by verse (whole book)",mor(P2),{'1:4':3,'1:5':3,'1:6':1,'1:7':3,'1:8':3,'1:9':2,'1:10':1,'1:13':1,'2:2':1,'2:3':3,'2:4':5,'2:5':4,'2:11':1,'2:15':2,'2:17':3,'2:18':4,'2:21':1,'2:23':3})
chk("first-person forms by verse (whole book)",mor(P1),{'1:8':2,'1:9':2,'1:11':1,'1:13':1,'2:4':1,'2:5':2,'2:6':1,'2:7':2,'2:8':2,'2:9':1,'2:14':1,'2:17':2,'2:19':1,'2:21':1,'2:22':3,'2:23':4})
chk("imperatives by verse (whole book)",mor(r'V.v'),{'1:5':1,'1:7':1,'1:8':2,'2:2':1,'2:4':4,'2:11':1,'2:15':1,'2:18':2,'2:21':1})
# ---- the draft's seams against the layers
rp=M8+'sp_durable/Hag/rows.jsonl'
rows=[json.loads(l) for l in open(rp,encoding='utf-8')]
ends=[tuple(int(x) for x in r['span'].split('-')[1].split('.')[1:]) for r in rows]
ons=[tuple(int(x) for x in r['span'].split('-')[0].split('.')[1:]) for r in rows]
chk("rows: count",len(rows),8)
chk("rows: spans",[r['span'].replace('Hag.','') for r in rows],L("1.1-1.2 1.3-1.6 1.7-1.11 1.12-1.15 2.1-2.5 2.6-2.9 2.10-2.19 2.20-2.23"))
chk("rows: unit ends that are not WEB sentence ends",[ref(c) for c in ends if not tailok(c)],[])
chk("rows: unit ends that are not Hebrew verse ends (sof pasuq)",[ref(c) for c in ends if not V[c]['heb'].endswith('׃')],[])
chk("rows: unit ends at which a WEB double quotation is open",[ref(c) for c in ends if ref(c) in OPEN],L("1:6 2:5"))
chk("rows: continuation flag set (a non-empty string) on exactly those units",[r['span'].split('-')[1].replace('Hag.','').replace('.',':') for r in rows if isinstance(r['continuation'],str) and r['continuation']],L("1:6 2:5"))
chk("rows: every other continuation value is false",[r['span'] for r in rows if not isinstance(r['continuation'],str) and r['continuation'] is not False],[])
chk("rows: seams on a mark",[ref(c) for c in ends[:-1] if V[c]['mark']],L("1:2 1:6 1:11 2:5 2:9 2:19"))
chk("rows: seams without a mark",[ref(c) for c in ends[:-1] if not V[c]['mark']],['1:15'])
chk("rows: marks inside a unit",[ref(c) for c in order if V[c]['mark'] and c not in ends],['1:14'])
chk("rows: WEB paragraph openings after 1:1 at a unit onset",[ref(c) for c in PV[1:] if c in ons],L("1:3 1:7 1:12 2:1 2:10 2:20"))
chk("rows: WEB paragraph openings inside a unit",[ref(c) for c in PV[1:] if c not in ons],L("1:13 1:14 2:13 2:14"))
chk("rows: unit onsets with no WEB paragraph opening",[ref(c) for c in ons if c not in PV],['2:6'])
chk("rows: word-event formula verses are all unit onsets",[r for r in WF if kk(r) not in ons],[])
chk("rows: first word of each onset (lemma, morph)",[(first(c)['lemma'],first(c)['morph']) for c in ons],[('b/8141','HR/Ncfsc'),('c/1961','HC/Vqw3ms'),('3541','HD'),('c/8085','HC/Vqw3ms'),('b/7637','HRd/Aomsa'),('3588 a','HC'),('b/6242','HR/Acbpa'),('c/1961','HC/Vqw3ms')])
chk("rows: parents by row",[r['parent_collection'][:2] for r in rows],['PA']*4+['PB']*2+['PC','PD'])
chk("rows: parent ranges from the rows assigned",[(p,min(o for o,r in zip(ons,rows) if r['parent_collection'][:2]==p),max(e for e,r in zip(ends,rows) if r['parent_collection'][:2]==p)) for p in ('PA','PB','PC','PD')],[('PA',(1,1),(1,15)),('PB',(2,1),(2,9)),('PC',(2,10),(2,19)),('PD',(2,20),(2,23))])
chk("rows: parent text carries those ranges, one text per parent",[(bool(re.search(x,[r for r in rows if r['parent_collection'][:2]==p][0]['parent_collection'])),len({r['parent_collection'] for r in rows if r['parent_collection'][:2]==p})) for p,x in (('PA','1:1-1:15'),('PB','2:1-2:9'),('PC','2:10-2:19'),('PD','2:20-2:23'))],[(True,1)]*4)
chk("rows: confidence by row",[r['confidence'] for r in rows],L("medium medium medium high medium medium medium high"))
chk("rows: fixed fields",sorted({(r['book'],r['model_id'],r['review_status'],r['writer_attempt_id'],r['writer_model'],r['language']) for r in rows}),[('Hag','M8_fable','lean_v1_candidate (review record: review.json, confirm.json, receipts/Hag_lean_close.json)','hag_writer_a1','claude-opus-5-5','H')])
hab=list(json.loads(open(M8+'sp_durable/Hab/rows.jsonl',encoding='utf-8').readline()))
chk("rows: key order equals that of the Habakkuk rows",[list(r)==hab for r in rows],[True]*8)
chk("rows: WEB words per unit",[words(f"{a[0]}:{a[1]}",f"{b[0]}:{b[1]}") for a,b in zip(ons,ends)],[69,87,130,132,135,96,254,112])
# ---- row 1 (1:1-2)
chk("1:1 date order: year (8141) before month ordinal (8345) before day (3117); 1:15 and 2:10: day before month before year",[[min(i for i,w in enumerate(W[c]) if haslem(w,l)) for l in ls] for c,ls in (((1,1),('8141','8345','3117')),((1,15),('3117','8345','8141')),((2,10),('6242','8671','8141')))],[[0,5,6],[0,4,5],[0,2,3]])
chk("1:1 last token is the speech infinitive (lemma 559); token 21",(cons(V[(1,1)]['tok'][21]),len(V[(1,1)]['tok'])),('לאמר',22))
chk("1:2: no first- or second-person form",(P1any((1,2)),P2any((1,2))),(False,False))
chk("second-person form in every verse 1:4-1:10; none in 1:11 or 1:12",([ref(c) for c in rng('1:4','1:10') if not P2any(c)],P2any((1,11)),P2any((1,12))),([],False,False))
chk("lemma 6256 (time) by verse; in 1:2 token 9 and 1:4 token 0",(lem('6256'),cons(V[(1,2)]['tok'][9]),cons(V[(1,4)]['tok'][0])),({'1:2':2,'1:4':1},'עת בא','העת'))
chk("lemma 4428 (king), lemma 8345 (sixth), lemma 1867 (Darius)",(lem('4428'),lem('8345'),lem('1867')),({'1:1':1,'1:15':1},{'1:1':1,'1:15':1},{'1:1':1,'1:15':1,'2:10':1}))
chk("lemma 3091 (Joshua) and lemma 2216 (Zerubbabel)",(lem('3091'),lem('2216')),({'1:1':1,'1:12':1,'1:14':1,'2:2':1,'2:4':1},{'1:1':1,'1:12':1,'1:14':1,'2:2':1,'2:4':1,'2:21':1,'2:23':1}))
chk("lemma 5971 followed by lemma 2088; 2:14 token 4",(seq('5971','2088'),cons(V[(2,14)]['tok'][4])),(L("1:2 2:14"),'העם הזה'))
# ---- row 2 (1:3-6)
chk("verses whose first word is lemma 1961 with a conjunction (consecutive)",[ref(c) for c in order if first(c)['lemma']=='c/1961'],L("1:3 2:20"))
chk("infinitive absolutes by verse; 1:6 first word a 2mp perfect",(mor(r'(^H|/)V.a$'),first((1,6))['morph']),({'1:6':5,'1:9':2},'HVqp2mp'))
chk("1:7 equals tokens 2 to 8 of 1:5 counting from 1 (pointed); 1:7 has seven tokens; 1:5 token 0",(V[(1,7)]['tok']==V[(1,5)]['tok'][1:8],len(V[(1,7)]['tok']),cons(V[(1,5)]['tok'][0])),(True,7,'ועתה'))
chk("lemma 1870 (way), lemma 3824 (heart), lemma 7760 (set)",(lem('1870'),lem('3824'),lem('7760')),({'1:5':1,'1:7':1},{'1:5':1,'1:7':1,'2:15':1,'2:18':2},{'1:5':1,'1:7':1,'2:15':2,'2:18':2,'2:23':1}))
chk("1:7 first word the messenger adverb, no conjunction",(first((1,7))['morph'],first((1,7))['lemma']),('HD','3541'))
FV=[ref(c) for c in order if re.search(r'(5002|^559)$',W[c][-2]['lemma'] or '') and haslem(W[c][-1],'3068') or (re.search(r'(5002|^559)$',W[c][-3]['lemma'] or '') and haslem(W[c][-2],'3068') and haslem(W[c][-1],'6635'))]
chk("verses that end with a speech formula (lemma 559 or 5002, the divine name, optionally 'Armies')",FV,L("1:8 1:13 2:4 2:7 2:8 2:9 2:17 2:23"))
chk("1:8 token 2 and 1:9 token 4 identical (pointed); tags",(V[(1,8)]['tok'][2]==V[(1,9)]['tok'][4],W[(1,8)][2]['morph'],W[(1,9)][5]['morph']),(True,'HC/Vhq2mp','HC/Vhp2mp'))
chk("lemma 7235 (much), lemma 4592 (little), lemma 2720 (waste), lemma 5603 (paneled), lemma 369",(lem('7235'),lem('4592'),lem('2720'),lem('5603'),lem('369')),({'1:6':1,'1:9':1},{'1:6':1,'1:9':1,'2:6':1},{'1:4':1,'1:9':1},{'1:4':1},{'1:6':3,'2:3':1,'2:17':1}))
chk("1:4 tokens 4-5 (consonants); token 8",(cons(' '.join(V[(1,4)]['tok'][4:6])),cons(V[(1,4)]['tok'][8])),('בבתיכם ספונים','חרב'))
# ---- row 3 (1:7-11)
chk("1:8: imperatives and the 2mp perfect with consecutive waw; 1cs forms",([w['morph'] for w in W[(1,8)] if re.search(r'V.[vq]2mp',w['morph'])],mor(P1)['1:8']),(['HVqv2mp','HC/Vhq2mp','HC/Vqv2mp'],2))
chk("1:9: first word an infinitive absolute; lemma 3282 (because) twice; lemma 4100 token 9",(first((1,9))['morph'],lem('3282'),cons(V[(1,9)]['tok'][9])),('HVqa',{'1:9':2},'מה'))
chk("1:11: first word a 1cs consecutive; lemma 5921 nine times",(first((1,11))['morph'],sum(1 for w in W[(1,11)] if haslem(w,'5921'))),('HC/Vqw1cs',9))
chk("1:12: first word a consecutive verb; no first- or second-person form",(first((1,12))['morph'],P1any((1,12)),P2any((1,12))),('HC/Vqw3ms',False,False))
chk("lemma 2022 (mountain), lemma 2721 (drought), lemma 3651",(lem('2022'),lem('2721'),lem('3651')),({'1:8':1,'1:11':1},{'1:11':1},{'1:10':1,'2:14':3}))
chk("WEB 1:11 renders the list with nine 'on'",len(re.findall(r'\bon\b',V[(1,11)]['web'])),9)
# ---- row 4 (1:12-15)
chk("lemma 7611 (remnant), lemma 7604 (be left)",(lem('7611'),lem('7604')),({'1:12':1,'1:14':1,'2:2':1},{'2:3':1}))
chk("1:15: no verb tag; first word preposition and noun, no conjunction; atnah on token 4",([w['morph'] for w in W[(1,15)] if re.search(r'(^H|/)V',w['morph'])],first((1,15))['morph'],atn((1,15))),([],'HR/Ncmsc',[4]))
DATES=[ref(c) for c in order if any(haslem(w,'2320','8345','7637','8671') for w in W[c])]
chk("date verses (lemma 2320 or a month ordinal); those without the word-event phrase; 2:18 inside an open WEB quotation",(DATES,[r for r in DATES if r not in WF],'2:17' in OPEN and '2:18' in OPEN),(L("1:1 1:15 2:1 2:10 2:18 2:20"),L("1:15 2:18"),True))
chk("lemma 7637 (seventh), lemma 8141 (year), lemma 8671 (ninth)",(lem('7637'),lem('8141'),lem('8671')),({'2:1':1},{'1:1':1,'1:15':1,'2:10':1},{'2:10':1,'2:18':1}))
chk("2:20: no lemma 8141; its ordinals",(lem('8141').get('2:20'),[w['lemma'] for w in W[(2,20)] if re.search(r'Ao',w['morph'])]),(None,['8145']))
chk("lemmas 4397, 4400 (messenger, message), 4399 (work); 1:14 token 18",(lem('4397'),lem('4400'),lem('4399'),cons(V[(1,14)]['tok'][18])),({'1:13':1},{'1:13':1},{'1:14':1},'מלאכה'))
chk("lemma 7307 (spirit), lemma 3372 (fear), lemma 854 (with)",(lem('7307'),lem('3372'),lem('854')),({'1:14':3,'2:5':1},{'1:12':1,'2:5':1},{'1:13':1,'2:4':1,'2:5':1}))
chk("pronoun lemma 589 followed by lemma 854 with a 2mp suffix",[ref(c) for c in order if any(haslem(W[c][i],'589') and haslem(W[c][i+1],'854') and 'Sp2mp' in W[c][i+1]['morph'] for i in range(len(W[c])-1))],L("1:13 2:4"))
# ---- row 5 (2:1-5)
chk("2:2: first word a 2ms imperative; the three addressees named",(first((2,2))['morph'],[any(haslem(w,l) for w in W[(2,2)]) for l in ('2216','3091','7611')]),('HVqv2ms',[True]*3))
chk("lemma 2388 (be strong); 2:4 tokens 15-16 (consonants)",(lem('2388'),cons(' '.join(V[(2,4)]['tok'][15:17]))),({'2:4':3},'כי אני אתכם'))
chk("jussive tags (whole book); 2:5 token 8",(mor(r'V.j'),cons(V[(2,5)]['tok'][8])),({'2:5':1},'אל תיראו'))
chk("second-person forms in 2:3, 2:4, 2:5; none in 2:6-2:9",([mor(P2).get(r) for r in L("2:3 2:4 2:5")],[ref(c) for c in rng('2:6','2:9') if P2any(c)]),([3,5,4],[]))
chk("verses whose first word is lemma 3588",[ref(c) for c in order if haslem(first(c),'3588')],['2:6'])
chk("lemma 7223 (former), lemma 3519 (glory), lemma 314 (latter)",(lem('7223'),lem('3519'),lem('314')),({'2:3':1,'2:9':1},{'2:3':1,'2:7':1,'2:9':1},{'2:9':1}))
chk("lane B rows files hold a unit of at least 231 WEB words (Amos)",max(sum(len(t.split()) for c,t in q.web_verses('AMO').items() if tuple(int(x) for x in r['span'].split('-')[0].split('.')[1:])<=c<=tuple(int(x) for x in r['span'].split('-')[1].split('.')[1:])) for r in (json.loads(l) for l in open(M8+'sp_durable/Amos/rows.jsonl',encoding='utf-8')))>=231,True)
chk("lemma 5971 followed by lemma 776; 2:5 first word the object marker; lemma 4714 (Egypt); lemma 6213 (do, work)",(seq('5971','776'),first((2,5))['morph'],lem('4714'),lem('6213')),(['2:4'],'HTo',{'2:5':1},{'1:14':1,'2:4':1}))
# ---- row 6 (2:6-9)
chk("first-person form in every verse of 2:6-2:9",[ref(c) for c in rng('2:6','2:9') if not P1any(c)],[])
chk("2:9: speech verb (lemma 559) token 7; lemma 6635 count in 2:6-2:9",(haslem(W[(2,9)][8],'559'),cons(V[(2,9)]['tok'][7]),sum(1 for c in rng('2:6','2:9') for w in W[c] if haslem(w,'6635'))),(True,'אמר',5))
chk("lemma 7493 (shake); 2:6 tokens 10-12 and 2:21 tokens 5-7: consonants equal, pointed forms differ",(lem('7493'),cons(' '.join(V[(2,6)]['tok'][10:13]))==cons(' '.join(V[(2,21)]['tok'][5:8])),V[(2,6)]['tok'][10:13]==V[(2,21)]['tok'][5:8]),({'2:6':1,'2:7':1,'2:21':1},True,False))
chk("2:6 list (8064, 776, 3220, 2724) and 2:21 list (8064, 776)",([l for l in ('8064','776','3220','2724') if any(haslem(w,l) for w in W[(2,6)])],[l for l in ('8064','776','3220','2724') if any(haslem(w,l) for w in W[(2,21)])]),(['8064','776','3220','2724'],['8064','776']))
chk("lemmas 2532, 3701, 2091, 4725, 7965",(lem('2532'),lem('3701'),lem('2091'),lem('4725'),lem('7965')),({'2:7':1},{'2:8':1},{'2:8':1},{'2:9':1},{'2:9':1}))
# ---- row 7 (2:10-19)
chk("2:11 imperative 2ms; WEB 2:10 and 2:11 end with commas",(W[(2,11)][4]['morph'],V[(2,10)]['web'][-1],V[(2,11)]['web'][-1]),('HVqv2ms',',',','))
chk("no Hebrew mark after 2:10-2:18",[ref(c) for c in rng('2:10','2:18') if V[c]['mark']],[])
chk("verses whose first word is 'and now' (lemma 6258 with conjunction); lemma 6258 by verse",([ref(c) for c in order if first(c)['lemma']=='c/6258'],lem('6258')),(L("1:5 2:4 2:15"),{'1:5':1,'2:3':1,'2:4':1,'2:15':1}))
chk("lemma 4639 (work); lemmas 3018 and 3709 of 1:11",(lem('4639'),lem('3018'),lem('3709')),({'2:14':1,'2:17':1},{'1:11':1},{'1:11':1}))
chk("lemma 2931 (unclean, adj.), 2930 (be unclean), 6942, 6944; 2:14 token 15",(lem('2931'),lem('2930'),lem('6942'),lem('6944'),cons(V[(2,14)]['tok'][15])),({'2:13':1,'2:14':1},{'2:13':2},{'2:12':1},{'2:12':1},'טמא'))
chk("lemma 3117 followed by lemma 2088; by lemma 1931",(seq('3117','2088'),seq('3117','1931')),(L("2:15 2:18 2:19"),['2:23']))
chk("2:10-19 the largest unit; halves 2:10-14 and 2:15-19",(words('2:10','2:19')>max(words(f"{a[0]}:{a[1]}",f"{b[0]}:{b[1]}") for a,b in zip(ons,ends) if a!=(2,10)),words('2:10','2:14'),words('2:15','2:19')),(True,125,129))
chk("lemma 3027 followed by the name Haggai; lemma 413 followed by it; WEB 'by Haggai' and 'to Haggai'",(seq('3027','2292'),seq('413','2292'),wv('by Haggai'),wv('to Haggai')),(L("1:1 1:3 2:1"),L("2:10 2:20"),L("1:1 1:3 2:1 2:10"),['2:20']))
XA=load('Amos')
chk("Hag 2:17 tokens 0-3 and Amos 4:9 tokens 0-3 (consonants)",(cons(' '.join(V[(2,17)]['tok'][0:4])),cons(' '.join(XA[(4,9)]['tok'][0:4]))),('הכיתי אתכם בשדפון ובירקון','הכיתי אתכם בשדפון ובירקון'))
chk("2:17 has one verb, its first word; 2:19 last word a 1cs imperfect without suffix",([w['morph'] for w in W[(2,17)] if re.search(r'(^H|/)V',w['morph'])],W[(2,19)][-1]['morph']),(['HVhp1cs'],'HVpi1cs'))
chk("lemma 1964 (temple), lemma 1288 (bless)",(lem('1964'),lem('1288')),({'2:15':1,'2:18':1},{'2:19':1}))
chk("lemma 6030 (answer) with 'the priests' (lemma 3548, plural) in 2:12 and 2:13",[(any(haslem(w,'6030') for w in W[c]),any(haslem(w,'3548') and 'mpa' in w['morph'] for w in W[c])) for c in [(2,12),(2,13)]],[(True,True)]*2)
# ---- row 8 (2:20-23)
chk("lemma 8145 (second); verses with lemmas 6242 and 702 together",(lem('8145'),[r for r in lem('6242') if r in lem('702')]),({'2:20':1},L("1:15 2:10 2:18 2:20")))
chk("lemma 3091 last verse",[r for r in lem('3091')][-1],'2:4')
chk("2:22: 1cs verbs; 2:23: second-person forms all 2ms suffixes; 2:21 its one second-person form an imperative",(sum(1 for w in W[(2,22)] if re.search(r'V[^/]*1cs',w['morph'])),[w['morph'][-5:] for w in W[(2,23)] if re.search(P2,w['morph'])],[w['morph'] for w in W[(2,21)] if re.search(P2,w['morph'])]),(3,['Sp2ms']*3,['HVqv2ms']))
chk("2:23: utterance formula three times; last three words",(sum(1 for w in W[(2,23)] if haslem(w,'5002')),[w['lemma'].split()[0] for w in W[(2,23)][-3:]]),(3,['5002','3068','6635']))
chk("lemmas 2015, 4467, 5650, 2368, 977, 3947",(lem('2015'),lem('4467'),lem('5650'),lem('2368'),lem('977'),lem('3947')),({'2:22':2},{'2:22':2},{'2:23':1},{'2:23':1},{'2:23':1},{'2:23':1}))
chk("particle of entreaty (lemma 4994) by verse; in 2:15 and 2:18 it follows the imperative of lemma 7760 (token 1 of 2:15, token 0 of 2:18); the second call of 2:18 (tokens 12-13) has none",(lem('4994'),cons(V[(2,15)]['tok'][1]),cons(V[(2,18)]['tok'][0]),cons(' '.join(V[(2,18)]['tok'][12:14]))),({'2:2':1,'2:11':1,'2:15':1,'2:18':1},'שימו נא','שימו נא','שימו לבבכם'))
chk("2:9 atnah on token 9, right after the speech formula of tokens 7-9",(atn((2,9)),cons(' '.join(V[(2,9)]['tok'][7:10]))),([9],'אמר יהוה צבאות'))
print(f"{N} claims checked, {len(FAIL)} failed")
for f in FAIL: print('FAILED:',f)
sys.exit(1 if FAIL else 0)
