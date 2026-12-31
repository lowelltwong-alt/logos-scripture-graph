"""Counts, over the skeletons of both Greek texts of Matthew, of every wording the 15 items turn on, in every form."""
import re,json,sys,unicodedata
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0,SP+r"\Matt\tools")
import matt_lib as M
def load(p):
    d=[]
    for l in open(p,encoding='utf-8'):
        if '\t' in l:
            k,v=l.rstrip('\n').split('\t',1); d.append((k.replace('Matt.','').replace('.',':'),' '.join(M.skeleton(v).split())))
    return d
T={'RP':load(SP+r"\Matt\Matt_rp.txt"),'SBL':load(SP+r"\Matt\Matt_sbl.txt")}
Q={
 '1 elthon+art+Jesus, any participle form, any particle':r'\bελθ(?:ων|οντ\w+|ουσ\w+) (?:\w{1,3} )?(?:ο|του|τω|τον) ιησου\w*',
 '1 exact with de':r'\bελθων δε ο ιησους',
 '1 kai elthon':r'\bκαι ελθων ο ιησους',
 '2 amen any':r'\bαμην (?:\w+ )?λεγω (?:υμιν|σοι)',
 '2 amen exact pl':r'\bαμην λεγω υμιν',
 '2 amen word inside':r'\bαμην (?!λεγω)\w+ λεγω',
 '2 amen soi':r'\bαμην λεγω σοι',
 '2 lego without amen':r'\bλεγω (?:υμιν|σοι)',
 '3 tote+proserch part':r'\bτοτε προσελθ\w+',
 '3 tote+proser any':r'\bτοτε προσ[ηε]\w+',
 '3 kat idian':r'\bκατ ?ιδιαν',
 '4 hetaire':r'\bεταιρ\w+',
 '5 ti dokei':r'\bτι (?:\w+ )?(?:υμιν|σοι|ημιν|αυτοις|αυτω) (?:\w+ )?δοκει',
 '6 genea+this':r'\bγενε(?:α|ας|αν|αι|ων) (?:αυτη|ταυτης|ταυτη|ταυτην)|\b(?:αυτη|ταυτης|ταυτη|ταυτην) \w+ γενε\w+',
 '6 exact acc':r'\bτην γενεαν ταυτην',
 '7 eat participle':r'\bεσθι(?:ων|οντ\w+|ουσ\w+)|\bφαγ(?:ων|οντ\w+)',
 '7 eating+auton':r'\bεσθιοντων (?:\w+ )?αυτων',
 '8 su eipas':r'\bσυ (?:ειπας|λεγεις|εφης|ερεις|ειπες)',
 '9 loud voice':r'\bφων\w+ μεγαλ\w+|\bμεγαλ\w+ φων\w+',
 '9 dative':r'\bφωνη μεγαλη',
 '10 taphos':r'\b(?:\w+ )?ταφ(?:ος|ου|ω|ον|οι|ων|οις|ους)\b',
 '10 acc':r'\bτον ταφον',
 '11 crowds pl':r'\bηκολουθησαν αυτω οχλοι πολλοι',
 '11 any':r'\bηκολουθησ\w+ αυτω (?:\w+ )?(?:οχλο\w+|πολλοι)(?: πολ\w+)?',
 '12 touto de':r'\bτουτο δε (?:ολον )?γεγονεν',
 '178 meti ego eimi':r'\bμητι εγω ειμι',
}
Q={k:p.replace('ς','σ') for k,p in Q.items()}
for k,p in Q.items():
    for w in T:
        h=[(r,m.group(0)) for r,s in T[w] for m in re.finditer(p,s)]
        print(k,'|',w,len(h),'| '+'; '.join('%s %s'%x for x in h) if '--full' in sys.argv or len(h)<16 else '| '+' '.join(r for r,_ in h))
pm=json.load(open(SP+r"\Matt\pmarks_Matt.json",encoding='utf-8'))
print([k for k in pm if 'rp' in k.lower() or 'para' in k.lower()])
