import json,sys
O=sys.argv[1]
def e(c,rec,field,b,a,l,r,t,chk,ev,v):
    return dict(c=c,record=rec,field=field,before_false_or_short=b,after_true=a,nothing_true_lost=l,reads_right=r,tier_right=t,checked_against=chk,evidence=ev,verdict=v)
F="the finding";W="witness lines";B="both"
RB="Findings carry ids only: reader model, date, 'word for word' and 'no judge wrote' are not in the papers. Missing: the reader's record-check file."
ch=[
e("C023",7,"story","yes","yes","yes","yes","none",W,"SBLGNT ends a sentence at 3:22 ('διαστολή.'), so 'one long sentence' was false.","confirm"),
e("C024",7,"story","yes","yes","yes","yes","none",F,"still_open: grade before 3:21 and confessional formula in 3:24-26.","confirm"),
e("C025",7,"story","no","yes","yes","yes","none",F,"Punctuation only (full stop to semicolon); meaning unchanged. Harmless.","confirm"),
e("C026",8,"ruling/reason","yes","yes","yes","yes","yes",B,"3:31 'Νόμον οὖν ... διὰ τῆς πίστεως'; 3:27 'νόμου πίστεως', 3:28 πίστει, 3:30 'διὰ τῆς πίστεως'; marked INFERRED.","confirm"),
e("C027",8,"still_open","yes","yes","yes","yes","none",F,"PB-W2-04 open lists W2-008's sentence under (EXTRACTED).","confirm"),
e("C028",8,"ruling/evidence","yes","yes","yes","yes","none",F,"Finding: labels and the 3:27 'then' were ruled in ruling_PB_W2.json.","confirm"),
e("C029",8,"story","yes","yes","yes","yes","none",F,"Ruling: no ruling chose on the merits; the plan's main break decided; writer also gave the parent seam.","confirm"),
e("C030",8,"story","no","yes","yes","yes","none",W,"Rephrasing only; 3:31 'ἀλλὰ νόμον ἱστῶμεν' is rendered correctly either way. Harmless.","confirm"),
e("C031",8,"ruling/reason_written_by","yes","unsettled","yes","yes","none",F,RB,"unsettled"),
e("C032",9,"ruling/reason","yes","yes","yes","yes","none",B,"4:9 'ἐπὶ τὴν περιτομήν, ἢ καὶ ἐπὶ τὴν ἀκροβυστίαν;' opens a new question; 4:9-12 apply it to circumcision.","confirm"),
e("C033",9,"still_open","yes","yes","yes","yes","none",F,"Finding: PB2-W3-05 left open on the same stale label.","confirm"),
e("C034",9,"ruling/reason_written_by","yes","unsettled","yes","yes","none",F,RB,"unsettled"),
e("C035",13,"ruling/reason","yes","no","yes","no","none",B,"'The main rival' is unqualified, but this record's rival and story give 5:12-17. 5:6-11 is the main rival for 5:9-5:11 only.","refute"),
e("C036",13,"ruling/reason","yes","yes","yes","yes","none",B,"5:14 ends 'τύπος τοῦ μέλλοντος'; 5:15 opens 'Ἀλλ’ οὐχ ὡς'; matches the writer's position.","confirm"),
e("C037",13,"escalation","yes","yes","yes","yes","none",F,"Finding: reviewers also sent up the 5:14 account and a wrong count at 5:17 (πολλῷ μᾶλλον twice).","confirm"),
e("C038",13,"story","yes","yes","yes","yes","none",F,"Positions: 5:15-21 or 5:12-21 alternative, and the 5:14 'as fact' objection; before_after says longer extent stays possible.","confirm"),
e("C039",13,"ruling/reason","yes","yes","yes","yes","none",B,"Finding quotes the ordered wording; both editions print a full stop ending 5:17.","confirm"),
e("C040",13,"story","no","yes","yes","yes","none",W,"Sentence join only; 5:18 'ὡς ... οὕτως καὶ' is correct. Harmless.","confirm"),
e("C041",13,"ruling/reason_written_by","yes","unsettled","yes","yes","none",F,"Count of three additions matches C035, C036, C039. "+RB,"unsettled"),
e("C042",14,"ruling/reason","yes","yes","yes","yes","yes",W,"6:5 'Εἰ γὰρ' ties back to 6:4; stated as INFERRED.","confirm"),
e("C043",14,"ruling/reason_written_by","yes","unsettled","yes","yes","none",F,RB,"unsettled"),
e("C044",15,"positions/1/view","yes","yes","yes","yes","none",F,"L1-W3-002 proposed 'the second person plural pronoun first stands at 6:11'.","confirm"),
e("C045",15,"story","yes","yes","yes","no","none",B,"Next sentence 'admitted that it opens with \"thus\"' now follows '6:12', so 'it' reads as 6:12; 6:12 opens 'Μὴ οὖν', 6:11 'Οὕτως'.","refute"),
e("C046",16,"story","yes","yes","yes","yes","none",B,"Finding quotes both reasons for medium_low; 6:15 repeats 'ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν' of 6:14.","confirm"),
]
json.dump(dict(part="C",reviewer="rom_kr_rows_confirm_a1",execution="rom_kr_rows_confirm_a1#e1",files_read_whole=["TF8_C_witness.md","TF8_C_records_02.md"],changes=ch,next_cursor="part D",
 for_the_end_review=["C025, C030, C040: punctuation or sentence-joining edits; BEFORE was not false.",
 "C029: 'The writer also held' follows a sentence about two writers.",
 "C032: 4:9 also repeats the reckoning words; the decline does not weigh this against the boss's shared-words rule quoted in the same reason.",
 "C037: the field now begins 'The reviewers also sent up' with nothing before it for 'also'.",
 "C042: 'a break here' follows sentences about 6:11."]),open(O+"/part_C.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(ch))
