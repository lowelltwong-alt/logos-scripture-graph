"""Adversarial copies for r243_checks: each changed copy must fail. usage: adv_r243.py SCRIPT MATT WORK"""
import json,shutil,subprocess,sys
from pathlib import Path
S,M,W=map(Path,sys.argv[1:4]); W.mkdir()
F=["disputes.json","disputes.json.pre_8d5d8b89d923","Matt_web_clean.txt","fable_end_review/routed_items.addendum_4.jsonl","decision_trail/checks/r214/sort270.v1.json"]+["decision_trail/stories/third_writing/b0%d.json"%i for i in (1,2,3)]
def e(d,n): return next(x for x in d["entries"] if x["decision_id"]=="M8-Matt-"+n)
def more(d): e(d,"009")["still_open"]+=" No edge rests on it."
def verse(d): e(d,"010")["still_open"]=e(d,"010")["still_open"].replace("at 3:1","at 4:1")
def word(d): e(d,"047")["still_open"]=e(d,"047")["still_open"].replace("counts as evidence","is no evidence")
def old(d): e(d,"110")["still_open"]=e(d,"110")["still_open"].replace("is real","is weak")
def src(d): e(d,"203")["sources"]["still_open"][0].append("x.json, y")
def dig(d): d["records"]["stories"]["b02.json"]="0"*64
def ident(d): pass
C={"clean":(None,0),"sentence_says_more":(more,1),"wrong_verse":(verse,1),"other_words":(word,1),"older_sentence_changed":(old,1),"extra_source":(src,1),"digest_wrong":(dig,1),"item_closed":("item",1),"item_no_longer_names":("names",1)}
ok=0
for n,(f,want) in C.items():
    T=W/n
    for x in F: (T/x).parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(M/x,T/x)
    if callable(f): p=T/"disputes.json"; d=json.loads(p.read_text(encoding="utf-8")); f(d); p.write_text(json.dumps(d,ensure_ascii=False),encoding="utf-8",newline="\n")
    elif f:
        p=T/F[3]; L=[json.loads(l) for l in p.read_text(encoding="utf-8").split("\n") if l.strip()]
        for o in L:
            if o["id"]=="WEBHEAD-01":
                if f=="item": o["status"]="closed"
                else: o["decision_ids"].remove("M8-Matt-154")
        p.write_text("\n".join(json.dumps(o,ensure_ascii=False) for o in L)+"\n",encoding="utf-8",newline="\n")
    r=subprocess.run([sys.executable,"-B",str(S),str(T),str(T/"out.json")],capture_output=True,text=True,encoding="utf-8"); good=r.returncode==want and (T/"out.json").is_file(); ok+=good; print(n,"exit",r.returncode,"want",want,"OK" if good else "NOT OK "+r.stderr[-200:])
print(ok,"of",len(C)); sys.exit(ok!=len(C))
