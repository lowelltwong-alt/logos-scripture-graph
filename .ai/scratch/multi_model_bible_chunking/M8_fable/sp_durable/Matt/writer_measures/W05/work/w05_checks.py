# w05_checks.py: measurements behind the W05 rows (read-only; prints). Writer matt_writer_W05_a1#e1.
from ctx import *
from phr import sk,find
import matt_lib as M,difflib
def stem(st,a,b,D=RP): return [k[5:] for k in rng(a,b) if any(t.startswith(sk(st)[0]) for t in sk(D[k]))]
def lem(g):
    from lexrun import run
    t=run('lemma',g); f=lambda p:[x.replace('Matt.','') for x in re.search(p+r'.*?: \d+ (.*)',t)[1].split()]
    return f('rp occurrences'),f('sbl occurrences')
print('a blind/mute stems 12:25-12:37',stem('τυφλ','12.25','12.37'),stem('κωφ','12.25','12.37'),stem('κωφ','12.25','12.37',SB))
print('a2 Beelzebul stem in part',stem('βεελζεβ','12.22','13.58'), 'demon',stem('δαιμον','12.22','13.58'))
print('b heads 12:26-12:37',[(k[5:],RP[k].split()[0],SB[k].split()[0]) for k in rng('12.25','12.37')])
print('c spirit/forgive 12:33-12:37',stem('πνευμ','12.33','12.37'),stem('αφε','12.33','12.37'),stem('βλασφημ','12.33','12.37'),stem('πνευμ','12.33','12.37',SB))
print('c2 logos',stem('λογ','12.22','12.50'),'laleo',stem('λαλ','12.22','12.50'),stem('λαλ','12.22','12.50',SB))
for g in 'G3384 G0080 G1074 G3850 G4920 G0863 G3624 G3614 G3793 G3101 G3968 G1411 G2147 G0059 G4097 G3101 G4816 G0954 G1325 G1342 G0873'.split():
    r,s=lem(g); f=lambda L:[x for x in L if 'Matt.'+x in rng('12.1','14.2')]
    print(g,f(r),'' if f(r)==f(s) else 'SBL '+str(f(s)))
print('tauta panta',find(sk('ταυτα παντα'),RP),find(sk('ταυτα παντα'),SB),'panta tauta',find(sk('παντα ταυτα'),RP))
print('pleion..hode',[k[5:] for k in RP if 'πλειον' in sk(RP[k]) and sk(RP[k])[-1]=='ωδε'],[k[5:] for k in SB if 'πλειον' in sk(SB[k]) and sk(SB[k])[-1]=='ωδε'])
print('en parabolais',find(sk('εν παραβολαις'),RP),find(sk('εν παραβολαις'),SB))
print('houtos estin 13',[x for x in find(sk('ουτος εστιν'),RP) if x.startswith('13')])
print('synteleia',find(sk('εν τη συντελεια του αιωνος'),RP),find(sk('εν τη συντελεια του αιωνος'),SB))
print('gen abs lalountos',find(sk('αυτου λαλουντος'),RP),find(sk('αυτου λαλουντος'),SB))
print('en ekeino',find(sk('εν εκεινω τω καιρω'),RP),'|',find(sk('εν τη ημερα εκεινη'),RP),find(sk('εν τη ημερα εκεινη'),SB),find(sk('εν δε τη ημερα εκεινη'),RP))
print('metaeiro',find(sk('μετηρεν εκειθεν'),RP),'elthon',find(sk('και ελθων'),RP),find(sk('και ελθων'),SB))
print('opening verb of saying to them',find(sk('λεγει αυτοις ο ιησους'),RP)[:9],find(sk('λεγει αυτοις ο ιησους'),SB)[:9])
W=rng('12.22','14.1')
print('diffs')
for k in W:
    if k in PM['rp_sbl_differences']:
        a,b=sk(RP[k]),sk(SB[k]); o=[]
        for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
            if t!='equal': o.append('%s>%s'%(' '.join(a[i1:i2]) or '-',' '.join(b[j1:j2]) or '-'))
        print(k[5:],'; '.join(o))
print('pilcrows strictly between 13:10 and 13:24',[k[5:] for k in rng('13.11','13.23') if k in PM['rp_paragraph_starts']])
print('12:23-12:37 pilcrows',[k[5:] for k in rng('12.23','12.37') if k in PM['rp_paragraph_starts']])
print('13:24 vs 13:31 first five words equal',RP['Matt.13.24'].split()[:5]==RP['Matt.13.31'].split()[:5],sk(SB['Matt.13.24'])[:5]==sk(SB['Matt.13.31'])[:5])
print('dia touto lego hymin',find(sk('δια τουτο λεγω υμιν'),RP),find(sk('δια τουτο λεγω υμιν'),SB))
print('vipers',find(sk('γεννηματα εχιδνων'),RP),find(sk('γεννηματα εχιδνων'),SB))
print('6:24 head',RP['Matt.6.24'].split()[:2])
print('no mark 12:31 12:32',[k for k in ('Matt.12.31','Matt.12.32') if k in PM['rp_paragraph_starts'] or k in PM['web_paragraph_starts']])
print('13:54 marks','Matt.13.54' in PM['rp_paragraph_starts'],'Matt.13.54' in PM['web_paragraph_starts'])
