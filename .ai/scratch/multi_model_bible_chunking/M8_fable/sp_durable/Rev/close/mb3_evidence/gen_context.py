"""Copies, word for word, the context the third boss ruling needs. It judges nothing.
Run: python -I -B gen_context.py SP OUT.json"""
import json,sys,hashlib,pathlib
sys.stdout.reconfigure(encoding="utf-8")
SP=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2])
src={}
def raw(rel):
    b=(SP/rel).resolve().read_bytes(); src[rel]=hashlib.sha256(b).hexdigest(); return b.decode("utf-8")
def lines(rel,a,b): return "\n".join(raw(rel).split("\n")[a-1:b])
EIGHT=["NQ-2","NQ-3","NQ-4","NQ-6","NQ-8","NQ-9","NQ-13","NQ-16"]
mb2=json.loads(raw("Rev/merged_close/boss_mb2_e1/ruling.json"))
gv=mb2["gate_verdicts"]
items=[json.loads(l) for l in raw("Rev/fable_end_review/routed_items.v1.jsonl").split("\n") if l.strip()]
by={i["id"]:i for i in items}
CAND={"A: W8-011 (PANTOKRATOR title wording)":["REV-FE-PB-W8-12"],
"A: W10-009 (SEAL_ERCHOU family name)":["REV-FE-BOSS-01"],
"A: W4-005 (quotation placed as the end of 6:8)":["REV-FE-WBF-02"],
"A: BOOK class (confidence grade not tied to a sentence)":["REV-FE-BOSS-07"],
"A and B: v11's dated count of 284":["none found naming the count itself; REV-FE-BOSS-06 is another v11 figure"],
"B: 56 rows, MEASURED names a writer script":["REV-FE-ORCH-17"],
"B: W1-006 stale 'No morphology layer is staged'":["REV-FE-ORCH-16"],
"B: W10-002 truncated end quotation 21:21":["REV-FE-BOSS-05","REV-FE-ORCH-06"],
"B: W5-008 edge wording 9:12":["REV-FE-ORCH-06 (same class; check whether it names this row)"],
"B: scholar record section 8, WEB term":["REV-FE-BOSS-10"],
"B: scholar record, private-term replacement garbles order ids":["REV-FE-BOSS-09"],
"A: W5-010 rival without its reason; B: W6-007 tier label; B: v11 lacks two things":["not settled by the search"]}
ids=[]
for v in CAND.values():
    for x in v:
        k=x.split(" ")[0].rstrip(";")
        if k in by and k not in ids: ids.append(k)
for k in ("REV-FE-BOSS-02","REV-FE-BOSS-06","REV-FE-BOSS-14"):
    if k not in ids: ids.append(k)
new=[i for i in items if i["id"] in {"REV-FE-ROW-%d"%n for n in range(22,36)}]
kept=[json.loads(l) for l in raw("Rev/fable_end_review/routed_items.v1.jsonl.pre_ee226dca6da1").split("\n") if l.strip()]
keptids={i["id"] for i in kept}
added=[i["id"] for i in items if i["id"] not in keptids]
view=json.loads(raw("Rev/close/lane_views_a4/gates.lane_view.json"))
def walk(o):
    if isinstance(o,dict):
        if o.get("met") is False: yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
RN=["W1-006","W4-005","W5-008","W5-010","W6-007","W8-011","W10-002","W10-009"]
rr={}
for l in raw("Rev/rows_v1_final.jsonl").split("\n"):
    if l.strip():
        r=json.loads(l); rr[r["decision_id"]]=r
F={"W8-011":["span","unit_type","boundary_rationale","observed_substrate_signals"],"W10-009":["span","boundary_rationale","observed_substrate_signals"]}
rowsx={k:{f:rr[k][f] for f in F.get(k,["span","boundary_rationale","strongest_rejected_alternative"])} for k in RN}
vv=dict(l.split("\t",1) for l in raw("Rev/Rev_rp.txt").split("\n") if "\t" in l)
verses={k:vv[k] for k in("Rev.6.8","Rev.9.12","Rev.21.21","Rev.22.17","Rev.22.20")}
digs={};bad=[]
for i in items:
    s=i["source"]; q=SP/s["path"]
    if not q.is_file(): q=SP.parent/s["path"]
    if s["path"] not in digs: digs[s["path"]]=hashlib.sha256(q.read_bytes()).hexdigest() if q.is_file() else None
    if digs[s["path"]]!=s["sha256"]: bad.append(i["id"])
meas={"routed_items":len(items),"open":sum(i["status"]=="open" for i in items),"distinct_source_files":len(digs),"items_whose_named_source_is_missing_or_has_another_digest_today":bad,"note":"All source files were opened by the script, the ones not pinned to the lanes included. It compares digests; it does not compare an item's words with its source."}
d={"what":"Copied word for word by script from the files under 'sources'. Nothing here is a judgement except 'routed_item_candidates', which is the coordinator's word search and rules on nothing.",
"task_text":{"named_questions_lines_85_112":lines("Rev/review/task_MERGED5.md",85,112),"close_act_lines_140_148":lines("Rev/review/task_MERGED5.md",140,148),"answer_types_lines_180_196":lines("Rev/review/task_MERGED5.md",180,196)},
"gate_item_1_text":lines("../CAMPAIGN_CLOSE_GATE.v1.md",14,30),
"unmet_gates_in_the_lanes_view":list(walk(view)),
"second_boss_ruling_on_the_a3_pair":{"ruling":mb2["ruling"],"ruling_reason":mb2["ruling_reason"],"item_1":[v for k,v in gv.items() if k.endswith("item 1")],"eight_questions":{q:gv[q] for q in EIGHT}},
"routed_item_candidates":CAND,
"routed_items_whole":{k:by[k] for k in ids},
"items_added_since_the_kept_list_of_284":{"count":len(added),"ids":added,"positions_in_the_list_in_force":[n for n,i in enumerate(items,1) if i["id"] in added],"kept_list_count":len(kept),"kept_ids_missing_from_the_list_in_force":sorted(keptids-set(by)),"kept_items_changed_since":[k["id"] for k in kept if by.get(k["id"])!=k],"REV-FE-ROW-22_to_35_in_the_kept_list":sum(1 for n in range(22,36) if "REV-FE-ROW-%d"%n in keptids),"distinct_sources_of_the_added":sorted({json.dumps(i.get("source"),ensure_ascii=False) for i in items if i["id"] in added})},
"rows_named_in_low_residuals":rowsx,"verses":verses,"measured_by_the_coordinator":meas,"sources":src}
s=json.dumps(d,ensure_ascii=False,indent=1)+"\n"
out.write_bytes(s.encode("utf-8"))
print(len(s.encode()),hashlib.sha256(s.encode()).hexdigest())
for k,v in d.items(): print(k,len(json.dumps(v,ensure_ascii=False)))
