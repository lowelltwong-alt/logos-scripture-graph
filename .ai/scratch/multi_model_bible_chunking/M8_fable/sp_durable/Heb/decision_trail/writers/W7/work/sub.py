import sys,os,json
W=os.path.dirname(os.path.abspath(__file__)); p=os.path.join(W,"rows_src.py"); t=open(p,encoding="utf-8").read()
for a,b in json.load(open(sys.argv[1],encoding="utf-8")):
    n=t.count(a); 
    if n!=1: raise SystemExit("count %d for %r"%(n,a[:70]))
    t=t.replace(a,b)
open(p,"w",encoding="utf-8",newline="\n").write(t); print("ok")
