import json,hashlib,sys
idx=sys.argv[1]; out=sys.argv[2]
raw=open(idx,encoding='utf-8').read()
rows=[json.loads(l) for l in raw.splitlines() if l.strip()]
hay="\n".join(json.dumps(r,ensure_ascii=False) for r in rows)
flat=" ".join(json.dumps(r,ensure_ascii=False) for r in rows)
def texts(o):
    if isinstance(o,str): yield o
    elif isinstance(o,dict):
        for v in o.values(): yield from texts(v)
    elif isinstance(o,list):
        for v in o: yield from texts(v)
alltext=[t for r in rows for t in texts(r)]
# also nested JSON-in-string (disputes ruling field)
for t in list(alltext):
    if t.startswith('{') or t.startswith('['):
        try: alltext+=list(texts(json.loads(t)))
        except Exception: pass
sha=hashlib.sha256(open(idx,'rb').read()).hexdigest()
D="C:/Users/lowel/AppData/Local/Temp/claude/s/768519703158/scratchpad/heb_rev/lane_F1/find_test_F1.json"
cmdbase='python -B SP\\campaign\\decision_index\\show_decision.py --index SP\\Heb\\decision_trail\\index\\decision_index_Heb.v1.jsonl'
quotes=[
"Should 2:10-2:18 be one passage or two? The other way was to make one passage, 2:10-2:18.",
"boundary kept; wording changed in: device_notes",
"Whether 2:10-2:18 should be one passage. Fable's review at the end of the campaign settles it.",
"The two readings are close in strength, and the choice for a cut favours the smaller unit that can stand by itself (INFERRED).",
"What decided it is that the author's own voice resumes at 2:14 with a new claim, that the Son shared our flesh and blood, which the quotations were not brought to prove.",
"both blind readers, Fable (claude-fable-5-2) and Sonnet (claude-sonnet-5-5), each on its own; the orchestrating session (claude-opus-5-5), after checking the request against the files",
]
bad=[q for q in quotes if not any(q in t for t in alltext)]
if bad: print("MISSING",bad); sys.exit(1)
d={"schema":"m8_find_test.v1","book":"Heb","lane":"F1","reviewer_model":"claude-sonnet-5-5","index_sha256":sha,
"rows_sha256":"0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8","disputes_sha256":"794fff8fadda23c9492fd19cca72e74212f40ba9a8a84fc2a6bedb36e42a34ee",
"steps":[
{"n":1,"command":cmdbase+" --help","told_me":"Options list (--unit, --verse, --find, --hardest, --language, --moved, --json, --full). Not counted per the brief; listed for completeness."},
{"n":2,"command":cmdbase+" --hardest 5 --book Heb","told_me":"Five hardest units in Hebrews, all confidence medium_low. Rank 1 in-book is M8-Heb-005 (Heb.2.10-Heb.2.13, score 5.328; signals confidence, boundary_contested, objections); then 009, 016, 006, 017 at lower scores (4.713 to 4.113)."},
{"n":3,"command":cmdbase+" --unit M8-Heb-005","told_me":"The tool crashed with KeyError: 'choice' (show_decision.py line 43). No answer."},
{"n":4,"command":cmdbase+" --unit M8-Heb-005 --json | head -c 12000","told_me":"Raw row, but the output was too large and was saved to a file; only a 2 KB preview was shown (it covered reason and start of rejected_alternative)."},
{"n":5,"command":"Read of the saved tool-output file C:\\Users\\lowel\\.claude\\projects\\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\\c4ce2980-df54-472a-87b7-7a4cc63751b0\\tool-results\\bxjtw6zt3.txt","told_me":"The whole JSON row of M8-Heb-005: reason, rejected alternative (one unit 2:10-2:18), trail of 4 steps (two reviewer objections, the disputes-record ruling with story, final_check pass), difficulty signals, and many fields UNAVAILABLE."},
],
"answer_decision_id":"M8-Heb-005","span":"Heb.2.10-Heb.2.13",
"answer":"The least sure place is M8-Heb-005, Heb.2.10-Heb.2.13, marked medium_low and ranked the hardest in the book. At stake was whether 2:10-2:13 is a passage of its own or the first half of one longer passage, 2:10-2:18. Both blind readers first read it as one unit or nearly so, and the index calls the two readings close in strength. The cut was kept at 2:13/2:14 because the three quotations end at 2:13 and at 2:14 the author's own voice returns in a new causal sentence with a new claim, that the Son shared flesh and blood, which the quotations were not brought to prove. The smaller unit that can stand alone was favoured. Only the wording changed: the naming of two Old Testament sources at 2:12 and 2:13 was relabelled from inferred to assumed.",
"who_decided":"Ruling recorded as by both blind readers, Fable (claude-fable-5-2) and Sonnet (claude-sonnet-5-5), each on its own, and the orchestrating session (claude-opus-5-5) after checking the request against the files. The decision itself was keep the passage as the writer divided it. The index does not name the writer of the first version (writer_first_version is UNAVAILABLE).",
"still_open":"Whether 2:10-2:18 should be one passage; the index says Fable's review at the end of the campaign settles it, and that question was sent on for that review. Sonnet also noted a reader may prefer the longer passage.",
"quotes":quotes,
"could_not_find":["Who wrote the first version, the first-version boundary, the cross-check and the author's response: all marked UNAVAILABLE in not_recorded.","Any hold or escalation record: hold is UNAVAILABLE and the difficulty signal for escalated is 0.0, although the ruling text says the question was sent to the end review.","Whether the four other medium_low units (009, 016, 006, 017) were less sure in substance: I read only their ranking line, not their trails.","Any structured language disagreement: structured_disagreements is UNAVAILABLE."],
"hard_to_follow":["show_decision.py --unit M8-Heb-005 in plain text crashed with KeyError 'choice'; only the --json form worked, and its output was long enough to be saved to a file instead of shown.","Trail steps 1 and 2 are identical duplicates (same reviewer note, same location /rows/4).","The difficulty signals say reviewers_split 0.0 and escalated 0.0, but the record says Fable asked for a change and Sonnet kept, and that the question was sent on for the end review.","Reviewer verdict shown as 'change' with note 'Tier-only change', yet the ruling outcome says boundary kept and only wording changed; the notes are cut off mid-sentence.","Rank 1 in-book but rank 430 across M8 and five units are all medium_low, so 'least sure' rests on a computed score rather than a stated confidence difference.","final_check says the record names 45 units, while the book has 63 passages.","Many fields are the word UNAVAILABLE, and Greek and Hebrew-style notation (rp:, G3804, CITATION) is unexplained for a newcomer."]}
open(out,'w',encoding='utf-8',newline='\n').write(json.dumps(d,ensure_ascii=False,indent=1)+"\n")
print("ok",hashlib.sha256(open(out,'rb').read()).hexdigest())
