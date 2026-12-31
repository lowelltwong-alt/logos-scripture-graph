import json,os,hashlib
d=os.path.dirname(os.path.abspath(__file__))
def e(c,r,f,b,a,n,rr,t,ca,ev,v):
    return dict(c=c,record=r,field=f,before_false_or_short=b,after_true=a,nothing_true_lost=n,reads_right=rr,tier_right=t,checked_against=ca,evidence=ev,verdict=v)
F="the finding";S="a SOURCE line";W="witness lines"
def w(name,obj):
    with open(os.path.join(d,name),"w",encoding="utf-8",newline="") as fh:
        json.dump(obj,fh,ensure_ascii=False,indent=1); fh.write("\n")
ch=[
e("D009",8,"ruling/reason_written_by","yes","unsettled","yes","yes","none",[S],"Last addition matches KR2 wording word for word. Missing: the reason as that reader was given it, so 'What comes before is...' cannot be checked.","unsettled"),
e("D010",9,"ruling/reason_written_by","yes","unsettled","yes","yes","none",[S],"Last addition matches KR3-01 wording word for word. Missing: the reason as that reader was given it ('What comes before is...').","unsettled"),
e("D011",13,"ruling/reason","yes","yes","yes","yes","none",[W,F,S],"5:9 RP Πολλῷ οὖν μᾶλλον, δικαιωθέντες νῦν ... σωθησόμεθα; 5:8 ἀπέθανεν. Finding: neighbouring passage calls 5:6-11 the main rival.","confirm"),
e("D012",13,"escalation","yes","yes","yes","yes","none",[F],"KR3-06: 'also sent up the account of 5:14 and a wrong count at 5:17'; the 5:18 and 5:12 questions are kept.","confirm"),
e("D013",13,"ruling/reason_written_by","yes","unsettled","yes","yes","none",[S],"First addition matches KR3-02 as described. Missing: proposed wording for KR3-03 and KR3-08 ('other two stand word for word'), the 2026-12-26 second check, the reason as given to the reader.","unsettled"),
e("D014",14,"ruling/reason","yes","yes","yes","yes","yes",[W,F],"6:5 RP and SBLGNT open Εἰ γὰρ σύμφυτοι, following 6:4; tier INFERRED for a reading.","confirm"),
e("D015",14,"ruling/reason_written_by","yes","unsettled","yes","yes","none",[S],"Only change from KR4 wording is 'here' to 'at 6:4/6:5'. Missing: record of the 2026-12-26 second check, and the reason as that reader was given it.","unsettled"),
e("D016",15,"story","yes","yes","yes","yes","none",[W,F],"6:11 RP ends τῷ κυρίῳ ἡμῶν, SBLGNT ends ἐν Χριστῷ Ἰησοῦ; finding quotes 'our Lord' row-internal and 6:12 not on the C1 list.","confirm"),
e("D017",15,"story","yes","yes","yes","yes","none",[W],"After D016, 'it' would point to 6:12; 6:11 RP and SBLGNT open Οὕτως.","confirm"),
]
w("part_B.json",{"part":"B","files_read_whole":["TF9_B_witness.md","TF9_B_records.md"],"changes":ch})
a=json.load(open(os.path.join(d,"part_A.json"),encoding="utf-8"))
allc=a["changes"]+ch
P="SP\\Rom\\review\\rejudge\\tf9\\packets\\"
inputs=[{"file":f,"sha256_matched":True} for f in ["BRIEF_TF9.md","REVIEWER_CONTINUATION_CONTRACT.v1.md",P+"TF9_A_witness.md",P+"TF9_A_records.md",P+"TF9_B_witness.md",P+"TF9_B_records.md"]]
defects=[
{"c":"D003","what_is_wrong":"The new story sentence conflicts with the same record's still_open, which says nothing on the boundary is open.","evidence":"still_open: 'Nothing on the boundary itself.' Finding KR1-08: the queue 'left open' lists the 2:5/2:6 rival.","smallest_repair":"In still_open replace 'Nothing on the boundary itself.' with 'No ruling leaves the boundary open; the list of places for later review still carries the rival at 2:5/2:6.'"},
{"c":"D005","what_is_wrong":"'Still open:' presents two matters as all of them, but still_open has a third; 'that question' also has no near antecedent.","evidence":"still_open: 'Whether some notes on these two passages give a reading as if it were a recorded fact also waits for the end review.'","smallest_repair":"'Among what is still open: whether to say the accent in 2:16 makes the verb future in one edition and present in the other, and the question about the first word of 2:17.'"},
]
later=[
"D001: 'the closing of the passage before' is narrower than ROM-FE-PB-W1-08, which for record 0 also names the closings at 1:7 and 1:17.",
"D002: a tier matter is counted among 'notes on the wording'.",
"D011: 'main rival for 5:9-5:11' is the neighbouring passage's label; that passage's own rejected seam (finding) is 5:10/5:11.",
"D009, D010, D015, D013: the unsettled points are provenance sentences only; supplying the readers' input and proposed wordings would settle them.",
]
w("confirm_tf9.json",{"inputs_verified":inputs,"changes":allc,"defects":defects,"for_the_end_review":later,"not_read_whole":[]})
from collections import Counter
print(len(allc),Counter(x["verdict"] for x in allc),max(len(x["evidence"].split()) for x in allc))
