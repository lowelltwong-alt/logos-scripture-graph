import json,hashlib,sys
out=sys.argv[1]
idx="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Luke/decision_trail/index/decision_index_Luke.v1.jsonl"
raw=open(idx,"rb").read()
text=raw.decode("utf-8")
sha=hashlib.sha256(raw).hexdigest()
quotes=[
"Whether 17:20-37 should be one passage. The end review should judge it from the text first.",
"One unit of 17:20-37 is a very close second, which is why confidence is low (INFERRED).",
"Disciples replace Pharisees as hearers, the Son of Man replaces the kingdom as subject, and days not yet seen replace what is already so (INFERRED).",
"A mention of the kingdom anywhere in 17:22-37, or of the Pharisees, would overturn this (INFERRED).",
"17:22 names the disciples in place of the Pharisees and turns from the kingdom to the days of the Son of Man, and the word kingdom does not come back in 17:22-37.",
]
# quotes must stand in index: JSON-escaped form check by decoding every line's strings
strs=[]
def walk(o):
    if isinstance(o,str): strs.append(o)
    elif isinstance(o,dict):
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
for l in text.splitlines():
    if l.strip(): walk(json.loads(l))
blob="\n".join(strs)
res=[(q in blob) for q in quotes]
print(res)
steps=[
{"n":1,"command":"python -B campaign\\decision_index\\show_decision.py --index Luke\\decision_trail\\index\\decision_index_Luke.v1.jsonl --hardest 10","told_me":"Ten hardest units ranked. Three tie at confidence medium_low and score 3.336 (M8-Luke-100, -122, -142); 100 is first in the stated order, with close=4 against 2 and 2, elsewhere=2 for all three. Remaining seven are medium_low with lower scores."},
{"n":2,"command":"python -B campaign\\decision_index\\show_decision.py --index Luke\\decision_trail\\index\\decision_index_Luke.v1.jsonl --unit M8-Luke-100","told_me":"17:20-21: decided but open; both blind readers read 17:20-37 as one passage and called the line very close; sent to end review; decided by the orchestrating session claude-opus-5-5; the other way is one unit 17:20-37; what would change it is a mention of the kingdom or the Pharisees in 17:22-37."},
{"n":3,"command":"python -B campaign\\decision_index\\show_decision.py --index Luke\\decision_trail\\index\\decision_index_Luke.v1.jsonl --unit M8-Luke-122","told_me":"21:20-28: tied rank; one open question (boundary at 21:25), readers called it very close once and close once; the 21:20 edge ruled by judge claude-fable-5-2. Used to compare with unit 100."},
{"n":4,"command":"python -B campaign\\decision_index\\show_decision.py --index Luke\\decision_trail\\index\\decision_index_Luke.v1.jsonl --unit M8-Luke-142","told_me":"23:50-54: tied rank; open question whether the line is at 23:55 or 24:1; both readers called it very close. Used to compare with unit 100."},
]
d={"schema":"m8_find_test.v1","book":"Luke","lane":"FT4","reviewer_model":"claude-sonnet-5-5","index_sha256":sha,
"rows_sha256":"f4906b74522280d18b3728d20012ed04338c73ad425ef25eea8120fb391c9b6d","disputes_sha256":"431208f936cbbe21d87ef6e38c2831a50802c7573a13213cae77a5cf362934e3",
"steps":steps,"answer_decision_id":"M8-Luke-100","span":"Luke.17.20-Luke.17.21",
"answer":"Three units tie at the lowest recorded confidence (medium_low, score 3.336): M8-Luke-100, -122 and -142. The index's own ordering puts M8-Luke-100 (17:20-21) first, because the readers called it very close four times, against twice for each of the others. At stake was whether the Pharisees' two-verse answer about the kingdom stands alone or joins the disciples' discourse of 17:22-37 as one passage. Both blind readers read 17:20-37 as one passage and called the writer's line very close; the other way is that single unit, since the pointing words of 17:21 return at 17:23 and the Pharisees' question when could rule the whole speech. The writer kept the cut because the hearers change from Pharisees to disciples, the subject from the kingdom to the days of the Son of Man, and the kingdom does not return in 17:22-37. The confidence stayed medium-low and the question was sent to the end review.",
"who_decided":"The orchestrating session (claude-opus-5-5) let the writer's boundary stand after both blind readers had weighed it; the index states the decision as keep 17:20-17:21. The tie-break between the three units is the tool's own ranking, not a person's decision.",
"still_open":"Whether 17:20-37 should be one passage, and whether there is a boundary at 17:21/17:22. Two items (NR-14, step 5; WD-07, step 6) are with the end review, which had given no answer.",
"quotes":quotes,
"could_not_find":["The index does not say why the three tied units cannot be separated by confidence alone; the ordering rule is stated only in the --hardest header, which is closer-count based. The question's 'least sure' therefore rests on that tie-break."],
"hard_to_follow":["Three units share the same lowest confidence and score, so the question has no single unambiguous answer without the tie-break on the 'close' count.","The output states 'Decided, but something is still open', which a newcomer may read as a contradiction.","The tool's 'rank' column is '-' for every row; only the in-book number gives order."]}
open(out,"w",encoding="utf-8",newline="\n").write(json.dumps(d,ensure_ascii=False,indent=1)+"\n")
print(hashlib.sha256(open(out,"rb").read()).hexdigest(), sha)
