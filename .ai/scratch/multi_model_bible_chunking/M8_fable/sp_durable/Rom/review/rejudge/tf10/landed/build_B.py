import json
D="C:/Users/lowel/AppData/Local/Temp/claude/7d39b8f3c29da5d9/26cf239a-a933-471d-b666-1c084000cf2e/scratchpad/a5land/fx87/rom_confirm_TF10/"
W,F,S="witness lines","the finding","a SOURCE line"
def e(c,r,fld,bf,at,ntl,rr,tier,chk,ev,v):
    return {"c":c,"record":r,"field":fld,"before_false_or_short":bf,"after_true":at,"nothing_true_lost":ntl,"reads_right":rr,"tier_right":tier,"checked_against":chk,"evidence":ev,"verdict":v}
ch=[
e("D030",26,"rival","yes","yes","yes","yes","none",[W,F],"9:24 ends with ';' in RP and ';\u2014' in SBLGNT; 9:25 opens \u1f69\u03c2 in RP, \u1f61\u03c2 in SBLGNT. The rival field did not state this.","confirm"),
e("D031",26,"ruling/reason","no","yes","yes","no","yes",[W,S,F],"The field already gives the comparison clause reading back to 9:24; D032 adds the question mark. The appended sentence repeats both. KR5-02's faulted words ('unfinished sentence') are not in this field.","refute"),
e("D032",26,"ruling/reason","yes","yes","yes","yes","none",[W,F],"Both editions end 9:24 with a question mark; finding KR5-03: the claim was stated as fact and hid this.","confirm"),
e("D033",26,"story","no","yes","yes","yes","none",[W],"Punctuation join only; no finding faults the full stop. \u1f10\u03ba\u03ac\u03bb\u03b5\u03c3\u03b5\u03bd 9:24, \u039a\u03b1\u03bb\u03ad\u03c3\u03c9 9:25. Harmless, meaning unchanged.","confirm"),
e("D034",26,"story","yes","yes","yes","yes","none",[W,F],"9:24 closes on ';' in both; 9:25 quotes \u039a\u03b1\u03bb\u03ad\u03c3\u03c9; record rival: question gives way to quoted divine speech; first judge kept it on the plan.","confirm"),
e("D035",26,"story","yes","yes","yes","yes","none",[W,F,S],"Finding quotes the ruling's if-sentence reason (9:22 \u0395\u1f30 \u03b4\u1f72); LATE-26 (9:19) and BB-07 (potter image) open; record says no judge named grade or type.","confirm"),
e("D036",26,"still_open","yes","unsettled","yes","yes","none",[S,F],"LATE-26, BB-03, BB-07 open: verified. No SOURCE or finding shows the false note statement, the file KR_ROWS_2026-12-26_fix.json and its check, or the 2026-12-23 date.","unsettled"),
e("D037",26,"ruling/reason_written_by","yes","unsettled","yes","yes","none",[S,F],"Last sentence matches the KR5-02 proposal except its opening: verified. Missing: KR5-03 proposed wording ('word for word'), both dates, the second reader's check, the text put to Lowell.","unsettled"),
e("D038",27,"still_open","yes","yes","yes","yes","none",[S,F],"LATE-26 and BB-03 status open (change of addressee at 9:19); BB-07 open on W5-009 potter image. 'it' was ambiguous.","confirm"),
e("D039",32,"positions/1/view","yes","unsettled","yes","yes","none",[F],"Finding KR6-04 says 'one of the weakest'; AFTER says 'one of the two weakest'. No SOURCE line gives 'two'. The rest matches the findings.","unsettled"),
e("D040",32,"still_open","yes","unsettled","yes","yes","none",[S,F],"Verified: PB-W6-03 open; LATE-46 open; label at 11:21 in W6-009 refs. Missing: the rule that boundary fields may not change after readers, routed_items.v7.jsonl, the 2026-12-23 date.","unsettled"),
]
json.dump({"part":"B","files_read_whole":["TF10_B_witness.md","TF10_B_records.md"],"changes":ch},open(D+"part_B.json","w",encoding="utf-8",newline=""),ensure_ascii=False,indent=1)
a=json.load(open(D+"part_A.json",encoding="utf-8"))["changes"]
allc=a+ch
assert [x["c"] for x in allc]==["D%03d"%i for i in range(18,41)]
inputs=[{"file":f,"sha256":h,"matched":True} for f,h in [
("BRIEF_TF10.md","251ee17dc52a19c42d33dae332a9dea2b2cceb47be67f6d2f4b47981fcde0879"),
("REVIEWER_CONTINUATION_CONTRACT.v1.md","4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
("TF10_A_witness.md","2725893ca085fdb3801232d30f948b155a6348ad3c7f8b5faac06267c75d7d1c"),
("TF10_A_records.md","63aeaccefd7e26ff9351ed187d45d3c402e9762accbdacf506f716040ad39758"),
("TF10_B_witness.md","fb13f2c624d1a74d03b2dccbe3581fb6dabd2cbb9ca6799d178c22e38169003e"),
("TF10_B_records.md","14e20f4df3ab2118bae117cc0a36b674baaf35e8c54f2fd4d405cab9f1dc5c28")]]
defects=[{"c":"D031","what_is_wrong":"The appended sentence fixes nothing that was false or short in this field: it repeats the comparison-clause reason already given and the question-mark concession that D032 adds, after the line saying 'This is the judges' reason'.","evidence":"Record 26 ruling/reason: 'a clause of comparison ... that hangs on 9:24' and 'although both editions put a question mark at the end of 9:24' both occur twice.","smallest_repair":"Drop the D031 sentence; in D037 remove 'and the last sentence' and the clause about filling out its opening."}]
end=[
"D019: ROM-FE-LATE-01 speaks of 'manuscripts, or the manuscript readings' and also asks whether the apparatus names them; the AFTER words shorten this.",
"D020: record 19's story says 'The boundary was not in question here' and 'One remark is left', while still_open now also carries the grade question on the break before 7:7.",
"D024: pathemata and pascho are one verb family; 'no such stem string' is true of spelling only.",
"D026: that the plan itself records 8:16/8:17 as a rival rests on the finding's wording 'besides'; position 0 says only that the plan 'also records keeping 8:1-30 together'.",
"D028: 'its answer at 8:39' is a reading inside a parenthesis tagged MEASURED; the measured fact is where the separation stem stands.",
"D029: finding KR5-01 quotes the row's rejected-alternative text, not this record's ruling reason; check that 'this reason was thin' names the right text.",
"D032: 'The judges held that' while the first judge of this part kept the break.",
"D033: punctuation only; it answers no finding.",
"D038: words added later now sit under the label 'Added on 2026-12-22'.",
"D040: SBLGNT ends 11:24 with a full stop; only RP prints it as a question."]
json.dump({"inputs_verified":inputs,"changes":allc,"defects":defects,"for_the_end_review":end,"not_read_whole":[]},open(D+"confirm_tf10.json","w",encoding="utf-8",newline=""),ensure_ascii=False,indent=1)
from collections import Counter
print(Counter(x["verdict"] for x in allc),[x["c"] for x in allc if x["verdict"]!="confirm"])
for n in ("part_A.json","part_B.json","confirm_tf10.json"): assert b"\r" not in open(D+n,"rb").read()
