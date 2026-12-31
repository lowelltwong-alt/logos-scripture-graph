import json,sys
O=sys.argv[1]
def e(c,rec,field,b,a,l,r,t,chk,ev,v):
    return dict(c=c,record=rec,field=field,before_false_or_short=b,after_true=a,nothing_true_lost=l,reads_right=r,tier_right=t,checked_against=chk,evidence=ev,verdict=v)
F="the finding";W="witness lines";B="both"
ch=[
e("C067",27,"still_open","yes","unsettled","yes","yes","none",F,"First two sentences fit KR1-05. No finding says the BB-07 note 'takes for granted scriptural wording'. Missing: ROM-FE-BB-07 text.","unsettled"),
e("C068",27,"story","yes","yes","yes","yes","none",B,"9:22 opens 'Εἰ δὲ' with no main clause in sight; reviewer called it a reading.","confirm"),
e("C069",28,"still_open","yes","yes","yes","yes","none",F,"Lowell decided 9:24/9:25, not 10:1; 10:1 question stays open.","confirm"),
e("C070",32,"escalation","yes","yes","yes","yes","none",F,"First reviewer put 'may prefer one row 11:16-11:24' to the boss; no ruling answered.","confirm"),
e("C071",32,"story","yes","yes","yes","yes","none",F,"Same quoted doubt; no answer from the part judge.","confirm"),
e("C072",32,"positions/2/view","yes","yes","yes","yes","none",F,"Judge was told among open doubts; no answer on 11:22.","confirm"),
e("C073",32,"positions/1/view","yes","yes","yes","yes","none",F,"Record 33 position and escalation give all three points, including 'one of the two weakest'.","confirm"),
e("C074",32,"still_open","yes","unsettled","yes","yes","none",F,"PB-W6-03 matches. Unchecked: the false '11:21 close' label, the field-change rule, ROM-FE-LATE-46, changes 'made here'.","unsettled"),
e("C075",33,"still_open","yes","yes","yes","no","none",F,"The field now runs '2026-12-22.Whether': the space after the new sentence was lost.","refute"),
e("C076",33,"still_open","yes","yes","yes","yes","none",F,"Lowell's 2026-12-22 decision was the 11:21/11:22 break.","confirm"),
e("C077",33,"positions/0/view","yes","no","yes","no","none",F,"Seam 11:10/11:11 is the end edge of 11:5-10, and this same view opens at 11:11. It is also an editor's note inside the writer's view.","refute"),
e("C078",33,"story","yes","yes","yes","yes","none",B,"11:13 'γὰρ' (RP), 'δὲ' (SBLGNT); 11:15 restates 11:12; ruling: upheld in part.","confirm"),
e("C079",33,"positions/2/view","yes","yes","yes","yes","none",F,"L2-W6-004: first ground carries the rejection; only the second was contested.","confirm"),
e("C080",33,"story","yes","unsettled","yes","yes","none",B,"11:5 'Οὕτως οὖν καὶ ἐν τῷ νῦν καιρῷ'. Finding gives only the grade, not why. Missing: the 11:5-10 row's own notes.","unsettled"),
e("C081",33,"story","no","yes","yes","yes","none",F,"Sentence join only. Harmless.","confirm"),
e("C082",33,"story","no","yes","yes","yes","none",F,"Punctuation only. Harmless.","confirm"),
e("C083",35,"outcome","yes","yes","yes","yes","none",F,"Finding names three further corrections.","confirm"),
e("C084",35,"before_after","yes","yes","yes","yes","none",F,"Same as C083.","confirm"),
e("C085",35,"story","yes","yes","yes","yes","none",F,"Record positions: both reviewers showed the claim false.","confirm"),
e("C086",35,"story","yes","yes","yes","yes","none",B,"12:13 participles, 12:14 'Εὐλογεῖτε'; matches the writer's two reasons.","confirm"),
]
json.dump(dict(part="E",reviewer="rom_kr_rows_confirm_a1",execution="rom_kr_rows_confirm_a1#e1",files_read_whole=["TF8_E_witness.md","TF8_E_records_04.md"],changes=ch,next_cursor="part F",
 for_the_end_review=["C067: the old closing sentence on 9:19-29 now follows the new open-note sentence instead of the decision it states.",
 "C073: 'Raised no formal objection' would be clearer as 'to the break': record 33 has the same reviewer objecting at 11:24.",
 "C075: LATE-18 and the writer's sending of the question drop out of record 33 (record 32 keeps them).",
 "C081, C082: punctuation only.",
 "C085: 'the second' has no first reviewer named before it."]),open(O+"/part_E.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(ch))
