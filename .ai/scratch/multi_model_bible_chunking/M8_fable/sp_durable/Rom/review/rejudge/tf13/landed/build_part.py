import json
OUT='C:/Users/lowel/AppData/Local/Temp/claude/7d39b8f3c29da5d9/26cf239a-a933-471d-b666-1c084000cf2e/scratchpad/a5land/fx87/rom_confirm_TF13'
def e(c,record,field,bf,at,nl,rr,tier,against,ev,verdict):
    assert len(ev.split())<=50,(c,len(ev.split()))
    return dict(c=c,record=record,field=field,before_false_or_short=bf,after_true=at,nothing_true_lost=nl,reads_right=rr,tier_right=tier,checked_against=against,evidence=ev,verdict=verdict)
W,F,S="witness lines","the finding","a SOURCE line"
ch=[
 e("D074",32,"still_open","yes","unsettled","yes","yes","none",[F,S],
   "KR5/KR6 ran 2026-12-23; ROM-FE-PB-W6-03 open; 11:21 label, field rule, ROM-FE-LATE-46 match. Unchecked: \"made here except one\"; no list of everything KR5/KR6 asked. SOURCE only says KR6's \"one more\" is unchanged.","unsettled"),
 e("D075",33,"still_open","yes","yes","yes","yes","none",[F,S],
   "Lowell 2026-12-22 took out 11:21/22; ROM-FE-LATE-18: \"writer sent this to the final review\". Removed grade survives in story; removed test belonged to the settled question. \"added on 2026-12-14\" is unchanged BEFORE text.","confirm"),
 e("D076",45,"ruling/reason","yes","yes","yes","yes","yes",[W,F,S],
   "15:33 and 16:20 begin Ὁ δὲ θεὸς τῆς εἰρήνης; 15:33 has no verb; 16:20 συντρίψει is future. SOURCE script count: only those two places, so MEASURED fits.","confirm"),
 e("D077",45,"ruling/reason_written_by","yes","unsettled","yes","yes","none",[S],
   "KR8 wording, model, date, tag-only difference and prior reason match. Unchecked: \"after counting the words\"; the count SOURCE names no counter or time; the 02:12 log line mentions wording changes, not a count.","unsettled"),
]
def put(n,o):
    with open(OUT+"/"+n,"w",encoding="utf-8",newline="") as f:
        f.write(json.dumps(o,ensure_ascii=False,indent=1)+"\n")
put("part_A.json",{"part":"A","files_read_whole":["TF13_A_witness.md","TF13_A_records.md"],"changes":ch})
