import json,sys,hashlib
idx,out=sys.argv[1],sys.argv[2]
S="python -B SP\\campaign\\decision_index\\show_decision.py --index SP\\Acts\\decision_trail\\index\\decision_index_Acts.v1.jsonl "
d={"schema":"m8_find_test.v1","book":"Acts","lane":"FT1","reviewer_model":"claude-sonnet-5-6",
"index_sha256":hashlib.sha256(open(idx,'rb').read()).hexdigest(),
"rows_sha256":"7072d9c1cd0585e84dc7e0c790e8e9edb1a14397b472f59117f3c1c28873ceac",
"disputes_sha256":"26bc55159f2a1750d9ad60e7faa7e4f428afaad897af72cc12994d3b88c34eed",
"steps":[
{"n":1,"command":S+"--hardest 10","told_me":"M8-Acts-028 (7:1-8) ranks first of the hardest: medium_low confidence, something sent on and unruled, readers put the break elsewhere. 027 and others are also medium_low; 028 stands above 027 on score."},
{"n":2,"command":S+"--unit M8-Acts-028","told_me":"Decided but open; story of the move from 7:2-8 to 7:1-8; who decided; the writer's rival of one section 7:1-16 and why it lost."},
{"n":3,"command":S+"--unit M8-Acts-028 --open","told_me":"Full text of the open items: 7:1 or 7:2 as the start; whether a change of figure and place at 7:9 is enough to divide the speech; items sent to the end review with no answer."},
{"n":4,"command":S+"--unit M8-Acts-028 --trail","told_me":"Ten trail steps: writer's first version, two dispute entries, the measured boundary move, five items routed to the end review; which readers said what; no judge was used."}],
"answer_decision_id":"M8-Acts-028","span":"Acts.7.1-Acts.7.8",
"answer":"The least-sure division the index ranks first is the opening of Stephen's speech, 7:1-8 (confidence medium_low). At stake was where the speech begins: the writer first opened it at 7:2, where Stephen starts to speak and addresses the council, with the high priest's question at 7:1 closing the previous passage; both blind readers asked for the break at 6:15/7:1 because 7:2 names no speaker and needs the question, and the move was made. The 7:2 opening remains the other way, and the strategy's default. At the far end, the writer's strongest rival was one section from 7:1 to 7:16, because 7:17 has the only time marker; it lost because from 7:9 other actors and Egypt carry the story.",
"who_decided":"The coordinating session (claude-opus-5-5), on both blind readers' request (Fable and Sonnet), without a judge; the fix lane FX1 (claude-opus-5-5) made the move, and a confirming reader accepted the changed fields. The writer (claude-opus-5-5) had written the first version at 7:2-8.",
"still_open":"Sent to the end review with no answer: whether the speech should open at 7:1 or 7:2, and whether a change of leading figure and country without a time marker (7:8/7:9) is enough to divide the speech (that routed item also raises the change of voice at 7:34/7:35).",
"quotes":[
"Both readers asked that the passage open at 7:1, because Stephen’s reply at 7:2 names no speaker and leans on the high priest’s question",
"Not sent to a judge: both readers asked for the same move (7:1 to open the speech passage), so the coordinating session (claude-opus-5-5) ruled it and the fix lane FX1 made it.",
"Whether the first speech row opens at 7:1 or 7:2. The strategy's default is 7:2",
"7:16/7:17: let one section run from Abraham's call to the burial at Shechem",
"Whether a change of leading figure and country without a time marker (7:8/7:9) and a change of voice (7:34/7:35) are enough to divide Stephen's speech."],
"could_not_find":["Any answer from the end review to the open questions.",
"Whether the people who divided the book themselves called this their single least-sure division: the ranking is computed by the lookup script, and several passages share medium_low.",
"The model or name of the confirming reader."],
"hard_to_follow":["Two open items are stale: one says neither reader drew the break Acts makes at 7:2 '(between M8-Acts-028)', and one says both drew 7:1 'where Acts has none'; their notes say the fix round moved the boundary, yet both are still listed as sent on with no answer. 'between M8-Acts-028' names only one unit.",
"The story says both readers agreed the end at 7:8/7:9 holds, but one dispute entry lists 'The Sonnet reader's own reading was Acts.7.1-Acts.7.16', and the hardness notes give claude-fable-5-2 and claude-sonnet-5-5 both as saying the boundary is wrong; which edge each meant is not clear from the pages.",
"The writer's 'other way, and why it lost' is about the end (7:16/7:17), while the move that actually happened and the main open question are about the start (7:1 or 7:2).",
"The same unit appears as 7:1-8 and 7:2-8 (and its neighbor as 6:8-15 and 6:8-7:1) on one page, and much of the neighbor's story is mixed into this unit's page.",
"Long fields are cut off with '... more characters in the record' unless --full is used, which I did not use."]}
def walk(x):
    if isinstance(x,str): yield x
    elif isinstance(x,dict):
        for v in x.values(): yield from walk(v)
    elif isinstance(x,list):
        for v in x: yield from walk(v)
strs=[s for l in open(idx,encoding='utf-8') if l.strip() for s in walk(json.loads(l))]
for q in d["quotes"]:
    print(any(q in s for s in strs),q[:60])
open(out,'w',encoding='utf-8',newline='\n').write(json.dumps(d,ensure_ascii=False,indent=1)+"\n")
