# own checks on a finished rows file: Greek bytes, witness-tag binding, attribution, sentence ends, field order, tag look-ups
import json,re,sys,os,hashlib
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
W=os.path.dirname(os.path.abspath(__file__))
raw=open(sys.argv[1],"rb").read(); rp=open(SP+r"\Heb_rp.txt","rb").read().decode("utf-8"); sb=open(SP+r"\Heb_sbl.txt","rb").read().decode("utf-8")
web=open(SP+r"\Heb_web_clean.txt",encoding="utf-8").read()
WB={}; _c=0; _v=None
for _l in web.splitlines():
    _m=re.match(r"===== HEBREWS (\d+)",_l)
    if _m: _c=int(_m.group(1)); _v=None; continue
    _m=re.match(r"\[v\] (\d+) ?(.*)",_l)
    if _m: _v="%d.%s"%(_c,_m.group(1)); WB[_v]=_m.group(2)
    elif _v: WB[_v]+=" "+_l
V=lambda t,c:next(l.split("\t",1)[1] for l in t.splitlines() if "\t" in l and l.split("\t",1)[0].endswith("."+c) and l.split("\t",1)[0].split(".",1)[1]==c)
ATT=json.load(open(SP+r"\heb_device_inventory.json",encoding="utf-8"))["attribution"]["greek"]
GK=r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03]"
RUN=re.compile(GK+r"(?:[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03\u2019\u02bc\u0300-\u036f ,.\u00b7\u0387;\u037e]*"+r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03\u2019\u02bc])?")
KEYS="decision_id book model_id chunk_index_in_book span boundary_rationale boundary_evidence_refs strongest_rejected_alternative literature_type_guess confidence strong_or_hebrew_tags_used wj_or_red_letter_considered frontier_flag_considered non_authorizing review_status parent_collection unit_type writer_part writer_decision_id writer_attempt_id observed_substrate_signals device_notes language lxx_vs_mt confidence_reason".split()
runs=bad=tagbad=0; heb=len(re.findall(r"[\u0590-\u05ff]",raw.decode("utf-8"))); rows=[json.loads(l) for l in raw.decode("utf-8").splitlines()]
for r in rows:
    assert list(r)==KEYS,(r["decision_id"],"keys")
    s=json.dumps(r,ensure_ascii=False); assert s.count(ATT)==1,r["decision_id"]
    fl=[(k,x) for k,v in r.items() for x in (v if isinstance(v,list) else [v]) if isinstance(x,str)]
    for k,x in fl:
        for m in RUN.finditer(x):
            g=m.group(0); runs+=1
            if g not in rp and g not in sb: bad+=1; print("BAD",r["decision_id"],k,repr(g))
            t=re.match(r"\s*\((rp|sbl):Heb\.(\d+\.\d+)\)",x[m.end():]) or (re.match(r"(rp|sbl):Heb\.(\d+\.\d+)",x) if k=="boundary_evidence_refs" else None)
            if not t or g not in V(rp if t.group(1)=="rp" else sb,t.group(2)): tagbad+=1; print("TAG",r["decision_id"],k,repr(g))
    last=r["span"].split("-Heb.")[1]; w=WB[last].replace("\u00b6","").rstrip(" \"'\u201d\u2019")
    if w[-1] not in ".?!": print("OPEN SENTENCE",r["decision_id"],last,repr(w[-12:]))
    for t in r["strong_or_hebrew_tags_used"]:
        open(os.path.join(W,"lex_lemma_%s.txt"%t),"rb").close()
print("rows",len(rows),"greek_runs",runs,"not_in_witness",bad,"tag_mismatch",tagbad,"hebrew",heb,"CR",raw.count(b"\r"),"sha256",hashlib.sha256(raw).hexdigest())

def bare(x):
    import unicodedata as u
    return re.sub(r"[^\u03b1-\u03c9]","","".join(c for c in u.normalize("NFD",x.lower()) if not u.combining(c)))
names={bare(V(rp,c).split()[i]) for c,i in (("11.1",1),("12.3",1),("12.1",0),("12.12",0),("12.5",0),("11.19",9))}
for c in ("12.4","12.14"):
    print("connectives (words sliced from 11.1 12.3 12.1 12.12 12.5 11.19) at head of",c,[w for w in V(rp,c).split()[:3] if bare(w) in names],"SBL",[w for w in V(sb,c).split()[:3] if bare(w) in names])
print("verse ends",{r["span"].split("-Heb.")[1]:WB[r["span"].split("-Heb.")[1]].replace("\u00b6","").rstrip()[-1] for r in rows})
