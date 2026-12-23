import json,hashlib,sys
o=sys.argv[1]
ix=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_f3\IN\decision_index_Heb.v1.jsonl"
h=hashlib.sha256(open(ix,'rb').read()).hexdigest()
text="\n".join(json.dumps(json.loads(l),ensure_ascii=False) for l in open(ix,encoding='utf-8') if l.strip())
# flatten strings
def strs(x):
    if isinstance(x,str): yield x
    elif isinstance(x,dict):
        for v in x.values(): yield from strs(v)
    elif isinstance(x,list):
        for v in x: yield from strs(v)
pool=[s for l in open(ix,encoding='utf-8') if l.strip() for s in strs(json.loads(l))]
quotes=[
"The main rival cuts at 13:16/13:17, and on the signals of the text it is the better-marked place (INFERRED).",
"It is not taken because 13:17 would then stand alone before the seam at 13:18, and this division of the letter sets one verse apart just for the closing grace or a benediction (EXTRACTED).",
"Not ruled on yet. Sent on for Fable's review at the end of the campaign.",
"Whether 13:17 should stand alone, join 13:18-13:19, stay here, or share one passage with everything from 13:7.",
"the strategy allows a one-verse row only for the grace of 13:25 or a benediction",
"13:17 is kept here for want of a better place: it lacks a connective and changes the subject, and it would otherwise stand as one verse between two seams (INFERRED).",
"A third rival, 13:7-13:17 as one unit, keeps the frame of the leaders whole but buries the onset at 13:10 (INFERRED).",
"keep the passage as the writer divided it",
]
for q in quotes:
    assert any(q in s for s in pool), q
d={"schema":"m8_find_test.v1","book":"Heb","lane":"F3","reviewer_model":"claude-sonnet-5-5","index_sha256":h,
"rows_sha256":"0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8","disputes_sha256":"91b214e1f1660b9da9fbb419ae0a41a9b5ca2a8cd93d69636fbc8d33c44dec6e",
"steps":[
{"n":1,"command":"python -B campaign\\decision_index\\show_decision.py --index <IN>\\decision_index_Heb.v1.jsonl --hardest 5 --book Heb","told_me":"Ranked by lowest confidence first: M8-Heb-060 (Heb.13.10-Heb.13.17) is the only unit rated low and ranks 1 in the book; four medium_low units follow (M8-Heb-005, -011, -016, -024)."},
{"n":2,"command":"python -B campaign\\decision_index\\show_decision.py --index <IN>\\decision_index_Heb.v1.jsonl --unit M8-Heb-060","told_me":"Crashed with a Python traceback (LookupError: /entries/53) instead of printing the one-page view; no information gained."},
{"n":3,"command":"python -B campaign\\decision_index\\show_decision.py --index <IN>\\decision_index_Heb.v1.jsonl --unit M8-Heb-060 --trail","told_me":"Gave the writer's reason, the strongest rejected alternative, what would change it, the readers' doubts, the ruling text, a 5-step trail (lean readers agreed/keep; three Greek parse disagreements judged not to rest on the boundary; a disputes record), and a story. Several long fields are cut off with 'more characters in the record' and could not be read without --full."}],
"answer_decision_id":"M8-Heb-060","span":"Heb.13.10-Heb.13.17",
"answer":"The index ranks M8-Heb-060 (Heb.13.10-Heb.13.17, the altar passage) as the least certain division in Hebrews: confidence low, rank 1. At stake is where the passage ends. The writer ended it at 13:17 (\"Obey your leaders\"). The main other way was to cut at 13:16/13:17, which the writer itself says is the better-marked place on the text's signals, because the chain of linking words stops at 13:16 and 13:17 opens bare with a new subject. That cut was not taken because it would leave 13:17 as a one-verse passage, and the plan allows a single verse to stand alone only for the closing grace of 13:25 or a benediction. Two further rivals are recorded: cutting at 13:14/13:15, and one unit from 13:7 to 13:17. So the division rests on a granularity rule, not on the strongest textual signal.",
"who_decided":"The writer (the story is credited to claude-opus-5-5) drew the boundary. Both full readers, Fable (claude-fable-5-2) and Sonnet (claude-sonnet-5-5), each on its own, ruled 'keep the passage as the writer divided it', though Fable first read it as 13:10-13:16 and both called it very close. The disputes record also says it was sent on for Fable's end-of-campaign review and is 'Not ruled on yet'. The index does not name who will make that final call beyond 'Fable's review'.",
"still_open":"Whether 13:17 should stand alone, join 13:18-13:19 across the plan's parent seam, stay here, or share one passage with everything from 13:7; the question awaits Fable's review at the end of the campaign. The bare-text reader also drew a break at 13:16/13:17 and none at 13:17/13:18. Three Greek parse disagreements (13:15 gender twice, 13:17 voice) are recorded as not affecting the boundary.",
"quotes":quotes,
"could_not_find":["The full text of several fields cut off in the tool output ('more characters in the record'): the rest of the reviewers' notes, the escalation, the ruling reason and the story. Reading them needs --full, which the brief forbids.","Who exactly will make the final end-of-campaign ruling beyond 'Fable', and when.","Why the one-verse rule was set (the index only cites it as the plan's rule)."],
"hard_to_follow":["The ruling says 'keep the passage as the writer divided it' (by both full readers), while the same record says 'Not ruled on yet' and sent on to Fable's end review: two statuses side by side with no plain statement of which is final.","The one-page view (--unit without --trail) crashes with a LookupError on /entries/53, so a newcomer has to know to add --trail.","The 'hardest' list gives an in-book rank but a dash for the overall rank, and the 'WHAT WOULD CHANGE IT' quotes a reviewer's heading ('granularity rule decides 13:17') with a step number that is hard to place.","Tags such as INFERRED/MEASURED/EXTRACTED and phrases like 'onset', 'inclusio', 'pilcrow' are unexplained for a newcomer."]}
open(o+"\\find_test_F3.json","w",encoding="utf-8",newline="\n").write(json.dumps(d,ensure_ascii=False,indent=1)+"\n")
print(hashlib.sha256(open(o+"\\find_test_F3.json","rb").read()).hexdigest(),h)
