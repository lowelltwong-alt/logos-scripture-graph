import json, sys, unicodedata, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt"
def skel(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower().replace("ς","σ")
    s = re.sub(r"[^a-zα-ω ]+", " ", s)
    return " ".join(s.split())
def load(n):
    d = {}
    for l in open(SP+"\\"+n, encoding="utf-8"):
        l = l.rstrip("\n")
        if "\t" in l:
            r,t = l.split("\t",1); d[r.replace("Matt.","").replace(".",":")] = t
    return d
def key(r):
    c,v = r.split(":"); return (int(c),int(v))
cmd = sys.argv[1]
if cmd == "marks":
    p = json.load(open(SP+r"\pmarks_Matt.json", encoding="utf-8"))
    lo,hi = key(sys.argv[2]), key(sys.argv[3])
    def f(lst):
        out=[]
        for r in lst:
            k = key(r.replace("Matt.","").replace(".",":"))
            if lo<=k<=hi: out.append("%d:%d"%k)
        return " ".join(out)
    print("RP_PILCROW:", f(p["rp_paragraph_starts"]))
    print("RP_MID:", f(p["rp_paragraph_midverse"].keys()))
    print("WEB_PARA:", f(p["web_paragraph_starts"]))
    print("WEB_MID:", f(p["web_paragraph_midverse"]))
    print("SBL_SIGN:", f(p["sbl_variant_sites"].keys()))
    print("RP_SBL_DIFF:", f(p["rp_sbl_differences"]))
    print("WEB_FN:", f(p["web_footnote_verses"].keys()))
elif cmd == "find":
    rp, sb = load("Matt_rp.txt"), load("Matt_sbl.txt")
    for ph in sys.argv[2:]:
        k = skel(ph)
        a = [r for r,t in rp.items() if (" "+k+" ") in (" "+skel(t)+" ")]
        b = [r for r,t in sb.items() if (" "+k+" ") in (" "+skel(t)+" ")]
        print("%s | RP %d: %s | SBL %d: %s" % (ph, len(a), " ".join(a), len(b), " ".join(b)))
elif cmd == "sub":
    rp, sb = load("Matt_rp.txt"), load("Matt_sbl.txt")
    for ph in sys.argv[2:]:
        k = skel(ph)
        a = [r for r,t in rp.items() if k in skel(t)]
        b = [r for r,t in sb.items() if k in skel(t)]
        print("%s~ | RP %d: %s | SBL %d: %s" % (ph, len(a), " ".join(a), len(b), " ".join(b)))
