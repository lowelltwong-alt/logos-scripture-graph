# Your own step-one ruling 176cec63e2d2, reading copy, file 1 of 3
attempt_id: rev_review_pbr_w4b_a1
execution_id: rev_review_pbr_w4b_a1#e1
book: Rev
lane: PB
part: W4
rows_file:
  path: Rev/writer_landed/W4/W4_rows.jsonl
  sha256: 00a16dc98635cc5c64ccc4b17c69717d4625e936f08f47db5d4b9041a6237a09
lens_inputs:
  - (1)
    lane: L1
    path: Rev/review/landed/lens_L1_W4.json
    sha256: 01db92bdc2a41d17719d01180e3ec579590e59fe6b3b0f5ace3707a07041e8a0
  - (2)
    lane: L1F
    path: Rev/review/landed/lens_L1F_W4.json
    sha256: a185855729df9c755e64f0d1e78420ce16348e3ab27bd4919a1dad590751f39c
  - (3)
    lane: L2
    path: Rev/review/landed/lens_L2_W4.json
    sha256: f41799a3d8bacadb24b8e8930bf1b32a8d36e1f4d6751337b12f92849d669b4d
  - (4)
    lane: L2O
    path: Rev/review/landed/lens_L2O_W4.json
    sha256: 7d226460b902682c44bdd40dfd4a1d757e1de3e5f53ba6b4cca1e7e5da1f4da0
verdict: ACCEPT_WITH_CORRECTIONS
rulings:
  - (1)
    finding_id: L1-W4-001
    lane: L1
    disposition: correction
    ref: correction 14
    reason: Upheld. In the row for 8:1 the rivals 8:1-8:2 and 8:1-8:5 are rejected as 'containment' claims on two strategy rules that speak only of what stands between members of a series, and the row's paraphrase of the first drops the words 'sixth and seventh' (book_strategy_Rev.md line 11, checked). I install the reviewer's ground, which is the seeing formula and new participants of 8:2 against the seal formula and ordinal of 8:1, all measured; the installed sentence is the reviewer's without its Greek quotation, which the row already has in its rationale, so that the row's own count of Greek quotations stays true. By a second correction from this finding (correction 13) I restore the dropped words in the sentence that cites the strategy. The boundary itself is not moved, and the open question of which way 8:1 faces is not decided.
  - (2)
    finding_id: L1-W4-002
    lane: L1
    disposition: correction
    ref: correction 20
    reason: Upheld. In the row for 8:2-8:5 the rival that joins 8:2 to 8:1 is rejected as a 'containment claim' on strategy rules about what stands between members of a series, which do not reach 8:2, and the row's citations of both rules drop the words that limit them (line 11 and section 8 rule 12, checked). I install the reviewer's replacement for the rejection with two changes: its tier word is INFERRED and not EXTRACTED, and its Greek quotation is left out because the row already has it in its rationale. Two further corrections from this finding (corrections 18 and 19) restore the dropped words. I checked the reviewer's facts: 8:2 is in cal_no_onset of strategy_plan_Rev.json and 8:3 is not; the inventory's one family at 8:3 stands after the head of the verse. The boundary 8:1/8:2 is not moved and the rival stays open for the end review.
  - (3)
    finding_id: L1F-W4-005
    lane: L1F
    disposition: correction
    ref: correction 4
    reason: Upheld. In 7:1-7:8 the row answers a rival boundary at the verse-start RP pilcrow of 7:5 with a strategy sentence tiered EXTRACTED, but that sentence (book_strategy_Rev.md line 231) speaks only of the eight mid-verse pilcrows of 7:5-7:8; I confirmed the line and the two separate lists in pmarks_Rev.json by script. Three reviewers raised this and each offered a different replacement; I install the shortest one that makes the tier true, which is not this reviewer's wording but has the same effect: EXTRACTED for the mid-verse marks, INFERRED for the verse-start mark.
  - (4)
    finding_id: L1F-W4-006
    lane: L1F
    disposition: correction
    ref: correction 6
    reason: Upheld in part. The reviewer is right that the sentence grounding 'high' for 7:9-7:12 misdescribes the 7:8/7:9 edge, and that sentence is corrected. I do not lower the confidence. At 7:8/7:9 three onset signals and the edition's paragraph mark stand together after a list that closes on its opening word, and the strategy itself names 7:9 a row onset inside its parent (book_strategy_Rev.md line 45). At 7:12/7:13 the speech ends on an amen after the duration phrase, and the strategy types 7:13-7:17 as an interpretation of its own (line 222); the rival that keeps 7:9-7:17 together is named in the row and answered. The rows for 7:1-7:8 and 7:13-7:17 hold lower for reasons of their own (an outer edge with no closing device; the end of the elder's answer), so the difference between neighbours is not a contradiction. A ruling that a reply verb with a subject already in the scene cannot open a row would change this.
  - (5)
    finding_id: L1F-W4-007
    lane: L1F
    disposition: correction
    ref: correction 11
    reason: Upheld, and this reviewer's replacement is the one installed. The row for 8:1 states as EXTRACTED that an RP paragraph runs from 7:13 through 8:2 and counts it against both seams; pmarks_Rev.json records starts, not extents, and no start at any chapter's first verse, so the run across 8:1 is not in the file and may not be weighed at 7:17/8:1 (strategy section 8 rule 9). Of the three replacements offered I take this one because it keeps the one thing the marks may legitimately say: the missing pilcrow at 8:2, which is not a chapter's first verse, informs the close at 8:1/8:2. Whatever the edition does at 8:1, it starts no paragraph between 8:1 and 8:2.
  - (6)
    finding_id: L2-W4-005
    lane: L2
    disposition: correction
    ref: correction 1
    reason: Upheld as a correction, although the reviewer filed it as wording. Calling the first-person plural sealing clause of 7:3 'The command' states something about the Greek that the bytes and the layer contradict (the command is the prohibition at the head of 7:3), so it is a matter of fact and not of style. This reviewer's replacement is installed: it is the smallest change and adds no claim.
  - (7)
    finding_id: L2-W4-006
    lane: L2
    disposition: correction
    ref: correction 3
    reason: Upheld as a correction, although filed as wording: 'whom 7:3 orders to be sealed' says that 7:3 orders a sealing, and it does not (the order is the prohibition; the sealing is in a first-person plural until-clause, REPORTED in the extract for both witnesses). I install 'whose sealing 7:3 names', the other reviewer's text, because 'names' claims less than 'awaits'.
  - (8)
    finding_id: L2-W4-007
    lane: L2
    disposition: correction
    ref: correction 4
    reason: Upheld, and this reviewer's replacement text is the one installed. In 7:1-7:8 the row tiers as EXTRACTED a strategy reading that the file gives only for the eight mid-verse pilcrows of 7:5-7:8, while the rival at 7:4/7:5 rests on the verse-start pilcrow of 7:5 (both confirmed by script on book_strategy_Rev.md line 231 and pmarks_Rev.json). The new wording adds no claim beyond the fact that 7:5 opens with the first list item.
  - (9)
    finding_id: L2-W4-008
    lane: L2
    disposition: correction
    ref: correction 7
    reason: Upheld. At 8:1, the far side of the close of the row for 7:13-7:17, one tier word EXTRACTED covers both a citation of the strategy and the grammatical reading that the opening verb has a new subject. I re-measured the reviewer's layer rows: the opening verb has no written subject and the verse's one nominative follows the second verb. The reviewer offered no replacement; the other Greek reviewer did, and I install it because every part of it is measured: the quotation stays EXTRACTED and the reading becomes INFERRED and is attached to the main clause. The reviewer's further remark, that the unwritten subject is evidence for keeping 8:1 with the seal series, bears on the boundary 7:17/8:1 and is weighed in my ruling on that boundary.
  - (10)
    finding_id: L2-W4-009
    lane: L2
    disposition: correction
    ref: correction 11
    reason: Upheld. The sentence on the RP paragraph of 7:13 in the row for 8:1 carries EXTRACTED for an extent the file does not record, and uses it against the seam at 7:17/8:1 against the strategy's rule on a chapter's first verse and against the row's own earlier sentence. I install another reviewer's shorter replacement. This reviewer's text adds a sentence tiered UNAVAILABLE on whether the paragraph crosses 8:1, which is true, but it also takes all weight from the absence at 8:2, and that absence is evidence the strategy itself lists against this close (line 171). The reviewer asked me to weigh that strategy line: read with section 4 (line 145) it counts for 8:2 and is only a disclosure for 8:1.
  - (11)
    finding_id: L2-W4-010
    lane: L2
    disposition: correction
    ref: correction 16
    reason: Upheld as a correction, although filed as wording. 'The angel casts the censer down' names an object for the verb of throwing in 8:5 that neither witness writes; I re-measured the reviewer's tokens in the extract (the verb at rp:Rev.8.5:15, then only the two accusatives of 'to the earth'). That is a statement about what the Greek says, so it is corrected, with the reviewer's replacement. The other Greek reviewer noted the same thing and filed no finding because no seam turns on it; that is true, and the correction changes no boundary.
  - (12)
    finding_id: L2O-W4-013
    lane: L2O
    disposition: for_fable_end_review
    ref: null
    reason: The row's account of the 6:17/7:1 boundary calls the speech of 6:16-6:17 'the kings' speech'. In RP the plural verb of speech in 6:16 has no subject of its own and takes the whole list of 6:15, which begins with the kings and ends with every slave and free person, so the phrase is a shorthand for the first-named group. It changes no fact the boundary rests on (the speech ends on a question at 6:17 whoever speaks it), so under the wording rule it goes to the end review and is not corrected here.
  - (13)
    finding_id: L2O-W4-014
    lane: L2O
    disposition: correction
    ref: correction 1
    reason: Upheld. In 7:3 the command is the second-person prohibition and the sealing verb is first person plural in the until-clause (rp:Rev.7.3:2 and rp:Rev.7.3:13 in the extract, REPORTED, with SBLGNT twins of the same parse). I install the other Greek reviewer's shorter replacement for the same words; this reviewer's longer text would also be true, but it rewrites the clause about 7:4 as well, which the finding does not need.
  - (14)
    finding_id: L2O-W4-015
    lane: L2O
    disposition: correction
    ref: correction 2
    reason: Upheld. In the sentence on the first and last items of the tribe list (7:5 and 7:8) the tier MEASURED rests on a skeleton comparison, which shows the same word and not a grammatical label. The layer reports both tokens as participles (REPORTED), so the label is true, but the tier word must match the named evidence; 'the same word' does. The later sentence that speaks of 'that participle' carries INFERRED and is left alone.
  - (15)
    finding_id: L2O-W4-016
    lane: L2O
    disposition: correction
    ref: correction 3
    reason: Upheld, and this reviewer's replacement is installed. In the rejection of the rival at 7:3/7:4 the row says 7:3 orders the sealing; the bytes and the layer (rp:Rev.7.3:2 second person plural with the negative; rp:Rev.7.3:13 first person plural) show that it orders only that harm wait. The rejection still stands on the shared sealing word of 7:3 and 7:4.
  - (16)
    finding_id: L2O-W4-017
    lane: L2O
    disposition: correction
    ref: correction 4
    reason: Upheld. Same point as the other two reviewers on the verse-start pilcrow of 7:5 and the strategy's sentence about the eight mid-verse pilcrows of 7:5-7:8. This reviewer's replacement adds a reason of its own ('since the list spells out the number of 7:4'), which is a new claim the row did not make; I install the replacement that adds none.
  - (17)
    finding_id: L2O-W4-018
    lane: L2O
    disposition: correction
    ref: correction 5
    reason: Upheld, with the reviewer's replacement. For 7:9 the row speaks of 'a sign' and says the content behind it is unavailable; pmarks_Rev.json gives three signs at 7:9 and the SBLGNT line shows each of them at a word that differs from RP, so the count is wrong and the denial is too wide. I re-measured both on pmarks_Rev.json and Rev_sbl.txt. The entry 'SBL sign at 7:9' in the row's signal list names the verse correctly and is left as it is.
  - (18)
    finding_id: L2O-W4-019
    lane: L2O
    disposition: correction
    ref: correction 7
    reason: Upheld, with the reviewer's replacement text. The row for 7:13-7:17 tiers as EXTRACTED the label 'a narrative verb with a new subject' for the opening verb of 8:1; the layer shows that verb without a written subject and the nominative 'silence' after the second verb, and 7:17 names the Lamb as subject inside the speech. Which verb carries the speech-ending signal of strategy section 8 rule 6 is a reading, and the replacement says so and tiers it INFERRED.
  - (19)
    finding_id: L2O-W4-020
    lane: L2O
    disposition: for_fable_end_review
    ref: null
    reason: The row for 7:13-7:17 reports in one sentence that no RP pilcrow stands at 8:1 and that the strategy grades the parent seam 7:17/8:1 C, without the words 'I conclude nothing from that' which other rows add at a chapter's first verse. Both statements are true on pmarks_Rev.json and on book_strategy_Rev.md line 171, and the row draws no conclusion from the absence in words. Strategy section 8 rule 9 asks that nothing be concluded from such an absence; the row does not break it, it only fails to say so. This is wording that changes no fact, so it goes to the end review and is not corrected here.
  - (20)
    finding_id: L2O-W4-021
    lane: L2O
    disposition: correction
    ref: correction 8
    reason: Upheld. The rival row 7:15-7:17 is described as having 'verbs I read as future'. Re-measured on the extract, RP has four present and four future indicatives in those verses, so the description fits 7:16 and the last clause of 7:15 and of 7:17 but not the span. The other Greek reviewer marked the same claim as holding because the one quoted verb of 7:16 is future, which is true of that verb; the fault is in what the phrase implies about the three verses. The reviewer's replacement is exact and is installed.
  - (21)
    finding_id: L2O-W4-022
    lane: L2O
    disposition: correction
    ref: correction 9
    reason: Upheld, with the reviewer's replacement. For 7:14-7:17 the row denies knowledge of 'which reading stands behind each sign' and then prints two of those readings. I checked the SBLGNT lines of 7:14-7:17 against RP: five of the six sign sites stand at a difference between the witnesses and one (7:16) does not. The denial is true only of the manuscripts, and the replacement says that.
  - (22)
    finding_id: L2O-W4-023
    lane: L2O
    disposition: correction
    ref: correction 10
    reason: Upheld, with the reviewer's replacement. 'The seal's content is one clause' in the row for 8:1 states the extent of the seventh seal under the tier EXTRACTED. The file gives the words of 8:1 and nothing about how far the seal reaches, and that extent is the question the strategy leaves open for 8:1-8:5. The other Greek reviewer passed the sentence because the words it quotes hold in the layer; they do, and the fault is in the frame, not in the quotation.
  - (23)
    finding_id: L2O-W4-024
    lane: L2O
    disposition: correction
    ref: correction 11
    reason: Upheld as to the fault: the row for 8:1 lets the missing pilcrow at the chapter's first verse count against its onset seam and contradicts its own earlier sentence. Not followed as to the replacement, which says that the missing pilcrow at 8:2 'weighs nothing against the close'. 8:2 is not a chapter's first verse, the mark note of pmarks_Rev.json calls edition paragraphing evidence that informs a boundary, and the strategy lists the absence at 8:2 against this close; so the installed text lets it inform the close and decide nothing.
  - (24)
    finding_id: L2O-W4-025
    lane: L2O
    disposition: correction
    ref: correction 12
    reason: Upheld, with the reviewer's replacement. The evidence entry for the close of the row for 8:1 says the silence clause 'completes the seventh seal' under EXTRACTED; the rationale of the same row says of the same clause that it 'completes the verse' under INFERRED. Only the second is on the page. The list field is replaced whole with that one phrase changed.
  - (25)
    finding_id: L2O-W4-026
    lane: L2O
    disposition: for_fable_end_review
    ref: null
    reason: The row for 8:1 says the rival row 8:1-8:2 follows 'the RP layout'. The two sentences that come next in the row state the facts that phrase rests on, and both are true of pmarks_Rev.json: no RP pilcrow at 8:2 and an RP pilcrow at 8:3. What the phrase may over-suggest is that RP opens a unit at 8:1, which cannot be known for a chapter's first verse. No fact in the row is wrong, so this is wording and goes to the end review; the reviewer's phrase ('its far edge on the RP pilcrow at 8:3') is a fair candidate for it.
  - (26)
    finding_id: L2O-W4-027
    lane: L2O
    disposition: correction
    ref: correction 15
    reason: Upheld, with the reviewer's replacement. In the row for 8:2-8:5 the tier MEASURED covers a phrase search (8:2 and 8:4) and the conclusion that the altar scene keeps the setting of 8:2. Only the search is measured; the conclusion is a reading and 8:3 names a different place. The two are parted and the reading is tiered INFERRED.
  - (27)
    finding_id: L2O-W4-028
    lane: L2O
    disposition: correction
    ref: correction 17
    reason: Upheld, with the reviewer's replacement. The SBLGNT sign at 8:3 stands at a verb form that differs from RP's, so 'the reading behind that sign is UNAVAILABLE' denies what both witness files show. What is not staged is the manuscript support.
  - (28)
    finding_id: PBR-W4B-01
    lane: PB
    disposition: for_fable_end_review
    ref: null
    reason: My own point, raised by a reviewer's evidence line without a correction: the evidence entry of the row for 7:1-7:8 at 7:8 describes the last word of the list as 'its framing participle' and ends with the tier EXTRACTED. The tier there belongs to the quotation taken from Rev_rp.txt, which I verified byte for byte; the word 'participle' is a grammatical label (true by the layer, REPORTED). Changing a list field needs the whole value replaced and no fact is wrong, so this goes to the end review as wording.
  - (29)
    finding_id: PBR-W4B-02
    lane: PB
    disposition: for_fable_end_review
    ref: null
    reason: My own point, carried from the row. The row for 7:13-7:17 itself records that two ends of the elder's answer remain possible, at 7:14 or at 7:17, and asks for the end review; the strategy lists this passage among its expected low-confidence regions for that question (book_strategy_Rev.md line 269). On the bytes no speech formula, narrative verb or change of addressee stands at 7:14/7:15, and 7:15 opens with a phrase that links back; RP continues in the present tense in 7:15 and 7:17 while SBLGNT has futures at two places of 7:17. Both ends lie inside the row, so no boundary of the row depends on it, and a boss ruling does not adjudicate a divided reading: it goes to the end review.
  - (30)
    finding_id: PBR-W4B-03
    lane: PB
    disposition: for_fable_end_review
    ref: null
    reason: My own point, carried from the row and the plan. The row for 8:1 asks the end review which way 8:1 faces: toward the six seals, alone, or toward 8:2-8:5; strategy_plan_Rev.json lists the facing of 8:1 among its end-review questions with the working answer that none is pre-decided, and the strategy records three rivals inside this parent (line 253). Evidence on the bytes: the opening verb of 8:1 has no written subject and repeats the opening formula of the earlier seals; 8:2 opens with a seeing formula and seven angels; RP starts no paragraph at 8:2 and starts one at 8:3; 8:6 takes up the seven angels of 8:2. A boss ruling does not adjudicate a divided reading, so the row boundaries stand as candidates and the question goes on.
  - (31)
    finding_id: PBR-W4B-04
    lane: PB
    disposition: for_fable_end_review
    ref: null
    reason: My own point. The device_notes of the row for 8:1 say of the SBLGNT sign at 8:1 that 'what stands behind it is UNAVAILABLE'. The sign stands at the conjunction where SBLGNT and RP differ, and the row prints both forms, so the reading is on the page; only the manuscripts are not. Two neighbouring rows had the same sentence in a plainly wrong form and are corrected; here the words can be read either way, so I send it to the end review as wording and do not correct it.
  - (32)
    finding_id: PBR-W4B-05
    lane: PB
    disposition: for_fable_end_review
    ref: null
    reason: My own point, carried from the row and the neighbour rows. The row for 8:2-8:5 asks the end review which way 8:2-8:5 faces and whether the parent seam belongs at 8:5/8:6 or the angels of 8:2 and 8:6 hold one unit; the accepted row for 8:6 asks whether 8:6 stands alone, closes 8:2-8:6, goes with 8:7 or heads the four soundings. On the bytes: 8:5 ends on the storm list, RP starts a paragraph at 8:6 and another at 8:7, and 8:6 repeats the angel and trumpet words of 8:2. The strategy grades the seam C. This is a divided reading at a parent seam and is not a boss ruling's to settle.
  - (33)
    finding_id: PBR-W4B-06
    lane: PB
    disposition: for_fable_end_review
    ref: null
    reason: My own point, from a note one Greek reviewer left for the boss. The description 'a narrative verb with a new subject' stands under the tier EXTRACTED at 7:11 in the row for 7:9-7:12 and at 7:13 in the row for 7:13-7:17, and under INFERRED for 7:13 in the row for 7:9-7:12. At both verses the subject is written in the nominative directly beside the verb (re-measured: rp:Rev.7.11:3 and rp:Rev.7.11:4; rp:Rev.7.13:1 and rp:Rev.7.13:2, all REPORTED), so the description is true of the bytes; I corrected only the case at 8:1, where it was not. Whether such a description is an extract or a reading under strategy section 8 rule 3 is a rule for the whole book and for every part, which a ruling on one part should not make; it goes to the end review.
corrections_in_order:
  - (1)
    n: 1
    row_id: W4-007
    field: boundary_rationale
    old: The command σφραγίσωμεν τοὺς δούλους (rp:Rev.7.3)
    new: The sealing awaited in σφραγίσωμεν τοὺς δούλους (rp:Rev.7.3)
    from_findings:
      - L2-W4-005
      - L2O-W4-014
    reason: In 7:1-7:8 the row calls the quoted clause of 7:3 'The command'. The layer extract parses the quoted verb (rp:Rev.7.3:13, twin sbl:Rev.7.3:12) as aorist active subjunctive, first person plural, tier REPORTED in both editions, and it stands in the until-clause; the order given to the four angels is the second-person prohibition at the head of the speech (rp:Rev.7.3:2). The quoted words are therefore not the command. The replacement keeps the quotation and the measured stem link to 7:4 and removes the wrong label. Both witnesses have the same verb form here; RP has two words for 'until' where SBLGNT has one behind a sign, and the correction does not rest on that.
  - (2)
    n: 2
    row_id: W4-007
    field: boundary_rationale
    old: The tribe list opens and closes on the same participle,
    new: The tribe list opens and closes on the same word,
    from_findings:
      - L2O-W4-015
    reason: The sentence on 7:5 and 7:8 ends with the tier MEASURED and names a skeleton comparison by gen_w4_rows.py. A skeleton comparison measures that the two words are the same word; it does not measure a grammatical label, which strategy section 8 rule 3 makes the writer's reading (INFERRED). The layer extract does report both tokens (rp:Rev.7.5:5 and rp:Rev.7.8:15) as perfect passive participles, nominative plural feminine, tier REPORTED, so the label is not wrong; only the tier is stronger than its evidence. 'The same word' is what the named script measures, and I re-measured it: the two tokens are byte-identical apart from the punctuation that follows.
  - (3)
    n: 3
    row_id: W4-007
    field: strongest_rejected_alternative
    old: whom 7:3 orders to be sealed
    new: whose sealing 7:3 names
    from_findings:
      - L2-W4-006
      - L2O-W4-016
    reason: The row rejects a boundary at 7:3/7:4 by saying that 7:4 counts those 'whom 7:3 orders to be sealed'. 7:3 orders no sealing: its command is the prohibition of harm (rp:Rev.7.3:2, second person plural), and the sealing verb is first person plural inside the until-clause (rp:Rev.7.3:13; the SBLGNT twin has the same parse; all REPORTED in the extract). The rejection of the rival does not need the order, because the shared sealing word in 7:3 and 7:4 carries it. 'Whose sealing 7:3 names' states only what the bytes show.
  - (4)
    n: 4
    row_id: W4-007
    field: strongest_rejected_alternative
    old: but book_strategy_Rev.md section 6 reads the pilcrows of the tribe list as list items (EXTRACTED)
    new: but book_strategy_Rev.md section 6 reads the eight mid-verse pilcrows of the tribe list as list items (EXTRACTED). The verse-start pilcrow of 7:5 stands on the first item of that list, and I read it the same way (INFERRED)
    from_findings:
      - L1F-W4-005
      - L2-W4-007
      - L2O-W4-017
    reason: The rival is a boundary at 7:4/7:5, which would rest on the verse-start RP pilcrow of 7:5. The strategy sentence the row cites (book_strategy_Rev.md line 231) speaks only of 'eight mid-verse pilcrows' in 7:5-7:8, and pmarks_Rev.json keeps the verse-start pilcrows of 7:5-7:8 apart from the eight mid-verse offsets. So the tier EXTRACTED covers more than the file says. The replacement keeps EXTRACTED for what the file says and gives the step to the verse-start mark its true tier, INFERRED; 7:5 does open with the first of the twelve list items in RP.
  - (5)
    n: 5
    row_id: W4-008
    field: device_notes
    old: SBLGNT prints a sign at 7:9, the sign verse of this span in pmarks_Rev.json (EXTRACTED). There is no SBL sign at 7:10, 7:11 or 7:12 in pmarks_Rev.json (EXTRACTED). The content behind the sign is UNAVAILABLE
    new: SBLGNT prints three signs at 7:9, the sign verse of this span in pmarks_Rev.json (EXTRACTED). There is no SBL sign at 7:10, 7:11 or 7:12 in pmarks_Rev.json (EXTRACTED). The manuscript support behind those signs is UNAVAILABLE
    from_findings:
      - L2O-W4-018
    reason: pmarks_Rev.json records three single-word signs at 7:9, and the SBLGNT line of 7:9 shows them: one after the verb 'to number' (a pronoun RP does not print), one on the participle 'standing' and one on the word for palm branches, where SBLGNT has the nominative and RP the accusative. Each sign meets a difference between the witnesses, so what stands behind the signs is on the page; what no staged file gives is the manuscript support. The row's 'a sign' is a wrong count and its 'content ... UNAVAILABLE' is a wrong denial under strategy section 8 rule 10, which calls the content unavailable only for a sign without a difference. The words the row quotes from RP at 7:9 meet none of the three signs, so no further disclosure is owed.
  - (6)
    n: 6
    row_id: W4-008
    field: boundary_rationale
    old: Each edge carries a formula or an amen on one side and a new participant or speaker with an RP pilcrow on the other, which is why the row stands at high (INFERRED).
    new: The onset has its formulae, its new participant and its RP pilcrow all on 7:9, after a list that 7:8 closes, and the close has an amen at 7:12 on one side and a new speaker with an RP pilcrow at 7:13 on the other, which is why the row stands at high (INFERRED).
    from_findings:
      - L1F-W4-006
    reason: The sentence that grounds the row's confidence says that each edge has a formula or an amen on one side and a new participant or speaker with a pilcrow on the other. That is true of 7:12/7:13 and false of 7:8/7:9, where the two formulae, the new participant and the RP pilcrow all stand on 7:9 and 7:8 has only the end of the list (device inventory and pmarks_Rev.json, re-measured). The replacement states each edge as the files show it. The confidence value is not changed.
  - (7)
    n: 7
    row_id: W4-009
    field: boundary_rationale
    old: , a narrative verb with a new subject, one of the speech-ending signals that rule 6 of section 8 in book_strategy_Rev.md names (EXTRACTED).
    new: , in Rev_rp.txt (EXTRACTED). Its first verb leaves its subject unexpressed, so I take from the main clause, whose subject is the silence, the narrative verb with a new subject that rule 6 of section 8 in book_strategy_Rev.md names as a speech-ending signal (INFERRED).
    from_findings:
      - L2-W4-008
      - L2O-W4-019
    reason: On the far side of 7:17/8:1 the row calls the opening verb of 8:1 'a narrative verb with a new subject' under the tier EXTRACTED. The layer extract gives that verb (rp:Rev.8.1:2) as third person singular with no nominative before it; the only nominative of the verse (rp:Rev.8.1:8, 'silence') follows the second verb (rp:Rev.8.1:7). The one who opens the seals was last written as subject at 7:17 (rp:Rev.7.17:2), inside the elder's speech. So 'a new subject' is a reading of the grammar, which strategy section 8 rule 3 tiers INFERRED, and it is true of the main clause and not of the quoted verb. The replacement keeps EXTRACTED for the quotation and gives the reading its own sentence and tier. SBLGNT has the same two verbs and the same nominative (its first word after the connective differs and carries a sign, which the row discloses); the correction does not rest on that difference.
  - (8)
    n: 8
    row_id: W4-009
    field: strongest_rejected_alternative
    old: with verbs I read as future,
    new: with present and future verbs by my reading,
    from_findings:
      - L2O-W4-021
    reason: The row describes the rival row 7:15-7:17 as having 'verbs I read as future' and quotes one from 7:16. In RP the eight indicatives of 7:15-7:17 are four presents (rp:Rev.7.15:2, rp:Rev.7.15:9, rp:Rev.7.17:8, rp:Rev.7.17:11) and four futures (rp:Rev.7.15:24, rp:Rev.7.16:1, rp:Rev.7.16:4, rp:Rev.7.17:18), all parse codes REPORTED in the extract. Said of the three verses, 'future' is true of half of them, and a description that implies more than the bytes show is not allowed to stand (OW-18). The replacement is true of RP. SBLGNT reads futures at the two places of 7:17 where RP reads presents (each behind a sign); the row discloses the first of them, and neither the rival nor its rejection rests on the difference.
  - (9)
    n: 9
    row_id: W4-009
    field: device_notes
    old: Which reading stands behind each sign is UNAVAILABLE
    new: Which manuscripts stand behind each sign is UNAVAILABLE
    from_findings:
      - L2O-W4-022
    reason: The row says that the reading behind each SBLGNT sign of 7:14-7:17 is unavailable and then prints such readings for 7:14 and 7:17. On the bytes, the signs of 7:14 (two), 7:15 (one bracketed pair) and 7:17 (two) each stand at words that differ from RP, so their content is on the page; the sign of 7:16 stands on a word that RP also reads. What no staged file gives is the manuscripts behind the signs. The replacement makes the denial true for all six sites and matches strategy section 8 rule 10.
  - (10)
    n: 10
    row_id: W4-010
    field: boundary_rationale
    old: The seal's content is one clause,
    new: The verse goes on,
    from_findings:
      - L2O-W4-023
    reason: In the row for 8:1 the sentence that quotes the silence clause begins 'The seal's content is one clause' and ends with the tier EXTRACTED. Rev_rp.txt gives the words of the verse; it does not give the extent of the seventh seal, and whether the seal holds only the silence or also what follows in 8:2-8:5 is the open question the strategy records for this parent (book_strategy_Rev.md line 253) and sends to the end review. The replacement says only what the file shows, that the verse goes on with this clause, and leaves the quotation and its tier as they are.
  - (11)
    n: 11
    row_id: W4-010
    field: boundary_rationale
    old: By pmarks_Rev.json the RP paragraph that starts at 7:13 runs on through 8:2, since the next RP pilcrow is at 8:3 (EXTRACTED). That layout informs both seams of this row against it and decides nothing by itself (INFERRED).
    new: By pmarks_Rev.json the RP pilcrow before this row is at 7:13 and the next RP pilcrow is at 8:3 (EXTRACTED). That there is no RP pilcrow at 8:2 informs the close of this row against it and decides nothing by itself (INFERRED).
    from_findings:
      - L1F-W4-007
      - L2-W4-009
      - L2O-W4-024
    reason: pmarks_Rev.json records the verses at which an RP paragraph starts: 7:13 and then 8:3, with none at 7:14-7:17, 8:1 or 8:2. It records no paragraph extents, and none of its 65 verse-start entries stands on a chapter's first verse, so whether the paragraph of 7:13 runs across 8:1 cannot be read from it; the strategy (section 4, line 145, and section 8 rule 9) orders that nothing be concluded from the absence at a chapter's first verse. The row's sentence states the extent as EXTRACTED and then counts it against both of its seams, the one at 7:17/8:1 included, three sentences after saying of the same absence that it concludes nothing from it. The absence at 8:2 is not at a chapter's first verse and may inform the close at 8:1/8:2. The replacement keeps what the file says and what may be weighed, and drops the rest.
  - (12)
    n: 12
    row_id: W4-010
    field: boundary_evidence_refs
    old:
      - rp:Rev.8.1 [WARRANT-onset:near] SEAL formula with the ordinal heads the verse in Rev_rp.txt: Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
      - rp:Rev.7.17 [WARRANT-onset:far] the elder's speech ends, in Rev_rp.txt: καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (EXTRACTED)
      - rp:Rev.8.1 [WARRANT-close:near] the silence clause completes the seventh seal, in Rev_rp.txt: ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον (EXTRACTED)
      - rp:Rev.8.2 [WARRANT-close:far] VISION heads the verse with new participants, in Rev_rp.txt: Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (EXTRACTED)
      - sbl:Rev.8.1 [DISCLOSURE-device] the SEAL formula in SBLGNT's wording, in Rev_sbl.txt: Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
    new:
      - rp:Rev.8.1 [WARRANT-onset:near] SEAL formula with the ordinal heads the verse in Rev_rp.txt: Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
      - rp:Rev.7.17 [WARRANT-onset:far] the elder's speech ends, in Rev_rp.txt: καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (EXTRACTED)
      - rp:Rev.8.1 [WARRANT-close:near] the silence clause ends the verse, in Rev_rp.txt: ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον (EXTRACTED)
      - rp:Rev.8.2 [WARRANT-close:far] VISION heads the verse with new participants, in Rev_rp.txt: Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (EXTRACTED)
      - sbl:Rev.8.1 [DISCLOSURE-device] the SEAL formula in SBLGNT's wording, in Rev_sbl.txt: Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
    from_findings:
      - L2O-W4-025
    reason: The evidence entry at 8:1 for the close says that the silence clause 'completes the seventh seal' and ends with the tier EXTRACTED. That the seal is complete at the end of 8:1 is the open question of this parent; the file shows only that the clause ends the verse, which is what the row's own rationale says of the same clause. The whole list value is replaced with one phrase changed and every quotation kept byte for byte.
  - (13)
    n: 13
    row_id: W4-010
    field: strongest_rejected_alternative
    old: whether a septet contains what stands between its members
    new: whether a septet contains what stands between its sixth and seventh members
    from_findings:
      - L1-W4-001
    reason: The row cites section 1 of the strategy under the tier EXTRACTED as leaving open 'whether a septet contains what stands between its members'. The file (book_strategy_Rev.md line 11) says 'between its sixth and seventh members'. The shortened wording makes the strategy's sentence reach the verses after the seventh member, which it does not speak of. The file's own words are restored.
  - (14)
    n: 14
    row_id: W4-010
    field: strongest_rejected_alternative
    old: I reject the rival because joining 8:2 to the seventh seal would assert by grouping that the giving of the trumpets belongs to that seal, which is a containment claim (INFERRED).
    new: I reject the rival because 8:2 heads with VISION and seven angels enter as new participants, while 8:1 carries its own SEAL formula and ordinal (INFERRED).
    from_findings:
      - L1-W4-001
    reason: The row rejects the rival row 8:1-8:2 (and with it 8:1-8:5) because joining 8:2 to the seventh seal would be 'a containment claim'. The two strategy rules it leans on speak of what stands between members of a series (section 1 item 1, line 11; section 8 rule 12), and 8:2 stands after the seventh member; the strategy itself records 8:1-8:2 and 8:1-8:5 as rivals to be argued (line 253), so a ground that bars them outright over-reads it. The same ground would also tell against the row itself, since a row of 8:1 alone groups just as much. The evidence that does separate 8:1 from 8:2 is in the bytes and the row already quotes it in its rationale: the seeing formula at the head of 8:2 (listed among the onset verses of strategy_plan_Rev.json), seven angels not named before, and the seal formula with its ordinal at the head of 8:1. The replacement rests the rejection on those. It is the reviewer's sentence without its Greek quotation, so that the row's own count of its Greek quotations stays true. It does not settle which way 8:1 faces; that stays with the end review.
  - (15)
    n: 15
    row_id: W4-011
