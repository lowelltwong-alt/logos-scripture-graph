from common import *
import json,hashlib
OUT=r'C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_C1\confirm_C1.json'
C=ch(); L=C['changes']; ids=[x['decision_id'] for x in C['rows_to_check']]
R={r['decision_id']:r for r in rows(2)}
S='book_strategy_Heb.md'
N={1:('strategy names Ps 2 (1:5), Ps 110 (1:13)',''),2:('strategy: Ps 2 text of 1:5 quoted again at 5:5',''),3:('row text and strategy',''),
4:('Heb_rp/sbl, concordance G2424 (14 refs, 4:8 is Joshua), Abbott-Smith',''),5:('strategy names Ps 8 at 2:6-8',''),
7:('strategy names no source for Ps 22 or Is 8',' ASSUMED is the right tier.'),8:('strategy names no source for Num 12:7',' ASSUMED right.'),
9:('strategy names Ps 95 at 3:7-11; verse numbers ASSUMED',''),10:('strategy names no source for Gen 2:2',' ASSUMED right; "from the account of the seventh day" carries no label but is not false.'),
11:('strategy names Ps 2:7 (5:5) and Ps 110:4 (5:6)',' Note: two refs in this row still carry the same fault (see row 015).'),12:('strategy rule 9 (6:2 baptismal debates)',''),13:('strategy rule 9 (6:4-6:6 apostasy)',''),
14:('strategy names no source for Gen 22:17',' ASSUMED right.'),15:('strategy names no source for Gen 14',' ASSUMED right.'),16:('strategy names Ps 110:4 at 7:17/7:21 (and 5:6)',''),17:('strategy names Ps 110:4 at 7:17',''),18:('strategy names Ps 110:4 at 7:21',''),
19:('strategy names no source for Exod 25:40',' ASSUMED right.'),20:('strategy names no source for Exod 25:40',' ASSUMED right.'),21:('strategy names Jer 31 at 8:8-12',''),22:('strategy names Jer 31; verse numbers ASSUMED',''),
23:('row 030 confidence_reason states a doubt (9:1-9:10 frame via G1345)',' high to medium is right; the reason does not state a level, so no conflict.'),24:('strategy names Ps 110:1 at 1:13; extract concordance run of 3 words',''),25:('strategy names Ps 110:1 at 1:13',''),
26:('strategy names Jer 31 re-quoted at 10:16-17',''),27:('lcr over RP and SBLGNT texts: 9/9 and 12/4',' Numbers re-run and true.'),28:('strategy section 5: P17 grade C',''),
29:('strategy rule 9 lists whether 11:1 is a definition of faith',''),30:('strategy names only the chapter, Proverbs 3',' ASSUMED for 3:11-12 is right.'),31:('strategy rule 9 lists 12:16-12:17 among apostasy warnings',''),32:('strategy section 4 mentions the chapter-13-added theory','')}
changes=[]
for i,x in enumerate(L,1):
    if i==6:
        changes.append({'change':6,'decision_id':x['decision_id'],'verdict':'wrong','checked_against':'book_strategy_Heb.md section 3 (2:7 paragraph)',
         'note':'The after text labels the longer form of 2:7 ASSUMED and its absence from both witnesses MEASURED. The strategy says the hardness entry REPORTS that the two forms exist (so REPORTED, not ASSUMED), and says that the longer form stands in neither witness is INFERRED because no pinned file gives its words (so MEASURED is unsupported). "Both print the short form" also has no label. Fix: "the book strategy reports that a longer form of 2:7 exists (REPORTED); that it stands in neither is INFERRED, since no pinned file gives its words".'}); continue
    cA,extra=N[i]
    changes.append({'change':i,'decision_id':x['decision_id'],'verdict':'right','checked_against':cA+('; v1 before-text and v2 after-text compared by script' if i==1 else ''),'note':'After text true to the source and label right.'+extra})
def fault(d,field,text,why,fix):
    v=R[d][field]; v=' '.join(v) if isinstance(v,list) else v
    assert text in v,(d,field,text)
    return {'field':field,'text':text,'why':why,'fix':fix}
F={}
F['M8-Heb-004']=[fault('M8-Heb-004','device_notes','a longer form is known elsewhere (ASSUMED) and stands in neither of them (MEASURED)','Change 6 text is wrong: the strategy REPORTS that the two forms exist and marks the absence from both witnesses INFERRED.','a longer form of 2:7 is reported by the book strategy (REPORTED); that it stands in neither is INFERRED, since no pinned file gives its words')]
F['M8-Heb-015']=[fault('M8-Heb-015','boundary_evidence_refs','rp:Heb.1.5 (where the text from Ps 2:7 is quoted before) (MEASURED)','Names Ps 2:7 under MEASURED; no OT text is pinned and the strategy REPORTS the source. Same fault family as changes 24 and 25.','rp:Heb.1.5 (where the text quoted again at 5:5 stands, which the book strategy names as Psalm 2 (REPORTED); the shared words are MEASURED)'),
 fault('M8-Heb-015','boundary_evidence_refs','rp:Heb.5.6 (CITATION; the text from Ps 110:4) (EXTRACTED)','The CITATION family hit is EXTRACTED but the source name Ps 110:4 is REPORTED from the strategy, not EXTRACTED.','rp:Heb.5.6 (CITATION family hit (EXTRACTED); the book strategy names the text as Psalm 110:4 (REPORTED))')]
F['M8-Heb-024']=[fault('M8-Heb-024','device_notes','The quotation at 7:17 is Ps 110:4, from','Source identification labelled INFERRED; the strategy names Ps 110:4 at 7:17 (REPORTED), as the same row lxx_vs_mt now says (change 17).','Split: the extent from the Σὺ ἱερεὺς to the verse close is INFERRED; the source Ps 110:4 is REPORTED by the strategy')]
F['M8-Heb-025']=[fault('M8-Heb-025','device_notes','The quotation is Ps 110:4, from','Same as row 024: source identification labelled INFERRED though the strategy names Ps 110:4 at 7:21 (REPORTED, change 18).','Split: extent INFERRED; source name REPORTED by the strategy')]
F['M8-Heb-037']=[fault('M8-Heb-037','boundary_evidence_refs','web:Heb.1.13 (the earlier quotation of Ps 110:1) (MEASURED)','Names Ps 110:1 under MEASURED; the source is REPORTED by the strategy. Changes 24 and 25 mended the same fault elsewhere in this row.','web:Heb.1.13 (the text quoted there, which the book strategy names as Psalm 110:1 (REPORTED); the words 10:13 shares with it are MEASURED)')]
rws=[]
for d in ids:
    r=R[d]; f=F.get(d,[])
    rws.append({'decision_id':d,'span':r['span'],'verdict':'fault' if f else 'true','claims_checked':0,'faults':f,'edges':'right','proposed':[],
      'note':'Greek quotes, G counts, parse codes, sign/difference/pilcrow marks, WEB paragraph starts, inventory families and Abbott-Smith wording checked by script against the extracts; no false claim found beyond the listed faults.' if not f else 'Label fault only; the facts stated are true.'})
LB_=[{'decision_id':d,'field':'device_notes','text':t,'why':w} for d,t,w in []]
left=[{'decision_id':'M8-Heb-013','field':'boundary_rationale','text':'a sweep of RP\'s parsing finds 0 first person plural forms in 5:1-5:10 (REPORTED)','why':'Label drift: the zero count is a counted result (MEASURED) over REPORTED parse labels; row 004 labels the same kind of sweep MEASURED, rows 013, 016, 018, 019 label it REPORTED. All counts are true; label only, low severity.'}]
for d,t in [('M8-Heb-016','a sweep of RP\'s parsing finds 0 first or second person forms in 5:1-5:10 (REPORTED)'),('M8-Heb-018','0 first or second person forms in 6:4-6:8, between the first person plural verbs of 6:3 and 6:9 (REPORTED)'),('M8-Heb-019','0 first or second person forms in 6:13-6:17 (REPORTED)')]:
    left.append({'decision_id':d,'field':'boundary_rationale','text':t,'why':'Same label drift as row 013 (count labelled REPORTED, row 004 labels the same sweep MEASURED); label only, low severity.'})
for x in left:
    v=R[x['decision_id']]['boundary_rationale']; assert x['text'] in v,(x['decision_id'])
out={'schema':'m8_heb_confirm.v1','book':'Heb','lane':'C1','reviewer_model':'claude-sonnet-5-5','rows_sha256':'dcbf773589e6491b24de0b1814c64390c6484ba32c1277512eab19c2f1e496ba',
'verdict':'fail','checked_decision_ids':ids,'changes':changes,'rows':rws,'left_behind':left,'open_end_rulings':[],
'note':'Fail: change 6 is wrong (row 004), and label faults remain in rows 015, 024, 025, 037 (OT source name under MEASURED, EXTRACTED or INFERRED where the strategy REPORTS it). Scan of all 63 rows for OT source names: no other unmended instance; the ASSUMED ones name sources the strategy does not name. Three rows have confidence high: 001, 036, 063; none states a doubt that conflicts with high (001 lists evidence against but concludes it shows a transition). Not checked: any OT text (none pinned); full Abbott-Smith/LSJ wording beyond the quoted senses; the reading behind each INFERRED claim.'}
s=json.dumps(out,ensure_ascii=False,indent=1)+'\n'
open(OUT,'w',encoding='utf-8',newline='\n').write(s)
d=json.load(open(OUT,encoding='utf-8'))
assert len(d['changes'])==32 and len(d['rows'])==45 and d['checked_decision_ids']==[r['decision_id'] for r in d['rows']]
assert all(x['decision_id'] in ids or x['decision_id'] in R for x in d['changes'])
print(hashlib.sha256(open(OUT,'rb').read()).hexdigest(), [r['decision_id'][-3:] for r in rws if r['verdict']=='fault'])
