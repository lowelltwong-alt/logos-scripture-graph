"""Planted failures on real records: the record of a reviewer that saw everything, cut in half, must come out as partial; a changed version must show.
Also: did the two close lanes see whole the passages their brief told them to read whole (J2, the repaired rows)?"""
import json,re
import read_coverage_rom as C
O={o["execution_id"]:o for o in C.runs()}; rec=lambda e:(C.TD/("agent-%s.jsonl"%O[e]["agent_id"])).read_text(encoding="utf-8",errors="replace")
res={}
for part in("w4","w6"):
    t=rec("rom_review_l1_%s_a1#e1"%part); L=t.split("\n"); D=C.rows_of((C.R/("writer/%s_rows.jsonl"%part.upper())).read_bytes()); T=[x for r in D for x in C.leaves(r)]
    res["L1_%s whole record"%part]=C.share(T,C.shown(t)[0])[0]
    first=next(i for i in range(len(L)) if (C.share(T,C.shown("\n".join(L[:i]))[0])[0] or 0)>.25) if part=="w4" else len(L)//8
    res["L1_%s cut where a quarter of the passages had been shown"%part if part=="w4" else "L1_%s first eighth of the record"%part]=C.share(T,C.shown("\n".join(L[:first]))[0])[0]
    half=re.sub(r'("type": ?"tool_result", ?"content": ?")((?:[^"\\]|\\.)*)"',lambda m:m[1]+m[2][:len(m[2])//2].rstrip("\\")+'"',t); res["L1_%s every result cut in half"%part]=C.share(T,C.shown(half)[0])[0]
a=C.rows_of((C.R/"review/accepted/W3_rows.jsonl").read_bytes()); res["accepted part 3 against the record of a run that saw only the writer's version"]=C.share([x for r in a for x in C.leaves(r)],C.shown(rec("rom_review_l1_w3_a1#e1"))[0])[0]
fin={r["decision_id"]:r for r in C.rows_of((C.R/"rows_v1_final.jsonl").read_bytes())}
for k in("a","b"):
    b=(C.SP.parent/O["rom_merged_close_lane_%s_a1#e1"%k]["brief"]).read_text(encoding="utf-8"); m=re.search(r"The rows are (.{5,900}?)\. Read each whole",b,re.S); ids=re.findall(r"W\d-\d{3}",m[1]) if m else []; s=C.shown(rec("rom_merged_close_lane_%s_a1#e1"%k))[0]
    q={i:C.share(list(C.leaves(fin[i])),s)[0] for i in ids if i in fin}; res["close lane %s: told to read whole"%k]={"passages":len(q),"shown whole":sum(v>=.99 for v in q.values()),"short":{"%s %s"%(i,fin[i]["span"]):v for i,v in q.items() if v<.99}}
    m2=re.search(r"every row graded low and every row a named question names:?(.{0,700})",b,re.S); low=sorted({i for i,r in fin.items() if r.get("confidence")=="low"}|set(re.findall(r"W\d-\d{3}",m2[1] if m2 else ""))); q={i:C.share(list(C.leaves(fin[i])),s)[0] for i in low if i in fin}; res["close lane %s: low or named"%k]={"%s %s"%(i,fin[i]["span"]):v for i,v in q.items()}
print(json.dumps(res,indent=1,ensure_ascii=False)); open("planted_failures.v1.json","w",encoding="utf-8",newline="\n").write(json.dumps(res,indent=1,ensure_ascii=False)+"\n")
