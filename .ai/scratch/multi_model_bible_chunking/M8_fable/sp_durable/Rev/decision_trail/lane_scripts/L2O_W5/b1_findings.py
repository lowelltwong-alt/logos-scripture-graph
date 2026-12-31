"""Builds work/findings.json: every finding with evidence and an exact correction."""
from lib_l2o import *
F = []
def add(n, rid, field, kind, tier, ev, old, new, idx=None):
    cur = rows[rid][field]
    if idx is None:
        assert isinstance(cur, str) and cur.count(old) == 1, (n, cur.count(old) if isinstance(cur, str) else None)
        assert new != old
        corr = {"field": field, "old": old, "new": new}
    else:
        assert cur[idx] == old
        nl = list(cur); nl[idx] = new
        corr = {"field": field, "old": cur, "new": nl}
    F.append({"id": "L2O-W5-%03d" % n, "row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": ev, "exact_correction": corr})

starts = {R._k(x) for x in pm["rp_paragraph_starts"]}
chfirst = [c for c in range(1, 23) if (c, 1) in starts]
assert chfirst == []
NOFIRST = ("pmarks_Rev.json rp_paragraph_starts, read by work/b1_findings.py: none of the 22 chapter-first verses is in the list, so no mark at 9:1 "
           "is the staging's uniform silence at chapter heads and tells nothing about where RP's paragraph runs")
RULE9 = ("book_strategy_Rev.md section 8 rule 9: conclude nothing from the absence of a pilcrow at a chapter's first verse; section 4 says the "
         "absence is disclosed and counts neither for nor against a seam")

# 1
old = cut("W5-001", "device_notes", "RP and SBLGNT have a 3sg passive verb", "The referent is unchanged.")
add(1, "W5-001", "device_notes", "CONCERN", "tier",
    ["Rev_rp.txt Rev.8.7 has %s and Rev_sbl.txt Rev.8.7 has the same word; the row quotes neither" % g("rp", "8.7", 13),
     "rev_web_departures.v1.json departure_list entry Rev.8.7, disclosure_line: the two sentences are that line word for word, with no tier word and no source named in this field (work/s08_checks.py finds no other tier-less sentence in the part outside the attribution lines)",
     "Rev_web_clean.txt Rev.8.7: \u201cthey were thrown to the earth\u201d; the line gives the WEB words in straight single quotes with no web: token",
     "book_strategy_Rev.md section 8 rule 3: every witness reading carries its tier word. Mitigation: the refs entry for web:Rev.8.7 names the file with EXTRACTED, and _validate_writer_part_rev.py demands the line verbatim, so the remedy keeps the line and adds its source, tier and bytes"],
    old,
    old + " That line is copied from rev_web_departures.v1.json for 8:7, where RP has %s and the WEB \u201cthey were thrown\u201d (web:Rev.8.7) (EXTRACTED)." % rp("8.7", 13))
# 2
old = cut("W5-002", "boundary_rationale", "8:9 closes on the ships,", "in Rev_rp.txt (EXTRACTED).")
add(2, "W5-002", "boundary_rationale", "CONCERN", "wording",
    ["Rev_rp.txt Rev.8.9 ends %s (singular); Rev_sbl.txt Rev.8.9 ends %s (plural, under a sign)" % (g("rp", "8.9", 13, 17), g("sbl", "8.9", 14, 18)),
     "The near-side close rests on the verse's last word but names it only as 'its verb'. Rule 10 of section 8 bites when the word is quoted; leaving it unquoted hides a witness difference that stands exactly at this seam",
     "The same wording stands in the W5-002 refs entry for Rev.8.9 and in W5-003 (boundary_rationale and refs, far side of 8:9/8:10)"],
    old,
    "8:9 closes on the ships, %s, where SBLGNT has %s, as Rev_rp.txt and Rev_sbl.txt print them (EXTRACTED)." % (rp("8.9", 12, 17), sbl("8.9", 18)))
# 3
old = cut("W5-005", "strongest_rejected_alternative", "8:13-9:12 as one row, following RP's paragraphing", "no RP pilcrow at 9:1 (EXTRACTED).")
add(3, "W5-005", "strongest_rejected_alternative", "DEFECT", "row", [NOFIRST, RULE9,
    "The rival is built on 'following RP's paragraphing', which for 8:13-9:12 needs the absence at 9:1 to mean that the paragraph runs on. W5-007, W5-008, W5-009 and W5-010 disclose the same silence at 10:1 and 11:1 and conclude nothing; this row does not"],
    old, "8:13-9:12 as one row (INFERRED). In pmarks_Rev.json there is no RP pilcrow at 9:1 (EXTRACTED). Since 9:1 heads chapter 9, this row concludes nothing from that, the cause being UNAVAILABLE (UNAVAILABLE).")
# 4
old = cut("W5-005", "device_notes", "RP's paragraph thus runs on from the eagle's cry", "as RP's paragraph does (INFERRED).")
new = old.replace("RP's paragraph thus runs on from the eagle's cry through the fifth sounding, which informs the rival above and decides nothing (INFERRED).",
                  "pmarks_Rev.json has no RP pilcrow at 9:1 (EXTRACTED). Since 9:1 heads chapter 9, nothing is concluded from that, its cause being UNAVAILABLE (UNAVAILABLE).")
new = new.replace("leads 9:1-9:12 as RP's paragraph does (INFERRED).", "leads 9:1-9:12 (INFERRED).")
assert new.count("RP's paragraph") == 0
add(4, "W5-005", "device_notes", "DEFECT", "row", [NOFIRST, RULE9,
    "pmarks_Rev.json rp_paragraph_starts does hold Rev.8.13 and Rev.9.13; what the row adds, that the paragraph 'runs on' between them, rests only on the missing mark at 9:1, a chapter's first verse"],
    old, new)
# 5
old = cut("W5-005", "boundary_rationale", "Close, far side: 9:1 opens", "listed under TRUMPET and VISION in rev_device_inventory.json (EXTRACTED).")
add(5, "W5-005", "boundary_rationale", "DEFECT", "tier",
    ["Row text: 'a narrative verb with a new subject' stands in a sentence whose one tier word is EXTRACTED",
     "book_strategy_Rev.md section 8 rule 3: a grammatical label is your reading of the bytes and is INFERRED; rev_device_inventory.json lists the families at 9:1 and no verb or subject label",
     "Extract rows rp:Rev.9.1:4 (V-AAI-3S) and rp:Rev.9.1:3 (N-NSM) bear the label out at REPORTED, so the tier is wrong and the reading is not"],
    old, "Close, far side: 9:1 opens %s, listed under TRUMPET and VISION in rev_device_inventory.json (EXTRACTED). That is a narrative verb with a new subject (INFERRED)." % rp("9.1", 0, 4))
# 6
old = cut("W5-006", "device_notes", "So RP's paragraph begun at the eagle", "decides nothing (INFERRED).")
add(6, "W5-006", "device_notes", "DEFECT", "row", [NOFIRST, RULE9,
    "The sentence before it lists 9:1 among the twelve verses with no RP pilcrow and draws from the whole list that the paragraph begun at 8:13 runs through the row; the step from 8:13 to 9:2 passes only through 9:1"],
    old, "Since 9:1 heads chapter 9, this row concludes nothing from the missing mark there, the cause being UNAVAILABLE (UNAVAILABLE).")
# 7
old = cut("W5-007", "boundary_rationale", "and their refusal", "(rp:Rev.9.20)")
add(7, "W5-007", "boundary_rationale", "DEFECT", "byte",
    ["Rev_rp.txt Rev.9.20: %s ; Rev_sbl.txt Rev.9.20: %s" % (g("rp", "9.20", 12, 13), g("sbl", "9.20", 12, 13)),
     "The row offers the verb alone as 'their refusal'. The verb alone says the opposite: extract row rp:Rev.9.20:13 is lexeme G3340, and Abbott-Smith (K_AS_STRONG, REPORTED) glosses it to repent; the refusal is in the negative before it",
     "The dropped word is also the witness difference: RP has the simple negative and SBLGNT, under a sign, another form. Nothing in the row discloses it beyond the bare sign list, so section 8 rule 10 is missed by the clipping"],
    old, "and their refusal %s, in SBLGNT %s" % (rp("9.20", 12, 13), sbl("9.20", 12, 13)))
# 8
old = cut("W5-008", "boundary_rationale", "which forbids the writing with", "(rp:Rev.10.4)")
add(8, "W5-008", "boundary_rationale", "CONCERN", "wording",
    ["Rev_rp.txt Rev.10.4: %s ; Rev_sbl.txt Rev.10.4 has the same words" % g("rp", "10.4", 21, 24),
     "The quoted verb commands sealing (extract row rp:Rev.10.4:15, V-AAM-2S; G4972, Abbott-Smith REPORTED: to seal, for this verse under concealment). The ban on writing is the negative with the subjunctive at rp:Rev.10.4:22 and rp:Rev.10.4:24, which the row does not quote"],
    old, "which orders sealing with %s and forbids the writing with %s" % (rp("10.4", 15), rp("10.4", 22, 24)))
# 9
old = cut("W5-009", "boundary_rationale", "and the angel's words", "come true in")
add(9, "W5-009", "boundary_rationale", "CONCERN", "wording",
    ["Rev_rp.txt Rev.10.9: %s ; Rev_sbl.txt Rev.10.9 has the same words" % g("rp", "10.9", 19, 22),
     "The words quoted as coming true are two imperatives (extract rows rp:Rev.10.9:14 and rp:Rev.10.9:16, V-2AAM-2S), which are obeyed. What comes true at 10:10 is the future %s (rp:Rev.10.9:19, V-FAI-3S), whose lexeme G4087 the verb of 10:10 repeats" % g("rp", "10.9", 19)],
    old, "and the angel's command %s is carried out, his words %s coming true in" % (rp("10.9", 14, 16), rp("10.9", 19, 22)))
# 10
old = cut("W5-010", "strongest_rejected_alternative", "It is set aside because 11:3 turns from measuring", "laid on the seer (EXTRACTED).")
add(10, "W5-010", "strongest_rejected_alternative", "DEFECT", "tier",
    ["Row text: the two witnesses 'then stay the subject through 11:13', inside a sentence tiered EXTRACTED",
     "Nominatives of the finite verbs, both witnesses, from the extract: 11:5 rp:Rev.11.5:2 and rp:Rev.11.5:6; 11:7 rp:Rev.11.7:7; 11:10 rp:Rev.11.10:2; 11:11 rp:Rev.11.11:7 and rp:Rev.11.11:22; 11:13 rp:Rev.11.13:6. The grammatical subject changes at each, so the statement fails as grammar, and section 8 rule 6 uses 'new subject' as a grammatical signal",
     "No file says it: book_strategy_Rev.md supplies only the example 11:1-11:2. The statement is the writer's reading and INFERRED (section 8 rule 3)"],
    old, "It is set aside because 11:3 turns from measuring to the two witnesses, who stay in view through 11:13 (INFERRED). book_strategy_Rev.md gives 11:1-11:2 as an example of an act laid on the seer (EXTRACTED).")
# 11
idx = [i for i, e in enumerate(rows["W5-010"]["boundary_evidence_refs"]) if e.startswith("rp:Rev.11.3 ")][0]
oldr = rows["W5-010"]["boundary_evidence_refs"][idx]
newr = oldr.replace(", first person inside the same speech, sliced from Rev_rp.txt (EXTRACTED)", ", sliced from Rev_rp.txt (EXTRACTED); first person inside the same speech (INFERRED)")
assert newr != oldr
add(11, "W5-010", "boundary_evidence_refs", "DEFECT", "tier",
    ["Entry %d of the list: 'first person inside the same speech, sliced from Rev_rp.txt (EXTRACTED)'" % idx,
     "book_strategy_Rev.md section 8 rule 3 names person among the labels that are INFERRED; that the speech is the same one is also a reading, and the row's own rationale tiers both INFERRED for the same verse",
     "Extract rows rp:Rev.11.3:1 (V-FAI-1S) and sbl:Rev.11.3:1 (V- 1FAI-S--) support the person at REPORTED"],
    oldr, newr, idx=idx)
# 12
old = cut("W5-011", "boundary_rationale", "11:6 closes the account of their powers with", "a clause of frequency (INFERRED).")
add(12, "W5-011", "boundary_rationale", "CONCERN", "byte",
    ["Rev_rp.txt Rev.11.6 ends %s" % g("rp", "11.6", 25, 34), "Rev_sbl.txt Rev.11.6 ends %s" % g("sbl", "11.6", 26, 35),
     "The verse ends on a clause of frequency only in SBLGNT. In RP, the witness the row cites, the phrase %s stands after that clause and closes the verse. The near-side close is described in SBLGNT's order, and the signed difference at this seam is not disclosed" % g("rp", "11.6", 32, 34),
     "The same wording stands in the W5-011 refs entry for Rev.11.6 and in W5-012 (boundary_rationale and refs, far side of 11:6/11:7)"],
    old, "11:6 closes the account of their powers with %s, where SBLGNT puts the clause of frequency last, %s (INFERRED)." % (rp("11.6", 25, 34), sbl("11.6", 30, 35)))
# 13
old = cut("W5-011", "boundary_rationale", "the witnesses staying the subject throughout (INFERRED)")
add(13, "W5-011", "boundary_rationale", "CONCERN", "wording",
    ["Extract, both witnesses: at 11:5 the nominatives of the finite verbs are rp:Rev.11.5:2 and rp:Rev.11.5:19 (X-NSM) and rp:Rev.11.5:6 (N-NSN); at 11:6 rp:Rev.11.6:8 (N-NSM) is the subject of the purpose clause. The witnesses are in the accusative or genitive in 11:5",
     "As a statement about the topic it stands; read as grammar, the sense section 8 rule 6 gives to 'subject', 11:5 contradicts it"],
    old, "the witnesses staying in view throughout (INFERRED)")
# 14
old = cut("W5-011", "strongest_rejected_alternative", "and the tense moves from the present of", "(rp:Rev.11.7) (INFERRED).")
add(14, "W5-011", "strongest_rejected_alternative", "CONCERN", "row",
    ["Rev_rp.txt Rev.11.3 opens %s and goes on %s ; Rev_sbl.txt Rev.11.3 has the same words" % (g("rp", "11.3", 0, 1), g("rp", "11.3", 6, 7)),
     "Extract rows rp:Rev.11.3:1 (V-FAI-1S) and rp:Rev.11.3:7 (V-FAI-3P) are futures, like rp:Rev.11.7:13 (V-FAI-3S). The future at 11:7 returns to the tense of this row's own first verse, so the move from present to future does not by itself part 11:7 from the row, and the row does not say so"],
    old, old + " The tense decides nothing alone, since this row's own 11:3 is already future, %s (INFERRED)." % rp("11.3", 1))
# 15
old = cut("W5-011", "device_notes", "Question for Fable's end review: where the voice of 11:1 stops", "or 11:10 (INFERRED).")
add(15, "W5-011", "device_notes", "CONCERN", "row",
    ["book_strategy_Rev.md section 8 rule 6: where two endings remain possible, say so and name the signal for each. The row leaves three ends open (11:3, 11:6, 11:10) and names a signal only at 11:3",
     "Rev_rp.txt Rev.11.7: %s with the new nominative %s ; Rev.11.11: %s . Extract: rp:Rev.11.7:13 is V-FAI-3S and rp:Rev.11.11:12 is V-2AAI-3S, the same tenses in SBLGNT" % (g("rp", "11.7", 13), g("rp", "11.7", 6, 7), g("rp", "11.11", 12))],
    old, "The signal for an end at 11:3 is the change from first person to third, %s (INFERRED). The signal for an end at 11:6 is weak: a new subject, %s, with a verb still in the future of 11:3, %s (INFERRED). The signal for an end at 11:10 is the aorist %s with a new subject (INFERRED). %s" % (
        rp("11.4", 0, 1), rp("11.7", 6, 7), rp("11.7", 13), rp("11.11", 12), old))
# 16
old = cut("W5-012", "boundary_rationale", "11:9 and 11:11 both give the span of days,", "(rp:Rev.11.9)")
add(16, "W5-012", "boundary_rationale", "DEFECT", "byte",
    ["Rev_rp.txt Rev.11.9: %s ; Rev_sbl.txt Rev.11.9: %s" % (g("rp", "11.9", 14, 16), g("sbl", "11.9", 14, 17)),
     "The row gives the span of 11:9 as %s, which is three days; the verse says three and a half. The word cut off (extract row rp:Rev.11.9:16, G2255, Abbott-Smith REPORTED: half) is what makes 11:9 and 11:11 the same span, and the row's rejection of a cut at 11:10/11:11 rests on that sameness" % g("rp", "11.9", 14, 15),
     "The cut falls exactly at SBLGNT's sign, so the witness difference (SBLGNT has one more word, under the sign) goes undisclosed against section 8 rule 10. The refs entry for rp:Rev.11.9 carries the same clipped words"],
    old, "11:9 and 11:11 both give the span of days, %s, in SBLGNT %s," % (rp("11.9", 14, 16), sbl("11.9", 14, 17)))
s16 = rows["W5-012"]["boundary_rationale"]
F[-1]["exact_correction"]["new"] = F[-1]["exact_correction"]["new"].rstrip(",") + ("," if not s16[s16.index(old) + len(old)] == "," else "")
# 17
old = cut("W5-012", "boundary_rationale", "is answered by", "a narrative verb with a new subject (EXTRACTED).")
add(17, "W5-012", "boundary_rationale", "DEFECT", "tier",
    ["Row text: 'turns to aorists with a new subject', 'first-person' and 'a narrative verb with a new subject' all stand under one EXTRACTED; section 8 rule 3 makes tense and person labels INFERRED",
     "Rev_rp.txt Rev.11.12: %s ; Rev_sbl.txt Rev.11.12: %s . Extract: rp:Rev.11.12:1 is V-AAI-1S, sbl:Rev.11.12:1 is V- 3AAI-P--, and the next verb is third plural in both (rp:Rev.11.12:12, sbl:Rev.11.12:12). The new subject, one of section 8 rule 6's end signals, is therefore RP's alone; in SBLGNT those who hear and those who go up can be the same" % (g("rp", "11.12", 0, 1), g("sbl", "11.12", 0, 1)),
     "rev_device_inventory.json formulae kai_ekousa, witness_disagreements: Rev.11.12 rp true, sbl false. The rationale names AUDITION at 11:12 without saying that the hit is RP's alone; the row discloses the SBLGNT verb in refs and device_notes but not what it does to this argument"],
    old, "is answered by %s, in RP a narrative verb with a new subject (INFERRED). SBLGNT's %s is already a third-person plural, so on its wording the subject need not change there (INFERRED). The AUDITION hit at 11:12 is RP's alone, as rev_device_inventory.json records it (EXTRACTED)." % (rp("11.12", 11, 12), sbl("11.12", 1)))
# 18
old = cut("W5-012", "device_notes", "At 11:12 SBLGNT reads", "as Rev_sbl.txt prints it (EXTRACTED).")
add(18, "W5-012", "device_notes", "DEFECT", "tier",
    ["Row text: 'a third-person plural' and 'is first person' stand under EXTRACTED, sourced to Rev_sbl.txt, which prints words and no person or number",
     "book_strategy_Rev.md section 8 rule 3: person is the writer's reading and INFERRED. Extract rows sbl:Rev.11.12:1 (V- 3AAI-P--) and rp:Rev.11.12:1 (V-AAI-1S) bear the labels out at REPORTED",
     "The one source named, Rev_sbl.txt, cannot carry the RP and WEB wordings quoted in the same sentence. The refs entry for web:Rev.11.12 has the same label under EXTRACTED"],
    old, "At 11:12 SBLGNT reads %s where RP has %s and the WEB “I heard” (web:Rev.11.12), as Rev_sbl.txt, Rev_rp.txt and Rev_web_clean.txt print them (EXTRACTED). SBLGNT's verb is a third-person plural and RP's a first person, which the WEB follows (INFERRED)." % (sbl("11.12", 0, 1), rp("11.12", 0, 1)))
# 19
old = cut("W5-008", "strongest_rejected_alternative", "It is set aside because at 10:8 the seer is given a command", "in the narration (INFERRED).")
add(19, "W5-008", "strongest_rejected_alternative", "CONCERN", "row",
    ["Rev_rp.txt Rev.10.4: %s ; Rev_sbl.txt Rev.10.4 has the same words. The same voice from heaven already commands the seer there (extract rows rp:Rev.10.4:15, V-AAM-2S, and rp:Rev.10.4:24, V-AAS-2S)" % g("rp", "10.4", 21, 24),
     "A command laid on the seer is therefore not new at 10:8, and Rev.10.8 itself points back to 10:4 with %s . What is new is that he acts: Rev_rp.txt Rev.10.10 %s , first person in both witnesses (rp:Rev.10.10:1, sbl:Rev.10.10:1). As worded, the reason given against the wider rival is half contradicted by 10:4" % (g("rp", "10.8", 3, 8), g("rp", "10.10", 0, 1))],
    old, "It is set aside because at 10:8 the seer is given a command that he carries out in his own narrated acts, %s, where the same voice's earlier command, %s, is followed by no narrated act of his (INFERRED)." % (rp("10.10", 0, 1), rp("10.4", 15)))
F.sort(key=lambda f: (f["row_id"], f["id"]))
open(W + "/findings.json", "w", encoding="utf-8", newline="\n").write(json.dumps(F, ensure_ascii=False, indent=1))
# apply every correction to a private copy
new = {k: json.loads(json.dumps(v, ensure_ascii=False)) for k, v in rows.items()}
for f in F:
    c = f["exact_correction"]; cur = new[f["row_id"]][c["field"]]
    if isinstance(c["old"], str):
        assert cur.count(c["old"]) == 1, f["id"]
        new[f["row_id"]][c["field"]] = cur.replace(c["old"], c["new"])
    else:
        assert cur == c["old"]; new[f["row_id"]][c["field"]] = c["new"]
open(W + "/W5_rows_patched.jsonl", "w", encoding="utf-8", newline="\n").write("".join(json.dumps(v, ensure_ascii=False) + "\n" for v in new.values()))
for f in F:
    c = f["exact_correction"]
    if isinstance(c["old"], str):
        print(f["id"], f["row_id"], c["field"], f["kind"], f["tier"], "\n   OLD:", c["old"], "\n   NEW:", c["new"])
    else:
        print(f["id"], f["row_id"], c["field"], f["kind"], f["tier"], "\n   NEWENTRY:", [a for a, b in zip(c["new"], c["old"]) if a != b])
