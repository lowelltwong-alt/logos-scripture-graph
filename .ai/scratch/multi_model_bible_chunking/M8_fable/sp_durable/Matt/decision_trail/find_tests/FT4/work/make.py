import json,sys,hashlib
O=sys.argv[1]
IDX=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\decision_trail\index\decision_index_Matt.v1.jsonl"
S="python -B SP\\campaign\\decision_index\\show_decision.py --index SP\\Matt\\decision_trail\\index\\decision_index_Matt.v1.jsonl"
d={"schema":"m8_find_test.v1","book":"Matt","lane":"FT4","reviewer_model":"claude-sonnet-5-6",
"index_sha256":hashlib.sha256(open(IDX,'rb').read()).hexdigest(),
"rows_sha256":"81f2ed543dfd96af53d7bc9eac4c9ac94042a6c36d690a2d64a85dec12e25353",
"disputes_sha256":"2045fbcb884fd5f253927f091d994343592bd64daf97361b5a09832d4c8521ae",
"steps":[
{"n":1,"command":S+" --hardest 10","told_me":"M8-Matt-106 (16:13-20) is number 1 of the hardest. All ten listed are medium_low; 106 stands above the next (M8-Matt-001) on the score key."},
{"n":2,"command":S+" --unit M8-Matt-106","told_me":"Decided but something still open; the story (first divided at 16:16/17, then joined), who decided (judge claude-fable-5-2, applied by the orchestrating session claude-opus-5-5), the other way and why it lost, and the open end-review questions."},
{"n":3,"command":S+" --unit M8-Matt-106 --trail","told_me":"The nine recorded steps: the Fable reader asked to merge, the judge ruled, confirm readers passed this passage, ROWQ-12 and R178-RS-q18 are open and R40-7 was settled in the fix pass."}],
"answer_decision_id":"M8-Matt-106","span":"Matt.16.13-Matt.16.20",
"answer":"The index ranks 16:13-20, Peter's confession and Jesus' reply, as the hardest passage in Matthew, graded medium_low (a grade it shares with others, so its first place comes from the ranking score). The question was whether to keep the whole scene as one passage or to cut at 16:16/16:17, as the writer first did, because at 16:17 the form changes to a blessing with promises spoken to Simon alone. It was joined into one passage because 16:17 answers the confession of 16:16, so a cut would part a reply from what it replies to, and the command to silence at 16:20 takes up Peter's title before 16:21 opens another stage. The record says a sentence of the narrator between 16:16 and 16:17, or a new hearer there, would have made the cut the better reading. A second rival, cutting at 16:19/16:20, lost because 16:20 looks back to the title while 16:21 brings a new theme.",
"who_decided":"The judge (claude-fable-5-2), after the two blind readers disagreed; applied by the orchestrating session (claude-opus-5-5). The judge divided the text before seeing any argument. The Fable reader had asked for the merge, and the Sonnet confirm reader later passed the joined passage.",
"still_open":"The division stands but confidence stays medium_low. Sent to the end review with no answer: ROWQ-12 (does the reply to Simon need a unit of its own at 16:17?) and R178-RS-q18 (seam 16:16/16:17; 16:13-16 and 16:17-20 have since been joined). The story also says the Fable reader listed whether a turn told as an answer, as at 16:17, can head a passage (R178-RF-q33 and q43, filed under other passages).",
"quotes":["Confidence is medium-low because the words of 16:17-16:19 go to Simon alone and have a form of their own, a beatitude and promises, so that a unit could be made of them inside the scene (INFERRED).",
"It lost because a reply cannot stand without what it replies to",
"divide here: 16:13-16:20",
"The scene closes when the command to silence at 16:20 takes up the title Peter gave at 16:16, before a time phrase opens another stage at 16:21.",
"Does the reply to Simon need a unit of its own at 16:17?",
"the cut at 16:16/16:17 the better reading"],
"could_not_find":["Any statement by the deciders naming this as the passage they were least sure of: the first place is the index's computed ranking among passages graded medium_low.",
"The Sonnet reader's own words for why it first kept the two parts: the trail gives only 'keep: no note'; its argument appears only as retold in the story.",
"The judge's own full wording: the reason shown was worded by a story writer."],
"hard_to_follow":["The story says both readers first drew 16:13-16:20 as one passage yet were unsure at 16:20/16:21 'where they drew a break', and then that the Sonnet reader kept both parts; it takes rereading to see that these are the readers' own division before reading and their verdict after.",
"The same judge model (claude-fable-5-2) is also named as one of the two blind readers; the page only says they were separate runs.",
"R178-RS-q18 and ROWQ-12 still read as open and speak of rows 106/107 although the two were joined, so it is unclear what remains to be decided.",
"Trail steps 4 and 5 are the same confirm record twice, with a run verdict 'fail' while the note on this passage says pass.",
"The --trail page is very long, with whole fix-list text in the ruling step."]}
open(O+"/find_test_FT4.json","w",encoding="utf-8",newline="\n").write(json.dumps(d,ensure_ascii=False,indent=1)+"\n")
strs=[]
def w(x):
    if isinstance(x,str): strs.append(x)
    elif isinstance(x,dict): [w(v) for v in x.values()]
    elif isinstance(x,list): [w(v) for v in x]
for l in open(IDX,encoding="utf-8"):
    if l.strip():
        o=json.loads(l)
        if 'M8-Matt-106' in l: w(o)
for q in d["quotes"]: print(any(q in s for s in strs), q[:50])
print(d["index_sha256"]); print(hashlib.sha256(open(O+"/find_test_FT4.json","rb").read()).hexdigest())
