import json,re,hashlib,io
from collections import Counter
IN='in/';OUT='out/'
dec=[]
for i in range(1,37):
    f=f'{OUT}dec_P{i:02d}.json'
    s=open(f,encoding='utf-8').read()
    if 'ἀρχιερεύς' in s:
        s=s.replace('Χριστὸς δὲ παραγενόμενος ἀρχιερεύς','Χριστὸς δὲ παραγενόμενος ἀρχιερεὺς'); open(f,'w',encoding='utf-8',newline='\n').write(s)
    dec+=json.loads(s)
G=json.load(open(IN+'records/greek_disagreements.v6.json',encoding='utf-8'))
words=[]
special_none={3,4,6,10,22,23}
for n,p in enumerate(G['pairs'],1):
    v=p['verse']; w=p['rp']['word']
    if n==27:
        verdict='false'
        why=("W1 says 'no reviewer spoke of this word'. Fable did: row 060 strongest_rival and note, and end_review[1] ('two bare plural imperatives; G3982 at 13:17 and 13:18'). Sonnet did: row 061 note ('Leaders verb (G3982) in 13:17 and 13:18'). Neither remarked on the voice difference (middle in RP, passive in SBLGNT), but both spoke of the word as a bare plural imperative, which is the point the reason relies on. Fix: cite Fable end_review[1] and Sonnet row 061 note, and say neither remarked on the voice difference.")
    elif n in special_none:
        verdict='true'; why="The pair, the codes and the boundary reason match greek_disagreements.v6.json; the claim 'no reviewer spoke of this word' held under search.py over RF, RS, C1, C2 and C3 for the Greek and transliterated forms (0 hits)."
    elif n in (19,20):
        verdict='true'; why="Matches the pair and its reason. Minor omission, not a fault: Fable's end_review[0] excludes 11:11 and its row 044 note says the question who receives power at 11:11 is left open; W1 does not cite that carve-out."
    elif n==5:
        verdict='true'; why="Matches the pair and its reason. Minor omission, not a fault: Sonnet's end_review note ('a reading difference as well as a parse; leans on neither') is not cited."
    else:
        verdict='true'; why="Pair, codes, reads and reason match greek_disagreements.v6.json; the 'said by' line matches Fable end_review[0] and Sonnet end_review[0..14] where it cites them."
    words.append({'n':n,'verse':v,'word':w,'verdict':verdict,'why':why})
front=[{'text':'They asked for changes of wording in 12.','why':"12 is the count of rows where Fable (10) and Sonnet (2) gave the verdict 'change'. But request_origin.v3.json and disputes.json record 17 passages changed at their request: 5 more (024, 025, 037, 042, 055) were asked by Fable through its book-level notes while its row verdict was 'keep' (024, 042 shown). disputes.json lists 'Fable objected to its wording' or 'Sonnet objected to its wording' for 17 passages. The sentence is incomplete and reads as 12 passages.",'fix':"They asked for changes of wording in 17 passages: 12 by their row verdicts (Fable 10, Sonnet 2) and 5 more by Fable's book-level notes."}]
c3=[
 {'decision_id':'M8-Heb-041','finding':"C3 faulted 'Habakkuk 2' as a name the strategy does not give.",'right':'ORCH','why':"book_strategy_Heb.md line 98 names Habakkuk 2 at 10:37-10:38."},
 {'decision_id':'M8-Heb-053','finding':"C3 change 39 'wrong' and its 'false' fault on lxx_vs_mt: the strategy does not name Proverbs.",'right':'ORCH','why':"book_strategy_Heb.md line 97 names Proverbs 3 for 12:5-6 ('introduced by a form outside the family')."},
 {'decision_id':'M8-Heb-053','finding':"C3 wording fault on '7 of the 8 verses, 12:5 to 12:11'.",'right':'ORCH','why':"The count is true: the paid- stem stands in 12:5 to 12:11, seven of the eight verses of 12:4-12:11. C3 is right only that the wording is easy to misread; that is label item 32, already known and not a row_statements_false item."},
 {'decision_id':'M8-Heb-054','finding':"C3 said Abbott-Smith marks G3886 as Septuagint wording is wrong; its quoted entry 'παρειμένας χεῖρας, He 12:12 (LXX ἀνειμ-)' is the headword form of G3935.",'right':'ORCH','why':"The row tags list both G3886 and G3935; C3's quoted entry has the G3935 form. Fable and Sonnet found G3886 marked LXX, and the orchestrating and coordinating sessions say its entry ends 'He 12:12(LXX)'. REPORTED by others: I did not open the dictionary file."},
]
nc=[
 "Abbott-Smith dictionary file was not opened: the G3886 'He 12:12(LXX)' entry rests on Fable, Sonnet and the two sessions (REPORTED).",
 "Not in my files, so unchecked: decision_trail/readers/RF/FINAL_REPORT.md and its claim that Fable judged the first 20 rows before its context was condensed; decision_trail/lexicon_check.v1.json and 'all 71 statements true'; decision_trail/readers/breaks_shown_first.v1.json and the '51 other edges' count; the K1, K2, F1 and F2 results in NOTES.md steps; 'Sonnet had listed the verse ranges of all 63 passages before it read the letter'; the '146 places, 135 and 128' SBLGNT-difference counts; any claim of what was on a reader's screen.",
 "Coverage of the confirm readers: C1 and C3 each checked 45 of 63 rows, C2 13. Rows 012, 013, 032, 033, 034, 035, 040, 044-050 and 060-063 had no C1/C3 pass. D1's intro says the third confirm reader 'was shown all of it', true of its 45 rows only.",
 "Row 033 lxx_vs_mt mentions 'Ex 24:8' with no tier of its own; no confirm reader checked row 033.",
 "Judgment calls, not checked against a record: row 038 'Fable had passed the wrong figure'; row 037 'first person plural' carried by the pronoun alone; stories 030 and 039 say 'too late for another fix round' (a process claim).",
 "Row 042 entry says 'four labels' (items 8-11); C3 items 25 and 26 make six, and the story's 'six more' is consistent.",
 "Observation, not a fault: row 048 device_notes says 'no wording difference' although capitals and punctuation differ (Πάσχα/πάσχα, χριστοῦ/Χριστοῦ); Fable and Sonnet accepted it.",
 "Observation, not a fault: D1 has no per-passage line for 3:1-3:6 (its still_open is 'Nothing.'), and merges 7:11-7:14 and 7:15-7:19 lines as in disputes.json; D1 lists 7:11-7:19 in section 7 too.",
 "Fable 'names a lexicon in 29 passages' matches a search for Abbott (29 rows); a wider search (lexicon, gloss) gives 30. D1 and NOTES.md agree with each other.",
 "NOTES.md and D1 counts checked by script and found true: 63 passages, 56 entries, 17 Fable first readings, 3+4 Sonnet readings, 37/14/11 B1 marks, 47 printed (28 named, 19 edge), 32 of 47 and 5 of 15 drawn by B1, Fable 45 of 47 and 9 of 15, 8 of 9 with a paragraph mark in the WEB, 35 of 55 and 2 of 7 at capitals, 11 of 12 chapter starts, 24 of 49 internal boundaries close in C3, 42 changes (14 by the orchestrator, texts verbatim in NOTES.md), 33 label items, 22 C3 faults, 28 Greek pairs. L1.md equals request_origin.v3.json, marks_B1 and disputes.json by script."
]
note=("Hebrews record check, lane K3. 58 reasons graded: all 58 real, none thin or false; entries and stories true for all (003 and 040 part A only). "
 "Failures: word 27 (Heb.13.17 Πείθεσθε) in W1 says no reviewer spoke of it, but Fable and Sonnet did; and D1 says changes of wording were asked in 12 passages where the records show 17. "
 "No hard decision is missing; no row statement is false; no boundary is called wrong. All four C3 points are for the orchestrating session. I ran no listing and no glob.")
out={'schema':'m8_record_check.v2','book':'Heb','lane':'K3','reviewer_model':'claude-sonnet-5-5',
 'disputes_sha256':'29f1a6dff44ae436b6e0ca822c5fb1b7d136f8699f14f6b862df1c12d3d33706','rows_sha256':'0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8',
 'verdict':'fail','decisions':dec,'words':words,'front_faults':front,'notes_faults':[],'decisions_missing':[],'c3_findings':c3,'row_statements_false':[],'boundary_wrong':[],'not_checked':nc,'note':note}
data=json.dumps(out,ensure_ascii=False,indent=1)+'\n'
open(OUT+'record_check_K3.json','w',encoding='utf-8',newline='\n').write(data)
b=open(OUT+'record_check_K3.json','rb').read()
print(hashlib.sha256(b).hexdigest(), b'\r' in b)
g=Counter(d['grade'] for d in dec); print(g, len(dec),len(words), [w['n'] for w in words if w['verdict']=='false'])
print([d['decision_id'] for d in dec if d['story'] not in ('true',None) or d['entry'] not in ('true',None)])
