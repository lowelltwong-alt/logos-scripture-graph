#!/usr/bin/env python3
"""Micah writer (mic_writer_a1, claude-fable-5-2): mechanical check of every census, exclusivity,
count, position, layout and morphology claim made in the rows. Reads Mic_work.txt (src.py), the
pinned OSHB XML (oshbsrc.py) and the raw WEB USFM zip (read-only). Hebrew compared on consonants
(points and accents stripped, maqqef read as a space, paseq dropped). Verse references printed here
are WEB numbering (WEB 5:1 = MT 4:14; WEB 5:2-15 = MT 5:1-14); OSHB words are looked up through
the WEB-to-MT map of the working view. Prints PASS/FAIL per claim; exits 1 on any failure."""
import re,sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from src import V,order,ZONE
from oshbsrc import load, D
M8='/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/'
sys.path.insert(0,M8+'checks')
import lean_quality_check as q
O=load('Mic'); W={c:O[V[c]['mt']]['words'] for c in order}
def cons(s): return ' '.join(''.join(ch if ('א'<=ch<='ת') else (' ' if ch in ' ־' else '') for ch in s).split())
C={c:cons(V[c]['heb']) for c in order}
def ref(c): return f"{c[0]}:{c[1]}"
def hv(p): return [ref(c) for c in order if re.search(p,C[c])]
def hn(p): return {ref(c):len(re.findall(p,C[c])) for c in order if re.search(p,C[c])}
def wv(p,fl=0): return [ref(c) for c in order if re.search(p,V[c]['web'],fl)]
def lem(*ls): return {ref(c):n for c in order if (n:=sum(1 for w in W[c] if w['lemma'] and any(l in re.split(r'[/ ]',w['lemma']) for l in ls)))}
def mor(p): return {ref(c):n for c in order if (n:=sum(1 for w in W[c] if re.search(p,w['morph'])))}
def kk(s): return tuple(int(x) for x in s.split(':'))
def rng(a,b): return [c for c in order if kk(a)<=c<=kk(b)]
def only(d,a,b): return {r:n for r,n in d.items() if kk(a)<=kk(r)<=kk(b)}
FAIL=[]; N=0
def chk(name,got,exp):
    global N; N+=1
    ok=(got==exp); print(('PASS ' if ok else 'FAIL ')+name+' -> '+str(got))
    if not ok: FAIL.append((name,got,exp))
L=lambda s:s.split()
P1='1c[sp]'; P2='2[mfc][sp]'
# ---- sources and layers
chk("verses in book",len(order),105)
chk("working-view MT line equals the line rebuilt from OSHB Mic.xml, all verses",[ref(c) for c in order if O[V[c]['mt']]['line']!=V[c]['heb']],[])
chk("working-view WEB text equals the raw zip text, whitespace apart",[ref(c) for c in order if q.web_verses('MIC')[c].replace(' ','')!=V[c]['web'].replace(' ','')],[])
chk("zone: WEB verses whose MT number differs",[ref(c) for c in order if c in ZONE],[f"5:{i}" for i in range(1,16)])
chk("zone map ends",(V[(5,1)]['mt'],V[(5,2)]['mt'],V[(5,15)]['mt']),((4,14),(5,1),(5,14)))
chk("MT marks (verse followed, kind)",[(ref(c),V[c]['mark']) for c in order if V[c]['mark']],[('1:16','setuma'),('2:2','petuha'),('2:13','petuha'),('3:4','petuha'),('3:8','setuma'),('3:12','petuha'),('4:5','petuha'),('4:7','petuha'),('5:1','setuma'),('5:6','setuma'),('5:9','petuha'),('5:15','setuma'),('6:8','petuha'),('6:16','petuha'),('7:8','setuma'),('7:13','setuma')])
xml=open(D+'Mic.xml',encoding='utf-8').read()
chk("OSHB pe/samekh segment counts",(xml.count('type="x-pe"'),xml.count('type="x-samekh"')),(9,7))
chk("ketiv/qere sites",[ref(c) for c in order if O[V[c]['mt']]['qere']],L("1:3 1:8 1:10 3:2"))
kt=[w for w in W[(1,10)] if w['type']=='x-ketiv'][0]
chk("1:10 ketiv tag 1cs, qere tag imperative 2fs; ketiv is token 8 of 8",(kt['morph'],O[(1,10)]['qere'][0]['morph'],cons(V[(1,10)]['tok'][7])==cons(kt['t']),len(V[(1,10)]['tok'])),('HVtp1cs','HVtv2fs',True,8))
chk("WEB stanza breaks (\\b) before",[ref(c) for c in order if '¶b' in V[c]['layout']],L("1:5 1:8 2:1 4:1 4:9 4:11 5:1 6:6 6:9 7:1"))
chk("WEB prose paragraph openings (\\p) before",[ref(c) for c in order if '¶p' in V[c]['layout']],L("1:1 3:1 3:5 6:1"))
chk("verses with no layout mark before them",[ref(c) for c in order if not V[c]['layout']],['4:5'])
chk("first poetry line of the book at 1:2",('q1' in V[(1,1)]['layout'],'q1' in V[(1,2)]['layout']),(False,True))
chk("WEB footnote at 1:10 has 'House of Dust'",'House of Dust' in V[(1,10)]['webraw'],True)
d=0; openend=[]
for c in order:
    d+=V[c]['web'].count('“')-V[c]['web'].count('”')
    if d>0: openend.append(ref(c))
chk("WEB quotation open at verse end",openend,L("1:5 1:6 2:3 3:1 3:2 3:3 3:6 4:6 5:10 5:11 5:12 5:13 5:14 6:1 6:2 6:3 6:4 6:9 6:10 6:11 6:12 6:13 6:14 6:15"))
chk("WEB verses with an opening double quotation mark",wv('“'),L("1:5 2:3 2:6 2:7 2:11 3:1 3:5 3:6 3:11 4:2 4:6 4:11 5:10 6:1 6:9 7:10 7:15"))
chk("WEB verses with a closing double quotation mark",wv('”'),L("1:7 2:4 2:6 2:7 2:11 3:4 3:5 3:7 3:11 4:2 4:6 4:7 4:11 5:10 5:15 6:5 6:16 7:10 7:15"))
chk("WEB verse-final punctuation of interior verse ends cited",{r:V[kk(r)]['web'][-1] for r in L("3:2 3:5 3:9 4:2 4:6")},{'3:2':';','3:5':':','3:9':',','4:2':';','4:6':';'})
# ---- the draft's seams against the layers (rows.jsonl if present)
rp=M8+'sp_durable/Mic/rows.jsonl'
if os.path.exists(rp):
    rows=[json.loads(l) for l in open(rp,encoding='utf-8')]
    ends=[tuple(int(x) for x in r['span'].split('-')[1].split('.')[1:]) for r in rows]
    ons=[tuple(int(x) for x in r['span'].split('-')[0].split('.')[1:]) for r in rows]
    chk("rows: count",len(rows),23)
    chk("rows: unit ends that are not WEB sentence ends",[ref(c) for c in ends if V[c]['web'].rstrip(' ”’')[-1] not in '.?!'],[])
    chk("rows: seams on a mark",[ref(c) for c in ends[:-1] if V[c]['mark']],L("1:16 2:13 3:4 3:8 3:12 4:5 5:6 5:9 5:15 6:8 6:16 7:13"))
    chk("rows: seams without a mark",[ref(c) for c in ends[:-1] if not V[c]['mark']],L("1:1 1:7 2:5 2:11 4:8 4:10 4:13 7:7 7:10 7:17"))
    chk("rows: marks inside a unit",[ref(c) for c in order if V[c]['mark'] and c not in ends],L("2:2 4:7 5:1 7:8"))
    chk("rows: stanza breaks inside a unit",[ref(c) for c in order if '¶b' in V[c]['layout'] and c not in ons],L("1:5 6:6"))
    chk("rows: chapter openings after 1:1 not at an onset",[ref(c) for c in order[1:] if '[chapter' in V[c]['layout'] and c not in ons],[])
    chk("rows: seams inside 7:8-20 and their marks",[(ref(c),V[c]['mark']) for c in ends[:-1] if c>=(7,8)],[('7:10',None),('7:13','setuma'),('7:17',None)])
# ---- row 1
chk("relative particle (lemma 834) in 1:1",lem('834').get('1:1'),2)
chk("no first- or second-person form in 1:1",[w['morph'] for w in W[(1,1)] if re.search(P1+'|'+P2,w['morph'])],[])
chk("1:2 first word imperative mp",W[(1,2)][0]['morph'],'HVqv2mp')
chk("name Micah (lemma 4318)",lem('4318'),{'1:1':1})
chk("WEB Jotham/Ahaz/Hezekiah",(wv('Jotham'),wv(r'Ahaz\b'),wv('Hezekiah')),(['1:1'],['1:1'],['1:1']))
chk("Samaria and Jerusalem in one verse",[r for r in hv('שמרון') if r in hv('ירושלם')],L("1:1 1:5"))
chk("lemma 2372 (see, of the title)",lem('2372'),{'1:1':1,'4:11':1})
# ---- row 2
chk("'therefore' particle (laken) verses",hv('(^| )לכן( |$)'),L("1:14 2:3 2:5 3:6 3:12 5:3"))
chk("WEB 'Therefore' verses",wv('Therefore'),L("1:6 1:14 2:3 2:5 3:6 3:12 5:3 6:13"))
chk("lemma 5064 (pour down)",lem('5064'),{'1:4':1,'1:6':1})
chk("Samaria (Hebrew and WEB)",(hv('שמרון'),wv('Samaria')),(L("1:1 1:5 1:6"),L("1:1 1:5 1:6")))
chk("1cs forms 1:6, 1:7, 1:8",[mor('1cs').get(r) for r in L("1:6 1:7 1:8")],[3,1,4])
chk("3fs suffixes 1:6, 1:7, 1:9 (and none in 1:8)",[mor('Sp3fs').get(r) for r in L("1:6 1:7 1:8 1:9")],[2,3,None,1])
chk("lemma 5594 (mourn)",lem('5594'),{'1:8':1,'1:11':1})
chk("WEB 'naked'",wv('naked'),L("1:8 1:11"))
chk("'gate' (Hebrew)",hv('שער'),L("1:9 1:12 2:13"))
chk("'high places' (Hebrew bamot)",hv('במות'),L("1:3 1:5 3:12"))
chk("imperative plural of lemma 8085",[ref(c) for c in order if any('8085' in re.split(r'[/ ]',w['lemma'] or '') and re.search('V.v2mp',w['morph']) for w in W[c])],L("1:2 3:1 3:9 6:1 6:2 6:9"))
# ---- row 3
places=["Gath","Beth Ophrah","Shaphir","Zaanan","Beth Ezel","Maroth","Lachish","Moresheth Gath","Achzib","Mareshah","Adullam"]
blob=' '.join(V[c]['web'] for c in rng('1:10','1:15'))
chk("eleven place names in WEB 1:10-15",(len(places),all(p in blob for p in places)),(11,True))
chk("capitalised names in WEB 1:10-15 beyond the eleven",sorted(set(re.findall(r'(?<![.!?] )(?<!^)\b[A-Z][a-z]+',blob))-set(' '.join(places).split())-{'I','Don','The','For','She','Therefore','At','Pass','Harness'}),['Israel','Jerusalem','Yahweh','Zion'])
chk("participle 'inhabitant' (yoshevet)",hn('יושבת'),{'1:11':2,'1:12':1,'1:13':1,'1:15':1})
chk("feminine singular imperatives in 1:16",len([w for w in W[(1,16)] if re.search('V.v2fs',w['morph'])]),3)
chk("woe interjection (lemma 1945) and Hebrew",(lem('1945'),hv('(^| )הוי( |$)')),({'2:1':1},['2:1']))
chk("the other woe interjection (lemma 480) stands at 7:1 only, first word, tagged interjection",(lem('480'),W[(7,1)][0]['lemma'],W[(7,1)][0]['morph']),({'7:1':1},'480','HTj'))
chk("WEB 3:1 ends with a question mark, 3:2 with a semicolon, 3:3 with a full stop",(V[(3,1)]['web'][-1],V[(3,2)]['web'][-1],V[(3,3)]['web'][-1]),('?',';','.'))
chk("2:6 OSHB words 4-6 are the negation, the verb of preaching and 'these'",([w['lemma'] for w in W[(2,6)]][3:6]),['3808','5197','l/428'])
chk("no second-person form in 1:8-9; second-person forms in 1:10-16",([ref(c) for c in rng('1:8','1:9') if any(re.search(P2,w['morph']) for w in W[c])],[ref(c) for c in rng('1:10','1:16') if any(re.search(P2,w['morph']) for w in W[c])]),([],L("1:10 1:11 1:13 1:14 1:15 1:16")))
S=load('2Sam')[(1,20)]
chk("2Sam 1:20 first two words vs Mic 1:10 first two words (consonants)",(cons(' '.join(S['tok'][0:2])),cons(' '.join(V[(1,10)]['tok'][0:2]))),('אל תגידו בגת','בגת אל תגידו'))
# ---- row 4
chk("lemma 2803 (plan)",lem('2803'),{'2:1':1,'2:3':1})
chk("lemma 7451 (evil) in 2:1 and 2:3",[lem('7451').get(r) for r in L("2:1 2:3")],[1,2])
chk("messenger formula",hv('כה אמר יהוה'),L("2:3 3:5"))
chk("'in that day' with preposition; bare 'day' forms",(hv('ביום ההוא'),hn('(^| )יום( |$)')),(L("2:4 4:6 5:10"),{'7:4':1,'7:11':2,'7:12':1}))
chk("2mp forms 2:3, 2:4; 2:5 suffix",([mor('2mp').get(r) for r in L("2:3 2:4")],[w['morph'] for w in W[(2,5)] if re.search(P2,w['morph'])]),([3,1],['HR/Sp2ms']))
chk("fields (lemma 7704) in 2:2 and 2:4",[lem('7704').get(r) for r in L("2:2 2:4")],[1,1])
# ---- row 5
chk("lemma 5197 (preach)",lem('5197'),{'2:6':3,'2:11':2})
chk("'my people' in 2:6-11",[r for r in hv('(^| )עמי( |$)') if kk('2:6')<=kk(r)<=kk('2:11')],L("2:8 2:9"))
chk("WEB quotation marks in 2:6-13",[r for r in wv('“') if kk('2:6')<=kk(r)<=kk('2:13')],L("2:6 2:7 2:11"))
chk("2mp forms in 2:6-11",[r for r in mor('2mp') if kk('2:6')<=kk(r)<=kk('2:11')],L("2:6 2:8 2:9 2:10"))
chk("2:11 verb of lying before the quoted words (lemma 3576 at token 5)",[i+1 for i,w in enumerate(W[(2,11)]) if w['lemma']=='3576'],[6])
# ---- row 6
chk("1cs forms 2:12, 2:13",[mor('1cs').get(r) for r in L("2:12 2:13")],[3,None])
chk("'remnant' verses",hv('שארית'),L("2:12 4:7 5:7 5:8 7:18"))
chk("lemmas 622 and 6908 in one verse",[r for r in lem('622') if r in lem('6908')],L("2:12 4:6"))
chk("'I said' form",hv('(^| )ואמר( |$)'),['3:1'])
# ---- row 7
chk("lemma 227 (then)",lem('227'),{'3:4':1})
chk("lemma 7101 (rulers)",lem('7101'),{'3:1':1,'3:9':1})
chk("'justice' (lemma 4941) in chapter 3",[r for r in lem('4941') if r.startswith('3:')],L("3:1 3:8 3:9"))
chk("WEB 'answer' in 3:4 and 3:7",('answer' in V[(3,4)]['web'],'answer' in V[(3,7)]['web']),(True,True))
# ---- row 8
chk("'prophets' (lemma 5030)",lem('5030'),{'3:5':1,'3:6':1,'3:11':1})
chk("lemma 595 (emphatic I)",lem('595'),{'3:8':1})
chk("transgression + sin + Jacob in one verse",[r for r in hv('פשע') if r in hv('חטא') and r in hv('יעקב')],L("1:5 3:8"))
chk("'spirit' (Hebrew ruach)",hv('רוח'),L("2:7 2:11 3:8"))
chk("2mp forms in 3:6",mor('2mp').get('3:6'),2)
# ---- row 9
chk("Zion and Jerusalem in one verse",[r for r in hv('ציון') if r in hv('ירושלם')],L("3:10 3:12 4:2 4:8"))
J=load('Jer')[(26,18)]
a=cons(' '.join(J['tok'][15:25])).split(); b=cons(' '.join(V[(3,12)]['tok'][2:12])).split()
chk("Jer 26:18 tokens 16-25 vs Mic 3:12 tokens 3-12: lengths, differing words, Mic 3:12 token count",(len(a),len(b),[(x,y) for x,y in zip(a,b) if x!=y],len(V[(3,12)]['tok'])),(10,10,[('וירושלים','וירושלם'),('עיים','עיין')],12))
chk("heads (lemma 7218) in chapter 3",[r for r in lem('7218') if r.startswith('3:')],L("3:1 3:9 3:11"))
chk("3:12 second word tagged 2mp",W[(3,12)][1]['morph'],'HR/Ncmsc/Sp2mp')
chk("WEB Isa 1:31 and 2:1 (before the parallel) have no 'plowed' and no 'Zion'",[v for v in ((1,31),(2,1)) if re.search('plowed|Zion',q.web_verses('ISA')[v])],[])
# ---- row 10
I=load('Isa')
chk("Mic 4:2 tokens 16-21 identical to Isa 2:3 tokens 16-21 (pointed)",(' '.join(V[(4,2)]['tok'][15:21])==' '.join(I[(2,3)]['tok'][15:21]),len(V[(4,2)]['tok'][15:21]),len(V[(4,2)]['tok'])),(True,6,21))
chk("lemma 6635 (Armies)",lem('6635'),{'4:4':1})
IW=q.web_verses('ISA')
chk("vine / fig in WEB Isa 2:2-5",[v for v in range(2,6) if re.search('vine|fig',IW[(2,v)])],[])
chk("'walk' lemmas 1980+3212 in 4:2 and 4:5",[lem('1980','3212').get(r) for r in L("4:2 4:5")],[3,2])
chk("1cp forms in 4:2 and 4:5",[mor('1cp').get(r) for r in L("4:2 4:5")],[3,3])
chk("Isa 2:5 tokens 3-4 are 'come, let us walk' (lemma 1980/3212, second one 1cp)",[w['morph'] for w in I[(2,5)]['words'][2:4]],['HVqv2mp','HC/Vqh1cp'])
chk("'many nations' / 'many peoples'",(hv('גוים רבים'),hv('עמים רבים')),(L("4:2 4:11"),L("4:3 4:13 5:7 5:8")))
# ---- row 11
chk("utterance formula",hv('נאם יהוה'),L("4:6 5:10"))
chk("'flock' (eder)",hv('עדר'),L("2:12 4:8 5:8"))
chk("lemmas 4427, 4475, 4467",(lem('4427'),lem('4475'),lem('4467')),({'4:7':1},{'4:8':1},{'4:8':1}))
chk("Zion in 4:7 and 4:8",('ציון' in C[(4,7)],'ציון' in C[(4,8)]),(True,True))
chk("2ms forms in 4:8",mor('2ms').get('4:8'),2)
chk("verse-initial 'and you'",hv('^ואתה'),L("4:8 5:2"))
chk("'daughter of Zion'",hv('בת ציון'),L("1:13 4:8 4:10 4:13"))
# ---- 'now' policy and rows 12-14
chk("'now' verses (any position)",hv('(^| )(ו|מ|כי )?עתה( |$)'),L("4:7 4:9 4:10 4:11 5:1 5:4 7:4 7:10"))
chk("'now' (lemma 6258) verses",sorted(lem('6258'),key=kk),L("4:7 4:9 4:10 4:11 5:1 5:4 7:4 7:10"))
chk("verse-initial 'now'",hv('^ו?עתה( |$)'),L("4:9 4:11 5:1"))
chk("2fs forms 4:9, 4:10, 4:11, 4:13, 5:1",[mor('2fs').get(r) for r in L("4:9 4:10 4:11 4:13 5:1")],[4,8,1,5,1])
chk("'woman in labour' (yoledah)",hv('יולדה'),L("4:9 4:10 5:3"))
chk("Babylon (Hebrew and WEB)",(hv('בבל'),wv('Babylon')),(['4:10'],['4:10']))
chk("4:10 and 4:13: two fs imperatives, 'daughter of Zion', then ki",([w['morph'] for w in W[(4,10)][:2]],[w['morph'] for w in W[(4,13)][:2]],cons(V[(4,10)]['tok'][2]),cons(V[(4,13)]['tok'][2]),cons(V[(4,10)]['tok'][4])[:2],cons(V[(4,13)]['tok'][3])[:2]),(['HVqv2fs','HC/Vqv2fs'],['HVqv2fs','HC/Vqv2fs'],'בת ציון','בת ציון','כי','כי'))
chk("lemma 622 at 4:11, lemma 6908 at 4:12",(lem('622').get('4:11'),lem('6908').get('4:12')),(1,1))
chk("1cs forms in 4:13",mor('1cs').get('4:13'),3)
chk("Israel verses",hv('ישראל'),L("1:5 1:13 1:14 1:15 2:12 3:1 3:8 3:9 5:1 5:2 5:3 6:2"))
chk("1cp forms in chapters 4-5",{r:n for r,n in mor('1cp').items() if r[0] in '45'},{'4:2':3,'4:5':3,'4:11':1,'5:1':1,'5:5':3,'5:6':2})
chk("invasion clause 5:5 tokens 6-9 = 5:6 tokens 10-13 (consonants)",(cons(' '.join(V[(5,5)]['tok'][5:9])),cons(' '.join(V[(5,6)]['tok'][9:13]))),('כי יבוא בארצנו וכי ידרך','כי יבוא בארצנו וכי ידרך'))
chk("lemma 7462 (shepherd)",lem('7462'),{'5:4':1,'5:5':1,'5:6':1,'7:14':2})
chk("lemma 4910 (ruler)",lem('4910'),{'5:2':1})
chk("lemma 7626 (rod/staff)",lem('7626'),{'5:1':1,'7:14':1})
chk("Assyria",hn('אשור'),{'5:5':1,'5:6':2,'7:12':1})
chk("5:1 has a 2fs verb; 5:2 has 2ms forms",([w['morph'] for w in W[(5,1)] if re.search(P2,w['morph'])],[w['morph'] for w in W[(5,2)] if re.search(P2,w['morph'])]),(['HVri2fs'],['HC/Pp2ms','HR/Sp2ms']))
chk("WEB 5:2 begins 'But you'; WEB 5:5 first sentence joins peace and invasion",(V[(5,2)]['web'].startswith('But you, Bethlehem'),V[(5,5)]['web'].startswith('He will be our peace when Assyria invades our land')),(True,True))
# ---- row 15
chk("'the remnant of Jacob' (Hebrew, WEB)",(hv('שארית יעקב'),wv('remnant of Jacob')),(L("5:7 5:8"),L("5:7 5:8")))
chk("verse-initial wehayah",hv('^והיה( |$)'),L("4:1 5:5 5:7 5:8 5:10"))
chk("2ms forms in 5:9",mor('2ms').get('5:9'),3)
chk("lemma 3772 (cut off)",lem('3772'),{'5:9':1,'5:10':1,'5:11':1,'5:12':1,'5:13':1})
chk("5:9 last word is the verb 'cut off'",W[(5,9)][-1]['lemma'],'3772')
# ---- row 16
chk("'and I will cut off' form and its position (1-based space-separated token of the MT line)",{ref(c):[i+1 for i,t in enumerate(V[c]['tok']) if cons(t)=='והכרתי'] for c in order if 'והכרתי' in C[c]},{'5:10':[4],'5:11':[1],'5:12':[1],'5:13':[1]})
chk("5:10 tokens 1-3 are the formula",cons(' '.join(V[(5,10)]['tok'][0:3])),'והיה ביום ההוא נאם יהוה')
chk("'from among you'",hv('מקרבך'),L("5:10 5:13 5:14"))
chk("1cs verbs per verse 5:10-15",[len([w for w in W[c] if re.search(r'V[a-zA-Z][a-z]1cs',w['morph'])]) for c in rng('5:10','5:15')],[2,2,1,1,2,1])
chk("1cs forms that are not verbs in 5:10-15",[w['morph'] for c in rng('5:10','5:15') for w in W[c] if '1cs' in w['morph'] and not re.search(r'V[a-zA-Z][a-z]1cs',w['morph'])],[])
chk("second-person forms 5:10-15",{ref(c):[w['morph'].split('/')[-1] for w in W[c] if re.search(P2,w['morph'])] for c in rng('5:10','5:15')},{'5:10':['Sp2ms']*3,'5:11':['Sp2ms']*2,'5:12':['Sp2ms','Sp2fs'],'5:13':['Sp2ms','Sp2ms','Sp2ms','HVvi2ms','Sp2ms'],'5:14':['Sp2ms']*3,'5:15':[]})
chk("5:12 the 2fs form is the last word",re.search('2fs',W[(5,12)][-1]['morph']) is not None,True)
chk("lemma 8085 in 5:15 and 6:1",(lem('8085').get('5:15'),lem('8085').get('6:1')),(1,2))
# ---- row 17
chk("lawsuit lemmas 7378+7379",lem('7378','7379'),{'6:1':1,'6:2':2,'7:9':2})
chk("'my people' first word",[ref(c) for c in order if C[c].split()[0]=='עמי'],L("6:3 6:5"))
chk("1cs forms 6:3-6:7",[mor('1cs').get(r) for r in L("6:3 6:4 6:5 6:6 6:7")],[4,3,1,3,5])
chk("lemma 4100 (what)",lem('4100'),{'4:9':1,'6:3':2,'6:5':2,'6:6':1,'6:8':2})
chk("'good' (lemma 2896) at 3:2 and 6:8",('3:2' in lem('2896'),'6:8' in lem('2896')),(True,True))
# ---- row 18
chk("lemma 859 (you, independent pronoun)",lem('859'),{'4:8':1,'5:2':1,'6:14':1,'6:15':2})
chk("3fs suffixes in 6:9-16",only(mor('Sp3fs'),'6:9','6:16'),{'6:9':1,'6:12':2,'6:16':1})
chk("WEB Omri / Ahab",(wv('Omri'),wv('Ahab')),(['6:16'],['6:16']))
chk("2mp forms in 6:16; 2ms forms 6:13-15",(mor('2mp').get('6:16'),[r for r in mor('2ms') if kk('6:13')<=kk(r)<=kk('6:15')]),(2,L("6:13 6:14 6:15")))
chk("6:13 first word (connective) is not laken",C[(6,13)].split()[0:2],['וגם','אני'])
chk("'my people' verses",hv('(^| )עמי( |$)'),L("1:9 2:4 2:8 2:9 3:3 3:5 6:3 6:5 6:16"))
# ---- row 19
chk("cry of woe at 7:1",hv('אללי'),['7:1'])
chk("1cs forms 7:1-7:10",only(mor('1cs'),'7:1','7:10'),{'7:1':3,'7:7':6,'7:8':6,'7:9':6,'7:10':3})
chk("lemma 6822 (watch)",lem('6822'),{'7:4':1,'7:7':1})
chk("7:8 first verb 2fs; 7:10 'your God' suffix 2fs",(W[(7,8)][1]['morph'],W[(7,10)][8]['morph']),('HVqj2fs','HNcmpc/Sp2fs'))
chk("7:5 second-person forms",(mor('2mp').get('7:5'),mor('2ms').get('7:5')),(2,3))
chk("no second-person form in 7:7; no first/second-person form marks Yahweh addressed",[w['morph'] for w in W[(7,7)] if re.search(P2,w['morph'])],[])
# ---- row 20
chk("'my enemy' feminine form: verses and 1-based space-separated token position (token 1 is the opening verb)",({ref(c):[i+1 for i,t in enumerate(V[c]['tok']) if cons(t)=='איבתי'] for c in order if 'איבתי' in C[c]},W[(7,8)][1]['morph'][:3],W[(7,10)][0]['morph']),({'7:8':[2],'7:10':[2]},'HVq','HC/Vqi3fs'))
chk("'my enemy' tags",[W[(7,8)][2]['morph'],W[(7,10)][1]['morph']],['HVqrfsc/Sp1cs','HVqrfsc/Sp1cs'])
chk("first-person forms in 7:11-13",[ref(c) for c in rng('7:11','7:13') if any(re.search(P1,w['morph']) for w in W[c])],[])
chk("lemma 7200 (see)",lem('7200'),{'7:9':1,'7:10':2,'7:15':1,'7:16':1})
chk("'enemy' (lemma 341) verses in chapter 7",[r for r in lem('341') if r.startswith('7:')],L("7:6 7:8 7:10"))
# ---- row 21
chk("second-person forms 7:11, 7:12, 7:13",[[w['morph'].split('/')[-1] for w in W[c] if re.search(P2,w['morph'])] for c in rng('7:11','7:13')],[['Sp2fs'],['Sp2ms'],[]])
chk("7:11-12 bare 'day' positions (1-based)",{ref(c):[i+1 for i,t in enumerate(C[c].split()) if t=='יום'] for c in rng('7:11','7:12')},{'7:11':[1,4],'7:12':[1]})
chk("7:13 begins with conjunction + verb",W[(7,13)][0]['morph'],'HC/Vqq3fs')
# ---- row 22
chk("7:14 first word imperative ms; 2ms forms in 7:14",(W[(7,14)][0]['morph'],mor('2ms').get('7:14')),('HVqv2ms',4))
chk("7:14 token 14 = 7:15 token 1 (pointed)",(V[(7,14)]['tok'][13]==V[(7,15)]['tok'][0],len(V[(7,14)]['tok'])),(True,15))
chk("first-person singular forms in 7:14-17",only(mor('1cs'),'7:14','7:17'),{'7:15':1})
chk("WEB 7:15 wholly inside quotation marks",(V[(7,15)]['web'][0],V[(7,15)]['web'][-1]),('“','”'))
chk("second-person forms 7:14-7:20",{ref(c):[i+1 for i,w in enumerate(W[c]) if re.search(P2,w['morph'])] for c in rng('7:14','7:20')},{'7:14':[1,2,3,5],'7:15':[2],'7:16':[],'7:17':[13],'7:18':[3],'7:19':[5],'7:20':[1,7]})
chk("7:17 the 2ms form is the last word; 7:19 has 9 OSHB words",(len(W[(7,17)]),len(W[(7,19)])),(13,9))
chk("lemma 5159 (heritage)",lem('5159'),{'2:2':1,'7:14':1,'7:18':1})
chk("'days of old' phrases differ: 7:14 and 7:20 (consonants)",(cons(' '.join(V[(7,14)]['tok'][13:15])),cons(' '.join(V[(7,20)]['tok'][7:9]))),('כימי עולם','מימי קדם'))
chk("1cp forms 7:17-7:20",only(mor('1cp'),'7:14','7:20'),{'7:17':1,'7:19':2,'7:20':1})
# ---- row 23
chk("lemma 5771 (iniquity)",lem('5771'),{'7:18':1,'7:19':1})
chk("WEB wrongdoing words in 7:18, 7:19",([x for x in ('iniquity','disobedience') if x in V[(7,18)]['web']],[x for x in ('iniquities','sins') if x in V[(7,19)]['web']]),(['iniquity','disobedience'],['iniquities','sins']))
chk("WEB 'nation' in 7:16-17 and in 7:18-20",([ref(c) for c in rng('7:16','7:20') if 'nation' in V[c]['web']],[ref(c) for c in rng('7:18','7:20') if re.search('גוי|עמים',C[c])]),(['7:16'],[]))
chk("lemma 2617 (loving kindness)",lem('2617'),{'6:8':1,'7:18':1,'7:20':1})
chk("the nouns of 1:5 in 7:18 and 7:19 (lemmas 6588, 2403)",(lem('6588'),lem('2403')),({'1:5':2,'1:13':1,'3:8':1,'6:7':1,'7:18':1},{'1:5':1,'1:13':1,'3:8':1,'6:7':1,'6:13':1,'7:19':1}))
chk("lemma 4310 (who)",lem('4310'),{'1:5':2,'6:9':1,'7:18':1})
chk("Abraham",(hv('אברהם'),wv('Abraham')),(['7:20'],['7:20']))
print(f"{N} claims checked, {len(FAIL)} failed")
sys.exit(1 if FAIL else 0)
