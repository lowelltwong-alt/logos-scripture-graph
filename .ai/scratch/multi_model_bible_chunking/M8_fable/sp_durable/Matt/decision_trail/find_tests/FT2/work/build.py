import json,hashlib
OUT='C:/Users/lowel/AppData/Local/Temp/claude/s/114047245999/scratchpad/matt_rv/find_FT2'
IDX='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Matt/decision_trail/index/decision_index_Matt.v1.jsonl'
base='python -B campaign/decision_index/show_decision.py --index Matt/decision_trail/index/decision_index_Matt.v1.jsonl'
W=OUT+'/work/'
def cmd(a,n): return base+' '+a+' > '+W+'s%d.txt   (run from SP)'%n
steps=[
(cmd('--hardest 10',1),'Ten hardest passages in Matthew, sorted by lowest confidence first; all ten medium_low. M8-Matt-106 (Matt.16.13-Matt.16.20) is first, above M8-Matt-001 on score.'),
(cmd('--unit M8-Matt-106',2),'The page: decided but open; the judge (claude-fable-5-2) joined 16:13-20; the rival cut at 16:16/16:17; open questions ROWQ-12 and R178-RS-q18.'),
(cmd('--unit M8-Matt-106 --trail',3),'Nine recorded steps: two reader objections (Fable asked for the join, Sonnet kept), disputes record with the ruling, confirm readers fail, fail, pass, three routed items.'),
(cmd('--unit M8-Matt-106 --open',4),'Full texts of what is open: the confidence note, ROWQ-12, R178-RS-q18.'),
(cmd('--hardest 202',5),'Counted the confidence column by script: 202 passages, 48 medium_low, 104 medium, 50 high, no low. So the lowest confidence is a 48-way tie.'),
]
quotes=[
'The best rival cuts at 16:16/16:17, after the confession (INFERRED).',
'It lost because a reply cannot stand without what it replies to',
'At 16:13 Jesus comes into the district of Caesarea Philippi and asks who people say he is, and up to 16:20 place and hearers stay the same while each turn needs the one before it.',
'the judge (claude-fable-5-2), applied by the orchestrating session (claude-opus-5-5)',
'Does the reply to Simon need a unit of its own at 16:17?',
'Confidence stands at medium-low because the words of 16:17-16:19 go to Simon alone and have a form of their own',
'the split rests on the change to a singular beatitude and WEB paragraph; a single 16:13-16:20 row is the live rival.',
]
def strings(o):
    if isinstance(o,str): yield o
    elif isinstance(o,dict):
        for v in o.values(): yield from strings(v)
    elif isinstance(o,list):
        for v in o: yield from strings(v)
allS=[s for l in open(IDX,encoding='utf-8') if l.strip() for s in strings(json.loads(l))]
missing=[q for q in quotes if not any(q in s for s in allS)]
print('missing',missing)
steps.append(('python -B '+W+'build.py   (own script: checks each quote against every string field of the index, then writes the deliverable)','Checked that each quote stands in the index; no new information about the passage.'))
d={"schema":"m8_find_test.v1","book":"Matt","lane":"FT2","reviewer_model":"claude-sonnet-5-6",
"index_sha256":hashlib.sha256(open(IDX,'rb').read()).hexdigest(),
"rows_sha256":"03ee831704b5696e5798655cf9415e542697be14ae184e3a4d5c3b8e06ce964a",
"disputes_sha256":"c7352fc0fe2a13b6ba08f77fb09eebfe30efe7b841b4fd159b8a593a1c22a0ec",
"steps":[{"n":i+1,"command":c,"told_me":t} for i,(c,t) in enumerate(steps)],
"answer_decision_id":"M8-Matt-106","span":"Matt.16.13-Matt.16.20",
"answer":"The index ranks Matt.16.13-Matt.16.20 (Peter's confession, Jesus' answer and the command to silence) as the hardest in Matthew; its confidence, medium_low, is the lowest level used but is shared by 48 of 202 passages, so it stands first on the list's further keys, not on confidence alone. The other way was to cut at 16:16/16:17, ending one passage after the confession, because the blessing and promises that follow have a form of their own and go to Simon alone; the writer had first divided it so. It was joined because a reply cannot stand without what it replies to, place and hearers stay the same from 16:13 to 16:20 with each turn needing the one before, and the command at 16:20 takes up the title of 16:16 before a time phrase opens a new stage at 16:21. The record says a sentence of the narrator between 16:16 and 16:17, or a new hearer there, would have favoured the cut.",
"who_decided":"The judge (claude-fable-5-2), who divided the text before seeing any argument, applied by the orchestrating session (claude-opus-5-5), after the two blind readers (claude-fable-5-2 asked for the join, claude-sonnet-5-5 kept the two parts) disagreed.",
"still_open":"The passage stands as 16:13-20 and confidence stays medium-low. Sent to the end review with no answer: ROWQ-12 (does the reply to Simon need a unit of its own at 16:17?) and R178-RS-q18 (seams 16:16/16:17 and 16:20/16:21). The record also says the Fable reader listed whether a turn told as an answer, as at 16:17, can head a passage (the trail cites R178-RF-q33 and R178-RF-q43, filed under other passages).",
"quotes":quotes,
"could_not_find":["An answer to the two questions sent to the end review (the index says there is none yet).","Why confirm readers in trail steps 4 and 5 gave the verdict fail, and whether it concerned this passage.","Any single passage marked less sure than all others by confidence itself: 48 share the lowest level."],
"hard_to_follow":[
"'Least sure' has no single answer from confidence: 48 passages are medium_low and the choice of this one rests on a composite ordering (sent-on, near/elsewhere, then score).",
"R178-RS-q18 still speaks of 'rows 106/107' and a split that no longer exists; a newcomer can take it that the passage is still divided.",
"The trail says claude-fable-5-2 'said the boundary is wrong', 'first read it as Matt.16.13-Matt.16.20' and 'could go either way on a break here' without saying which break each refers to.",
"Trail steps 4 and 5 show verdict fail and step 6 pass, with no reason for the fail shown.",
"The disputes text says 'Our side' and 'as our division itself grants' without saying who that is.",
"The page says the record is thin ('no ruling gives a reason of 12 words or more') while showing a judge's reason far longer than 12 words.",
"Step 2 of the trail belongs to the former passage 16:17-20, which the reader must notice from the bracketed note."]}
open(OUT+'/find_test_FT2.json','w',encoding='utf-8',newline='\n').write(json.dumps(d,ensure_ascii=False,indent=1)+'\n')
print(d['index_sha256'],len(steps),hashlib.sha256(open(OUT+'/find_test_FT2.json','rb').read()).hexdigest())
