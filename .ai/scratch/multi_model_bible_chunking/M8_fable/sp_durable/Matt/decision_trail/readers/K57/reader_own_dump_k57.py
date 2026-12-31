import json, subprocess, sys, re
from pathlib import Path
M = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt"); V = M/"p0_scripts/trail/rc_view.v3.py"
O = Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True); cap = 40000
plan = json.loads((M/"decision_trail/readers/lean_reading_plan.v3.json").read_text(encoding="utf-8")); me = next(x for x in plan["shares"] if x["lane"]=="K57")
sys.path.insert(0, str(V.parent))
def text_fallback(d):
    # own text part: viewer 'text' raises when an edition lacks a verse of the span; print each edition with absent verses marked
    rows = [json.loads(l) for l in (M/"review/r1/rows_fixed.b6.jsonl").read_text(encoding="utf-8").split("\n") if l.strip()]
    r = next(x for x in rows if x["decision_id"]==d); pts = [tuple(map(int,x)) for x in re.findall(r"Matt\.(\d+)\.(\d+)", r["span"])]; s, e = pts[0], pts[-1]
    def verses(f): return [(tuple(map(int,l.split("\t")[0].split(".")[-2:])), l.split("\t",1)[1]) for l in (M/f).read_text(encoding="utf-8").split("\n") if "\t" in l]
    def web():
        c = re.split(r"===== MATTHEW (\d+) =====", (M/"Matt_web_clean.txt").read_text(encoding="utf-8")); out=[]
        for i in range(1,len(c),2):
            v = re.split(r"\[v\]\s+(\d+)\s", c[i+1]); out += [((int(c[i]),int(v[j])), re.sub(r"\s+"," ",v[j+1]).strip()) for j in range(1,len(v),2)]
        return out
    lines = ["== %s %s confidence %s   [fallback text part: viewer text command fails on an absent verse]" % (d, r["span"], r["confidence"])]
    for name, Vv in (("RP", verses("Matt_rp.txt")), ("SBLGNT", verses("Matt_sbl.txt")), ("WEB", web())):
        lines.append("-- "+name); present = dict(Vv)
        ids = [v for v,_ in Vv]
        lo = [v for v in ids if v < s][-2:]; hi = [v for v in ids if v > e][:2]
        inside = [v for v in ids if s <= v <= e]
        for v in lo+inside+hi: lines.append("  %s %d:%d %s" % (">" if s<=v<=e else " ", v[0], v[1], present[v]))
        # report span verses absent
        allv = set(ids); miss = [v for v in ids] and None
    return "\n".join(lines)
files, cur = [], []
def size(): return sum(len(l)+1 for l in cur)
def close():
    global cur
    if cur:
        p = O/("view_%02d.txt" % (len(files)+1)); p.open("x", encoding="utf-8", newline="\n").write("".join(l+"\n" for l in cur)); files.append({"file":str(p),"chars":size(),"lines":len(cur)}); cur=[]
for d in me["decisions"]:
    for c in ("text","reasons","readers","changes","endreview","entry","story"):
        out = subprocess.run([sys.executable,"-B",str(V),c,d[-3:]], cwd=str(M.parent), capture_output=True, text=True, encoding="utf-8")
        o = out.stdout
        if out.returncode or not o.strip():
            if c=="text": o = text_fallback(d)
            else: sys.exit("STOP %s %s %s" % (c,d,out.stderr[-300:]))
        for l in ["===== %s : %s =====" % (d,c)] + o.rstrip("\n").split("\n"):
            if cur and size()+len(l)+1 > cap: close()
            cur.append(l)
close(); print(json.dumps(files, indent=1))
