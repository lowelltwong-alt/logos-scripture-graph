import json, hashlib, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
IDX = SP + r"\Mark\decision_trail\index\decision_index_Mark.v1.jsonl"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\find_F2\find_test_F2.json"
cmd0 = r"python -B SP\campaign\decision_index\show_decision.py --index SP\Mark\decision_trail\index\decision_index_Mark.v1.jsonl"
steps = [
 {"n":1,"command":cmd0+" --hardest 5 --book Mark","told_me":"Ranked the five hardest units in Mark. Number 1 is W4-006 (Mark 6:30, one verse), the only one with confidence 'low'; the next four (W9-014 13:3-4, W9-007 13:1-2, W3-002 4:10-12, W10-010 14:51-52) are 'medium_low'."},
 {"n":2,"command":cmd0+" --unit W4-006","told_me":"Page for 6:30: decided but something still open; story, who decided (readers claude-fable-5-2 and claude-sonnet-5-5, writer claude-opus-5-5), decision 'keep 6:30 as the writer divided it, confidence low', the rival seam 6:29/6:30 and why it lost, and 'what would change it: no separate record'."},
 {"n":3,"command":cmd0+" --unit W4-006 --trail","told_me":"The four recorded steps: two blind readers each 'keep', their joint review row, and the disputes record (not sent to a judge; question goes to the end review of the book; would_change_it UNAVAILABLE). Also the writer's full reason and the doubts of both readers."}]
want = [
 "Confidence is held low because the pronoun addressed at 6:31 finds its group in 6:30, so the far edge is weaker by grammar than the near one (INFERRED).",
 "The rival is not taken because the report completes the sending of 6:7-13, which would otherwise stay open, and because the call to a deserted place at 6:31 starts a movement that the report does not foresee (INFERRED).",
 "keep 6:30 as the writer divided it, confidence low",
 "Whether 6:30 belongs with what precedes or opens the story of the lonely place at 6:31. For the end review.",
 "the two readers, claude-fable-5-2 and claude-sonnet-5-5, each on its own; the writer was claude-opus-5-5",
 "Not sent to a judge: Lowell's order sends a boundary to Fable only when the two readers disagree on it, and after reading the reasons both kept this one.",
]
txt = open(IDX, encoding="utf-8").read()
# also compare against JSON-decoded string values
vals=[]
def walk(o):
    if isinstance(o,str): vals.append(o)
    elif isinstance(o,list): [walk(x) for x in o]
    elif isinstance(o,dict): [walk(x) for x in o.values()]
for l in txt.splitlines():
    if l.strip(): walk(json.loads(l))
bad=[q for q in want if not any(q in v for v in vals)]
print("missing quotes:", bad)
if bad: sys.exit(1)
d = {"schema":"m8_find_test.v1","book":"Mark","lane":"F2","attempt_id":"mark_find_F2_a1","reviewer_model":"claude-sonnet-5-5",
 "index_sha256":"d66d789f9a40405a122e36f8451c60d705648ac134816b56622840ecf1e4864b",
 "rows_sha256":"4464980a9ae3d984f9157cdb17241e9232332b8c7e9d2cc55a191b02056aa540",
 "disputes_sha256":"6983e29e7fe1009689cc750081b8edb7448b29eb89998e0c0c091b7f9e72f4de",
 "steps":steps,"answer_decision_id":"W4-006","span":"Mark.6.30-Mark.6.30",
 "answer":"The least certain place is the one-verse passage at 6:30 (W4-006), the only one graded confidence 'low'. At stake was whether the apostles' return and report at 6:30 closes the mission begun at 6:7-13, or opens the next story of the quiet place at 6:31. The other way is a break between 6:29 and 6:30, making 6:30 the head of the deserted-place story; the writer says the group Jesus addresses at 6:31 is named in 6:30, the Byzantine-text paragraph mark stands at 6:30 and not at 6:31, and Mark's gathering verb usually sits at or near the head of a scene. It was divided as it was because the report completes the sending of 6:7-13, which would otherwise be left open, and because the call to a deserted place at 6:31 starts a movement the report does not foresee; the plan for the book also allows a one-verse bridge. Joining 6:30 to the death of John (6:21-29) was also refused, since the apostles do not appear there. Confidence stays low because the pronoun at 6:31 finds its group in 6:30, so the far edge is weaker than the near one.",
 "who_decided":"Both blind readers, claude-fable-5-2 and claude-sonnet-5-5, each on its own, agreed to keep the writer's division; the writer was claude-opus-5-5. No judge was called: both readers kept it, so under the owner's rule it was not sent to Fable. The plain-words ruling text was written by the coordinating session (claude-opus-5-5).",
 "still_open":"Whether 6:30 belongs with what precedes it or opens the story of the lonely place at 6:31. This is left for the end review of the book (a question in the end-review file). Nothing was changed.",
 "quotes":want,
 "could_not_find":["What would change the decision: the index says 'UNAVAILABLE' / no separate record.","The text of the end-review question itself and any result of it: the index only names where it will go, and I was told not to open other files.","What the writer's first version and any cross-check or author-response steps said: the tool reports no separate step for them."],
 "hard_to_follow":["The story paragraph says Mark uses the gathering word 'in its four other places' at or near the head of a scene, while the writer's text lists 5 places including 6:30 and calls the other four 'at or next to' a scene head: it is the same count but is worded as if it were an argument for and against.","The story says both readers 'drew the break before the verse' while also saying both 'could go either way' and 'first saw no break at one of its edges'; a newcomer cannot tell which edge (6:29/6:30 or 6:30/6:31) the readers first missed.","The rival is called 'strong' in the story yet the ruling reason given is one short sentence that does not mention the rival; the real argument is only in the trail step. The 'reason written by the coordinating session' is a rewrite, not the readers' own words.","Brackets of evidence tiers (INFERRED, EXTRACTED, MEASURED, REPORTED) and codes like G4863, RP, 'pilcrow' are unexplained for a newcomer.","'Confidence low' ranks first, but ranks 2-5 are 'medium_low' with higher scores; the order depends on a rule stated only in the tool's header line."]}
s=json.dumps(d,ensure_ascii=False)
open(OUT,"w",encoding="utf-8",newline="\n").write(s+"\n")
print(hashlib.sha256(open(OUT,"rb").read()).hexdigest())
