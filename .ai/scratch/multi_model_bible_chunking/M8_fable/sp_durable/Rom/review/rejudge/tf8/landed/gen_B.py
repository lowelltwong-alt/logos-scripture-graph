import json,sys
O=sys.argv[1]
def e(c,rec,field,b,a,l,r,t,chk,ev,v):
    return dict(c=c,record=rec,field=field,before_false_or_short=b,after_true=a,nothing_true_lost=l,reads_right=r,tier_right=t,checked_against=chk,evidence=ev,verdict=v)
F="the finding";W="witness lines";B="both"
ch=[
e("C001",0,"still_open","yes","unsettled","yes","yes","none",F,"Finding: PB-W1-08 open, names W1-002 and W1-003 'for closings tiered EXTRACTED'; it never says 'the closing of the passage before'. Missing: the item's text.","unsettled"),
e("C002",1,"story","yes","yes","yes","yes","none",B,"1:24 opens 'Διὸ καὶ' (RP), 'Διὸ' (SBLGNT): Therefore; finding says the writer recorded that link against the close.","confirm"),
e("C003",1,"story","yes","yes","yes","yes","none",B,"Close has its own recorded doubt, so 'the doubtful end' was wrong; 1:18 opens with γὰρ.","confirm"),
e("C004",2,"story","yes","yes","yes","yes","none",W,"1:25 ends 'Ἀμήν'; 1:26 'Διὰ τοῦτο παρέδωκεν αὐτοὺς ὁ θεὸς'; same verb at 1:24 and 1:28.","confirm"),
e("C005",2,"still_open","yes","unsettled","yes","yes","none",F,"Both items open per finding, phrase quoted for PB2-W1-02; finding gives no subject for PB-W1-08, so 'closing of the passage before' cannot be checked.","unsettled"),
e("C006",3,"story","yes","yes","yes","yes","none",F,"Finding: specialist-review queue under W1-008 leaves the 2:5/2:6 rival 'left open'; 'no doubt was sent on' was false.","confirm"),
e("C007",4,"story","yes","yes","yes","yes","none",B,"2:16 RP κρινεῖ, SBLGNT ⸀κρίνει; names reversed; still_open shows tense question open (PB2-W1-05).","confirm"),
e("C008",4,"still_open","yes","yes","yes","yes","none",F,"Finding: PB-W1-08 and PB-W2-04 open, naming notes on these passages whose tier labels are to be swept.","confirm"),
e("C009",4,"outcome","yes","unsettled","yes","yes","none",F,"Finding confirms the 2:17 address label went to INFERRED, but does not say it was in the first account. Missing: which row carried that label.","unsettled"),
e("C010",4,"ruling/evidence","yes","yes","yes","yes","none",F,"Finding: the order of names in the second account was ruled on in ruling_PB_W2.json.","confirm"),
e("C011",4,"story","yes","yes","yes","yes","none",B,"Matches still_open: tense of 2:16 (κρινεῖ/κρίνει) and first word of 2:17.","confirm"),
e("C012",5,"story","yes","yes","yes","yes","none",W,"3:2 'Πολὺ κατὰ πάντα τρόπον' answers 3:1; 3:3 asks again; 3:4 'Μὴ γένοιτο ... θεὸς ἀληθής'.","confirm"),
e("C013",5,"positions/0/view","yes","yes","yes","yes","none",W,"3:4 δικαιωθῇς and 3:5 δικαιοσύνην share a root, not a word.","confirm"),
e("C014",5,"positions/2/view","yes","yes","yes","yes","none",F,"Finding: both reviewers (L1-W2-004, L2-W2-004) objected that the 3:4 quotation end was marked EXTRACTED.","confirm"),
e("C015",5,"story","yes","yes","yes","yes","none",F,"still_open: whether the plan's grade for the break before 3:1 may stand.","confirm"),
e("C016",6,"story","yes","yes","yes","yes","none",W,"3:10 opens 'καθὼς γέγραπται'; quotations run to 3:18: nine verses.","confirm"),
e("C017",6,"still_open","yes","yes","yes","yes","none",F,"Finding: writer's account grades the 3:8/3:9 parent seam C, so 'strong grades' did not fit 3:9.","confirm"),
e("C018",6,"still_open","yes","unsettled","yes","yes","none",F,"LATE-25 hold on 3:9-18 matches. Finding only says BB-02 and PB-W2-04 'name these passages': 'unit type' and 'note on 3:5-8' are not in the papers.","unsettled"),
e("C019",6,"rival","yes","yes","yes","yes","none",B,"Finding quotes the writer's rival 3:6/3:7; 3:7 turns to first person (ἐμῷ), 3:8 reports slander.","confirm"),
e("C020",6,"outcome","yes","unsettled","yes","yes","none",F,"Finding says the part boss ruled on the 3:4 label (L1/L2-W2-005) but not what the ruling did. Missing: the ruling's result / new label.","unsettled"),
e("C021",6,"story","yes","yes","yes","yes","none",F,"Positions quote the 3:19 rival and its refusal; still_open names PB-W2-01 (formula) and the unruled 3:1-20.","confirm"),
e("C022",6,"story","no","yes","yes","yes","none",F,"Punctuation only (full stop to semicolon); meaning unchanged, BEFORE was not false. Harmless.","confirm"),
]
json.dump(dict(part="B",reviewer="rom_kr_rows_confirm_a1",execution="rom_kr_rows_confirm_a1#e1",files_read_whole=["TF8_B_witness.md","TF8_B_records_01.md"],changes=ch,next_cursor="part C",
 for_the_end_review=["C006: 'The lists of places' (plural) where the finding names one queue; the story also sits beside still_open 'Nothing on the boundary itself'.",
 "C007+C011 (record 4 story): the 2:16 tense question is now stated twice in one paragraph.",
 "C021 (record 6 story): 'Still open' names two items only; still_open also lists the 3:9 grade question and the 3:9-18 hold.",
 "C022: punctuation-only change."]),open(O+"/part_B.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(ch))
