"""Draft of the wording corrections about 'blind' and about agreement in Romans, and the list of shown-only breaks. Reads the closed record, writes only here.
Every old text is checked against the file: it must stand there exactly as often as said, and the new text nowhere."""
from seen import *
import hashlib
H=lambda b:hashlib.sha256(b).hexdigest(); RID="deliverables/disputes/"
DIV="One division of the whole book was made without our passages: the plan's second checker divided it before seeing the plan. It stands in c2_independent_reading.json, with 61 boundaries; 55 of our 85 are among them. It was not free of hints: its instructions showed 10 of our boundaries as edges of verse ranges, and the Byzantine edition's paragraph marks stood beside the text. Without those 10 it has 47 of 75. Of the 45 for which it had been shown nothing, it has 21."
E=[
("ROM-CW-12","The one real division, with its counts, in place of 'blind division'; and what a reviewer's silence means",[("disputes.json",1)],
 "A blind division of the whole book does exist. The plan's second checker made it before seeing the plan; it stands in c2_independent_reading.json, with 61 boundaries.",
 "A reviewer who raised nothing about a boundary had been shown it, so that silence is a check and not a second finding of the same boundary. "+DIV,
 "through gen_disputes_rom.py: add a new correction to record_corrections.v1.json. The earlier entry (DTR-09) stays, as history"),
("ROM-CW-13","The same limit for readers of the dispute report",[(RID+"ROMANS_DISPUTES.v1.md",1)],
 "- All of these models come from one provider. When they agree, that is one voice and not several independent witnesses.",
 "- All of these models come from one provider. When they agree, that is one voice and not several independent witnesses.\n- The two reviewers were given the writer's passages and asked for objections. They did not divide the text themselves. Where an\n  entry says that a reviewer raised nothing, the boundary passed a check; it was not found a second time.",
 "through render_disputes.py"),
("ROM-CW-14","9:5/9:6 (which had been shown to every reader): 'agreed' reads as support for the break",[("disputes.json",1),(RID+"disputes_data.v1.jsonl",1),(RID+"ROMANS_DISPUTES.v1.md",1)],
 "Both reviewers looked at this place and agreed with that handling; neither objected to the boundary.",
 "Both reviewers were given this boundary and checked how the amen is handled; neither objected to either.",
 "through the authored text and both generators"),
("ROM-CW-15","11:1-11:4: 'neither reviewer objected' stands as a reason for not sending the question up",[("disputes.json",1)],
 "and neither reviewer objected. On the start,",
 "and neither reviewer, given the passage and asked for objections, raised one. On the start,",
 "as ROM-CW-12"),
("ROM-CW-16","Scholar record: the one division",[("scholar_record/book_params.v1.json",1),("scholar_record/ROM_SCHOLAR_RECORD.v1.md",1)],
 "one whole blind division of the letter; it is named here and not quoted",
 "one division of the whole letter, made before its maker saw the plan, though its instructions and an edition's paragraph marks had shown it some of the boundaries; it is named here and not quoted",
 "change the parameter, then run gen_scholar_record.py"),
("ROM-CW-17","Scholar record: what 'blind' means in the instructions it quotes. The quotation stays as it is",[("scholar_record/ROM_SCHOLAR_RECORD.v1.md",2),("scholar_record/gen_scholar_record.py",1)],
 "How the two readings were told to differ is stated in the instructions given to them:",
 "Both readings were given the drafted passages and asked for objections; neither divided the text itself. Where the instructions say blind, they mean that neither reading saw the other. How the two readings were told to differ is stated in the instructions given to them:",
 "in gen_scholar_record.py, then run it"),
("ROM-CW-18","Feed files: what 'blind lane' means there",[("deliverables/README.md",1)],
 "means that exactly one blind lane raised a defect on the unit.",
 "means that exactly one of the two review lanes raised a defect on the unit. Both were given the passages;\n  where a field or note calls them blind, it means that neither saw the other's work.",
 "by hand: the file has no generator"),
("ROM-CW-19","Feed files, the note on 86 records",[("deliverables/Rom_atlas_dimensions.v1.jsonl",86)],
 "the blind lanes write findings (a defect or a concern), not a verdict per row; both lanes read every row of a part, so no finding means read and not questioned",
 "the review lanes write findings (a defect or a concern), not a verdict per row; both were given every row of a part, so no finding means read and not questioned, never found a second time",
 "in gen_atlas_rows.py, then run it"),
("ROM-CW-20","Feed files, a second note on the same 86 records",[("deliverables/Rom_atlas_dimensions.v1.jsonl",86),("deliverables/gen_atlas_rows.py",1)],
 "findings of either blind lane that the first part ruling did not dismiss","findings of either review lane that the first part ruling did not dismiss","in gen_atlas_rows.py, then run it"),
("ROM-CW-21","Sidecar rule on 52 records",[("deliverables/Rom_sidecar_derivation.v1.jsonl",52),("deliverables/gen_sidecars.py",1)],
 "where one blind lane alone raised a defect","where one review lane alone raised a defect","in gen_sidecars.py, then run it"),
("ROM-CW-22","Three sidecar records: 8:26-27, 8:31-34, 9:19-24",[("sidecar_src_rom.jsonl",3),("fable_end_review/Rom_fable_end_packet.v1.json",3),("decision_trail/index/decision_index_Rom.v1.jsonl",3)],
 "the two blind lanes ","the two review lanes ","in the sidecar source; the packet and the index are then built again"),
("ROM-CW-23","Method proposal: when recurring questions are gathered",[("deliverables/method_change_proposals.Rom.adjudicated.jsonl",1)],
 "When the blind lanes have landed","When the two review lanes have landed","through gen_proposals_adjudicated.py"),
("ROM-CW-24","Method proposal: who had the word layer",[("deliverables/method_change_proposals.Rom.adjudicated.jsonl",1)],
 "given to one of two blind lenses","given to one of the two reviewers","through gen_proposals_adjudicated.py"),
("ROM-CW-25","Closing evidence, item 25",[("close/close_evidence.v1.json",1),("close/gen_close_evidence_rom.py",1)],
 "two blind lenses read every part before the BOSS ruled","two reviewers, neither of whom saw the other's work, were given every part's passages and checked them before the BOSS ruled","in gen_close_evidence_rom.py, then run it"),
]
out=[]; dig={}
for i,what,fs,old,new,how in E:
    for f,n in fs:
        t=rd(f); k=t.count(old); assert k==n,(i,f,k,n); assert t.count(new)==0,(i,f)
        dig[f]=H(open(os.path.join(B,f),"rb").read())
    allf=[f for f in FFILES if f not in dict(fs) and old in rd(f)] if (FFILES:=[os.path.relpath(p,B).replace("\\","/") for d in("","decision_trail","decision_trail/index","scholar_record","deliverables","deliverables/disputes","fable_end_review","close","review/coverage") for p in glob.glob(os.path.join(B,d,"*.*")) if p.endswith((".json",".jsonl",".md",".py")) and ".pre_" not in p]) else []
    out.append({"id":i,"what":what,"files":[{"path":f,"times":n,"sha256":dig[f]} for f,n in fs],"also_in_and_left":allf,"old":old,"new":new,"how":how,"status":"waits for Lowell's yes to item 4; nothing applied","proposed_by":"the Romans session, wording not read by a second reader"})
    print(i,[(f.split("/")[-1],n) for f,n in fs],"also in:",allf)
wr=lambda n,t:open("draft/"+n,"wb").write(t.encode())
wr("blind_and_agreement_corrections.v1.jsonl","".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out))
# the 23
J=json.load(open("rom_breaks_shown.v1.json",encoding="utf-8"))["joins"]; g=json.load(open("c2_shown.json"))
brief=rd("phase0_lanes/BRIEF_C2.md"); SS=rd("book_strategy_Rom.md"); PL=rd("strategy_plan_Rom.json"); T=[]
def where(t,v):
    p=V[at[v]-1]; r=[]
    for m in list(SEAM.finditer(t))+list(RANGE.finditer(t)):
        if m.re is SEAM: ok=m[2]==v
        else: a="%s:%s"%(m[1],m[2]); b="%s:%s"%(m[3] or m[1],m[4]); ok=a in at and b in at and at[b]>at[a] and (a==v or b==p)
        if ok and m[0].strip() not in r: r.append(m[0].strip())
    return r
for x in J:
    if x["class"][0] not in "24": continue
    v=x["join"].split("/")[1]; two=x["class"][0]=="2"; wb=where(brief,v); ws=where(SS,v); wp=where(PL,v); assert (wb if two else ws or wp),(v)
    T.append({"break":x["join"],"passage_it_opens":x["passage"],"confidence":x["confidence"],"plan_part_seam":x["part_seam_of_the_plan"],"drawn_by":"the plan, the plan's second checker and the writer" if two else ("the judge of part 9, after a reviewer named it" if v=="16:20" else "the writer"),"shown_in":({"the checker's instructions":wb} if two else {"the plan":list(dict.fromkeys(ws+wp))[:6]}),"RP_paragraph_mark":x["RP_paragraph_mark"],"SBLGNT_capital":x["SBLGNT_capital"]})
assert len(T)==23
item={"id":"ROM-FE-LATE-19 (proposed number)","book":"Rom","from":"the count of what each reader had been shown, 2026-12-21","ruling":None,"what":"23 of the 85 breaks were drawn only by workers who had been shown them as a break or as the edge of a verse range. Does the text by itself carry each of them?","why":"No one found these breaks without having been shown them. That does not make them wrong: most were shown as the edge of a range named for another reason. The 8 at the plan's part seams were drawn by the plan's second checker after its instructions had shown them; it did not draw the other 15.","breaks":T,"status":"draft; not in routed_items","tier":"MEASURED (the counts and where shown); INFERRED (the question as put)"}
wr("shown_only_breaks.v1.json",json.dumps(item,ensure_ascii=False,indent=1)+"\n")
for x in T: print(x["break"],x["passage_it_opens"],x["confidence"],x["shown_in"])
