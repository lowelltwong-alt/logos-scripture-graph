import json,hashlib,sys
out=r"C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\find_FT3"
idx=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\decision_trail\index\decision_index_Luke.v1.jsonl"
raw=open(idx,'rb').read()
sha=hashlib.sha256(raw).hexdigest()
text=raw.decode('utf-8')
rows=[json.loads(l) for l in text.splitlines() if l.strip()]
flat="\n".join(json.dumps(r,ensure_ascii=False) for r in rows)
def strings(o):
    if isinstance(o,str): yield o
    elif isinstance(o,dict):
        for v in o.values(): yield from strings(v)
    elif isinstance(o,list):
        for v in o: yield from strings(v)
allstr=list(strings(rows))
quotes=[
"Whether 17:20-37 should be one passage. The end review should judge it from the text first.",
"One unit of 17:20-37 is a very close second, which is why confidence is low (INFERRED).",
"17:22 names the disciples in place of the Pharisees and turns from the kingdom to the days of the Son of Man, and the word kingdom does not come back in 17:22-37. The pointing words of 17:21 do come back at 17:23.",
"Disciples replace Pharisees as hearers, the Son of Man replaces the kingdom as subject, and days not yet seen replace what is already so (INFERRED).",
"A mention of the kingdom or of the Pharisees anywhere in 17:22-37.",
"the orchestrating session (claude-opus-5-5), which let the writer's boundary stand after both blind readers had weighed it",
"Is there a boundary at 17:21/17:22, between 17:20-21 and 17:22-37?",
]
bad=[q for q in quotes if not any(q in s for s in allstr)]
print("bad quotes:",bad)
if bad: sys.exit(1)
steps=[
(1,"python -B campaign\\decision_index\\show_decision.py --index Luke\\decision_trail\\index\\decision_index_Luke.v1.jsonl --hardest 10 --book Luke","Ranks the hardest units. Three tie at the lowest confidence (medium_low, score 3.336, both signals 'confidence, left_open'): M8-Luke-100 (17:20-21), M8-Luke-122 (21:20-28), M8-Luke-142 (23:50-54). Ties are ordered by verse. Seven more units sit just below at medium_low 2.936. No unit is rated lower than medium_low."),
(2,"python -B campaign\\decision_index\\show_decision.py --index ... --unit M8-Luke-100","Page for 17:20-21: medium_low, rank 1; still open whether 17:20-37 should be one passage; two items sent to the end review (NR-14, WD-07); both blind readers read 17:20-37 as one passage and called our line very close; neither drew the line first; orchestrating session kept the writer's boundary; other way = one unit 17:20-37."),
(3,"python -B campaign\\decision_index\\show_decision.py --index ... --unit M8-Luke-122","Page for 21:20-28: medium_low, rank 2; open whether 21:25 should begin a passage (BR-02, with end review); readers called it very close (Sonnet) and close (Fable); a Fable judge ruled the 21:20 front edge; other way = cut at 21:24/21:25."),
(4,"python -B campaign\\decision_index\\show_decision.py --index ... --unit M8-Luke-142","Page for 23:50-54: medium_low, rank 3; open whether the line belongs at 23:55 or 24:1 (NR-18); both readers ended at 23:56 and called it very close; other way = end at 23:56/24:1."),
(5,"python -B campaign\\decision_index\\show_decision.py --index ... --unit M8-Luke-100 --trail","Six recorded steps for 17:20-21: both readers kept the boundary after reading rows; disputes record 'gave the ground'; two confirm checks passed; NR-14 routed to end review (status open); WD-07 wording question routed (status open). Outcome: boundary kept, no word of the row changed. No separate step for writer_first_version, cross_check, author_response, escalation, change, later_audit."),
(6,"python -B campaign\\decision_index\\show_decision.py --index ... --unit M8-Luke-122 --trail (output saved; searched only for the words confidence/little/very close, not read whole)","Output saved; only keyword hits seen: 'very close' and 'little confidence' repeat what the unit page already said. Nothing that ranks 122 lower than 100."),
(7,"python -B campaign\\decision_index\\show_decision.py --index ... --unit M8-Luke-142 --trail (output saved, not read)","Generated for comparison; not read, so it contributed nothing to the answer."),
]
d={"schema":"m8_find_test.v1","book":"Luke","lane":"FT3","reviewer_model":"claude-sonnet-5-5","index_sha256":sha,
"rows_sha256":"f4906b74522280d18b3728d20012ed04338c73ad425ef25eea8120fb391c9b6d","disputes_sha256":"431208f936cbbe21d87ef6e38c2831a50802c7573a13213cae77a5cf362934e3",
"steps":[{"n":n,"command":c,"told_me":t} for n,c,t in steps],
"answer_decision_id":"M8-Luke-100","span":"Luke.17.20-Luke.17.21",
"answer":"The index rates three units equally low, at medium_low: 17:20-21, 21:20-28 and 23:50-54; nothing is rated lower. The tool lists 17:20-21 (M8-Luke-100) first only because ties go in verse order, so this answer is a choice among three tied candidates, and 17:20-21 is the one chosen. At stake: Jesus answers the Pharisees about the kingdom in 17:20-21, then speaks to the disciples about the days of the Son of Man in 17:22-37. The writer cut between 17:21 and 17:22. The other way is one passage, 17:20-37, which the record calls a very close second: both blind readers read it as one passage, and the pointing words of 17:21 come back at 17:23, so the Pharisees' question 'when' could govern the whole speech. The cut won because the hearers change from Pharisees to disciples, the subject changes from the kingdom to the Son of Man, and the word kingdom does not return in 17:22-37.",
"who_decided":"The orchestrating session (claude-opus-5-5) let the writer's boundary stand after both blind readers (claude-sonnet-5-5 and claude-fable-5-2) had weighed it. Neither reader drew the line first; both first read 17:20-37 as one passage. The index's story was told by claude-opus-5-5 on 2026-12-21.",
"still_open":"Whether 17:20-37 should be one passage. It is sent to the end review as NR-14 (is there a boundary at 17:21/17:22), status open with no answer yet, and a wording question WD-07 is also open. What would change it: a mention of the kingdom or of the Pharisees anywhere in 17:22-37.",
"quotes":quotes,
"could_not_find":["Which of the three tied units (17:20-21, 21:20-28, 23:50-54) the people were least sure of: the index gives all three the same confidence, medium_low, and does not separate them. 'Least sure' as one place is not answerable from it beyond a verse-order tie-break.","Any numeric or finer-than-medium_low confidence value for the answer unit.","The end review's answer to NR-14 or WD-07: both are open."],
"hard_to_follow":["Three-way tie at the top; the tool's ranking order within the tie is only verse order, which a newcomer could mistake for ranking by doubt.","Page text is truncated with '[N more characters in the record]' and the full text needs --full, which this test forbade; the 'sent to end review' line is cut mid-sentence on the unit page.","The 'gave the ground' label on the disputes record is unexplained, while its outcome says 'boundary kept; no word of the row changed', which reads as the opposite.","The tool console output is cut off by the harness, so output had to be saved to a file and read in ranges."]}
p=out+r"\find_test_FT3.json"
b=(json.dumps(d,ensure_ascii=False,indent=1)+"\n").encode("utf-8")
open(p,"wb").write(b)
print(hashlib.sha256(b).hexdigest(),sha)
