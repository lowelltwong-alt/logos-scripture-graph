#!/usr/bin/env python3
"""Jonah writer (jonah_writer_opus_a1): mechanical check of every census, exclusivity, layout and
morphology claim made in the rows. Reads Jonah_work.txt (src.py), the pinned OSHB XML (oshbsrc.py)
and the raw WEB USFM zip via lean_quality_check (read-only). Verses are keyed in WEB numbering
(the zone WEB 1:17 = MT 2:1, WEB 2:1-10 = MT 2:2-11 is mapped by the working view's MT column).
Hebrew compared on consonants (points and accents stripped, maqqef read as a space, paseq dropped).
Prints PASS/FAIL per claim; exits 1 on any failure."""
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from src import V,order
from oshbsrc import load, D
sys.path.insert(0,'/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/checks')
import lean_quality_check as q
O=load('Jonah'); J=load('Joel'); JW=q.web_verses('JOL')
def W(c): return O[V[c]['mt']]['words']
def cons(s): return ' '.join(''.join(ch if ('א'<=ch<='ת') else (' ' if ch in ' ־' else '') for ch in s).split())
C={c:cons(V[c]['heb']) for c in order}
def ref(c): return f"{c[0]}:{c[1]}"
def kk(s): return tuple(int(x) for x in s.split(':'))
def hv(p): return [ref(c) for c in order if re.search(p,C[c])]
def wv(p): return [ref(c) for c in order if p in V[c]['web']]
def wn(p): return {ref(c):V[c]['web'].count(p) for c in order if p in V[c]['web']}
def lem(*ls):
    out={}
    for c in order:
        n=sum(1 for w in W(c) if w['lemma'] and any(l in re.split(r'[/ ]',w['lemma']) for l in ls))
        if n: out[ref(c)]=n
    return out
def tokc(c,a,b): return cons(' '.join(V[c]['tok'][a:b]))
def rng(a,b): return [c for c in order if kk(a)<=c<=kk(b)]
FAIL=[]; N=0
def chk(name,got,exp):
    global N; N+=1
    ok=(got==exp); print(('PASS ' if ok else 'FAIL ')+name+' -> '+str(got))
    if not ok: FAIL.append((name,got,exp))
L=lambda s:s.split()
# ---- layers
chk("verses in book",len(order),48)
chk("zone: WEB verses whose MT key differs",[f"{ref(c)}=MT {ref(V[c]['mt'])}" for c in order if V[c]['mt']!=c],
    ["1:17=MT 2:1"]+[f"2:{v}=MT 2:{v+1}" for v in range(1,11)])
chk("marks in mark column",[(ref(c),V[c]['mark']) for c in order if V[c]['mark']],[('2:9','setuma'),('2:10','petuha'),('4:3','setuma')])
chk("WEB \\p verses",[ref(c) for c in order if '¶p' in V[c]['layout']],L("1:1 1:3 1:4 1:7 1:9 1:10 1:12 1:13 1:17 2:1 2:10 3:1 3:3 3:5 3:10 4:1 4:4 4:5 4:9 4:10"))
chk("WEB \\b verses",[ref(c) for c in order if '¶b' in V[c]['layout']],["2:7"])
chk("WEB poetry verses (q layout or inline q)",[ref(c) for c in order if '¶q' in V[c]['layout'] or any(x.startswith('q') for x in V[c]['inline'])],L("2:2 2:3 2:4 2:5 2:6 2:7 2:8 2:9"))
d=0; opens={}
for c in order:
    t=V[c]['web']; o=t.count('“'); cl=t.count('”')
    if t.startswith('“') and d>0: o-=1
    d+=o-cl; opens[ref(c)]=d
chk("WEB quotation open at verse end",[r for r,v in opens.items() if v>0],L("2:2 2:3 2:4 2:5 2:6 2:7 2:8 3:7 3:8 4:2 4:10"))
chk("WEB opening marks",wv('“'),L("1:2 1:6 1:7 1:8 1:9 1:10 1:11 1:12 1:14 2:2 2:7 3:2 3:4 3:7 4:2 4:4 4:8 4:9 4:10"))
chk("WEB closing marks",wv('”'),L("1:2 1:6 1:7 1:8 1:9 1:10 1:11 1:12 1:14 2:9 3:2 3:4 3:9 4:3 4:4 4:8 4:9 4:11"))
chk("every WEB quotation in 1:4-16 opens and closes inside its verse",all(V[c]['web'].count('“')==V[c]['web'].count('”') for c in rng('1:4','1:16')),True)
chk("WEB 3:7 ends with ';', 3:8 with '.'",(V[(3,7)]['web'][-1],V[(3,8)]['web'][-1]),(';','.'))
# ---- row 1
chk("word-event formula to Jonah",hv('דבר יהוה אל יונה'),L("1:1 3:1"))
chk("imperatives in 1:2",[w['morph'] for w in W((1,2)) if re.search(r'Vqv',w['morph'])],['HVqv2ms','HVqv2ms','HC/Vqv2ms'])
chk("lemma 6965 'arise'",lem('6965'),{'1:2':1,'1:3':1,'1:6':1,'3:2':1,'3:3':1,'3:6':1})
chk("1:3 tokens 3:6 = 19:22 (consonants)",(tokc((1,3),3,6)==tokc((1,3),19,22),tokc((1,3),3,6)),(True,'תרשישה מלפני יהוה'))
chk("WEB 'from the presence of Yahweh'",wn('from the presence of Yahweh'),{'1:3':2,'1:10':1})
chk("wayyiqtol forms in 1:3",len([w for w in W((1,3)) if re.search(r'V.w',w['morph'])]),5)
chk("lemma 3381 'go down'",lem('3381'),{'1:3':2,'1:5':1,'2:6':1})
chk("1:2 tokens 0:5 = 3:2 tokens 0:5 (consonants)",tokc((1,2),0,5)==tokc((3,2),0,5),True)
chk("1:4 first two words: subject, then perfect",[w['morph'] for w in W((1,4))[:2]],['HC/Np','HVhp3ms'])
chk("first verse with lemma 3220 'sea'",list(lem('3220'))[0],'1:4')
chk("lemma 3220 'sea'",lem('3220'),{'1:4':2,'1:5':1,'1:9':1,'1:11':2,'1:12':2,'1:13':1,'1:15':2,'2:3':1})
chk("WEB 'that great city'",wv('that great city'),L("1:2 3:2 4:11"))
chk("WEB 'an exceedingly great city'",wv('an exceedingly great city'),["3:3"])
chk("lemma 7451",lem('7451'),{'1:2':1,'1:7':1,'1:8':1,'3:8':1,'3:10':2,'4:1':1,'4:2':1,'4:6':1})
chk("lemma 7451 tags are noun or adjective",sorted({re.sub(r'.*?(N|A)[a-z]+.*',r'\1',w['morph']) for c in order for w in W(c) if w['lemma'] and '7451' in re.split(r'[/ ]',w['lemma'])}),['A','N'])
chk("WEB renderings of lemma 7451",[('wickedness' in V[(1,2)]['web']),('evil' in V[(1,7)]['web']),('evil' in V[(1,8)]['web']),('evil way' in V[(3,8)]['web']),('evil way' in V[(3,10)]['web']),('disaster' in V[(3,10)]['web']),('displeased' in V[(4,1)]['web']),('harm' in V[(4,2)]['web']),('discomfort' in V[(4,6)]['web'])],[True]*9)
chk("Tarshish (lemma 8659)",lem('8659'),{'1:3':3,'4:2':1})
# ---- row 2
chk("'the sea grew more and more stormy' Hebrew",hv('הים הולך וסער'),L("1:11 1:13"))
chk("WEB 'the sea grew more and more stormy'",wv('the sea grew more and more stormy'),L("1:11 1:13"))
chk("lemma 2904 'hurl'",lem('2904'),{'1:4':1,'1:5':1,'1:12':1,'1:15':1})
chk("lemma 2904 forms are hiphil",all(re.search(r'Vh',w['morph']) for c in order for w in W(c) if w['lemma'] and '2904' in re.split(r'[/ ]',w['lemma'])),True)
chk("lemmas 3372/3373 'fear'",sorted(lem('3372','3373')),sorted(L("1:5 1:9 1:10 1:16")))
chk("lemma 4419 'mariners'",lem('4419'),{'1:5':1})
chk("definite plural of lemma 376",{ref(c):n for c in order if (n:=sum(1 for w in W(c) if w['lemma'] and '376' in re.split(r'[/ ]',w['lemma']) and w['morph'].startswith('HTd/Ncmp')))},{'1:10':2,'1:13':1,'1:16':1})
chk("ship lemmas 591/5600",lem('591','5600'),{'1:3':1,'1:4':1,'1:5':2})
chk("lemma 6213 in 1:10 and 1:11",('1:10' in lem('6213'),'1:11' in lem('6213')),(True,True))
chk("lemma 6 'perish'",lem('6'),{'1:6':1,'1:14':1,'3:9':1,'4:10':1})
chk("lemma 3004 'dry land'",lem('3004'),{'1:9':1,'1:13':1,'2:10':1})
chk("no quotation mark before 1:9 attributed to Jonah: speakers of 1:2-1:8 quotations",[ref(c) for c in rng('1:1','1:8') if '“' in V[c]['web']],L("1:2 1:6 1:7 1:8"))
# ---- row 3
chk("lemma 4487 'prepared'",lem('4487'),{'1:17':1,'4:6':1,'4:7':1,'4:8':1})
chk("lemma 4578 'belly'",lem('4578'),{'1:17':1,'2:1':1})
chk("2:2 first word: wayyiqtol of 'say'",(W((2,2))[0]['morph'],W((2,2))[0]['lemma']),('HC/Vqw3ms','c/559'))
chk("lemma 1709 masculine 'fish'",lem('1709'),{'1:17':2,'2:10':1})
chk("lemma 1710 feminine 'fish'",lem('1710'),{'2:1':1})
chk("petuha count",sum(1 for c in order if V[c]['mark']=='petuha'),1)
chk("lemma 2076 'sacrifice' (verb)",lem('2076'),{'1:16':1,'2:9':1})
chk("lemma 5087 'vow' (verb)",lem('5087'),{'1:16':1,'2:9':1})
chk("2:4 and 2:7 last two tokens (consonants)",(tokc((2,4),8,10)==tokc((2,7),8,10),tokc((2,4),8,10)),(True,'אל היכל קדשך'))
chk("WEB 'your holy temple'",wv('your holy temple'),L("2:4 2:7"))
chk("2:3 first verb lemma",W((2,3))[0]['lemma'],'c/7993')
chk("2:8 no first- or second-person form",[w['morph'] for w in W((2,8)) if re.search(r'(Sp|Pp)[12]|V[a-zA-Z][a-z][12]',w['morph'])],[])
chk("lemma 6419 'pray'",lem('6419'),{'2:1':1,'4:2':1})
# ---- row 4
chk("lemma 8145 'second'",lem('8145'),{'3:1':1})
chk("WEB 'Arise, go to Nineveh, that great city,'",wv('Arise, go to Nineveh, that great city,'),L("1:2 3:2"))
chk("3:3 tokens 6-7: subject then perfect",[w['morph'] for w in W((3,3))[7:9]],['HC/Np','HVqp3fs'])
chk("lemma 4109 'journey'",lem('4109'),{'3:3':1,'3:4':1})
chk("lemma 7121 in 3:2 and 3:4",('3:2' in lem('7121'),'3:4' in lem('7121')),(True,True))
chk("Jonah's name absent from 3:5-10",[ref(c) for c in rng('3:5','3:10') if ref(c) in lem('3124')],[])
chk("3:4 proclamation: tokens 9-13 are the last five",(len(V[(3,4)]['tok']),' '.join(V[(3,4)]['tok'][9:14])==' '.join(V[(3,4)]['tok'][-5:])),(14,True))
chk("'overthrown' morph",W((3,4))[-1]['morph'],'HVNrfsa')
# ---- row 5
chk("lemma 8242 'sackcloth'",lem('8242'),{'3:5':1,'3:6':1,'3:8':1})
chk("lemma 7725 'turn'",lem('7725'),{'1:13':1,'3:8':1,'3:9':2,'3:10':1})
chk("lemma 5162 'relent'",lem('5162'),{'3:9':1,'3:10':1,'4:2':1})
chk("4:1 lemmas 7489 and 7451",[w['lemma'] for w in W((4,1)) if re.search(r'7489|7451',w['lemma'] or '')],['c/7489 a','7451 c'])
chk("Joel 2:14 tokens 0:4 = Jonah 3:9 tokens 0:3 (consonants)",(cons(' '.join(J[(2,14)]['tok'][0:4]))==tokc((3,9),0,3),tokc((3,9),0,3)),(True,'מי יודע ישוב ונחם'))
chk("Joel 2:14 WEB quote",'Who knows? He may turn and relent' in JW[(2,14)],True)
chk("lemma 929 'animal'",lem('929'),{'3:7':1,'3:8':1,'4:11':1})
chk("last word of the book",W((4,11))[-2]['lemma'],'c/929')
# ---- row 6
chk("Joel 2:13 tokens 11:14 = Jonah 4:2 tokens 21:24 (consonants)",cons(' '.join(J[(2,13)]['tok'][11:14]))==tokc((4,2),21,24),True)
chk("Joel 2:13 WEB quote",'slow to anger, and abundant in loving kindness, and relents from sending calamity.' in JW[(2,13)],True)
chk("lemma 577 interjection",lem('577'),{'1:14':1,'4:2':1})
chk("1:14 tokens 3:5 = 4:2 tokens 3:5 (consonants)",tokc((1,14),3,5)==tokc((4,2),3,5),True)
chk("lemma 2734 'be angry'",lem('2734'),{'4:1':1,'4:4':1,'4:9':2})
chk("4:4 tokens 2:5 = 4:9 tokens 3:5 (consonants)",tokc((4,4),2,5)==tokc((4,9),3,5),True)
chk("death wish 4:3 tokens 6:9 = 4:8 tokens 18:21 (consonants)",tokc((4,3),6,9)==tokc((4,8),18,21),True)
chk("death wish consonants",hv('טוב מותי מחיי'),L("4:3 4:8"))
# ---- row 7
chk("lemma 7021 'vine'",lem('7021'),{'4:6':2,'4:7':1,'4:9':1,'4:10':1})
chk("lemma 2347 'be concerned'",lem('2347'),{'4:10':1,'4:11':1})
chk("4:10 and 4:11 heading pronouns",(W((4,10))[2]['morph'],W((4,11))[0]['morph']),('HPp2ms','HC/Pp1cs'))
chk("lemma 6738 'shade'",lem('6738'),{'4:5':1,'4:6':1})
chk("lemma 7307 'wind'",lem('7307'),{'1:4':1,'4:8':1})
print(f"{N} claims checked, {len(FAIL)} failed")
sys.exit(1 if FAIL else 0)
