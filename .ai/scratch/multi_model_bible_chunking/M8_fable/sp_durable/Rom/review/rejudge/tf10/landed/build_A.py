import json
W,F,S="witness lines","the finding","a SOURCE line"
def e(c,r,fld,bf,at,ntl,rr,tier,chk,ev,v):
    return {"c":c,"record":r,"field":fld,"before_false_or_short":bf,"after_true":at,"nothing_true_lost":ntl,"reads_right":rr,"tier_right":tier,"checked_against":chk,"evidence":ev,"verdict":v}
ch=[
e("D018",18,"story","yes","yes","yes","yes","none",[W,F],"Finding: rival field records 7:13/7:14, rejected for the causal particle. 7:14 opens Οἴδαμεν γὰρ; 7:13 carries the question and answer; the story told only 7:24/7:25.","confirm"),
e("D019",18,"still_open","yes","yes","yes","yes","none",[S,F],"ROM-FE-LATE-01: W5-002 and W4-007 say manuscripts or readings behind the signs are not staged; apparatus staged, closed to lanes; status open.","confirm"),
e("D020",19,"still_open","yes","yes","yes","yes","none",[F],"Finding quotes record 7:7-8:1: whether the plan's grade for the break before 7:7 may stand, nothing on the closing-sign list in the verse before, ROM-FE-TB-01.","confirm"),
e("D021",20,"story","yes","yes","yes","yes","none",[W,F],"Finding: writer's 'Rejected: 8:12 is a cal_no_onset verse and 8:11 closes on no listed closure kind', then the two reasons; three in all.","confirm"),
e("D022",20,"story","yes","yes","yes","yes","none",[W,F],"8:9 Ὑμεῖς δὲ begins direct address; 8:15 ἐλάβετε continues it after 8:13, so 'up to 8:13' was wrong.","confirm"),
e("D023",20,"positions/0/view","yes","yes","yes","yes","none",[F],"Finding quotes the writer's first reason: 8:12 is cal_no_onset and 8:11 closes on no listed closure kind; the other two reasons are kept.","confirm"),
e("D024",21,"story","yes","yes","yes","yes","none",[W,S,F],"8:17 συνδοξασθῶμεν / 8:18 δόξαν share δοξ-; συμπάσχομεν / παθήματα share no stem string. Ruling quoted in record says the same.","confirm"),
e("D025",21,"story","yes","yes","yes","yes","none",[F],"Ruling: 'The break stayed because the plan sets it, and the grade stayed under the ceiling that the plan's doubtful grade puts on it.'","confirm"),
e("D026",21,"still_open","yes","yes","yes","yes","none",[F],"Finding: 'the plan records keeping 8:1-30 together as a rival besides 8:16/8:17'; the condition test would not settle whether 8:1-30 is one parent.","confirm"),
e("D027",21,"positions/2/view","yes","yes","yes","yes","none",[W,S],"L2-W4-007: stem list 'nowhere in 8:4-8:13' omits the son stem at 8:3; 8:3 τὸν ἑαυτοῦ υἱὸν in both editions.","confirm"),
e("D028",24,"ruling/reason","yes","yes","yes","yes","yes",[W,S],"ὑπὲρ ἡμῶν at 8:31, 8:32, 8:34, not 8:35-39; χωρίσει 8:35, χωρίσαι 8:39; W5-004 'Rejected narrowly'; LATE-16 'No ruling answers it', open.","confirm"),
e("D029",24,"ruling/reason_written_by","yes","unsettled","yes","yes","none",[S,F],"SOURCE gives only KR5, claude-sonnet-5-6, rom_record_kr5_a1 and its one sentence. Missing: the dates 2026-12-23 and 2026-12-26, the coordinating session's authorship, the second reader's check, the text that reader saw.","unsettled"),
]
json.dump({"part":"A","files_read_whole":["TF10_A_witness.md","TF10_A_records.md"],"changes":ch},open("C:/Users/lowel/AppData/Local/Temp/claude/7d39b8f3c29da5d9/26cf239a-a933-471d-b666-1c084000cf2e/scratchpad/a5land/fx87/rom_confirm_TF10/part_A.json","w",encoding="utf-8",newline=""),ensure_ascii=False,indent=1)
