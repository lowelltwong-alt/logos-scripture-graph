import json,hashlib,re
L=[json.loads(l) for l in open('work/decs.jsonl',encoding='utf8')]
order="002 004 005 006 007 008 009 010 011 012 013 014 015 016 017 018 019 020 021 023 024 025 026 028 029 030 033 034 035 037 038 039 041 042 044 045 046 047 051 052 053 054 055 059 060 061 062 040 043".split()
assert [d['decision_id'] for d in L]==['M8-Heb-'+x for x in order], 'order'
# seam words found in condensed view
bad=[]
for d in L:
    t=open('work/C_%s.txt'%d['decision_id'],encoding='utf8').read()
    for s in d['seam_words']:
        if s not in t: bad.append((d['decision_id'],s[:40]))
print('seam not in view',bad)
words_src=[(1,'1:3','ὑψηλοῖς'),(2,'3:1','μέτοχοι'),(3,'3:8','σκληρύνητε'),(4,'3:15','σκληρύνητε'),(5,'3:16','Τινὲς / τίνες'),(6,'4:7','σκληρύνητε'),(7,'5:12','τίνα / τινὰ'),(8,'5:12','τὰ'),(9,'5:12','στοιχεῖα'),(10,'6:9','ἐχόμενα'),(11,'6:17','ᾧ'),(12,'7:15','περισσότερον'),(13,'9:6','παντὸς'),(14,'9:19','ὑσσώπου'),(15,'9:28','δευτέρου'),(16,'10:13','ὑποπόδιον'),(17,'10:27','ζῆλος'),(18,'10:32','Ἀναμιμνῄσκεσθε'),(19,'11:11','αὐτὴ / αὐτῇ'),(20,'11:11','Σάρρα / Σάρρᾳ'),(21,'11:23','τρίμηνον'),(22,'12:5','ἐκλέλησθε'),(23,'12:25','ἀποστρεφόμενοι'),(24,'13:4','πᾶσιν'),(25,'13:15','παντὸς'),(26,'13:15','ὁμολογούντων'),(27,'13:17','Πείθεσθε'),(28,'13:22','βραχέων')]
T="Checked: the YES/NO, the reason against the passage's own record, and rests_said_by against RF and RS in every field."
why={5:("The rests_said_by line names only Sonnet (RS end_review[1]: 'The accent differs ... the row reports both and leans on neither'). It leaves out Fable: RF's note on row 009 says the RP indefinite against the SBLGNT interrogative at 3:16 was 'confirmed in both parsed texts and neither chosen'. RF's end_review[0] list does not include 3:16, so Fable spoke of it only in that row note. The NO and the reason are true.","false"),
18:("The rests_said_by line says only 'no edge rests on it'. RS also says in its row-040 note that 'the row's reliance on the parse is a light one', and in end_review[10] that row 041's onset claim should be read as resting on the command sense. The line leaves that out. The reason text does carry the command-sense point, and the NO is true; RF does not speak of 10:32 (it is not in RF end_review[0]). Not true as written because the reader's caveat is missing.","false")}
words=[]
for n,v,w in words_src:
    if n in why: wd,vd=why[n]
    else:
        vd='true'
        if n in (3,4,6,10,22,23,27): wd="No reader spoke of this word: searched RF and RS (Greek, transliteration and verse forms); the verse appears only for other reasons. NO and the reason hold for the passage; rests_said_by is true."
        elif n in (19,20): wd="YES in part is true to the records: RS row 044 note says 'The case reading at 11:11 is correctly disclosed and no edge rests on it' and both readers lead their case against 11:11-11:12 with the case difference. RF's end_review[0] leaves 11:11 out because the forms themselves differ. The orchestrator's reading is labelled as its own."
        else: wd="NO and the reason hold. RF end_review[0] lists this verse with 'no edge, type or confidence rests on' any of them; RS end_review has edge_rests_on_it false. Nothing left out."
    words.append({"n":n,"verse":v,"word":w,"verdict":vd,"why":wd})
ff=[
{"kind":"false","text":"Fable judged the first 20 passages before its memory was condensed and the rest after, by its own account.","record":"DISPUTES_Heb.md section 8, third bullet","why":"No record says this. Searched every field of rows, RF, RS, C1, C2, requests, disputes and strategy for condens, memory, compact, first 20, first twenty, 20 rows, reset, context: the only hits are the word 'memory' in the 10:32-10:34 story and 'context' inside row 017's rival. RF book_level[0..8] contain nothing of the kind.","fix":"Remove it, or write UNAVAILABLE, or cite the record that holds it."},
{"kind":"false","text":"Sonnet checked no statement about the lexicon","record":"DISPUTES_Heb.md section 8, third bullet; RS rows[M8-Heb-001].note","why":"RS row 001 note: 'G5287 gloss claim (Abbott-Smith: substance for 1:3; assurance for 3:14, 11:1) matches the lexicon entry'. So Sonnet did check a lexicon statement. RS also checked Strong's lists against the lexical layer in rows 002 and 003.","fix":"Say Sonnet checked the lexicon statement of row 001 (and the Strong's lists), and that it did not check the others, if that is what the records show."},
{"kind":"false","text":"all 71 were then checked against the lexicon by the orchestrating session and found true","record":"DISPUTES_Heb.md section 8, third bullet","why":"No record holds this check or the number 71 for it (the only 71 in the records is the C2 count of text-then-reference patterns, a different thing). Not found by search in any record; it cannot stand as written.","fix":"Cite where the check is recorded, or remove the sentence, or mark it UNAVAILABLE."},
{"kind":"missing","text":"Where Fable first read one longer passage and the book has two, and it kept the cut: 2:13/2:14, 5:4/5:5, 5:14/6:1, 7:22/7:23, 10:14/10:15 and 11:19/11:20.","record":"DISPUTES_Heb.md section 7, third bullet; RF book_level[0]","why":"RF book_level[0] names eight finer cuts inside its own units: 2:13/2:14, 4:5/4:6, 5:4/5:5, 5:14/6:1, 7:14/7:15, 7:22/7:23, 10:14/10:15, 11:19/11:20. The bullet lists six and leaves out 4:5/4:6 (row 010) and 7:14/7:15 (row 024). Section 1 for row 010 says both reviewers read 4:1-4:11 as one passage.","fix":"Add 4:5/4:6 and 7:14/7:15, or say 'six of eight'."},
{"kind":"missing","text":"What is still open (section 7) as a whole","record":"DISPUTES_Heb.md section 7; disputes.json still_open of rows 009, 010, 013, 018, 020, 024, 033, 053, 054, 055, 059","why":"Open questions recorded in the entries and not in section 7: 3:19/4:1 strength (009); whether 4:1-4:11 should be one passage (010); whether 4:14-4:16 belongs with what comes before (013); the front break 6:3/6:4 (018); the missing paragraph mark at 7:1 (020); whether 7:18-7:19 judges 7:16 or all of 7:11-7:17 (024); the sense of the covenant/will word at 9:16-9:17 (033); whether 12:12 is the last step of the 12:4-12:11 teaching (053, 054); the front break 12:13/12:14 (055); whether 059 should stop at 13:8 (059). The section is headed as what is still open.","fix":"Add these, or say the section lists only the questions sent to Fable's end review."}]
R=json.load(open('partial_K2.json',encoding='utf8'))
bad_dec=[d for d in L if d['grade']!='real']
stories_false=[d['decision_id'][-3:] for d in L if d['story_faults'] and any(f['kind']=='false' for f in d['story_faults'])]
stories_inc=[d['decision_id'][-3:] for d in L if d['story_faults'] and not any(f['kind']=='false' for f in d['story_faults'])]
ef=[d['decision_id'][-3:] for d in L if d['entry_faults'] and any(f['kind']=='false' for f in d['entry_faults'])]
ei=[d['decision_id'][-3:] for d in L if d['entry_faults'] and not any(f['kind']=='false' for f in d['entry_faults'])]
out={"schema":"m8_record_check.v2","book":"Heb","lane":"K2","reviewer_model":"claude-sonnet-5-5","disputes_sha256":"794fff8fadda23c9492fd19cca72e74212f40ba9a8a84fc2a6bedb36e42a34ee","rows_sha256":"0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8","verdict":"fail","decisions":L,"words":words,"front_faults":ff,"decisions_missing":[],"row_statements_false":[],"boundary_wrong":[],"note":"All 49 grades are real. Fail rests on entry faults, story faults, 2 words whose rests_said_by omits a reader's remark, and 5 front faults. No row statement and no boundary found wrong. Part D by script over RF, RS, C1, C2, requests and rows: every one of the 47 listed units has a trigger; the 14 unlisted non-sample units hold only parse-difference items or non-objection items. No listing or glob was run (E-19)."}
s=json.dumps(out,ensure_ascii=False,indent=1)+"\n"
open('record_check_K2.json','w',encoding='utf8',newline='\n').write(s)
b=open('record_check_K2.json','rb').read()
print(hashlib.sha256(b).hexdigest(), b.count(b'\r'))
print({'sf':stories_false,'si':stories_inc,'ef':ef,'ei':ei,'wf':[w['n'] for w in words if w['verdict']!='true'],'ff':len(ff)})
