import json, os, re, hashlib
WORK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(WORK)
rows = [json.loads(l) for l in open(os.path.join(WORK, "W6_rows.jsonl"), encoding="utf-8").read().splitlines() if l.strip()]
rw = {r["decision_id"]: r for r in rows}
ROWS_SHA = hashlib.sha256(open(os.path.join(WORK, "W6_rows.jsonl"), "rb").read()).hexdigest()
S3 = "work/s3.py (inputs: Rev_rp.txt, Rev_sbl.txt, Rev_web_clean.txt, pmarks_Rev.json, rev_device_inventory.json, rev_web_departures.v1.json, private rows copy)"
S4 = "work/s4.py (inputs: Rev_rp.txt, Rev_sbl.txt, rev_web_departures.v1.json, private rows copy)"
TIER_NULL = "The sentence joins a witness quotation (EXTRACTED) and a grammatical label (INFERRED under section 8 rule 3) under one tier word; the remedy splits it into two sentences, which needs new prose rather than a one-phrase replacement."
F = []
def add(row, field, kind, tier, evidence, corr=None, why=None):
    d = {"id": "L1F-W6-%03d" % (len(F) + 1), "row_id": row, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": corr}
    if corr is None: d["no_correction_reason"] = why
    F.append(d)
add("W6-001", "boundary_rationale", "DEFECT", "byte",
    ["Row sentence: 'The verse before it ends on the notice <quotation> (rp:Rev.11.14), which rev_device_inventory.json lists as WOE_DEPARTED'. " + S4 + ": in Rev_rp.txt Rev.11.14 the 24-character notice the row quotes stands at offset 0 of the 61-character verse line, with 37 characters after it; the verse does not end on it (MEASURED).",
     S4 + ": the announcement of the third woe that the row itself quotes in device_notes from rp:Rev.11.14 starts at offset 26 and is what ends the verse (MEASURED). The words standing directly before the trumpet formula of 11:15 are therefore that announcement, not the WOE_DEPARTED notice.",
     "Form consequence: the far side of the onset seam 11:14/11:15 is a verse that opens with a closing-family notice and ends with a forward-pointing announcement; the row's warrant describes the position of the closing device wrongly, although its device_notes carries the right bytes."],
    {"field": "boundary_rationale", "old": "The verse before it ends on the notice", "new": "The verse before it opens with the notice"})
add("W6-001", "boundary_evidence_refs", "CONCERN", "wording",
    ["Entry index 1 ('rp:Rev.11.14 [WARRANT-onset:far] the WOE_DEPARTED notice ... closes the verse before, in Rev_rp.txt (EXTRACTED)') can be read as a position claim. " + S4 + ": the notice stands at offset 0 of Rev_rp.txt Rev.11.14 and the verse closes on the third-woe announcement (MEASURED). The same position error as L1F-W6-001."],
    None, "The field is a list, so an exact correction must restate its whole JSON value, Greek quotations included; the one-phrase remedy is to change 'closes the verse before' to 'opens the verse before' in entry index 1, which the BOSS can order with the sibling correction.")
add("W6-003", "boundary_rationale", "CONCERN", "tier",
    ["Row sentence beginning 'At 12:8 RP prints' states 'with one subject, the dragon of <quotation> (rp:Rev.12.7)' and closes with '(EXTRACTED)'. Section 8 rule 3 of book_strategy_Rev.md: a grammatical label is the writer's reading of the bytes and is INFERRED. Naming the subject of the singular verb of Rev_rp.txt Rev.12.8 is such a reading; the bytes of 12:8 print no subject noun (the row's own 12:8 quotation holds none).",
     "boundary_evidence_refs entry index 7 repeats the label ('RP's singular verb and pronoun') under EXTRACTED. " + S3 + ": the quoted bytes collate to Rev_rp.txt Rev.12.8 and Rev_sbl.txt Rev.12.8 (MEASURED), so only the tier of the label is in question."],
    None, TIER_NULL)
add("W6-004", "boundary_rationale", "CONCERN", "tier",
    ["Row sentence 'SBLGNT prints one more verse before 13:1, sbl:Rev.12.18, in the third person, <quotation> (sbl:Rev.12.18), as Rev_sbl.txt shows (EXTRACTED)': the person label is tiered EXTRACTED from the witness file. Section 8 rule 3 names person among the labels that are INFERRED; the strategy's own line on 5:9-5:10 (section 7, voice extent) writes 'the person labels are INFERRED'. " + S3 + ": the quotation itself collates to Rev_sbl.txt Rev.12.18 (MEASURED)."],
    None, TIER_NULL)
add("W6-005", "boundary_rationale", "CONCERN", "row",
    ["book_strategy_Rev.md section 3, line 113 (read by exact line): 'The row holding 13:1 quotes RP for the clause, discloses SBLGNT's wording, person and number (sbl:Rev.12.18), and states that under SBLGNT's reading the subject of the verb is the dragon of 12:17, so that the clause would close the preceding narrative.'",
     S4 + ": no sentence of W6-005 contains the word 'subject', and no field states who stands under SBLGNT's reading (MEASURED). The row gives the wording and the person ('in the third person') and leaves the close-or-open question to Fable, but omits the stated subject and the number. Section 8 rule 11 (the copy the writer held) asks only for the third-person verb, so the gap is between section 3 and section 8; the BOSS should weigh which binds the row."],
    {"field": "boundary_rationale", "old": "The onset rests on the vision formula and the new participant (INFERRED).",
     "new": "book_strategy_Rev.md states in its section 3 that under SBLGNT's reading the subject of the verb is the dragon of 12:17, so that the clause would close the preceding narrative (EXTRACTED). The onset rests on the vision formula and the new participant (INFERRED)."})
add("W6-005", "boundary_rationale", "CONCERN", "tier",
    ["Row sentence 'Before it RP prints the standing clause in the first person, <quotation> (rp:Rev.13.1), and SBLGNT prints the same clause as sbl:Rev.12.18 in the third person, <quotation> (sbl:Rev.12.18), as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)': two person labels under EXTRACTED from the witness files. Section 8 rule 3: person is INFERRED. " + S3 + ": both quotations collate to Rev_rp.txt Rev.13.1 (at the head of the verse) and Rev_sbl.txt Rev.12.18 (MEASURED)."],
    None, TIER_NULL)
add("W6-005", "boundary_evidence_refs", "CONCERN", "row",
    ["fx_ruling_fxb.json writer_brief_bindings, F03: 'the rival pairs 12.17/12.18 and 12.18/13.1 are tokened only in an sbl:Rev.12.18 entry (near side of 12.17/12.18 on the row opening 13:1; far side of 12.18/13.1 on the row ending 12:17)'. W6-005 opens 13:1 and its entry index 4 reads 'sbl:Rev.12.18 [WARRANT-rival:far] 12.18/13.1 ...': the pair and side F03 gives to the row ending 12:17 (W6-004 entry index 4 carries the same token), not the near side of 12.17/12.18 that F03 gives to the row opening 13:1.",
     "run_validator_suite.py on the private copy: role_tokens GREEN, so the token passes the form check; whether F03's parenthesis prescribes the pair for each row or only permits it is the BOSS's reading."],
    None, "The field is a list and the remedy changes a role token and its seam pair, a ruling on what F03 requires that this lens cannot ground in witness bytes.")
add("W6-006", "boundary_rationale", "CONCERN", "tier",
    ["Row sentence 'At 13:8 RP prints <quotation> (rp:Rev.13.8) with a plural relative after the dwellers, where SBLGNT prints <quotation> (sbl:Rev.13.8), as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)': a number label and an antecedent reading under EXTRACTED from the witness files. Section 8 rule 3: a grammatical label is INFERRED. boundary_evidence_refs entry index 8 repeats it ('RP's plural relative ... (EXTRACTED)'). " + S3 + ": both quotations collate to their verses (MEASURED)."],
    None, TIER_NULL)
add("W6-006", "frontier_flag_considered", "CONCERN", "row",
    ["The row's onset seam 13:4/13:5 is the seam its neighbour W6-005 calls weak: W6-005 boundary_rationale, 'The seam 13:4/13:5 is weak, since the dragon and the beast of 13:2-13:4 stay the participants after it', with confidence low and frontier_flag_considered true. W6-006 holds the other side of that seam at medium_low with frontier_flag_considered false, and names the merge across it (one row 13:1-13:10) as its strongest rejected alternative.",
     S3 + ": pmarks_Rev.json rp_paragraph_starts in 11:14-14:1 are Rev.11.14, 11.15, 11.19, 12.7, 12.13 and 13.11, so no RP pilcrow stands at 13:5 (MEASURED); " + S4 + ": W6-006 nowhere states that (MEASURED), though it is the row's first verse (section 8 rule 9) and W6-005 does state it.",
     S3 + ": the only inventory family at 13:5 is KAI_EDOTHE, role 'evidence' (rev_device_inventory.json citation_sweep_constants family_role); book_strategy_Rev.md section 2 table calls it 'evidence: row-internal', and the row itself calls it texture. The onset therefore rests on one signal, the end of a two-question speech inside 13:4, with no formula, no mark and no change of participant; the stated evidence is the same on both sides of the seam, but the two rows grade and flag it differently."],
    {"field": "frontier_flag_considered", "old": False, "new": True})
add("W6-007", "device_notes", "CONCERN", "row",
    [S3 + ": rev_device_inventory.json citation_sweep_constants KAI_EDOTHE_PAIRS holds 13:15 as well as 13:5 and 13:7 (MEASURED); book_strategy_Rev.md section 2 table lists KAI_EDOTHE at '... 13:5 13:7 13:15 ...'. " + S4 + ": Rev_rp.txt Rev.13.15 opens with the same three-word formula that opens 13:5 and 13:7, and the string KAI_EDOTHE occurs nowhere in W6-007 (MEASURED).",
     "The device stands inside the row's span, one verse before the rival seam 13:15/13:16 that the row weighs, and goes unnamed in device_notes and observed_substrate_signals, although W6-006 names and weighs the same family at 13:5 and 13:7. It is an evidence family (row-internal in the strategy's table), so the span stands; the device list is incomplete."],
    {"field": "device_notes", "old": "rev_device_inventory.json lists VISION at 13:11 and, after the row, VISION and KAI_IDOU at 14:1 (EXTRACTED).",
     "new": "rev_device_inventory.json lists VISION at 13:11, KAI_EDOTHE at 13:15 and, after the row, VISION and KAI_IDOU at 14:1 (EXTRACTED)."})
# validate corrections
for f in F:
    c = f["exact_correction"]
    assert (c is None) == ("no_correction_reason" in f)
    if c:
        cur = rw[f["row_id"]][c["field"]]; assert c["field"] == f["field"]
        if isinstance(cur, str): assert cur.count(c["old"]) == 1, f["id"]
        else: assert cur == c["old"] and type(cur) is type(c["old"]), f["id"]
STEPS = ["1 seam from both sides", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations", "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]
C = {
"W6-001": [
 "Onset 11:14/11:15: the TRUMPET formula with its ordinal stands at the head of Rev_rp.txt 11:15 (s3.py, MEASURED) and 11:15 is in the strategy's device-onset list; the far side is misdescribed, since the WOE_DEPARTED notice opens 11:14 and the verse ends on the third-woe announcement (finding L1F-W6-001). Close 11:19/12:1: the row quotes the storm catalogue as the tail of 11:19 and SIGN_OPHTHE with a new participant at the head of 12:1 (both MEASURED as tail and head), and argues 11:19 from 11:18 and from 12:1 with the rival 11:18/11:19 named.",
 "Inventory families in 11:15-11:19 are TRUMPET 11:15, DOXOLOGY 11:15, PANTOKRATOR_TITLE 11:17 and THEOPHANY_CATALOGUE 11:19, all four named by the row; THEOPHANY_CATALOGUE pairs are 4:5, 8:5, 11:19, 16:18 as the row says; the row's claim that one verb form stands at 11:19, 12:1 and 12:3 is confirmed over 11:15-13:18 and over the whole of Rev_rp.txt (s3.py, MEASURED). DOXOLOGY at 11:15 stands after the head of the verse, the case convention C1 exempts.",
 "Not a hymn-typed row and outside the speaker spans of rule 7. The elders' speech is introduced by the participle the row quotes at the head of 11:17, and its end is named at 11:19 as a narrative verb with a new subject (rule 6 signal). The voices' speech of 11:15 has its own introducing participle in the verse, which the row does not quote; nothing rests on it.",
 "C4: first verse 11:15 is in the TRUMPET pairs; the row gives the ordinal as the text prints it at 11:15 and cites the series register of section 5; it leaves the place of the third woe undecided and says nothing of what lies between members.",
 "Span 11:15-11:19 equals parent P20 and straddles no seam (check_tiling GREEN, 40 of 40 verses). unit_type septet_member is in the section 6 list and matches the default of one row per member. Confidence medium_low with the frontier flag set; the close is the C-graded seam 11:19/12:1 and section 7 expects 11:19 argued from both sides, which the row does. The row does not weigh a separate hymn row 11:16-11:18; the strategy's granularity rule keeps a hymn with its scene unless argued, so this is noted and not raised.",
 "Lexicon scan (s3.py): no banned order word of rule 4, no school or referent name of rule 5 and no other book's name; 'before', 'after' and 'then' refer to the order of the text (11:14 before 11:15; '11:19 then turns'). No allusion is claimed.",
 "s3.py: every Greek run in the row collates to the verse it is bound to; the one WEB quotation (two words at web:Rev.11.19) is verbatim in Rev_web_clean.txt 11:19; the noun SBLGNT adds at 11:19 is absent from Rev_rp.txt 11:19, as the row's MEASURED sentence says. Both attribution lines stand in device_notes. Tier note without a finding: 'so the onset holds' closes a sentence tiered EXTRACTED. The row names RP pilcrows at 11:15 and 11:19 (both in pmarks_Rev.json) and is silent on 12:1, where no pilcrow stands (a chapter's first verse)."],
"W6-002": [
 "Onset 11:19/12:1: near side the catalogue that ends 11:19, far side SIGN_OPHTHE at the head of 12:1 with a new participant (head and tail MEASURED by s3.py); the parent rival 11:18/11:19 of section 5 is named. Close 12:6/12:7: the time words the row quotes end Rev_rp.txt 12:6 and 12:7 opens with a new event and new participants at the head of the verse (MEASURED); an RP pilcrow stands at 12:7 (pmarks_Rev.json).",
 "Inventory families in 12:1-12:6 are SIGN_OPHTHE 12:1 and 12:3 and KAI_IDOU 12:3; the row names all three and weighs 12:3, the strategy's 'row onset candidate inside' P21, as its rival 12:2/12:3, declined on the labour of 12:2 reaching the birth of 12:5.",
 "No speech stands in 12:1-12:6 and the row is outside the speaker spans; nothing to test under C2 or C3.",
 "Rule 12: the row cites the series register for the signs at 12:1 and 12:3, quotes the text's own words for each and states that neither carries an ordinal; it makes no claim about what stands between members.",
 "Span lies inside P21 from its first verse; unit_type sign_narrative is the section 6 type for P21. Confidence medium on an onset at the C-graded seam 11:19/12:1 with the rival named, which C12 allows; six verses with one participant set and one rival weighed, so neither over- nor under-split on the stated evidence.",
 "Lexicon scan: no banned word; the hits for 'again' are the word 'against' and one textual remark that three words stand again at 12:14, a statement about wording and not about events. The time words of 12:6 are quoted, not paraphrased. Figures are 'the woman', 'the dragon', 'the child'. No allusion is claimed.",
 "s3.py: all Greek runs collate to their bound verses; no WEB quotation. The words the row says recur stand at 12:6 and 12:14 and nowhere else in Rev_rp.txt (MEASURED). The SBLGNT sign list 12:2, 12:3, 12:5, 12:6 equals pmarks_Rev.json. No pilcrow at 12:1 is disclosed with the rule 9 caution; attribution lines present."],
"W6-003": [
 "Onset 12:6/12:7: far side the time words ending 12:6, near side a new event with new participants at the head of 12:7 and an RP pilcrow at 12:7. Close 12:12/12:13: the speech's last words end Rev_rp.txt 12:12 and 12:13 opens with a narrative verb and the dragon as subject, with an RP pilcrow at 12:13 (heads, tails and marks MEASURED by s3.py). Both sides argued.",
 "Inventory families in 12:7-12:12 are AUDITION 12:10 and WOE 12:12; the row names both, weighs the audition at 12:10 as the rival 12:9/12:10 and treats the woe as row-internal, as the strategy's table does. The verb the row says links 12:9, 12:10 and 12:13 stands at exactly those three verses of 11:15-13:18 (MEASURED).",
 "The speech of 12:10-12:12 begins at the speech-introducing participle the row quotes from the head-clause of 12:10; its end signal is named at 12:13 (narrative verb with a new subject); the change of addressee at 12:12 is said to end nothing, as rule 6 states for this verse. The row is not hymn-typed: the inventory has no hymn family in 12:10-12:12 (MEASURED over the PAIRS sets), and the granularity rule lets the speech stay with the scene it answers. Outside the rule 7 speaker spans.",
 "The woe of 12:12 carries no ordinal and the row says so; it cites the register's woe verses and claims no membership for 12:12. No septet member or proclamation in the span.",
 "Inside P21; unit_type sign_narrative is in the list. Confidence medium_low with the frontier flag, matching the strategy's expectation for the voice extent of 12:10-12:12; two rivals (12:9/12:10 and 12:11/12:12) are named.",
 "Lexicon scan: no banned word; 'after' is used of text order. Figures named by the text's words (the dragon, Michael and his angels by quotation, the voice). No allusion.",
 "s3.py: all Greek runs collate; the departure line for Rev.12.8 is verbatim from rev_web_departures.v1.json (MEASURED) and RP is quoted with SBLGNT disclosed at 12:8, as rule 10 asks. Tier concern raised: the subject of the 12:8 verb is named under EXTRACTED (finding L1F-W6-003). The copied departure sentences carry no tier word of their own and rest on the lead-in sentence's EXTRACTED."],
"W6-004": [
 "Onset 12:12/12:13: far side the end of the speech at the tail of 12:12, near side a narrative verb with the dragon as subject at the head of 12:13, with an RP pilcrow at 12:13. Close 12:17/13:1: the words the row quotes end Rev_rp.txt 12:17, and 13:1 opens with the standing clause and then the vision formula with a new participant (MEASURED). The row discloses that SBLGNT prints one more verse before 13:1 (rule 11) and leaves the clause's direction to Fable.",
 "No inventory family has a pair in 12:13-12:17 (s3.py over every PAIRS set, MEASURED), as the row says; VISION at 13:1 after the row is named. The difference verse 12:13 without an SBLGNT sign and the sign verse 12:14 equal pmarks_Rev.json.",
 "No speech in the span; outside the speaker spans.",
 "No series member in the span; the row claims none.",
 "Ends at the parent seam 12:17/13:1 and does not cross it; sign_narrative is the type for P21. Confidence medium_low is what section 7 expects for the row ending at 12:17, on a C-graded seam; the SBLGNT-order rival is tokened on sbl:Rev.12.18 as far side of 12.18/13.1, the token F03 gives this row.",
 "Lexicon scan: no banned word; the nine hits of 'after' are text-order uses (after the speech, after 12:17, after the row). The time words of 12:14 are quoted. The serpent is tied to the dragon by the text's own naming at 12:9, quoted. No allusion.",
 "s3.py: all Greek runs collate; the clause is bound to rp:Rev.13.1 and to sbl:Rev.12.18, never across, and no web: or rp: token names 12:18. Tier concern raised: the person label of sbl:Rev.12.18 is tiered EXTRACTED (finding L1F-W6-004). Attribution lines present."],
"W6-005": [
 "Onset 12:17/13:1: far side the tail of 12:17; near side the vision formula and the new participant, which the row quotes from rp:Rev.13.1 after the standing clause, and on which alone it rests the onset. Close 13:4/13:5: the worshippers' question ends Rev_rp.txt 13:4 and 13:5 opens with a passive grant (MEASURED); the row calls this seam weak and says no RP pilcrow stands at 13:5 (true in pmarks_Rev.json).",
 "The only inventory family in 13:1-13:4 is VISION at 13:1, named. C5: the row holds an RP slice of the clause from the head of 13:1, the token sbl:Rev.12.18 with SBLGNT's wording, and no web: or rp: token at 12:18 (MEASURED); the onset warrant quotes the vision formula, not the clause.",
 "The worshippers' speech of 13:4 is embedded speech ending with the verse; the row names the turn at 13:5 as a new grammatical frame. Not hymn-typed; outside the rule 7 spans.",
 "No series member in the span.",
 "Opens parent P22 and stays inside it; vision_report is in the list. Confidence low, as section 7 expects for the row holding 13:1; the merge to 13:10 is named as rival. Concern raised: section 3 of the strategy asks this row to state the subject of the verb under SBLGNT's reading, and it does not (finding L1F-W6-005). Concern raised on the F03 token (finding L1F-W6-007).",
 "Lexicon scan: no banned word; the beast is 'the beast', the dragon 'the dragon', identified with nothing. No allusion.",
 "s3.py: all Greek runs collate, the SBLGNT slice at sbl:Rev.13.1 included; RP's wording at 13:4 is disclosed against SBLGNT's. The sign list 13:1, 13:3, 13:4 equals pmarks_Rev.json and the WEB footnote at 13:1 is there. Tier concern raised on the two person labels (finding L1F-W6-006)."],
"W6-006": [
 "Onset 13:4/13:5: far side the question ending 13:4, near side a passive grant at the head of 13:5; the row rests the onset on the end of the speech alone and calls the grant formula texture. It does not say that no RP pilcrow stands at 13:5 (finding L1F-W6-009). Close 13:10/13:11: the hode saying ends Rev_rp.txt 13:10 and 13:11 opens with the vision formula and a new participant, with an RP pilcrow at 13:11 (MEASURED).",
 "Inventory families in 13:5-13:10 are KAI_EDOTHE 13:5 and 13:7, NATIONS_LIST 13:7 and HEARING 13:9; all are named. The grant verb is counted 4 times in 13:5-13:7 (2 in 13:5, 2 in 13:7; MEASURED), as the row says. HEARING stands at the head of 13:9, interior to the row and tokened close:interior with its family name, and a row 13:9-13:10 is rightly barred under C1.",
 "No hymn; the hearing call and the saying of 13:9-13:10 are outside the rule 7 speaker spans and the row names no speaker for them, which no rule requires here.",
 "No series member; HEARING at 13:9 is treated as closing-side texture inside P22, as the strategy's table states.",
 "Ends at the parent seam 13:10/13:11 without crossing; vision_report is in the list. Confidence medium_low with frontier_flag_considered false, against low and true on the other side of the same weak seam (finding L1F-W6-009).",
 "Lexicon scan: no banned word; the time words of 13:5 are quoted from both witnesses. No allusion.",
 "s3.py: all Greek runs collate; RP is quoted at 13:8 with SBLGNT disclosed and the departure line for Rev.13.8 is verbatim from rev_web_departures.v1.json, lane token included (MEASURED). Tier concern raised on the number label at 13:8 (finding L1F-W6-008)."],
"W6-007": [
 "Onset 13:10/13:11: far side the hode saying ending 13:10, near side the vision formula with a new participant at the head of 13:11 and an RP pilcrow. Close 13:18/14:1: the hode saying opens Rev_rp.txt 13:18 and the count ends it; 14:1 opens with the vision formula, KAI_IDOU and a new participant (heads and tails MEASURED). No pilcrow at 14:1 is disclosed with the rule 9 caution.",
 "Inventory families in 13:11-13:18: VISION 13:11 and KAI_EDOTHE 13:15. The row names the first and not the second, which stands at the head of 13:15 next to its rival seam (finding L1F-W6-010). The verb the row counts stands once each at 13:12, 13:13 and 13:16 (MEASURED).",
 "No hymn; the saying of 13:18 addresses the audience and the row treats it as closing-side, as the strategy does for the hode sayings; outside the rule 7 spans.",
 "No series member in the span.",
 "Span equals parent P23; vision_report is in the list. Confidence medium on a B-graded onset with formula, pilcrow and new participant, and a close at a parent seam with the next formula; the rival 13:15/13:16 is named. The evidence stated bears the grade.",
 "Lexicon scan: no banned word. The count of 13:18 is quoted and called 'the count'; the beasts are named by the text's words and identified with nothing. No allusion.",
 "s3.py: all Greek runs collate; RP's count at 13:18 is quoted with SBLGNT's wording disclosed inside its signs, and RP's possessive at 13:14 is absent from Rev_sbl.txt 13:14 while the WEB prints 'my own' there with a footnote (MEASURED). The sign list 13:12 to 13:18 equals pmarks_Rev.json. Attribution lines present."],
}
rows_checked = [{"row_id": rid, "checks": [{"step": s, "result": t} for s, t in zip(STEPS, C[rid])]} for rid in sorted(C)]
assert all(len(C[r]) == 7 for r in C) and sorted(C) == sorted(rw)
T = [
 {"target": "8:2-11:19 trumpets with the 10:1-11:14 interlude and 11:15-19 seventh trumpet", "rows": ["W6-001"], "follows_disposition": True,
  "evidence": ["W6-001 spans 11:15-11:19, the whole of transition parent P20, and opens at the TRUMPET formula at the head of Rev_rp.txt 11:15 (s3.py, MEASURED).",
               "11:19 is argued from both sides inside the row: from 11:18 (the catalogue as a closing shape) and from 12:1 (the shared verb, MEASURED at 11:19, 12:1, 12:3), with the rival 11:18/11:19 named and left to Fable.",
               "The woe notice of 11:14 lies outside the row and is cited as its far side, but its position in 11:14 is misdescribed (finding L1F-W6-001): it opens that verse, and the verse ends on the third-woe announcement. The disposition is followed; the wording needs the correction."]},
 {"target": "12:1-14:20 the great signs cycle; the 12:18/13:1 variant and versification seam", "rows": ["W6-002", "W6-003", "W6-004", "W6-005", "W6-006", "W6-007"], "follows_disposition": True,
  "evidence": ["Both sides of 12:17/13:1 are in this part: W6-004 ends at 12:17 at medium_low and discloses SBLGNT's extra verse; W6-005 opens at 13:1 at low.",
               "W6-005 quotes the clause from rp:Rev.13.1, discloses sbl:Rev.12.18, carries no web: or rp: token at 12:18 and rests its onset on the vision formula and the new participant, never on the clause (C5; s3.py and s4.py, MEASURED; citation_sweep GREEN with 7 zone-ref WARN entries, which is its standing disclosure list).",
               "Two concerns stand against W6-005 without reversing the answer: it omits the subject statement that section 3 of the strategy asks of the row holding 13:1 (L1F-W6-005), and its sbl:Rev.12.18 rival token differs from the one F03 assigns (L1F-W6-007)."]},
 {"target": "Majority-text vs NA28 readings disclosed at every affected row", "rows": ["W6-001", "W6-002", "W6-003", "W6-004", "W6-005", "W6-006", "W6-007"], "follows_disposition": True,
  "evidence": ["Every row lists its SBLGNT sign verses, and each list equals pmarks_Rev.json sbl_variant_sites for the row's span (s3.py, 7 of 7 MEASURED).",
               "s4.py folds accents, case, punctuation and signs and finds 10 of the 87 RP quotations in prose fields not contiguous in the SBLGNT verse of the same number; each of the 10 has an SBLGNT disclosure in its row (9 on the same verse, and the standing clause through sbl:Rev.12.18). This is an approximation of C6, not the tool's own predicate.",
               "13:18, one of the readings section 3 names: W6-007 quotes RP's count and discloses SBLGNT's wording inside its signs; no row names the Nestle-Aland text or any unstaged witness."]},
]
tool_runs = [
 {"tool": "sha256sum", "args": "BRIEF_L1F_W6.md REVIEWER_CONTINUATION_CONTRACT.v1.md", "rc": 0, "result": "both digests equal the launch message's"},
 {"tool": "work/s1.py", "args": "(none)", "rc": 0, "result": "25 of 25 pinned inputs match their digests; rows copied to work/W6_rows.jsonl (7 rows, no CR); rows and the three ruling keys dumped to work files"},
 {"tool": "work/s2.py", "args": "(none), run twice (second run redirected to work/s2_out.txt because the first printed too much)", "rc": 0, "result": "shapes of pmarks, departures, inventory and plan; 52 strategy lines naming this part's parents, seams and devices"},
 {"tool": "sed", "args": "-n 93p;113p;229p;269p book_strategy_Rev.md", "rc": 0, "result": "four strategy lines read whole"},
 {"tool": "run_validator_suite.py", "args": "work/W6_rows.jsonl", "rc": 0, "result": "hard_status GREEN; dead_members none; citation_sweep GREEN; greek_normalize_dryrun ok=159 fixed=0 defects=0; web_quotes, refs_mirror, mark_symmetry, ngram7, cap_sweep, role_tokens, placeholders GREEN; universals FLAGS (13); register FLAGS (292: governance_tooling 160, staged_file_stem 120, strategy_citation 12); triage_flags 305"},
 {"tool": "check_tiling.py", "args": "work/W6_rows.jsonl --range Rev.11.15-Rev.13.18", "rc": 0, "result": "GREEN; 40 of 40 verses; 7 decisions; no problems"},
 {"tool": "check_marks.py", "args": "work/W6_rows.jsonl", "rc": 0, "result": "GREEN; 7 rows checked; 0 flags; 0 warns"},
 {"tool": "citation_sweep.py", "args": "work/W6_rows.jsonl", "rc": 0, "result": "problems 0; nfd_degraded 0; sbl_sigla_stripped 0; zone_ref_warn_count 7 (WARN only)"},
 {"tool": "_validate_writer_part_rev.py", "args": "work/W6_rows.jsonl --part W6", "rc": 0, "result": "verdict GREEN; tiling EXACT; problems 0; 12 warnings, all the T3B-2 decimal pattern on seam-pair tokens in refs entries (hand-inspected: seam pairs, not decimals)"},
 {"tool": "work/s3.py", "args": "(none)", "rc": 1, "result": "first run failed with KeyError: my loader misread the format of Rev_web_clean.txt"},
 {"tool": "python heredoc patch of work/s3.py", "args": "(inline)", "rc": 1, "result": "my own slip against the brief's rule on writing scripts: an inline patch broke a string literal in s3.py; repaired with the file-editing tool; nothing outside work/ was touched"},
 {"tool": "work/s3.py", "args": "(none)", "rc": 0, "result": "collation: 87 rp-bound and 13 sbl-bound prose quotations and 43 refs-entry Greek runs all found in their bound verses, 1 WEB quotation verbatim, 0 unbound Greek runs, 0 bad; word, mark, sign, family, departure, head and tail facts as cited in rows_checked"},
 {"tool": "work/s4.py", "args": "(none)", "rc": 0, "result": "11:14 notice at offset 0 of 61 with 37 characters after it; 13:15 opens with the grant formula; KAI_EDOTHE absent from W6-007; correction anchors each occur once; 10 of 87 RP prose quotations not contiguous in SBLGNT, all disclosed"},
 {"tool": "work/build_deliv.py", "args": "(none)", "rc": 0, "result": "validated every exact_correction against the private rows copy, recomputed the summary, checked the deliverable for CR bytes and Greek-script runs, wrote items.jsonl, cursor.json and the deliverable"},
]
by = {"byte": 0, "row": 0, "tier": 0, "wording": 0}
for f in F: by[f["tier"]] += 1
D = {"attempt_id": "rev_review_l1f_w6_a1", "execution_id": "rev_review_l1f_w6_a1#e1", "book": "Rev", "lane": "L1F", "part": "W6",
     "model_ordered": "Fable (the launch message: this lane runs on Fable as a blind CHECKER)",
     "rows_file": {"path": "Rev/writer_landed/W6/W6_rows.jsonl", "sha256": ROWS_SHA},
     "rows_reviewed": sorted(rw), "findings": F, "rows_checked": rows_checked, "target_answers": T, "tool_runs": tool_runs,
     "greek_collation": {"strings_checked": 0, "all_found": True, "method": "work/build_deliv.py scans the finished deliverable for Greek-script and critical-sign code points and finds none: every Greek site is named by verse, offset and position instead of rendered. Separately, work/s3.py collated all 143 Greek runs of the seven rows against Rev_rp.txt and Rev_sbl.txt (0 not found)."},
     "summary": {"defects": sum(f["kind"] == "DEFECT" for f in F), "concerns": sum(f["kind"] == "CONCERN" for f in F), "by_tier": by},
     "unresolved_uncertainty": [
        {"what": "Whether section 3 line 113 of the strategy (the subject statement) or only section 8 rule 11 binds the row holding 13:1, and whether F03's parenthesis prescribes or only permits the rival pair for each of the two rows.", "why_it_matters": "It decides whether findings L1F-W6-005 and L1F-W6-007 are corrections or stand as written; the writer brief was not pinned to this lane."},
        {"what": "The writer brief is not among my inputs, so I cannot tell whether copying the departure lines verbatim (unquoted, without a tier word on each copied sentence, and for 13:8 with a lane token) was ordered.", "why_it_matters": "I raised no finding on those sentences in W6-003 and W6-006; if the brief did not order the copy, they are a tier and register question for the BOSS."},
        {"what": "build_w6.py, the writer's script named beside each MEASURED claim, is not pinned to this lane.", "why_it_matters": "I re-measured each such claim with my own scripts and all held, but I cannot confirm what the writer's script did."},
        {"what": "Convention C6 was tested by my own folding (accents, case, punctuation, signs), not by the port's predicate; the original-language lens owns the Greek.", "why_it_matters": "A disclosure duty that depends on the skeleton rule could differ at the margin from my approximation."},
        {"what": "The per-row records in work/items.jsonl were written in one pass at the end, after all seven rows were judged, not one at a time.", "why_it_matters": "The efficiency contract asks for early saves; had the run been interrupted before the build, only the tool reports and script outputs in work/ would have survived."}],
     "e19_selfreport": "I ran no listing and no glob, no existence check and no recursive search; every file was opened by its exact path, and every Grep-like read was a script or sed on one exact file.",
     "limit": "one lens; candidate-only, non-authorizing research review"}
txt = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt
assert not re.search(r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05]", txt)
with open(os.path.join(WORK, "items.jsonl"), "w", encoding="utf-8", newline="\n") as fh:
    for rc in rows_checked:
        fh.write(json.dumps({"reviewer_id": "L1F_W6", "execution_id": D["execution_id"], "rows_sha256": ROWS_SHA, "row_id": rc["row_id"], "checks": rc["checks"], "findings": [f for f in F if f["row_id"] == rc["row_id"]], "accepted": False}, ensure_ascii=False) + "\n")
open(os.path.join(WORK, "cursor.json"), "w", encoding="utf-8", newline="\n").write(json.dumps({"next": "DONE", "saved": 7}) + "\n")
p = os.path.join(OUT, "lens_L1F_W6.json")
open(p, "w", encoding="utf-8", newline="\n").write(txt)
b = open(p, "rb").read(); json.loads(b.decode("utf-8"))
print("findings", len(F), D["summary"], "bytes", len(b), "CR", b"\r" in b, "sha256", hashlib.sha256(b).hexdigest())
