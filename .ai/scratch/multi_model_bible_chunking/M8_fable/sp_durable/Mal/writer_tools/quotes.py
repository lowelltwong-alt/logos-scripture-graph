"""WEB double-quotation depth tracker for Malachi (copied from sp_durable/Zech/writer_tools/quotes.py) (footnotes removed). A verse-initial or
paragraph-initial opening mark while a quotation is open continues it (WEB convention)."""
import re
from src import V, order
def track():
    d=0; OPEN={}; EV=[]
    for c in order:
        raw=re.sub(r'\s*\[fn [^\]]*\]','',V[c]['webraw'])
        segs=re.split(r'\s*/p/\s*',raw)
        for i,s in enumerate(segs):
            s=re.sub(r'\s*/q\d/\s*',' ',s).strip()
            para=(i>0) or bool(V[c]['layout'])
            if para and s.startswith('“') and d>0:
                EV.append((c,'reopen')); s=s[1:]
            for ch in s:
                if ch=='“': d+=1
                elif ch=='”': d-=1
        OPEN[c]=d
    return OPEN,EV
if __name__=='__main__':
    O,E=track()
    print([f"{c[0]}:{c[1]}={d}" for c,d in O.items() if d])
    print(E)
