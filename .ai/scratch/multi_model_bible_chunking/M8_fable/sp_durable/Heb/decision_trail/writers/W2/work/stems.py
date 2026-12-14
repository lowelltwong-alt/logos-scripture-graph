import re,sys,unicodedata
sys.dont_write_bytecode=True
H='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb'
sys.path.insert(0,H+'/tools')
import heb_lib as L
def rd(f): return dict(l.split('\t',1) for l in open(f'{H}/{f}',encoding='utf-8',newline='').read().split('\n') if '\t' in l)
rp,sb=rd('Heb_rp.txt'),rd('Heb_sbl.txt')
# stems given as latin keys mapped from the bytes: take the skeleton of words sliced from the witness
def w(ref,i): return L.skeleton(rp['Heb.'+ref].split()[i])
def stem(ref,i,n): return w(ref,i)[:n]
def find(st,d): return [r[4:].replace('.',':') for r in d if any(x.startswith(st) for x in L.skeleton(d[r]).split())]
Q=[('3.2',0,4,'pist'),('3.2',11,3,'oik'),('3.2',7,3,'mos'),('3.1',5,6,'metoch'),('3.1',10,7,'archier'),('3.1',12,5,'homolog'),
('3.3',15,9,'kataskeu'),('3.5',11,9,'therap'),('3.12',9,6,'apist'),('3.12',0,4,'blep'),('3.8',1,7,'skler'),('3.12',7,5,'kard'),('3.8',8,8,'parapikr'),('3.16',3,7,'parepik'),
('3.18',12,7,'apeith'),('4.6',15,7,'apeith2'),('4.1',4,6,'epang'),('4.1',6-1,5,'eiselth'),('3.11',7,7,'eiseleu'),('3.11',10,6,'katap'),('4.6',2,7,'apoleip'),('4.1',3,8,'kataleip'),
('4.2',10,4,'log'),('4.10',12,3,'erg'),('4.9',2,6,'sabbat'),('4.11',0,6,'spoud'),('4.1',0,5,'phob'),('4.2',3,6,'eueng'),('3.17',2,7,'prosoch'),('3.17',3,5,'tessar'),('3.14',8,6,'hypost'),('3.14',12,5,'bebai'),('3.14',13,7,'katasch'),('3.13',1,7,'parakal'),('4.12',0,4,'zon'),('4.7',0,5,'palin'),('3.7',7,5,'semer'),('4.8',3,5,'ies'),('3.7',4,6,'pneum')]
for ref,i,n,lab in Q:
    s=stem(ref,i,n); a,b=find(s,rp),find(s,sb)
    print(lab,repr(s),len(a),' '.join(a),'' if a==b else '| SBL '+' '.join(b))
