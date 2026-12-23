import json,hashlib
O=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_F2"
IDX=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\decision_trail\index\decision_index_Heb.v1.jsonl"
raw=open(IDX,'rb').read()
txt=raw.decode('utf-8')
def run(n,c,t): return {"n":n,"command":c,"told_me":t}
B="python -B SP\\campaign\\decision_index\\show_decision.py --index SP\\Heb\\decision_trail\\index\\decision_index_Heb.v1.jsonl"
steps=[
run(1,"python -B SP\\campaign\\decision_index\\show_decision.py --help","Lists options: --unit, --verse, --find, --hardest, --language, --moved. (not counted per brief)"),
run(2,B+" --hardest 5","Ranks hardest units; M8-Heb-060 (Heb.13.10-Heb.13.17) is #1, confidence low, score 3.952; next is M8-Heb-005, medium_low."),
run(3,B+" --unit M8-Heb-060","Full trail: why the unit ends at 13:17, rival cut at 13:16/13:17, readers' doubts, ruling 'keep', still_open, and a note that several fields are NOT RECORDED. Some long fields are cut ('N more characters in the record'); --full not used."),
run(4,"python (work\\mk.py) reading the index file to check that each quote occurs in it","Quote check run by script; result reported in final message."),
]
quotes=[
"The main rival cuts at 13:16/13:17, and on the signals of the text it is the better-marked place",
"It is not taken because 13:17 would then stand alone before the seam at 13:18",
"keep the passage as the writer divided it",
"Whether 13:17 should stand alone, join 13:18-13:19, stay here, or share one passage with everything from 13:7. Fable's review at the end of the campaign settles it.",
"both blind readers, Fable (claude-fable-5-2) and Sonnet (claude-sonnet-5-5), each on its own",
]
chk={}
for q in quotes:
    chk[q]= (q in txt)
print(chk)
d={"schema":"m8_find_test.v1","book":"Heb","lane":"F2","reviewer_model":"claude-sonnet-5-5",
"index_sha256":hashlib.sha256(raw).hexdigest(),
"rows_sha256":"0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8",
"disputes_sha256":"1ae2d3e0ef9b55180c2b40907f69392fa450a4532ed8c42216cc05ce11e454c0",
"steps":steps,"answer_decision_id":"M8-Heb-060","span":"Heb.13.10-Heb.13.17",
"answer":"The index ranks M8-Heb-060 (13:10-13:17, the passage about the altar) as the hardest in the book, with confidence low. At stake was where it ends. The writer ended it at 13:17 (\"Obey your leaders\"), closing a frame that opens with the leaders at 13:7. The other way was to end at 13:16 and let 13:17 stand apart; the record itself says that on the words alone this is the better-marked seam, because the chain of linking words from 13:11 stops at 13:16 and 13:17 opens bare with a new subject. It was not taken because 13:17 would then be a one-verse passage, and the plan allows a single verse alone only for the closing grace of 13:25 or a benediction. Two further rivals (a cut at 13:14/13:15, and one unit 13:7-13:17) were also rejected. The outcome is 'boundary kept; wording unchanged'.",
"who_decided":"The ruling field names both blind readers, Fable (claude-fable-5-2) and Sonnet (claude-sonnet-5-5), each on its own, deciding to keep the passage as the writer divided it. The same record says the question was sent on for Fable's review at the end of the campaign and is not yet ruled on. The index does not name a final single decider.",
"still_open":"Whether 13:17 should stand alone, join 13:18-13:19, stay here, or share one passage with everything from 13:7; Fable's end-of-campaign review is to settle it. Also not recorded for this unit: writer_first_version, author_response, escalation, change, final_check, open_items, later_audit.",
"quotes":quotes,
"could_not_find":["The tail of several long fields (the ruling reason, the escalation text, the reviewer note, the story) is cut in the tool output; the cut part is only reachable with --full, which opens other project files and was forbidden.","Fields marked NOT RECORDED: writer_first_version, author_response, escalation, change, final_check, open_items, later_audit.","No single named final decider."],
"hard_to_follow":["The ruling says 'keep' as decided by both blind readers, yet the escalation text says 'Not ruled on yet'; both appear in the same trail step.","The 'hardest' ranking is by confidence and signals, and 'low' confidence sits beside 'keep' with the writer's own admission that the rival is better marked.","Trail step 1 note is truncated mid-sentence ('I do not ask for a chan ...').","Labels such as 'lean process, this checkout', 'dispute record: gave the ground' and the bracketed (MEASURED)/(INFERRED) tags are not explained for a newcomer.","Three Greek parsing disagreements are listed in the trail but the record says none bears on the boundary; a newcomer must read each to learn that."]}
open(O+r"\find_test_F2.json",'w',encoding='utf-8',newline='\n').write(json.dumps(d,ensure_ascii=False)+"\n")
print(hashlib.sha256(open(O+r"\find_test_F2.json",'rb').read()).hexdigest())
