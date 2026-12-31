"""own_test.py SP NEW : the campaign check's own own_words(), run on 073 (K71) and 146 (K73): the entry read, with the reader's words, must equal the entry now. Then three copies that must not pass."""
import sys,json,hashlib
sys.path.insert(0, sys.argv[1]+"/campaign/decision_index"); import check_minimum_trail as C
E=lambda f:{e["decision_id"]:e for e in json.load(open(f,encoding="utf-8"))["entries"]}
old,new=E(sys.argv[1]+"/Matt/disputes.json"),E(sys.argv[2])
def false(run):
    out=[]
    def w(o):
        if isinstance(o,dict):
            if {"id","kind","decision_id"}<=set(o) and o["kind"]=="false": out.append(o)
            for v in o.values(): w(v)
        elif isinstance(o,list):
            for v in o: w(v)
    w(json.load(open("%s/Matt/decision_trail/readers/%s/record_check_%s.json"%(sys.argv[1],run,run),encoding="utf-8"))); return out
c=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True)
for d,run in (("M8-Matt-073","K71"),("M8-Matt-146","K73")):
    e,used,why=C.own_words(old[d],false(run),{d}); print(d,run,used,why,"EQUAL" if c(e)==c(new[d]) else "DIFFERENT")
    bad=json.loads(c(new[d])); bad["story_by"]+="."; print("  story_by touched:", "EQUAL" if c(e)==c(bad) else "refused")
    print("  before the fix:", "EQUAL" if c(e)==c(old[d]) else "refused")
e,u,why=C.own_words(old["M8-Matt-073"],false("K72"),{"M8-Matt-073"}); print("073 with K72's words:",u,why,"EQUAL" if c(e)==c(new["M8-Matt-073"]) else "refused")
