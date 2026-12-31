import json, hashlib, sys
idx, out = sys.argv[1], sys.argv[2]
C = 'python -B SP\\campaign\\decision_index\\show_decision.py --index SP\\Matt\\decision_trail\\index\\decision_index_Matt.v1.jsonl '
d = {"schema":"m8_find_test.v1","book":"Matt","lane":"FT3","reviewer_model":"claude-sonnet-5-6",
"index_sha256":hashlib.sha256(open(idx,'rb').read()).hexdigest(),
"rows_sha256":"03ee831704b5696e5798655cf9415e542697be14ae184e3a4d5c3b8e06ce964a",
"disputes_sha256":"c7352fc0fe2a13b6ba08f77fb09eebfe30efe7b841b4fd159b8a593a1c22a0ec",
"steps":[
{"n":1,"command":C+"--hardest 10","told_me":"The hardest list sorts by lowest confidence first. M8-Matt-106 (16:13-20) is number 1. All ten shown are medium_low, so it stands first on the later keys (decided by score against the next one)."},
{"n":2,"command":C+"--unit M8-Matt-106","told_me":"Decided but still open. The rival is a break at 16:16/16:17. The judge (claude-fable-5-2) kept one passage; the orchestrating session applied it."},
{"n":3,"command":C+"--unit M8-Matt-106 --open","told_me":"Three open texts: the confidence note from the disputes record, ROWQ-12 and R178-RS-q18."},
{"n":4,"command":C+"--unit M8-Matt-106 --trail","told_me":"The first writing split 16:13-16 from 16:17-20; the Fable reader asked to join them, the Sonnet reader said keep; the judge joined them. Two confirm records say fail and a later one says pass."}],
"answer_decision_id":"M8-Matt-106","span":"Matt.16.13-Matt.16.20",
"answer":"On the index's own ranking, the least sure place is the scene of Peter's confession, 16:13 to 16:20, held at medium-low. The question was whether Jesus' reply to Simon should begin its own passage at 16:17. It was first divided that way, because at 16:17 the form changes to a blessing with promises spoken to one man, and the Sonnet reader would have kept the two parts. The Fable reader asked for them to be joined, and the judge joined them: a reply cannot stand without what it answers, place and hearers stay the same, and the command to silence at 16:20 takes up Peter's title of 16:16. The record says a sentence of the narrator or a new hearer between 16:16 and 16:17 would have made the split the better reading.",
"who_decided":"The judge (claude-fable-5-2) ruled to divide as one passage, 16:13-16:20, and the orchestrating session (claude-opus-5-5) applied it, after the two blind readers (claude-sonnet-5-5 and claude-fable-5-2) disagreed.",
"still_open":"Whether the reply to Simon needs a passage of its own at 16:17. It was sent to the end review as ROWQ-12 and R178-RS-q18, with no answer yet, and confidence stays medium-low. The trail also notes related questions filed under other passages (R178-RF-q33 and R178-RF-q43) about whether an 'answering' turn can head a passage.",
"quotes":[
"Confidence stands at medium-low because the words of 16:17-16:19 go to Simon alone and have a form of their own, a blessing and promises, so that a passage could be made of them, as our division itself grants.",
"Does the reply to Simon need a unit of its own at 16:17?",
"The best rival cuts at 16:16/16:17, after the confession (INFERRED).",
"It lost because a reply cannot stand without what it replies to",
"The scene closes when the command to silence at 16:20 takes up the title Peter gave at 16:16, before a time phrase opens another stage at 16:21.",
"the judge (claude-fable-5-2), applied by the orchestrating session (claude-opus-5-5)",
"would have made the cut at 16:16/16:17 the better reading."],
"could_not_find":[
"Any statement by those who divided the book that this was the place they were least sure of. The answer rests on the lookup tool's sort order; other passages share the medium_low label.",
"Any answer from the end review to ROWQ-12 or R178-RS-q18.",
"Why the two earlier confirm records say fail: the trail notes give only counts of rows read."],
"hard_to_follow":[
"The page says 'Thin record: there were objections, and no ruling gives a reason of 12 words or more', yet the same page prints a judge's reason far longer than 12 words.",
"'The judge saw nothing in the text that would change it, but said that a break by the narrator at 16:17 would' reads as contradicting itself.",
"claude-fable-5-2 is named both as the blind reader who asked for the join and as the judge; a newcomer cannot tell from the page whether these were separate runs.",
"R178-RS-q18 is still listed as open in words written before the join ('the split rests on ...'), as though a split still stood.",
"The writer first split at 16:16/16:17, but the page gives 'the writer's words' rejecting that split; only the trail shows the field was reworded in the fix pass.",
"Trail steps 4 and 5 say 'fail' and step 6 says 'pass', with no reason or order between them explained, and they speak of 35 and 200 units while the task says the book has 202 passages."]}
rows=[json.loads(l) for l in open(idx,encoding='utf-8') if l.strip()]
S=[]
def walk(x):
    if isinstance(x,str): S.append(x)
    elif isinstance(x,dict):
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
walk(rows)
for q in d["quotes"]:
    print(any(q in s for s in S), q[:60])
b=(json.dumps(d,ensure_ascii=False,indent=1)+"\n").encode('utf-8')
open(out,'wb').write(b); print(hashlib.sha256(b).hexdigest(), d["index_sha256"])
