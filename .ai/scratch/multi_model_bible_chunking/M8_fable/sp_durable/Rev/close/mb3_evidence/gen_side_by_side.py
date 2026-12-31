"""Put the parts where Revelation's two a5 close lanes differ side by side, word for word, for the boss run MB3.
Usage: python -I -B gen_side_by_side.py SP OUT.json      Reads the two lanes' filed files only; judges nothing."""
import hashlib,json,sys
sys.stdout.reconfigure(encoding="utf-8")
SP,OUT=sys.argv[1],sys.argv[2]
NQ=[2,3,4,6,8,9,13,16]
src={}
def load(rel):
    b=open(SP+"/"+rel,"rb").read(); src[rel]=hashlib.sha256(b).hexdigest(); return json.loads(b)
L={k:{n:load("Rev/review/landed_a5/MERGED_%s5/%s.json"%(k,n)) for n in ("named_questions","final_check")} for k in "AB"}
def item1(fc):
    r=[x for x in fc["close_gate_assessment"] if str(x.get("item",x.get("id",""))).strip() in("1","item 1","item_1")]
    assert len(r)==1,(len(r),[list(x)[:6] for x in fc["close_gate_assessment"][:2]])
    return r[0]
out={"what":"The parts where lanes A5 and B5 differ, copied word for word from their filed files. Nothing is judged here.",
 "named_questions":{"NQ-%d"%n:{k:L[k]["named_questions"]["NQ-%d"%n] for k in "AB"} for n in NQ},
 "class_of_all_sixteen":{"NQ-%d"%n:{k:L[k]["named_questions"]["NQ-%d"%n]["class"] for k in "AB"} for n in range(1,17)},
 "low_residuals":{k:L[k]["final_check"]["residual"] for k in "AB"},
 "item_1":{k:item1(L[k]["final_check"]) for k in "AB"},
 "a_items_due_at_the_close_act":L["A"]["final_check"]["j3_items_due_at_the_close_act"],
 "process_findings":{k:L[k]["final_check"]["process_findings"] for k in "AB"},
 "verdict_and_statement":{k:{f:L[k]["final_check"][f] for f in("verdict","statement","transcript_coverage")} for k in "AB"},
 "sources":src}
b=(json.dumps(out,ensure_ascii=False,indent=1)+"\n").encode("utf-8")
open(OUT,"wb").write(b); print(len(b),hashlib.sha256(b).hexdigest(),{k:len(v) for k,v in out["low_residuals"].items()})
