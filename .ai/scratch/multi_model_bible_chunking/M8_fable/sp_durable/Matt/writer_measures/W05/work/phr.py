# phr.py: skeleton phrase search over RP and SBLGNT of Matthew; args are 'C.V:i-j' token slices of the RP verse
from ctx import *
import matt_lib as M
def sk(t): return M.skeleton(t).split()
def find(seq,D):
    out=[]
    for k,t in D.items():
        s=sk(t)
        for i in range(len(s)-len(seq)+1):
            if s[i:i+len(seq)]==seq: out.append(k[5:]); break
    return out
if __name__=='__main__':
    for a in sys.argv[1:]:
        v,ij=a.split(':'); i,j=map(int,ij.split('-')); toks=RP['Matt.'+v].split()[i:j]
        q=sk(' '.join(toks)); r,s=find(q,RP),find(q,SB)
        print(a,' '.join(toks),'| RP',len(r),' '.join(r)[:200],'| SBL','same' if r==s else '%d %s'%(len(s),' '.join(s)[:200]))
