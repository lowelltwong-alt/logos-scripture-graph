"""W6 lane measurements on the RP skeleton (rom_lib.skeleton). Writes work/w6_measure.json. Reads only pinned files."""
import json,sys,importlib.util,os
SP=r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
spec=importlib.util.spec_from_file_location("rom_lib",SP+"tools/rom_lib.py"); R=importlib.util.module_from_spec(spec); sys.modules["rom_lib"]=R; spec.loader.exec_module(R)
W=R.load_witnesses(); rp=W["rp"]
def rng(a,b):
    out=[];c,v=a
    while True:
        out.append((c,v))
        if (c,v)==b: return out
        v+=1
        if v>R.LAST_VERSE[c]: c,v=c+1,1
def hits(span,prefixes):
    res={}
    for x in rng(*span):
        t=R.skeleton(rp[x]).split()
        n=sum(1 for w in t if any(w.startswith(p) for p in prefixes))
        if n: res["%d:%d"%x]=n
    return res
M={
 "olive_stems_11_11_to_11_24":{p:hits(((11,11),(11,24)),[p]) for p in ("κλαδ","ριζ","ελαι","αγριελαι","καλλιελαι","κεντρ","εκκοπ","εξεκοπ")},
 "pas_forms_10_9_to_10_14":hits(((10,9),(10,14)),["πασ","παντ","παν"]),
 "pos_questions_10_14_to_10_15":hits(((10,14),(10,15)),["πωσ"]),
 "akou_stems_10_14_to_10_21":hits(((10,14),(10,21)),["ακου","ακοη","ακοη","ηκουσ"]),
 "akoe_10_16_10_17":hits(((10,16),(10,17)),["ακοη"]),
 "ekloge_11_1_to_11_10":hits(((11,1),(11,10)),["εκλογ"]),
 "dikaiosyn_9_30_to_10_10":hits(((9,30),(10,10)),["δικαιοσυν"]),
 "pistis_stems_9_30_to_10_17":hits(((9,30),(10,17)),["πιστ"]),
 "parazelo_11_11_to_11_14":hits(((11,11),(11,14)),["παραζηλ"]),
 "eleos_apeith_11_28_to_11_32":{p:hits(((11,28),(11,32)),[p]) for p in ("ελε","ηλεη","απειθ","ηπειθ")},
 "first_second_person_9_30_to_10_4":{p:hits(((9,30),(10,4)),[p]) for p in ("εμησ","μαρτυρω","αυτοισ")},
 "sy_11_11_to_11_25":hits(((11,11),(11,25)),["συ","σε","σου"]),
 "hymeis_11_11_to_11_32":hits(((11,11),(11,32)),["υμιν","υμασ","υμεισ","υμετερ"]),
 "mysterion_pleroma_11_11_to_11_32":hits(((11,11),(11,32)),["πληρωμ","μυστηρ","πωρω"]),
}
# skeleton exact-word filter for 'συ','σε','σου' (prefix would over-match)
sy={}
for x in rng((11,11),(11,25)):
    t=R.skeleton(rp[x]).split(); n=sum(1 for w in t if w in("συ","σε","σου","σοι"))
    if n: sy["%d:%d"%x]=n
M["sy_exact_11_11_to_11_25"]=sy; del M["sy_11_11_to_11_25"]
hy={}
for x in rng((11,11),(11,32)):
    t=R.skeleton(rp[x]).split(); n=sum(1 for w in t if w in("υμιν","υμασ","υμεισ","υμων") or w.startswith("υμετερ"))
    if n: hy["%d:%d"%x]=n
M["hymeis_exact_11_11_to_11_32"]=hy; del M["hymeis_11_11_to_11_32"]
kc={}
for x in rng((11,11),(11,24)):
    t=R.skeleton(rp[x]).split(); n=sum(1 for w in t if "κεντρ" in w)
    if n: kc["%d:%d"%x]=n
M["olive_stems_11_11_to_11_24"]["κεντρ"]=kc
json.dump(M,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"w6_measure.json"),"w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=1)
print(json.dumps(M,ensure_ascii=False))
