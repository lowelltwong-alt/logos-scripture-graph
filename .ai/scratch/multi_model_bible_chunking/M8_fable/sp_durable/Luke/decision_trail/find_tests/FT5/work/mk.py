import json,sys
W="work/"
idx=open(r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Luke/decision_trail/index/decision_index_Luke.v1.jsonl",encoding="utf-8").read()
cmd="python -B campaign/decision_index/show_decision.py --index Luke/decision_trail/index/decision_index_Luke.v1.jsonl "
quotes=["Whether 21:25 should begin a passage","The row itself holds the front edge at 21:20 with little confidence, since no narrator speaks there.","21:25 has no introduction, address or command, so no line was drawn there."]
s1=open(W+"s1.txt",encoding="utf-8").read(); s2=open(W+"s2.txt",encoding="utf-8").read(); s3=open(W+"s3.txt",encoding="utf-8").read()
allout=s1+s2+s3
chk=[(q, q in allout, q in idx) for q in quotes]
print(chk)
d={"schema":"m8_find_test.v1","book":"Luke","lane":"FT5","reviewer_model":"claude-sonnet-5-5",
"index_sha256":"ecfb537b657bfdce3cc534ef9e9251428da58ddb80fcbac6369d83d826032132",
"rows_sha256":"f4906b74522280d18b3728d20012ed04338c73ad425ef25eea8120fb391c9b6d",
"disputes_sha256":"431208f936cbbe21d87ef6e38c2831a50802c7573a13213cae77a5cf362934e3",
"steps":[
{"n":1,"command":cmd+"--hardest 10 --book Luke","told_me":"Ranked list by lowest confidence. Ten passages tie at medium_low (no lower label shown); M8-Luke-122 (Luke.21.20-Luke.21.28) is number 1, ahead of 100 and 142, decided by score; all have sent-on yes."},
{"n":2,"command":cmd+"--unit M8-Luke-122","told_me":"Page for 21:20-28: medium_low, decided but something open; both blind readers first cut at 21:25 then kept it whole; rival cut at 21:24/21:25 (city|sky) and a second rival leaving 21:10-28 whole; decided by the orchestrating session (claude-opus-5-5), with the edge at 21:19/21:20 ruled by the judge claude-fable-5-2."},
{"n":3,"command":cmd+"--unit M8-Luke-122 --open","told_me":"Full text of what is open: disputes-record item on 21:25, and three items sent to the end review with no answer yet: BR-02, RF-Q24, RS-Q30."}],
"answer_decision_id":"M8-Luke-122","span":"Luke.21.20-Luke.21.28",
"answer":"The index ranks 21:20-28 first of the hardest passages in Luke (medium_low confidence; ten passages tie on that label, and it comes first on the score key). At stake is whether the siege of Jerusalem (21:20-24) and the signs in the sky (21:25-27) with the call of 21:28 form one passage. The other way is a cut at 21:24/21:25, between city and sky, which both blind readers drew in their own first division; a second rival would leave 21:10-28 whole. It was kept as one passage because 21:25 continues with a plain 'and' and has no introduction, address or command, the nations word runs across the proposed cut, and 21:28 gathers siege and sky as 'these things'. The front edge at 21:20 is held with little confidence because the narrator is silent there. After seeing the row both readers kept it whole, one calling it very close and the other close.",
"who_decided":"The orchestrating session (claude-opus-5-5) let the writer's boundary stand after both blind readers weighed it; the edge at 21:19/21:20 was ruled by the judge (claude-fable-5-2). Readers were claude-sonnet-5-5 and claude-fable-5-2 (lean reader lane).",
"still_open":"Whether 21:25 should begin a passage (disputes record, step 2); three items sent to the end review with no answer yet: BR-02 (a boundary at 21:25), RF-Q24 (one rule for seams where the narrator is silent; 21:20 is cut but 21:34 is not), RS-Q30 (one unit or split at 21:24/21:25).",
"quotes":quotes,
"could_not_find":["The index shows no label lower than medium_low, so 'least sure' rests on a ranking among ten tied medium_low passages; it does not state 'this is the single least certain place' in those words."],
"hard_to_follow":["Many passages tie on confidence, so which is 'least sure' depends on the tie-break keys (score), which the page explains only in a dense header.","The rival is described two ways (cut at 21:24/21:25 versus leaving 21:10-28 whole), so 'the other way' is not single."]}
open("find_test_FT5.json","w",encoding="utf-8",newline="\n").write(json.dumps(d,ensure_ascii=False)+"\n")
