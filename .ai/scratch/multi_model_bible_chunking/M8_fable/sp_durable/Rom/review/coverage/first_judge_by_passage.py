"""What the first judge (parts 1-5) did not see, passage by passage, and which later reader of the final text saw that passage whole."""
import json
import read_coverage_rom as C
O={o["run"]:o for o in json.load(open("read_coverage_rom.v1.json",encoding="utf-8"))}; A=O["rom_review_pbb_a_a1#e1"]
seen=C.shown(open(C.TD/("agent-%s.jsonl"%A["agent_id"]),encoding="utf-8",errors="replace").read(),A["resumed_at"])[0]
fin=C.rows_of((C.R/"rows_v1_final.jsonl").read_bytes()); lat={k:C.shown(open(C.TD/("agent-%s.jsonl"%O[k]["agent_id"]),encoding="utf-8",errors="replace").read())[0] for k in O if "merged_close" in k or "disputes_reader" in k or "trail_reader" in k or "bb_book" in k or "trail_recheck" in k}
ident={r["span"]:r for r in fin}; out=[]
for w in range(1,6):
    for r in C.rows_of((C.R/("writer/W%d_rows.jsonl"%w)).read_bytes()):
        sp=r["span"]; e={"part":"W%d"%w,"row":r["decision_id"],"span":sp,"seen":C.share(list(C.leaves(r)),seen)[0],"rival_seen":C.share(list(C.leaves(r["strongest_rejected_alternative"])),seen)[0]}
        f=ident.get(sp); e["final"]=bool(f)
        if f: e["later"]={k.split("_a1")[0][4:]:[C.share(list(C.leaves(f)),s)[0],C.share([f["boundary_rationale"]],s)[0],C.share(list(C.leaves(f["strongest_rejected_alternative"])),s)[0]] for k,s in lat.items()}
        e["boss"]="second round, read whole" if w in(1,3) else "this judge only"; out.append(e)
json.dump(out,open("first_judge_by_passage.v1.json","w",encoding="utf-8",newline="\n"),indent=1,ensure_ascii=False)

for w in("W2","W4","W5"):
    for e in out:
        if e["part"]==w: print(w,e["row"][-3:],e["span"].replace("Rom.",""),e["seen"],"rival",e["rival_seen"],"| later",{k[-14:]:v for k,v in e.get("later",{}).items() if v[1] is not None and v[1]>=.9} if e["final"] else "span not final")
S={}
for k,s2 in lat.items(): S[k]=[r["decision_id"] for r in fin if C.share(list(C.leaves(r)),s2)[0]>=.99]; print(k[4:],"final passages shown whole:",len(S[k]),"of 86")
U=set().union(*S.values()); print("shown whole to at least one later checker",len(U),"| of parts 2,4,5:",len([x for x in U if x[:2] in("W2","W4","W5")]),"of",len([r for r in fin if r["decision_id"][:2] in("W2","W4","W5")]))
