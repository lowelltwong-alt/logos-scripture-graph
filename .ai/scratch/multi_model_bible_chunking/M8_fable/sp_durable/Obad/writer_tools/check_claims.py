#!/usr/bin/env python3
"""Obadiah writer (obad_writer_opus_a1): mechanical check of every census, exclusivity, layout and
morphology claim made in the rows. Reads Obad_work.txt (src.py), the pinned OSHB XML (oshbsrc.py)
and the raw WEB USFM zip (read-only). Hebrew compared on consonants (points and accents stripped,
maqqef read as a space). Prints PASS/FAIL per claim; exits 1 on any failure."""
import re,sys,os,zipfile
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from src import V,order
from oshbsrc import load, D
O=load('Obad')
def cons(s): return ' '.join(''.join(ch if ('א'<=ch<='ת') else (' ' if ch in ' ־' else '') for ch in s).split())
C={c:cons(V[c]['heb']) for c in order}
def ref(c): return f"{c[0]}:{c[1]}"
def hv(p): return [ref(c) for c in order if re.search(p,C[c])]
def hn(p): return {ref(c):len(re.findall(p,C[c])) for c in order if re.search(p,C[c])}
def wv(p,fl=0): return [ref(c) for c in order if re.search(p,V[c]['web'],fl)]
def lem(l): return {ref(c):n for c in order if (n:=sum(1 for w in O[c]['words'] if w['lemma'] and l in re.split(r'[/ ]',w['lemma'])))}
def mor(p): return {ref(c):n for c in order if (n:=sum(1 for w in O[c]['words'] if re.search(p,w['morph'])))}
def rng(a,b):
    kk=lambda s:tuple(int(x) for x in s.split(':'))
    return [c for c in order if kk(a)<=c<=kk(b)]
FAIL=[]; N=0
def chk(name,got,exp):
    global N; N+=1
    ok=(got==exp); print(('PASS ' if ok else 'FAIL ')+name+' -> '+str(got))
    if not ok: FAIL.append((name,got,exp))
L=lambda s:s.split()
# ---- layers
chk("verses in book",len(order),21)
chk("no petuha/setuma in mark column",[ref(c) for c in order if V[c]['mark']],[])
xml=open(D+'Obad.xml',encoding='utf-8').read()
chk("OSHB segment/word types present",sorted(set(re.findall(r'type="(x-[a-z-]+)"',xml))),['x-ketiv','x-maqqef','x-qere','x-sof-pasuq'])
chk("one ketiv and one qere in Obad.xml",(xml.count('type="x-ketiv"'),xml.count('type="x-qere"')),(1,1))
chk("ketiv/qere verse",[ref(c) for c in order if O[c]['qere']],['1:11'])
kt=[w for w in O[(1,11)]['words'] if w['type']=='x-ketiv'][0]
chk("ketiv tag singular, qere tag plural",(kt['morph'],O[(1,11)]['qere'][0]['morph']),('HNcmsc/Sp3ms','HNcmpc/Sp3ms'))
chk("WEB 'his gates' at 1:11",'entered into his gates' in V[(1,11)]['web'],True)
z=zipfile.ZipFile('/home/user/logos-scripture-graph/data/raw/bible/eng-web/usfm/eng-web_usfm.zip')
u=z.read([n for n in z.namelist() if n.endswith('OBAeng-web.usfm')][0]).decode('utf-8')
chk("WEB raw paragraph markers",(len(re.findall(r'^\\p\b',u,re.M)),len(re.findall(r'^\\(q\d?|b|m|s\d?|d)\b',u,re.M))),(3,0))
chk("WEB \\p verses",[ref(c) for c in order if '¶p' in V[c]['layout']],L("1:1 1:8 1:19"))
# ---- WEB quotation state (curly double quotes; depth at verse end)
d=0; opens={}
for c in order:
    d+=V[c]['web'].count('“')-V[c]['web'].count('”'); opens[ref(c)]=d
chk("WEB quotation open at verse end",[r for r,v in opens.items() if v>0],L("1:1 1:2 1:3 1:5 1:6 1:8 1:9 1:10 1:11 1:12 1:13 1:14 1:15 1:16 1:17"))
chk("WEB opening marks",[ref(c) for c in order if '“' in V[c]['web']],L("1:1 1:5 1:8"))
chk("WEB closing marks",[ref(c) for c in order if '”' in V[c]['web']],L("1:4 1:7 1:8 1:18"))
# ---- formulas and names
chk("utterance formula",hv('נאם יהוה'),L("1:4 1:8"))
chk("'Yahweh has spoken'",hv('יהוה דבר'),L("1:18"))
chk("day of Yahweh",hv('יום יהוה'),L("1:15"))
chk("Obadiah name",hv('עבדיה'),L("1:1"))
chk("Edom",hv('אדום'),L("1:1 1:8")); chk("WEB Edom",wv('Edom'),L("1:1 1:8"))
chk("Esau verses",hn('עשו'),{'1:6':1,'1:8':1,'1:9':1,'1:18':2,'1:19':1,'1:21':1})
chk("Teman",hv('תימן'),L("1:9"))
chk("Jacob",hv('יעקב'),L("1:10 1:17 1:18"))
chk("Judah",hv('יהודה'),L("1:12")); chk("Jerusalem",hv('ירושלם'),L("1:11 1:20")); chk("Israel",hv('ישראל'),L("1:20"))
chk("Zion",hv('ציון'),L("1:17 1:21"))
chk("Joseph",hv('יוסף'),L("1:18"))
chk("brother (your)",hv('אחיך'),L("1:10 1:12")); chk("WEB brother",wv('brother'),L("1:10 1:12"))
chk("nations",hv('גוים'),L("1:1 1:2 1:15 1:16")); chk("all the nations",hv('כל הגוים'),L("1:15 1:16"))
chk("WEB 'among the nations'",wv('among the nations'),L("1:1 1:2"))
chk("ka'asher",hv('כאשר'),L("1:15 1:16"))
chk("verse-initial ki",hv('^כי'),L("1:15 1:16"))
chk("holy",hv('קדש'),L("1:16 1:17"))
chk("escape (plt)",hv('פליט'),L("1:14 1:17")); chk("survivor (srd)",hv('שריד'),L("1:14 1:18"))
chk("understanding",hv('תבונה'),L("1:7 1:8"))
chk("deceive (hiphil nsh')",hv('השיא'),L("1:3 1:7"))
chk("lemma yarad (bring down)",lem('3381'),{'1:3':1,'1:4':1})
chk("lemma karat (cut off)",lem('3772'),{'1:9':1,'1:10':1,'1:14':1})
chk("lemma yarash + morash (possess)",{**lem('3423'),**{k:v for k,v in lem('4180').items()}},{'1:17':1,'1:19':2,'1:20':1})
chk("lemma morash",lem('4180'),{'1:17':1})
chk("day (yom) per verse",hn('(^| )ב?יום'),{'1:8':1,'1:11':2,'1:12':4,'1:13':3,'1:14':1,'1:15':1})
chk("yom count 1:11-14",sum(len(re.findall('(^| )ב?יום',C[c])) for c in rng('1:11','1:14')),10)
chk("'in the day of distress' verse-final",[ref(c) for c in order if C[c].endswith('ביום צרה')],L("1:12 1:14"))
chk("'in the day of distress' anywhere",hv('ביום צרה'),L("1:12 1:14"))
chk("day of their/his calamity (eid)",hn('איד'),{'1:13':3})
chk("negative 'al (lemma 408)",lem('408'),{'1:12':3,'1:13':3,'1:14':2})
chk("jussive tags",mor(r'V.j'),{'1:12':3,'1:13':3,'1:14':2})
chk("jussive 2fp tag",[ref(c)+':'+w['morph'] for c in order for w in O[c]['words'] if re.search(r'V.j2fp',w['morph'])],['1:13:HVqj2fp'])
chk("Negev",hv('נגב'),L("1:19 1:20"))
chk("mount Esau",hv('הר עשו'),L("1:8 1:9 1:19 1:21"))
chk("WEB 'mountain of Esau'",wv('mountain of Esau'),L("1:8 1:9 1:19"))
# ---- person and speaker (OSHB morphology tags, EXTRACTED)
sec=lambda pat:[ref(c) for c in order if any(re.search(pat,w['morph']) for w in O[c]['words'])]
chk("2ms/2fs forms (address to Edom)",sec(r'(V[a-zA-Z][a-z]2[mf]s|Sp2[mf]s|Pp2[mf]s)'),L("1:2 1:3 1:4 1:5 1:7 1:9 1:10 1:11 1:12 1:13 1:14 1:15"))
chk("2mp forms",{ref(c):[w['morph'] for w in O[c]['words'] if re.search(r'2mp',w['morph'])] for c in order if any(re.search(r'2mp',w['morph']) for w in O[c]['words'])},{'1:1':['HVqv2mp'],'1:16':['HVqp2mp']})
chk("no second-person form in 1:17-21",[ref(c) for c in rng('1:17','1:21') if any(re.search(r'2[mfc][sp]',w['morph']) for w in O[c]['words'])],[])
chk("no second-person form in 1:6 and 1:8",[ref(c) for c in (( 1,6),(1,8)) if any(re.search(r'2[mfc][sp]',w['morph']) for w in O[c]['words'])],[])
chk("1cs verb forms",{ref(c):[cons(w['t']) for w in O[c]['words'] if re.search(r'V[a-zA-Z][a-z]1cs',w['morph'])] for c in order if any(re.search(r'V[a-zA-Z][a-z]1cs',w['morph']) for w in O[c]['words'])},{'1:2':['נתתיך'],'1:4':['אורידך'],'1:8':['והאבדתי']})
chk("no 1cs verb in 1:5-7",[ref(c) for c in rng('1:5','1:7') if any(re.search(r'1cs',w['morph']) for w in O[c]['words'])],[])
chk("1cs suffix 'my' on nouns",[ref(c) for c in order if any(re.search(r'N[a-z]+/Sp1cs$',w['morph']) and not w['lemma'].startswith('136') for w in O[c]['words'])],L("1:13 1:16"))
chk("3fs suffix 'her' at 1:1",[w['morph'] for w in O[(1,1)]['words'] if 'Sp3fs' in w['morph']],['HR/Sp3fs'])
chk("weqatal 3cp opening 1:19 and 1:21",[O[(1,19)]['words'][0]['morph'],O[(1,21)]['words'][0]['morph']],['HC/Vqq3cp','HC/Vqq3cp'])
chk("MT 1:1 token count",len(V[(1,1)]['tok']),17)
chk("1:9 last word before sof pasuq",(C[(1,9)].split()[-1],V[(1,9)]['heb'].endswith('׃')),('מקטל',True))
# ---- Jeremiah parallels (WEB from the raw zip; OSHB Jer.xml)
sys.path.insert(0,'/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/checks')
import lean_quality_check as q
J=q.web_verses('JER'); JO=load('Jer')
chk("Jer 49:14 WEB shares Obad 1:1 report", 'heard news from Yahweh, and an ambassador is sent among the nations' in J[(49,14)] and 'heard news from Yahweh, and an ambassador is sent among the nations' in V[(1,1)]['web'],True)
chk("Jer 49:15 WEB shares 1:2", 'I have made you small among the nations' in J[(49,15)],True)
chk("Jer 49:16 WEB shares 1:3-4", all(s in J[(49,16)] for s in ('the pride of your heart has deceived you','who dwell in the clefts of the rock','I will bring you down from there','says Yahweh')),True)
chk("Jer 49:16 ends on utterance formula (consonants)",cons(JO[(49,16)]['line']).endswith('משם אורידך נאם יהוה'),True)
chk("Obad 1:4 ends the same",C[(1,4)].endswith('משם אורידך נאם יהוה'),True)
chk("Jer 49:9: grape gatherers before thieves",(J[(49,9)].index('grape gatherers')<J[(49,9)].index('thieves'), V[(1,5)]['web'].index('thieves')<V[(1,5)]['web'].index('grape pickers')),(True,True))
chk("lemma nasha' (deceive)",lem('5377'),{'1:3':1,'1:7':1})
chk("1:5 suffixes",[w['morph'] for w in O[(1,5)]['words'] if 'Sp2' in w['morph']],['HR/Sp2ms','HR/Sp2fs'])
chk("1:15 suffixes",[w['morph'].split('/')[-1] for w in O[(1,15)]['words'] if 'Sp2' in w['morph']],['Sp2fs','Sp2ms','Sp2ms'])
chk("'even you'",hv('גם אתה'),L("1:11 1:13"))
chk("every 'al directly followed by a jussive",all(re.search(r'V.j',O[c]['words'][i+1]['morph']) for c in order for i,w in enumerate(O[c]['words']) if '408' in re.split(r'[/ ]',w['lemma'] or '')),True)
chk("no first- or second-person form in 1:19-21",[ref(c) for c in rng('1:19','1:21') if any(re.search(r'[12]c[sp]|[12][mf][sp]',w['morph']) for w in O[c]['words'])],[])
chk("1:21 har singular; WEB plural",([w['morph'] for w in O[(1,21)]['words'] if w['lemma']=='2022'],'the mountains of Esau' in V[(1,21)]['web']),(['HNcmsc'],True))
chk("last second-person form at 1:16",[ref(c) for c in order if any(re.search(r'2[mfc][sp]',w['morph']) for w in O[c]['words'])][-1],'1:16')
chk("Jer 49:14 opens with the report (no messenger formula)",cons(JO[(49,14)]['line']).split()[:2],['שמועה','שמעתי'])
print(f"{N} claims checked, {len(FAIL)} failed")
sys.exit(1 if FAIL else 0)
