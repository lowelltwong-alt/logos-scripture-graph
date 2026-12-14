#!/usr/bin/env python3
"""Malachi writer (mal_writer_a1, claude-opus-5-5): mechanical check of every census, exclusivity,
count, position, layout and morphology claim made in the rows. Adapted from sp_durable/Zech/writer_tools/check_claims.py.
Reads Mal_work.txt (src.py), the pinned OSHB XML (oshbsrc.py) and the raw WEB USFM zip (read-only).
Verse keys are WEB numbering; the OSHB words of a WEB verse are taken from its MT verse (WEB 4:1-6 = MT 3:19-24).
Hebrew compared on consonants where stated (points and accents stripped, maqqef read as a space,
paseq dropped). Lemma censuses run over all 55 verses. Token indices in comments are 0-based; the
rows count tokens from 1 where they give a token number. Prints PASS/FAIL per claim; exits 1 on any failure."""
import re,sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from src import V,order
from oshbsrc import load, D
from quotes import track
M8='/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/'
sys.path.insert(0,M8+'checks')
import lean_quality_check as q
O=load('Mal'); W={c:O[V[c]['mt']]['words'] for c in order}
def cons(s): return ' '.join(''.join(ch if ('א'<=ch<='ת') else (' ' if ch in ' ־' else '') for ch in s).split())
def noacc(s): return ''.join(ch for ch in s if not ('֑'<=ch<='֯' or ch in 'ֽ׀׃'))
def ref(c): return f"{c[0]}:{c[1]}"
def kk(s): return tuple(int(x) for x in s.split(':'))
def L(s): return s.split()
def haslem(w,*ls): return bool(w['lemma']) and any(l in re.split(r'[/ ]',w['lemma']) for l in ls)
def lem(*ls): return {ref(c):n for c in order if (n:=sum(1 for w in W[c] if haslem(w,*ls)))}
def mor(p,cs=None): return {ref(c):n for c in (cs or order) if (n:=sum(1 for w in W[c] if re.search(p,w['morph'])))}
def seq(a,b): return [ref(c) for c in order if any(haslem(W[c][i],a) and haslem(W[c][i+1],b) for i in range(len(W[c])-1))]
def rng(a,b): return [c for c in order if kk(a)<=c<=kk(b)]
def words(a,b): return sum(len(V[c]['web'].split()) for c in rng(a,b))
def tail(c): return V[c]['web'].rstrip(' ”’')[-1]
def lay(c): return V[c]['layout']
def has(c,*ls): return any(haslem(w,*ls) for w in W[c])
def inr(d,a,b): return {k:v for k,v in d.items() if kk(a)<=kk(k)<=kk(b)}
P2=r'2[mfc][sp]'; P2FS=r'2fs'; P1=r'1cs'
FAIL=[]; N=0
def chk(name,got,exp):
    global N; N+=1
    ok=(got==exp); print(('PASS ' if ok else 'FAIL ')+name+' -> '+str(got))
    if not ok: FAIL.append((name,got,exp))
PV=[c for c in order if '¶p' in lay(c)]
SB=[c for c in order if '¶b' in lay(c)]
QO,QE=track(); OPEN=[ref(c) for c in order if QO[c]]
MARKS=[(ref(c),V[c]['mark']) for c in order if V[c]['mark']]
MK=[r for r,_ in MARKS]
def first(c): return W[c][0]
def conj0(c): return W[c][0]['morph'].startswith('HC')
def obj(c):
    # a second-person plural verb of lemma 559 followed within the next two words by a word of lemma 4100 (interrogative)
    ws=W[c]; return any(haslem(ws[i],'559') and re.search(r'V[^/]*2mp',ws[i]['morph']) and any(haslem(x,'4100') for x in ws[i+1:i+3]) for i in range(len(ws)))
OBJ=[ref(c) for c in order if obj(c)]
def fin(s): return s.replace('ך','כ').replace('ם','מ').replace('ן','נ').replace('ף','פ').replace('ץ','צ')
def fv(c): return W[c][0]
# ---------------------------------------------------------------- sources and layers
chk("verses in book",len(order),55)
chk("versification zone: WEB verses whose MT number differs, and their MT numbers",[(ref(c),ref(V[c]['mt'])) for c in order if V[c]['mt']!=c],[(f"4:{v}",f"3:{v+18}") for v in range(1,7)])
chk("last OSHB verse of Malachi is MT 3:24 (WEB 4:6)",max(O),(3,24))
chk("working-view MT line equals the line rebuilt from OSHB Mal.xml, all verses",[ref(c) for c in order if O[V[c]['mt']]['line']!=V[c]['heb']],[])
RAW=q.web_verses('MAL')
chk("working-view WEB text equals the raw zip text (whitespace apart)",[ref(c) for c in order if RAW[c].replace(' ','')!=V[c]['web'].replace(' ','')],[])
chk("MT marks (verse followed, WEB numbering, kind)",MARKS,[('1:13','setuma'),('2:9','petuha'),('2:12','petuha'),('2:16','setuma'),('3:12','setuma'),('3:18','setuma'),('4:3','petuha')])
xml=open(D+'Mal.xml',encoding='utf-8').read()
chk("OSHB pe/samekh segment counts",(xml.count('type="x-pe"'),xml.count('type="x-samekh"')),(3,4))
chk("no ketiv/qere note in Malachi",[ref(c) for c in order if O[V[c]['mt']]['qere']],[])
chk("WEB paragraph openings at a verse onset",[ref(c) for c in PV],L("1:1 1:2 1:5 1:6 1:9 1:10 1:14 2:1 2:13 2:17 3:1 3:5 3:6 3:8 3:13 3:16 4:1 4:4 4:5"))
chk("WEB paragraph openings inside a verse: two, both in 1:2",[(ref(c),V[c]['webraw'].count('/p/')) for c in order if '/p/' in V[c]['webraw']],[('1:2',2)])
chk("no WEB poetry line mark or stanza break",[ref(c) for c in order if '¶q' in lay(c) or '¶b' in lay(c) or re.search(r'/(q\d|b)/',V[c]['webraw'])],[])
chk("WEB chapter openings after 1:1",[ref(c) for c in order[1:] if '[chapter' in lay(c)],L("2:1 3:1 4:1"))
chk("WEB verses that do not end a sentence (final character, closing marks apart)",{ref(c):tail(c) for c in order if tail(c) not in '.?!'},{'1:2':';','3:2':';'})
chk("verses at whose end a WEB double quotation is open",OPEN,L("1:2 1:6 1:7 1:10 1:12 2:1 2:2 2:3 2:5 2:6 2:7 2:9 2:10 2:11 2:12 2:13 2:14 2:15 2:16 2:17 3:2 3:3 3:4 3:6 3:7 3:8 3:9 3:10 3:13 3:14 3:15 3:16 3:17 3:18 4:1 4:2 4:4 4:5"))
chk("fresh opening marks at a paragraph onset that continue an open quotation",[ref(c) for c,_ in QE],L("2:13 3:1 4:1"))
chk("WEB 2:9 opens a quotation (verse begins with an opening mark; none open at the end of 2:8) and holds no closing double mark",(V[(2,9)]['web'][0],'2:8' in OPEN,'”' in V[(2,9)]['web']),('“',False,False))
chk("no double quotation mark in WEB 2:10-2:12",[ref(c) for c in rng('2:10','2:12') if re.search('[“”]',V[c]['web'])],[])
chk("WEB 2:16 opens a double quotation before 'Therefore pay attention' and ends open; WEB 2:17 has no opening mark",('“Therefore pay attention' in V[(2,16)]['web'],'2:16' in OPEN,V[(2,17)]['web'][0]),(True,True,'Y'))
chk("WEB 2:17 ends with a question closed by a single mark",V[(2,17)]['web'][-2:],'?’')
chk("WEB 4:4 begins with an opening mark; 4:5 does not; the quotation is closed at the end of 4:6 and open at the end of 4:4 and 4:5",(V[(4,4)]['web'][0],V[(4,5)]['web'][0],'4:6' in OPEN,'4:4' in OPEN,'4:5' in OPEN),('“','B',False,True,True))
chk("WEB 1:14 opens a fresh quotation after 1:13 closes one ending with the formula 'says Yahweh'",(V[(1,14)]['web'][0],'1:13' in OPEN,V[(1,13)]['web'].endswith('says Yahweh.'),[w['lemma'] for w in W[(1,13)][-2:]]),('“',False,True,['559','3068']))
chk("WEB quotation closed at the end of 1:9, 2:4, 3:5, 3:12 and opened afresh at the head of 1:10, 2:5, 3:6, 3:13",([r for r in L("1:9 2:4 3:5 3:12") if r in OPEN],[V[kk(r)]['web'][0] for r in L("1:10 2:5 3:6 3:13")]),([],['“']*4))
chk("WEB 3:1: no quotation open at its end (the quotation open since 2:16 is closed in 3:1)",'3:1' in OPEN,False)
# ---------------------------------------------------------------- rows
rows=[json.loads(l) for l in open(M8+'sp_durable/Mal/rows.jsonl',encoding='utf-8')]
def sp(r): a,b=r['span'].split('-'); return tuple(int(x) for x in a.split('.')[1:]),tuple(int(x) for x in b.split('.')[1:])
ons=[sp(r)[0] for r in rows]; ends=[sp(r)[1] for r in rows]
SPANS="1.1-1.1 1.2-1.5 1.6-1.14 2.1-2.9 2.10-2.16 2.17-3.5 3.6-3.12 3.13-4.3 4.4-4.6"
chk("rows: count",len(rows),9)
chk("rows: spans",[r['span'].replace('Mal.','') for r in rows],L(SPANS))
chk("rows: tiling, every verse once in order",[c for a,b in zip(ons,ends) for c in order[order.index(a):order.index(b)+1]]==order,True)
chk("rows: unit ends that are not WEB sentence ends",[ref(c) for c in ends if tail(c) not in '.?!'],[])
chk("rows: unit ends that are not Hebrew verse ends (sof pasuq)",[ref(c) for c in ends if not V[c]['heb'].endswith('׃')],[])
CONT=L("2:9 2:16")
chk("rows: unit ends at which a WEB double quotation is open",[ref(c) for c in ends if ref(c) in OPEN],CONT)
chk("rows: continuation flag set (a non-empty string) on exactly those units",[ref(sp(r)[1]) for r in rows if isinstance(r['continuation'],str) and r['continuation']],CONT)
chk("rows: every other continuation value is false",[r['span'] for r in rows if not isinstance(r['continuation'],str) and r['continuation'] is not False],[])
chk("rows: seams on a mark / without a mark",([ref(c) for c in ends[:-1] if V[c]['mark']],[ref(c) for c in ends[:-1] if not V[c]['mark']]),(L("2:9 2:16 3:12 4:3"),L("1:1 1:5 1:14 3:5")))
chk("rows: marks inside a unit",[ref(c) for c in order if V[c]['mark'] and c not in ends],L("1:13 2:12 3:18"))
chk("rows: unit onsets without a WEB paragraph opening at the verse onset",[ref(c) for c in ons if c not in PV],['2:10'])
chk("rows: WEB paragraph openings inside a unit",[ref(c) for c in PV[1:] if c not in ons],L("1:5 1:9 1:10 1:14 2:13 3:1 3:5 3:8 3:16 4:1 4:5"))
chk("rows: chapter openings at a unit onset / inside a unit",([ref(c) for c in L2 if c in ons] if (L2:=[c for c in order[1:] if '[chapter' in lay(c)]) else None,[ref(c) for c in L2 if c not in ons]),(['2:1'],['3:1','4:1']))
chk("rows: confidence by row",[r['confidence'] for r in rows],L("high high medium medium medium high medium medium medium_low"))
chk("rows: parents by row",[r['parent_collection'][:2] for r in rows],['PA']+['PB']*7+['PC'])
chk("rows: parent texts end with the range of the rows assigned",[bool(re.search(re.escape(x)+r'\)$',[r for r in rows if r['parent_collection'][:2]==p][0]['parent_collection'])) and len({r['parent_collection'] for r in rows if r['parent_collection'][:2]==p})==1 for p,x in (('PA','1:1'),('PB','1:2-4:3 (MT 1:2-3:21)'),('PC','4:4-6 (MT 3:22-24)'))],[True]*3)
chk("rows: fixed fields",sorted({(r['book'],r['model_id'],r['review_status'],r['writer_attempt_id'],r['writer_model'],r['language']) for r in rows}),[('Mal','M8_fable','lean_v1_candidate (review record: review.json, confirm.json, receipts/Mal_lean_close.json)','mal_writer_a1','claude-opus-5-5','H')])
hag=list(json.loads(open(M8+'sp_durable/Hag/rows.jsonl',encoding='utf-8').readline()))
chk("rows: key order equals that of the Haggai rows",[list(r)==hag for r in rows],[True]*9)
chk("rows: decision ids and indices",[(r['decision_id'],r['chunk_index_in_book']) for r in rows],[(f"M8-Mal-{i:03d}",i) for i in range(1,10)])
chk("rows: WEB words per unit",[words(ref(a),ref(b)) for a,b in zip(ons,ends)],[8,105,337,259,228,217,187,254,68])
chk("rows: first words of each next row: conjunction-prefixed (HC) or verse-initial lemma 3588",[(ref(c),conj0(c),haslem(fv(c),'3588')) for c in ons[1:]],[('1:2',False,False),('1:6',False,False),('2:1',True,False),('2:10',False,False),('2:17',False,False),('3:6',True,True),('3:13',False,False),('4:4',False,False)])
chk("rows: unit onsets beginning with lemma 3588: only 3:6",[ref(c) for c in ons if haslem(fv(c),'3588')],['3:6'])
# ---------------------------------------------------------------- disputation pattern used across rows
chk("objection pattern (2mp verb of lemma 559, lemma 4100 within the next two words)",OBJ,L("1:2 1:6 1:7 2:14 2:17 3:7 3:8 3:13"))
chk("objection pattern at the onsets 1:2, 1:6, 2:17, 3:13; none in 2:1-2:9, 2:10-2:12, 4:4-4:6",([r for r in L("1:2 1:6 2:17 3:13") if r in OBJ],[r for r in OBJ if kk(r) in rng('2:1','2:12')+rng('4:4','4:6')]),(L("1:2 1:6 2:17 3:13"),[]))
ENDF=[c for c in order if [w['lemma'] for w in W[c][-2:]]==['559','3068'] or [w['lemma'] for w in W[c][-3:]]==['559','3068','6635 b']]
chk("verses ending with the formula 'says Yahweh (of Armies)'",[ref(c) for c in ENDF],L("1:8 1:9 1:11 1:13 2:4 2:8 3:1 3:5 3:11 3:12 4:3"))
chk("of those, the verses followed by a verse whose first word carries lemma 3588",[ref(c) for c in ENDF if c!=order[-1] and haslem(fv(order[order.index(c)+1]),'3588')],['3:5'])
chk("verse-initial lemma 3588 (first word)",[ref(c) for c in order if haslem(fv(c),'3588')],L("1:4 1:8 1:11 2:7 2:16 3:6 4:1"))
# ---------------------------------------------------------------- row 1 (1:1)
chk("1:1: no verb and no first- or second-person form",[w['morph'] for w in W[(1,1)] if re.search(r'V|[12][mfc][sp]',w['morph'])],[])
chk("1:1 ends with a full stop",V[(1,1)]['web'][-1],'.')
chk("lemma 4853 (burden)",lem('4853'),{'1:1':1})
chk("Zechariah 9:1 and 12:1: first word lemma 4853",[load('Zech')[c]['words'][0]['lemma'] for c in [(9,1),(12,1)]],['4853 b','4853 b'] if load('Zech')[(9,1)]['words'][0]['lemma']=='4853 b' else ['4853','4853'])
chk("1:2 first two words: a first-person verb and an object with a second-person plural suffix; 1:2 opens a WEB paragraph and a double quotation",(W[(1,2)][0]['morph'],W[(1,2)][1]['morph'],'¶p' in lay((1,2)),V[(1,2)]['web'][0]),('HVqp1cs','HTo/Sp2mp',True,'“'))
LB={}
for b in ('Hos','Joel','Amos','Mic','Nah','Hab','Zeph'):
    LB[b]=json.loads(open(M8+(f'book_chunks/{b}/chunks.jsonl' if b!='Zeph' else 'sp_durable/Zeph/rows.reviewed.jsonl'),encoding='utf-8').readline())['span']
chk("lane B closed books whose first unit is the heading alone (book_chunks)",LB,{b:f"{b}.1.1-{b}.1.1" for b in ('Hos','Joel','Amos','Mic','Nah','Hab','Zeph')})
HG=q.web_verses('HAG'); ZW=q.web_verses('ZEC')
chk("Haggai 1:1 and Zechariah 1:1: WEB ends with a comma; OSHB last word the infinitive of lemma 559",(HG[(1,1)][-1],ZW[(1,1)][-1],load('Hag')[(1,1)]['words'][-1]['lemma'],load('Zech')[(1,1)]['words'][-1]['lemma'],load('Hag')[(1,1)]['words'][-1]['morph'],load('Zech')[(1,1)]['words'][-1]['morph']),(',',',','l/559','l/559','HR/Vqc','HR/Vqc'))
chk("lemma 4397 (messenger); lemma 4401 on the last word of 1:1",(lem('4397'),W[(1,1)][-1]['lemma']),({'2:7':1,'3:1':2},'4401'))
# ---------------------------------------------------------------- row 2 (1:2-5)
chk("lemma 157 (love)",lem('157'),{'1:2':3,'2:11':1})
chk("lemma 123 (Edom); lemma 6215 (Esau); first verse with lemma 3548 (priest)",(lem('123'),lem('6215'),list(lem('3548'))[0]),({'1:4':1},{'1:2':1,'1:3':1},'1:6'))
chk("no quotation open at the end of 1:3, 1:4, 1:5",[r for r in L("1:3 1:4 1:5") if r in OPEN],[])
chk("first Hebrew mark of the book",MK[0],'1:13')
chk("lemma 3541; lemma 1366 (border)",(lem('3541'),lem('1366')),({'1:4':1},{'1:4':1,'1:5':1}))
chk("1:5 first word: conjunction, noun with a second-person plural suffix; 1:5 has a 2mp verb of lemma 559",(W[(1,5)][0]['morph'],any(haslem(w,'559') and '2mp' in w['morph'] for w in W[(1,5)])),('HC/Ncbdc/Sp2mp',True))
chk("'great': lemma 1431 (verb) at 1:5 only; lemma 1419 (adjective) at 1:11",(lem('1431'),has((1,11),'1419')),({'1:5':1},True))
# ---------------------------------------------------------------- row 3 (1:6-14)
chk("lemma 7979 (table); lemma 1351 (pollute); lemma 7521 (accept)",(lem('7979'),lem('1351'),lem('7521')),({'1:7':1,'1:12':1},{'1:7':2,'1:12':1},{'1:8':1,'1:10':1,'1:13':1}))
chk("1:12 token 5 is lemma 136 and WEB 1:12 reads 'Yahweh’s table is polluted'",(W[(1,12)][5]['lemma'],'Yahweh’s table is polluted' in V[(1,12)]['web']),('136',True))
chk("lemma 1471 (nations)",lem('1471'),{'1:11':2,'1:14':1,'3:9':1,'3:12':1})
chk("no quotation open at the end of 1:14",'1:14' in OPEN,False)
chk("lemma 4687 (commandment)",lem('4687'),{'2:1':1,'2:4':1})
chk("lemma 779 (curse, verb)",lem('779'),{'1:14':1,'2:2':2,'3:9':1})
chk("1:14 token index 1 (deceiver): masculine singular participle",W[(1,14)][1]['morph'],'HVqrmsa')
chk("lemma 6258 (now)",lem('6258'),{'1:9':1,'2:1':1,'3:15':1})
chk("lemma 8034 (name)",lem('8034'),{'1:6':2,'1:11':3,'1:14':1,'2:2':1,'2:5':1,'3:16':1,'4:2':1})
# ---------------------------------------------------------------- row 4 (2:1-9)
chk("lemma 3878 (Levi); lemma 959 (despise)",(lem('3878'),lem('959')),({'2:4':1,'2:8':1,'3:3':1},{'1:6':2,'1:7':1,'1:12':1,'2:9':1}))
chk("2:10: words with a first-person plural form; the verb after lemma 410 is 3ms with a 1cp suffix",(sum(1 for w in W[(2,10)] if '1cp' in w['morph']),W[(2,10)][7]['morph'],W[(2,10)][5]['lemma']),(4,'HVqp3ms/Sp1cp','410'))
chk("lemma 1285 (covenant)",lem('1285'),{'2:4':1,'2:5':1,'2:8':1,'2:10':1,'2:14':1,'3:1':1})
chk("lemma 3994 (curse, noun); lemma 8193 (lips); lemma 6310 (mouth)",(lem('3994'),lem('8193'),lem('6310')),({'2:2':1,'3:9':1},{'2:6':1,'2:7':1},{'2:6':1,'2:7':1,'2:9':1}))
chk("2:9: the word of lemma 6310 is prefixed with the preposition k; WEB 2:9 reads 'according to'",([w['morph'] for w in W[(2,9)] if haslem(w,'6310')],'according to the way' in V[(2,9)]['web']),(['HR/Ncmsc'],True))
chk("lemma 5375 with lemma 6440 within the next two words",[ref(c) for c in order if any(haslem(W[c][i],'5375') and any(haslem(x,'6440') for x in W[c][i+1:i+3]) for i in range(len(W[c])))],L("1:8 1:9 2:9"))
# ---------------------------------------------------------------- row 5 (2:10-16)
chk("lemma 898 (deal treacherously)",lem('898'),{'2:10':1,'2:11':1,'2:14':1,'2:15':1,'2:16':1})
chk("lemma 259 (one); lemma 8145 (second)",(lem('259'),lem('8145')),({'2:10':2,'2:15':2},{'2:13':1}))
GS=[ref(c) for c in order if any(haslem(W[c][i],'8104') and '2mp' in W[c][i]['morph'] and haslem(W[c][i+1],'7307') and 'Sp2mp' in W[c][i+1]['morph'] for i in range(len(W[c])-1))]
chk("guard (lemma 8104, 2mp) directly followed by spirit (lemma 7307) with a 2mp suffix",GS,L("2:15 2:16"))
chk("2:17 first word: no conjunction, a 2mp perfect verb; Yahweh the next word",(W[(2,17)][0]['morph'],W[(2,17)][1]['lemma']),('HVhp2mp','3068'))
chk("lemma 3027 with a second-person plural suffix",[ref(c) for c in order if any(haslem(w,'3027') and 'Sp2mp' in w['morph'] for w in W[c])],L("1:9 1:10 1:13 2:13"))
chk("lemma 2490 (profane)",lem('2490'),{'1:12':1,'2:10':1,'2:11':1})
chk("2:16 first two tokens: conjunction, 3ms perfect verb, infinitive",[w['morph'] for w in W[(2,16)][:3]],['HC','HVqp3ms','HVpc'])
chk("2:16 token 0 is one printed word joined by maqqef holding two OSHB words (lemma 3588 + lemma 8130); token 1 lemma 7971",(V[(2,16)]['tok'][0].count('־'),[w['lemma'] for w in W[(2,16)][:3]]),(1,['3588 a','8130','7971']))
chk("WEB 2:16 begins 'One who hates and divorces' with no word before it (the conjunction is not rendered)",V[(2,16)]['web'].startswith('One who hates and divorces'),True)
chk("WEB 2:16: the quotation open at its end was opened before 'Therefore pay attention' (the last opening mark of the verse)",V[(2,16)]['web'].rfind('“')==V[(2,16)]['web'].find('“Therefore pay attention'),True)
chk("4:1 token 0 is one printed word joined by maqqef (lemma 3588 + lemma 2009); WEB 4:1 opens 'For behold'",(V[(4,1)]['tok'][0].count('־'),V[(4,1)]['web'].lstrip('“').startswith('For behold')),(1,True))
chk("WEB 1:13 and 2:4: the quotation closes just before the closing formula ('” says Yahweh' / '” says Yahweh of Armies'); 2:5 opens with an opening mark",(V[(1,13)]['web'].endswith('” says Yahweh.'),V[(2,4)]['web'].endswith(',” says Yahweh of Armies.'),V[(2,5)]['web'][0]),(True,True,'“'))
chk("lemma 430 directly followed by lemma 3478 (God of Israel)",seq('430','3478'),['2:16'])
# ---------------------------------------------------------------- row 6 (2:17-3:5)
chk("lemma 2654 (delight, verb); lemma 2655 (desire, adjective); lemma 4941 (justice)",(lem('2654'),lem('2655'),lem('4941')),({'2:17':1},{'3:1':1},{'2:17':1,'3:5':1,'4:4':1}))
chk("2:17 token 15 and 3:1 token 15 share their first three consonants (final forms normalised)",(fin(cons(V[(2,17)]['tok'][15]))[:3],fin(cons(V[(3,1)]['tok'][15]))[:3]),('חפצ','חפצ'))
chk("no quotation open at the end of 3:5; MT 3:1 is WEB 3:1",('3:5' in OPEN,V[(3,1)]['mt']),(False,(3,1)))
chk("Qal participle of lemma 7971 (send)",[ref(c) for c in order if any(haslem(w,'7971') and 'Vqr' in w['morph'] for w in W[c])],L("3:1 4:5"))
chk("no Hebrew mark between 2:16 and 3:12",[r for r in MK if kk(r) in rng('2:17','3:11')],[])
# ---------------------------------------------------------------- row 7 (3:6-12)
chk("lemma 7725 (return) three times in 3:7; lemma 6906 (rob); lemma 4643 (tithe)",(lem('7725')['3:7'],lem('6906'),lem('4643')),(3,{'3:8':3,'3:9':1},{'3:8':1,'3:10':1}))
chk("lemma 1697 with a second-person plural suffix",[ref(c) for c in order if any(haslem(w,'1697') and 'Sp2mp' in w['morph'] for w in W[c])],L("2:17 3:13"))
chk("3:13 first word: no conjunction",conj0((3,13)),False)
chk("3:6 token index 0 is lemma 3588 alone",(V[(3,6)]['tok'][0],W[(3,6)][0]['lemma'],W[(3,6)][1]['lemma']),(V[(3,6)]['tok'][0],'3588 a','589'))
chk("lemma 8138 (change); lemma 3615 (consume)",(lem('8138'),lem('3615')),({'3:6':1},{'3:6':1}))
chk("3:7 first word a preposition (no conjunction)",W[(3,7)][0]['morph'],'HR/R/Ncmpc')
chk("lemma 1293 (blessing); lemma 833 (call blessed)",(lem('1293'),lem('833')),({'2:2':1,'3:10':1},{'3:12':1,'3:15':1}))
chk("no quotation open at the end of 3:12",'3:12' in OPEN,False)
# ---------------------------------------------------------------- row 8 (3:13-4:3)
chk("lemma 5647 (serve)",lem('5647'),{'3:14':1,'3:17':1,'3:18':2})
chk("4:1 first word: lemma 3588 joined to lemma 2009",(W[(4,1)][0]['lemma'],W[(4,1)][1]['lemma']),('3588 a','2009'))
chk("lemma 2086 (proud); lemma 6213 directly followed by lemma 7564",(lem('2086'),seq('6213','7564')),({'3:15':1,'4:1':1},L("3:15 4:1")))
chk("lemma 3373 at 4:2; lemma 3372 tagged as an adjective",(lem('3373'),{ref(c):n for c in order if (n:=sum(1 for w in W[c] if haslem(w,'3372') and re.search(r'(^H|/)A',w['morph'])))}),({'4:2':1},{'3:16':2}))
chk("lemma 7563 (wicked)",lem('7563'),{'3:18':1,'4:3':1})
DM=[ref(c) for c in order if any(haslem(W[c][i],'3117') and haslem(W[c][i+1],'834') and haslem(W[c][i+2],'589') and haslem(W[c][i+3],'6213') for i in range(len(W[c])-3))]
chk("lemmas 3117, 834, 589, 6213 in sequence",DM,L("3:17 4:3"))
W3=[V[x]['web'] for x in [(3,13),(3,14),(3,15),(3,16),(3,17),(3,18)]]
chk("3:13-3:18 quotation path: 3:13 opens a quotation before 'Yet you say' and ends open; no double mark in 3:14-3:16 and no opening mark at the paragraph of 3:16; 3:17 closes it before 'says Yahweh of Armies' and opens a new one at 'my own possession'; no double mark in 3:18",
    ('“Yet you say' in W3[0],'3:13' in OPEN,[bool(re.search('[“”]',s)) for s in W3[1:4]],'They shall be mine,” says Yahweh of Armies, “my own possession in the day that I make' in W3[4],W3[4].count('“'),W3[4].count('”'),bool(re.search('[“”]',W3[5]))),
    (True,True,[False,False,False],True,1,1,False))
chk("no quotation open at the end of 4:3; open at the end of 3:18",('4:3' in OPEN,'3:18' in OPEN),(False,True))
chk("4:4 first word: plural imperative, no conjunction",W[(4,4)][0]['morph'],'HVqv2mp')
chk("lemma 1696 (speak)",lem('1696'),{'3:13':1,'3:16':1})
chk("3:16 first word lemma 227 (then)",W[(3,16)][0]['lemma'],'227 a')
# ---------------------------------------------------------------- row 9 (4:4-6)
chk("lemmas 2142, 4872, 2722, 452",(lem('2142'),lem('4872'),lem('2722'),lem('452')),({'4:4':1},{'4:4':1},{'4:4':1},{'4:5':1}))
chk("first-person forms: a first-person verb in 4:4, a first-person pronoun in 4:5, two first-person verbs in 4:6",([w['morph'] for w in W[(4,4)] if re.search(r'V[^/]*1cs',w['morph'])],[w['morph'] for w in W[(4,5)] if '1cs' in w['morph']],[w['morph'] for w in W[(4,6)] if re.search(r'V[^/]*1cs',w['morph'])]),(['HVpp1cs'],['HPp1cs'],['HVqi1cs','HC/Vhq1cs']))
chk("no Hebrew mark after 4:4 or 4:5; last mark of the book after 4:3",([r for r in MK if r in ('4:4','4:5')],MK[-1]),([],'4:3'))
chk("lemma 2146 (memory)",lem('2146'),{'3:16':1})
chk("3:16 token 11 and 4:4 token 0 share their first three consonants",(cons(V[(3,16)]['tok'][11])[:3],cons(V[(4,4)]['tok'][0])[:3]),('זכר','זכר'))
chk("lemma 1 (father)",lem('1'),{'1:6':2,'2:10':2,'3:7':1,'4:6':2})
print(f"{N} claims checked, {len(FAIL)} failed")
for f in FAIL: print('FAILED:',f)
sys.exit(1 if FAIL else 0)
