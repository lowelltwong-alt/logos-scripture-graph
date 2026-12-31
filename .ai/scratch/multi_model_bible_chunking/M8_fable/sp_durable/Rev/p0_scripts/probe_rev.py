import sys, zipfile, hashlib, collections, json
sys.stdout.reconfigure(encoding="utf-8")
G = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\greek_substrate\tools"
sys.path.insert(0, G)
import greek_lib as g
z = zipfile.ZipFile(g.WEB_ZIP)
mem = [n for n in z.namelist() if "REV" in n.upper()]
print("members", mem)
raw = z.read(mem[0]); print("sha", hashlib.sha256(raw).hexdigest(), len(raw), "CR", raw.count(b"\r"))
w = g.load_web()["Rev"]; r = g.load_rp()["Rev"]; s = g.load_sbl()["Rev"]
print("counts web/rp/sbl", len(w), len([k for k,v in r.items() if v]), len([k for k,v in s.items() if v]))
print("chapters", len({c for c,_ in w}))
print("WEB_EMPTY Rev", sorted((c,v) for b,c,v in g.WEB_EMPTY if b=="Rev"))
xw = g.crosswalk("Rev")
nat = [e for e in xw if not (e["web"] and e["rp"] and e["sbl"])]
fl = [e for e in xw if set(e) - {"ref","web","rp","sbl"}]
print("not_all_three", [e["ref"] for e in nat])
print("flags", json.dumps(fl, ensure_ascii=False)[:800])
per = {}
for sp,d in (("web",w),("rp",r),("sbl",s)):
    for (c,v),t in d.items():
        if t: per.setdefault(c,{}).setdefault(sp,0); per[c][sp]+=1
print("divergent", {c:per[c] for c in sorted(per) if len(set(per[c].values()))>1 or len(per[c])<3})
print("rp pilcrows", len([1 for b,c,v in g.RP_PARAGRAPH if b=="Rev"]))
print("RP_MID attr?", [a for a in dir(g) if "MID" in a.upper() or "PARA" in a.upper() or "EMPTY" in a.upper()])
sig = collections.Counter("U+%04X"%ord(ch) for t in s.values() for ch in t if 0x2E00<=ord(ch)<=0x2E7F or ord(ch) in (0x27E6,0x27E7))
print("sbl signs", dict(sig))
print("RP_SEPARATE", g.RP_SEPARATE)
