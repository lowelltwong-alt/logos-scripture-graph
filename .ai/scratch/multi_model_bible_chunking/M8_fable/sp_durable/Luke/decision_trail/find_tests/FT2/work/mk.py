import json,sys
idx,out=sys.argv[1],sys.argv[2]
raw=open(idx,encoding='utf-8').read()
def flat(o,acc):
    if isinstance(o,str): acc.append(o)
    elif isinstance(o,dict):
        for v in o.values(): flat(v,acc)
    elif isinstance(o,list):
        for v in o: flat(v,acc)
acc=[]
for l in raw.splitlines():
    if l.strip(): flat(json.loads(l),acc)
big="\n".join(acc)
quotes=[
"One unit of 17:20-37 is a very close second, which is why confidence is low (INFERRED).",
"Disciples replace Pharisees as hearers, the Son of Man replaces the kingdom as subject, and days not yet seen replace what is already so (INFERRED).",
"A mention of the kingdom or of the Pharisees anywhere in 17:22-37.",
"Whether 17:20-37 should be one passage. The end review should judge it from the text first.",
"17:22 names the disciples in place of the Pharisees and turns from the kingdom to the days of the Son of Man, and the word kingdom does not come back in 17:22-37.",
"the orchestrating session (claude-opus-5-5), which let the writer's boundary stand after both blind readers had weighed it",
"Is there a boundary at 17:21/17:22, between 17:20-21 and 17:22-37?",
]
bad=[q for q in quotes if q not in big]
print("missing:",bad)
S=lambda n,c,t:{"n":n,"command":c,"told_me":t}
base="python -B SP\\campaign\\decision_index\\show_decision.py --index SP\\Luke\\decision_trail\\index\\decision_index_Luke.v1.jsonl"
steps=[
S(1,base+" --hardest 5","Ranked the hardest units. Three tie at the top: M8-Luke-100 (17:20-21), M8-Luke-122 (21:20-28), M8-Luke-142 (23:50-54), all confidence medium_low, score 3.336, ordered by verse. No unit lower than medium_low."),
S(2,"for u in 100 122 142: "+base+" --unit M8-Luke-$u (output to console, saved by tool)","Output too large; only the first part of M8-Luke-100 was visible: still open whether 17:20-37 should be one passage; decided by the orchestrating session; two items sent to the end review."),
S(3,"sed -n 1,200p <tool-saved copy of step 2 output>","Re-read of the saved step 2 output; showed the same truncated start, nothing new."),
S(4,"same three --unit commands re-run with output to files in work\\, then sed -n 1,60p work\\u100.txt","Full one-page view of M8-Luke-100: story, who decided, the other way (one unit 17:20-37), what would change it."),
S(5,"cat work\\u122.txt; cat work\\u142.txt","One-page views of 122 and 142. Each also medium_low and each with one open item for the end review (BR-02 and NR-18). Nothing in them marks either as less sure than 100."),
S(6,base+" --unit M8-Luke-{100,122,142} --trail  (to files; cut -c1-900 of t100)","Trails saved; the console view was cut off."),
S(7,"grep -n -i -E 'confidence|step lines' work\\t100.txt t122.txt t142.txt","All three show identical signals: confidence 0.812, language 0.4, left_open 1.0. The index gives no finer difference in sureness between them. 100 has two open items (NR-14, WD-07); 122 and 142 have one each."),
S(8,"sed -n 9,60p work\\t100.txt","Full trail of M8-Luke-100: both blind readers first read 17:20-37 as one passage and called the line very close; ruling by the orchestrating session; two items left open."),
]
d={"schema":"m8_find_test.v1","book":"Luke","lane":"FT2","reviewer_model":"claude-sonnet-5-5",
"index_sha256":"f3cc7edb723b375dd678146c8a4115ef9478467ef18037035fffa865c6778663",
"rows_sha256":"f4906b74522280d18b3728d20012ed04338c73ad425ef25eea8120fb391c9b6d",
"disputes_sha256":"373cee6a20010475ad0501a8aefa52bdecb450384b20dcae79ec1c70d29945a1",
"steps":steps,"answer_decision_id":"M8-Luke-100","span":"Luke.17.20-Luke.17.21",
"answer":"The index does not single out one place: three units tie as least sure (medium_low, identical signal scores): M8-Luke-100, 122 and 142. I chose M8-Luke-100 because the tool ranks it first and it has two items sent on to the end review where the others have one; that is a tie-break of mine, not something the index states. At stake: whether the two verses where the Pharisees ask when the kingdom comes should stand alone, or be joined with the long speech to the disciples (17:20-37 as one passage). Both blind readers first read it as one passage and called the line very close. The writer cut at 17:21/17:22 because the hearers change from Pharisees to disciples, the subject changes from the kingdom to the days of the Son of Man, and the word kingdom does not return in 17:22-37. The pointing words of 17:21 do recur at 17:23, which is the best case for the long reading.",
"who_decided":"The orchestrating session (claude-opus-5-5), which let the writer's boundary stand after both blind readers (claude-sonnet-5-5 and claude-fable-5-2) had weighed it; the first division was by the lean-process writer. The ruling is recorded as 'keep 17:20-17:21'.",
"still_open":"Whether 17:20-37 should be one passage; the question NR-14 (is there a boundary at 17:21/17:22) is sent to the end-of-campaign Fable review with no answer yet, and WD-07 (wording of a remark about the pointing word in 17:21) is also open. It would be overturned by a mention of the kingdom or the Pharisees in 17:22-37.",
"quotes":quotes,
"could_not_find":["The index does not say which of the three medium_low units (Luke-100, 122, 142) is least sure; it gives them the same confidence label and the same signal scores.","No numeric confidence per unit beyond the label medium_low and the shared signal value 0.812 was found."],
"hard_to_follow":["The question asks for 'the one' least sure, but three units tie; only the tool's verse-order tie-break puts 100 first.","Display output was cut off ('[... more characters in the record]') and needed --full or --trail to read.","The first mention of who divided is 'the writer' while the ruling is by the orchestrating session; the writer's identity is not clearly named on the one-page view."]}
open(out,"w",encoding="utf-8",newline="\n").write(json.dumps(d,ensure_ascii=False,indent=1)+"\n")
