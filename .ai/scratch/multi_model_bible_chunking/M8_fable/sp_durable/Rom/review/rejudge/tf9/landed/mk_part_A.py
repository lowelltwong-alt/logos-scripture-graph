import json
def e(c,r,f,b,a,n,rr,t,ca,ev,v):
    return dict(c=c,record=r,field=f,before_false_or_short=b,after_true=a,nothing_true_lost=n,reads_right=rr,tier_right=t,checked_against=ca,evidence=ev,verdict=v)
F="the finding";S="a SOURCE line";W="witness lines"
ch=[
e("D001",0,"still_open","yes","yes","yes","yes","none",[F,S],"ROM-FE-PB-W1-08, status open, names W1-002 and W1-003 closings tiered EXTRACTED, including '1:15 ends the eagerness statement'.","confirm"),
e("D002",2,"still_open","yes","yes","yes","yes","none",[F,S],"ROM-FE-PB2-W1-02 and ROM-FE-PB-W1-08 are both 'status: open' and name W1-005 (PB-W1-08 also W1-006).","confirm"),
e("D003",3,"story","yes","yes","yes","no","none",[F],"Finding: queue 'left open' lists the 2:5/2:6 rival. The record's still_open still says 'Nothing on the boundary itself.'","refute"),
e("D004",4,"outcome","yes","yes","yes","yes","none",[F,S],"FX-W1-02 (row W1-010, first account): the 2:17 'named addressee' entry goes from (EXTRACTED) to (INFERRED).","confirm"),
e("D005",4,"story","yes","no","yes","no","none",[F],"'Still open:' gives two questions; still_open also has a third: notes giving a reading as recorded fact (ROM-FE-PB-W1-08, ROM-FE-PB-W2-04).","refute"),
e("D006",6,"still_open","yes","yes","yes","yes","none",[F,S],"LATE-25: 'W2-005 stays held' on 'family'; BB-02 names unit_type of W2-005 (catena); PB-W2-04 names W2-004's 'counter-question on God judging the world' (3:6).","confirm"),
e("D007",6,"outcome","yes","yes","yes","yes","none",[F,S],"corrections_in_order/4: '...citation ends with that verse (EXTRACTED)' becomes (INFERRED), from L1-W2-005 and L2-W2-005.","confirm"),
e("D008",6,"story","yes","yes","yes","yes","none",[F,W],"Position: join refused 'because Paul's own voice returns there' (3:19 RP Οἴδαμεν δὲ); still_open names the formula and section 3:1-20.","confirm"),
]
with open(__file__.replace("mk_part_A.py","part_A.json"),"w",encoding="utf-8",newline="") as fh:
    json.dump({"part":"A","files_read_whole":["TF9_A_witness.md","TF9_A_records.md"],"changes":ch},fh,ensure_ascii=False,indent=1); fh.write("\n")
