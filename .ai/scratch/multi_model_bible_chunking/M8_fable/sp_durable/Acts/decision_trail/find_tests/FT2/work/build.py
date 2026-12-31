import json,hashlib,sys
idx=sys.argv[1]; out=sys.argv[2]
raw=open(idx,'rb').read()
strs=[]
def walk(o):
    if isinstance(o,str): strs.append(o)
    elif isinstance(o,dict):
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
for line in raw.decode('utf-8').splitlines():
    if line.strip(): walk(json.loads(line))
S="python -B SP\\campaign\\decision_index\\show_decision.py --index SP\\Acts\\decision_trail\\index\\decision_index_Acts.v1.jsonl "
quotes=[
"Both readers called the boundary very close",
"Both readers asked that the passage open at 7:1, because Stephen’s reply at 7:2 names no speaker and leans on the high priest’s question, so question and reply make one exchange; the end at 7:8/7:9 holds because the patriarchs and Joseph take over the action and the place moves to Egypt.",
"Not sent to a judge: both readers asked for the same move (7:1 to open the speech passage), so the coordinating session (claude-opus-5-5) ruled it and the fix lane FX1 made it.",
"7:16/7:17: let one section run from Abraham's call to the burial at Shechem [INFERRED].",
"It loses because after 7:8 Abraham is out of the action",
"A question still goes to the end review on whether the speech should open at 7:1 or at 7:2.",
"Whether a change of leading figure and country without a time marker (7:8/7:9) and a change of voice (7:34/7:35) are enough to divide Stephen's speech.",
"Whether the first speech row opens at 7:1 or 7:2. The strategy's default is 7:2",
]
missing=[q for q in quotes if not any(q in s for s in strs)]
print("missing",missing)
obj={"schema":"m8_find_test.v1","book":"Acts","lane":"FT2","reviewer_model":"claude-sonnet-5-6",
"index_sha256":hashlib.sha256(raw).hexdigest(),
"rows_sha256":"7072d9c1cd0585e84dc7e0c790e8e9edb1a14397b472f59117f3c1c28873ceac",
"disputes_sha256":"6f02bc4ee5d0e745d2e73c2066f16853bd22cc00c4094960f1bc7a76e33dd16a",
"steps":[
{"n":1,"command":S+"--hardest 10","told_me":"All ten listed are medium_low; M8-Acts-028 (7:1-8) stands first, decided by score (4.868). The tool's own ordering is what I read as 'least sure'."},
{"n":2,"command":S+"--unit M8-Acts-028","told_me":"Story, who decided, the other way (one section 7:1-7:16; also 7:2 as the opening), and open items sent to the end review."},
{"n":3,"command":S+"--unit M8-Acts-028 --trail","told_me":"Writer began at 7:2; both readers asked for 7:1; coordinating session ruled, FX1 made the move; items routed to the end review; the Sonnet reader's own reading was 7:1-16."},
{"n":4,"command":S+"--unit M8-Acts-028 --open","told_me":"Full texts of the open items: 7:1 or 7:2 (RF-06, RS-06) and whether 7:8/7:9 and 7:34/7:35 are enough to divide the speech (RF-08)."}],
"answer_decision_id":"M8-Acts-028","span":"Acts.7.1-Acts.7.8",
"answer":"The passage is the high priest's question and the start of Stephen's speech, the Abraham history; it is rated medium_low and ranks first on the index's hardest list (by score, among several medium_low passages). The writer first opened it at 7:2, where Stephen begins to speak and addresses the council; both blind readers asked for 7:1, because 7:2 names no speaker and leans on the question, so the edge was moved. The other way at the far end was one section from 7:1 to 7:16, since 7:17 has the only plain time marker; the writer rejected it because after 7:8 Abraham leaves the action and from 7:9 the patriarchs, Joseph and Egypt carry the story. The doubt is that this change at 7:9 comes without a time word.",
"who_decided":"The writer (claude-opus-5-5) set the first version (7:2-8). The two blind readers (claude-fable-5-2 and claude-sonnet-5-5) both asked for 7:1; the coordinating session (claude-opus-5-5) ruled it on their request without sending it to a judge, and fix lane FX1 (claude-opus-5-5) made the change. A confirm reader accepted the changed fields.",
"still_open":"Three end-review questions with no ruling: whether the speech should open at 7:1 or 7:2 (Acts-R178-RF-06 and Acts-R178-RS-06), and whether a change of leading figure and place without a time marker (7:8/7:9), with a change of voice at 7:34/7:35, is enough to divide Stephen's speech (Acts-R178-RF-08). Confidence stays medium_low.",
"quotes":quotes,
"could_not_find":[
"Any ruling on the three open end-review questions.",
"An explicit record field naming this passage as the one the dividers were least sure of; I rely on the index's hardest-list ordering, where all ten shown share confidence medium_low.",
"The text of 'the strategy's default' that the speech row opens at 7:2: the index reports it but does not show the strategy rule or its reason."],
"hard_to_follow":[
"The Sonnet reader's own reading is given as Acts.7.1-Acts.7.16, yet the story and open text say both readers held that the end at 7:8/7:9 holds; the story adds only that Sonnet had marked it unsure, which does not explain a whole own reading that runs on to 7:16.",
"The page for this passage mixes in open text for the neighbour (headed 'Still open on 6:8-15 and 6:8-7:1') and the pre-move names, so it takes care to see which question belongs to 7:1-8.",
"Trail steps 8 and 9 are headed 'left open' but their status is settled_in_the_fix_pass.",
"RF-06 and RF-08 speak in the first person ('I have asked', 'I cut both places blind') without naming which reader is speaking.",
"'6:15/7:1' and '7:1/7:2' are used for moves of one and the same edge; a newcomer must work out that the slash marks a break between two verses."]}
assert not missing
open(out,'w',encoding='utf-8',newline='\n').write(json.dumps(obj,ensure_ascii=False,indent=1)+"\n")
