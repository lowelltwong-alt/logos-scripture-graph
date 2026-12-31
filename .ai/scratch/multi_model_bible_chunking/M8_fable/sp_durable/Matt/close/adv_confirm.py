"""Damages one input at a time in a scratch copy and shows that the maker refuses each. usage: py adv_confirm.py SP_MATT MAKER WORKDIR"""
import json,shutil,subprocess,sys,os
from pathlib import Path
src,maker,work=Path(sys.argv[1]),Path(sys.argv[2]).resolve(),Path(sys.argv[3])
if work.exists(): sys.exit("REFUSED: WORKDIR exists")
F=["review/r1/rows_fixed.b%d.jsonl"%n for n in (5,6,7,8,9,10)]+["review/r1/rows_only_this_changed.b10.v1.json"]+["decision_trail/readers/FC/s%d/%s_FC_s%d.json"%(s,k,s) for s in (5,6,7) for k in ("fc_verdicts","older_words")]+["review/r1/confirm/joined/confirm.json","review/r1/review.json","review/r1/reviewed_rows.jsonl","decision_trail/readers/K5/record_check_K5.json","decision_trail/readers/FC/s1/fc_verdicts_FC_s1.json","decision_trail/readers/FC/s4/fc_verdicts_FC_s4.json","decision_trail/readers/FC/s4/r010_marks_check.v1.json","fable_end_review/routed_items.addendum_5.jsonl"]
D=["decision_trail/readers/fixconf/packets.v1","decision_trail/readers/fixconf/packets.s4.v1","decision_trail/readers/fixconf/packets.s5.v1","decision_trail/readers/FC/s6/packet","decision_trail/readers/FC/s7/packet"]
base=work/"base/Matt"
for f in F: (base/f).parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(src/f,base/f)
for d in D: shutil.copytree(src/d,base/d)
def jed(f,fn):
    def g(m):
        p=m/f; d=json.loads(p.read_text(encoding="utf-8")); fn(d); p.write_text(json.dumps(d,ensure_ascii=False),encoding="utf-8",newline="\n")
    return g
def row(n,u,fn):
    def g(m):
        p=m/("review/r1/rows_fixed.b%d.jsonl"%n); o=[]
        for x in p.read_text(encoding="utf-8").split("\n"):
            if x.strip():
                r=json.loads(x)
                if r["decision_id"]==u: fn(r)
                o.append(json.dumps(r,ensure_ascii=False))
        p.write_text("\n".join(o)+"\n",encoding="utf-8",newline="\n")
    return g
def setv(i,v):
    def g(d):
        for x in d["items"]:
            if x["id"]==i: x["verdict"]=v
    return g
def drop(m):
    p=m/"fable_end_review/routed_items.addendum_5.jsonl"; p.write_text("\n".join(x for x in p.read_text(encoding="utf-8").split("\n") if "FCROW-01" not in x),encoding="utf-8",newline="\n")
S="decision_trail/readers/"
T=[("nothing damaged",lambda m:None),
("a span changed in batch 8",row(8,"M8-Matt-050",lambda r:r.update(span="Matt.1.1-Matt.1.2"))),
("a confidence changed in batch 8",row(8,"M8-Matt-050",lambda r:r.update(confidence="zz"))),
("an unread reason changed in batch 8",row(8,"M8-Matt-050",lambda r:r.update(boundary_rationale="zz"))),
("the words of 098 are not those shown",row(7,"M8-Matt-098",lambda r:r.update(boundary_rationale="zz"))),
("step 1 has a failed row",jed("review/r1/confirm/joined/confirm.json",lambda d:d["rows"][3].update(verdict="fail"))),
("step 1 is bound to other rows",jed("review/r1/confirm/joined/confirm.json",lambda d:d.update(rows_sha256="0"*64))),
("K5 calls a statement of 126 false",jed(S+"K5/record_check_K5.json",lambda d:d["units_checked"][1].update(false=1))),
("another row is false and was not sent on",jed(S+"FC/s1/fc_verdicts_FC_s1.json",setv("R003","false"))),
("a row item was not settled",jed(S+"FC/s1/fc_verdicts_FC_s1.json",setv("R003","cannot_tell"))),
("the corrected row is false again",jed(S+"FC/s4/fc_verdicts_FC_s4.json",setv("R010","false"))),
("the marks check failed",jed(S+"FC/s4/r010_marks_check.v1.json",lambda d:d.update(verdict="FAIL"))),
("065 was never sent to the end review",drop),
("a second row changed in batch 9",row(9,"M8-Matt-050",lambda r:r.update(boundary_rationale="zz"))),
("a confidence changed in batch 9",row(9,"M8-Matt-050",lambda r:r.update(confidence="zz"))),
("the words of 093 in batch 9 are not those shown",row(9,"M8-Matt-093",lambda r:r.update(strongest_rejected_alternative="zz"))),
("sitting 5 calls 099 false and nothing was corrected",jed(S+"FC/s5/fc_verdicts_FC_s5.json",setv("R005","false"))),
("sitting 5 calls 093 true though batch 9 changed it",jed(S+"FC/s5/fc_verdicts_FC_s5.json",setv("R003","true"))),
("the corrected 093 is false again",jed(S+"FC/s6/fc_verdicts_FC_s6.json",setv("R001","false"))),
("the corrected 093 can't be told",jed(S+"FC/s6/fc_verdicts_FC_s6.json",setv("R001","cannot_tell"))),
("the reader of sitting 6 was shown older words",jed(S+"FC/s6/older_words_FC_s6.json",lambda d:d.update(no_older_words_shown=False))),
("a reader of another family",jed(S+"FC/s6/fc_verdicts_FC_s6.json",lambda d:d.update(reviewer_model="claude-opus-5-6"))),
("a second row changed in batch 10",row(10,"M8-Matt-050",lambda r:r.update(boundary_rationale="zz"))),
("the words of 150 in batch 10 are not those shown",row(10,"M8-Matt-150",lambda r:r.update(device_notes="zz"))),
("150 is false with its references",jed(S+"FC/s7/fc_verdicts_FC_s7.json",setv("R001","false"))),
("150 can't be told",jed(S+"FC/s7/fc_verdicts_FC_s7.json",setv("R001","cannot_tell"))),
("the reader of sitting 7 was shown older words",jed(S+"FC/s7/older_words_FC_s7.json",lambda d:d.update(no_older_words_shown=False))),
("sitting 1 had called 150 false",jed(S+"FC/s1/fc_verdicts_FC_s1.json",setv("R008","false"))),
("the one-field check of batch 10 failed",jed("review/r1/rows_only_this_changed.b10.v1.json",lambda d:d.update({"pass":False}))),
("the reader is the writer's model",jed("review/r1/review.json",lambda d:d.update(writer_model="claude-sonnet-5-5")))]
bad=0
for k,(name,fn) in enumerate(T):
    d=work/("t%02d"%k); shutil.copytree(work/"base",d); fn(d/"Matt")
    r=subprocess.run([sys.executable,"-B",str(maker),"out.json"],cwd=d,capture_output=True,text=True,encoding="utf-8",env={**os.environ,"PYTHONUTF8":"1"})
    ok=(r.returncode==0)==(k==0) and (k==0 or "REFUSED" in r.stderr); bad+=not ok
    print("ok " if ok else "BAD",name,"->","accepted" if r.returncode==0 else r.stderr.strip().split("\n")[-1][:150])
print("bad:",bad,"of",len(T))
