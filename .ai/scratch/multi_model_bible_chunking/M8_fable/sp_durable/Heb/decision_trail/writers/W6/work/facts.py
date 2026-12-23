# re-tests each MEASURED / EXTRACTED factual claim of the rows against the bytes
import sys,json,re
sys.dont_write_bytecode=True
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
W=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W6\work"
sys.path.insert(0,H+r"\tools")
import heb_lib as L
w=L.load_witnesses(); rp,sb=w["rp"],w["sbl"]; order=sorted(rp)
T=lambda v:tuple(map(int,v.split(":")))
def occ(g):
    t=open(W+r"\lex_l_%s.txt"%g,encoding="utf-8").read()
    m=re.search(r"^rp occurrences in Heb.*?: \d+  (.*)$",t,re.M).group(1)
    return [x[4:].replace(".",":") for x in m.split()]
def nt(g): 
    t=open(W+r"\lex_l_%s.txt"%g,encoding="utf-8").read(); return int(re.search(r"^NT set A.*?total (\d+)",t,re.M).group(1))
ok=True
def chk(n,a,b):
    global ok
    r=a==b; ok&=r; print("ok " if r else "BAD",n,"" if r else (a,b))
chk("G3954",occ("G3954"),["3:6","4:16","10:19","10:35"])
chk("G4334",occ("G4334"),["4:16","7:25","10:1","10:22","11:6","12:18","12:22"])
chk("G3671",occ("G3671"),["3:1","4:14","10:23"]); chk("G2722",occ("G2722"),["3:6","3:14","10:23"])
chk("G1457",(occ("G1457"),nt("G1457")),(["9:18","10:20"],2)); chk("G1997",nt("G1997"),2); chk("G1596",nt("G1596"),2)
chk("G3765",occ("G3765"),["10:18","10:26"]); chk("G5398",occ("G5398"),["10:27","10:31","12:21"])
chk("G0037 ch10",[x for x in occ("G0037") if x.startswith("10:")],["10:10","10:14","10:29"])
chk("G5278",occ("G5278"),["10:32","12:2","12:3","12:7"]); chk("G5281",occ("G5281"),["10:36","12:1"])
chk("G4102 near",[x for x in occ("G4102") if x in("10:38","10:39","11:1")],["10:38","10:39","11:1"])
chk("G2192",all(x in occ("G2192") for x in("10:34","10:35","10:36")),True)
chk("G5289",(occ("G5289"),nt("G5289")),(["10:39"],1)); chk("G5288 ch10",occ("G5288"),["10:38"])
chk("G3405",(occ("G3405"),nt("G3405")),(["2:2","10:35","11:26"],3)); chk("G5461",occ("G5461"),["6:4","10:32"])
chk("G2865&G1860",sorted(set(occ("G2865"))&set(occ("G1860"))),["10:36","11:39"])
chk("oun&G3954",[x for x in occ("G3767") if x in occ("G3954")],["4:16","10:19","10:35"])
def has(f,n,ph):
    p=L.skeleton(ph).split(); out=[]
    for x in order:
        t=L.skeleton(f[x]).split()
        if any(t[i:i+len(p)]==p for i in range(len(t)-len(p)+1)): out.append("%d:%d"%x)
    return out
a=" ".join(rp[T("10:29")].split()[7:10]); b=" ".join(rp[T("10:31")].split()[5:7]); c=" ".join(rp[T("10:30")].split()[10:12])
for f,n in((rp,"rp"),(sb,"sbl")):
    chk("son "+n,has(f,n,a),["4:14","6:6","10:29"]); chk("living "+n,has(f,n,b),["3:12","10:31","12:22"]); chk("kaipalin "+n,has(f,n,c),["1:5","2:13","10:30"])
chk("10:29 ends",(rp[T("10:29")][-1],sb[T("10:29")][-1]),(";","."))
d=json.load(open(H+r"\heb_device_inventory.json",encoding="utf-8"))["citation_sweep_constants"]
h=sorted(map(tuple,d["HORTATORY_PAIRS"])); i=h.index((10,24)); chk("hort next",h[i+1],(12,1))
chk("echontes",sorted(map(tuple,d["ECHONTES_OUN_PAIRS"])),[(4,14),(10,19)])
chk("citation sbl-only",[x for x in d.get("CITATION_SBL_ONLY_PAIRS",[]) if x[0]==10],[])
pm=json.load(open(H+r"\pmarks_Heb.json",encoding="utf-8"))
S=lambda k:[x[4:].replace(".",":") for x in pm[k] if x.startswith("Heb.10.") and int(x.split(".")[2])>=19]
chk("signs",S("sbl_variant_sites"),["10:30","10:34","10:35","10:38"]); chk("diff",S("rp_sbl_differences"),["10:22","10:30","10:34","10:35","10:37","10:38"])
chk("rp pil",S("rp_paragraph_starts"),["10:19","10:26","10:32"]); chk("11:1 pil","Heb.11.1" in pm["rp_paragraph_starts"],False)
chk("web par",S("web_paragraph_starts"),["10:19","10:24","10:26","10:32","10:39"])
# greek byte substring test on the rows
RP=open(H+r"\Heb_rp.txt",encoding="utf-8").read(); SB=open(H+r"\Heb_sbl.txt",encoding="utf-8").read()
n=bad=0
for l in open(sys.argv[1],encoding="utf-8"):
    r=json.loads(l)
    for k,v in r.items():
        for s in (v if isinstance(v,list) else [v]):
            if not isinstance(s,str): continue
            for m in re.finditer(r'(rp|sbl):Heb\.(\d+)\.(\d+) "([^"]+)"',s):
                src=(rp if m.group(1)=="rp" else sb)[(int(m.group(2)),int(m.group(3)))]
                n+=1; bad+= m.group(4) not in src
            rest=re.sub(r'(rp|sbl):Heb\.\d+\.\d+ "[^"]+"',"",s)
            for g in re.findall(r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03]+",rest): bad+=1; print("untagged greek",r["decision_id"],k,g)
print("tagged greek quotes",n,"bad",bad,"ALL OK" if ok and not bad else "FAIL")
