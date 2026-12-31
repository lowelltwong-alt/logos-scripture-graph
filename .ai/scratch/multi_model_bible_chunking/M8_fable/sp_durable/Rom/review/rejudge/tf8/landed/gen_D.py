import json,sys
O=sys.argv[1]
def e(c,rec,field,b,a,l,r,t,chk,ev,v):
    return dict(c=c,record=rec,field=field,before_false_or_short=b,after_true=a,nothing_true_lost=l,reads_right=r,tier_right=t,checked_against=chk,evidence=ev,verdict=v)
F="the finding";W="witness lines";B="both"
ch=[
e("C047",18,"story","yes","yes","yes","yes","none",B,"Rival field has 7:13/7:14; 7:14 opens 'Οἴδαμεν γὰρ'; finding gives that as the rejection ground.","confirm"),
e("C048",18,"still_open","yes","unsettled","yes","yes","none",F,"Finding gives only 'left open [ROM-FE-LATE-01]'. Missing: that item's text (W4-007, W5-002, unstaged manuscripts, closed apparatus).","unsettled"),
e("C049",19,"still_open","yes","yes","yes","yes","none",F,"Matches the quoted group record on ROM-FE-TB-01.","confirm"),
e("C050",20,"story","yes","yes","yes","yes","none",B,"Finding: two facts on 8:11/8:12 plus the two reasons already told; 8:12 opens 'Ἄρα οὖν'.","confirm"),
e("C051",20,"story","yes","yes","yes","yes","none",W,"8:15 'ἐλάβετε' still addresses the readers, so 'up to 8:13' was false; 8:9 'Ὑμεῖς δὲ' opens address.","confirm"),
e("C052",20,"positions/0/view","yes","yes","yes","yes","none",F,"Writer's first rejection ground (cal_no_onset; 8:11 no listed closure) is now told.","confirm"),
e("C053",21,"story","yes","yes","yes","yes","none",B,"δόξαν / συνδοξασθῶμεν share δοξ; παθήματα / συμπάσχομεν share no such string; ruling says the same.","confirm"),
e("C054",21,"story","yes","yes","yes","yes","none",F,"Ruling: break stayed because the plan sets it; grade under the plan ceiling.","confirm"),
e("C055",21,"still_open","yes","yes","yes","yes","none",F,"Finding: plan records keeping 8:1-30 together as a rival besides 8:16/8:17.","confirm"),
e("C056",21,"positions/2/view","yes","unsettled","yes","yes","none",F,"υἱὸν at 8:3 is right. Finding does not say the first account's count 'had not mentioned' it. Missing: note L2-W4-007 and that count's wording.","unsettled"),
e("C057",24,"ruling/reason","yes","no","yes","no","no",B,"Finding says nothing in the source defeats rival (a); still_open says nobody ruled. MEASURED sits on a reading ('court answers end'). '(a)' is undefined in this record.","refute"),
e("C058",24,"ruling/reason_written_by","yes","unsettled","yes","yes","none",F,"Reader model, date, 'word for word', 'no judge wrote' are not in the papers.","unsettled"),
e("C059",26,"rival","yes","yes","yes","yes","none",B,"9:24 ends ';' (RP) and ';—' (SBLGNT); 9:25 'Ὡς' (RP), 'ὡς' (SBLGNT).","confirm"),
e("C060",26,"ruling/reason","no","yes","yes","no","yes",B,"'Rejected because' has no subject: the reason field names no rival, and it follows 'Lowell gave ... no reason of Lowell's own'.","refute"),
e("C061",26,"ruling/reason","yes","yes","yes","yes","none",B,"Both editions end 9:24 with a question mark; the sentence is now attributed to the judges.","confirm"),
e("C062",26,"story","no","yes","yes","yes","none",F,"Sentence join only. Harmless.","confirm"),
e("C063",26,"story","yes","yes","yes","yes","none",B,"Question closes at 9:24; rival: quoted divine speech at 9:25; first judge's ground was the plan.","confirm"),
e("C064",26,"story","yes","yes","yes","yes","none",F,"Ruling reason gives the unfinished if-sentence; open items match still_open.","confirm"),
e("C065",26,"still_open","yes","unsettled","yes","yes","none",F,"LATE-26 wording matches. Unchecked: changes 'made here', the false note and fix file, BB-03's subject, BB-07 'takes for granted scriptural wording'.","unsettled"),
e("C066",26,"ruling/reason_written_by","yes","unsettled","yes","yes","none",F,"Which words are new fits C060/C061; reader model, date and 'no judge wrote' are not in the papers.","unsettled"),
]
json.dump(dict(part="D",reviewer="rom_kr_rows_confirm_a1",execution="rom_kr_rows_confirm_a1#e1",files_read_whole=["TF8_D_witness.md","TF8_D_records_03.md"],changes=ch,next_cursor="part E",
 for_the_end_review=["C048: 'what they say about the manuscripts behind SBLGNT's signs not being staged' is hard to read.",
 "C050/C052: the plan is said to record the 8:12 rival while its working rule bars a start there.",
 "C059: 'the two rows' follows the second rival; naming 9:19-24 and 9:25-29 would be clearer.",
 "C062: punctuation only.",
 "C066: 'The judges held that' is also new wording, not listed as the reader's."]),open(O+"/part_D.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(ch))
