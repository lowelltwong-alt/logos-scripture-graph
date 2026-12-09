import re,unicodedata,sys
from src import V,order
def cons(s): return ''.join(ch for ch in s if 'א'<=ch<='ת' or ch in ' ־').replace('־',' ')
C={c:' '.join(cons(V[c]['heb']).split()) for c in order}
def H(label,pat):
    hits=[f"{c[0]}:{c[1]}x{len(re.findall(pat,C[c]))}" if len(re.findall(pat,C[c]))>1 else f"{c[0]}:{c[1]}" for c in order if re.search(pat,C[c])]
    print(label,len(hits),' '.join(hits))
def W(label,pat,fl=0):
    hits=[f"{c[0]}:{c[1]}x{len(re.findall(pat,V[c]['web'],fl))}" if len(re.findall(pat,V[c]['web'],fl))>1 else f"{c[0]}:{c[1]}" for c in order if re.search(pat,V[c]['web'],fl)]
    print(label,len(hits),' '.join(hits))
if __name__=='__main__':
    for a in sys.argv[1:]:
        k,p=a.split('=',1)
        (H if k=='h' else W)(p,p)
