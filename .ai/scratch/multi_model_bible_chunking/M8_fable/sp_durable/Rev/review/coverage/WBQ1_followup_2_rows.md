# Follow-up on Q2, step 2: the rows, the strategy and an earlier decision

Open this only after your answers to step 1 are saved.

## Where the draft rows divide at those places

- 4:9 stands in the row 4:1-4:11 (medium_low confidence, type throne_scene).
- 5:11 stands in the row 5:11-5:14 (medium_low confidence, type throne_scene); it is the first verse of that row.
- 5:13 stands in the row 5:11-5:14 (medium_low confidence, type throne_scene).
- 5:14 stands in the row 5:11-5:14 (medium_low confidence, type throne_scene).
- 7:11 stands in the row 7:9-7:12 (high confidence, type throne_scene).
- 7:13 stands in the row 7:13-7:17 (medium_low confidence, type interpretation); it is the first verse of that row.
- 11:16 stands in the row 11:15-11:19 (medium_low confidence, type septet_member).
- 16:7 stands in the row 16:4-16:7 (medium confidence, type septet_member).
- 19:3 stands in the row 19:1-19:4 (medium_low confidence, type throne_scene).
- 19:4 stands in the row 19:1-19:4 (medium_low confidence, type throne_scene).
- 19:5 stands in the row 19:5-19:8 (medium_low confidence, type hymn); it is the first verse of that row.
- 19:6 stands in the row 19:5-19:8 (medium_low confidence, type hymn).
- 1:7 stands in the row 1:7-1:7 (medium_low confidence, type oracle); it is the first verse of that row.
- 14:13 stands in the row 14:6-14:13 (medium_low confidence, type vision_report).
- 22:20 stands in the row 22:18-22:20 (low confidence, type epilogue_exchange).

## Strategy lines that speak to it

Line 46:

| AUDITION | evidence | 1:10 5:11 6:1 6:6 7:4 8:13 9:13 10:4 11:12 12:10 14:2 14:13 16:1 16:5 16:7 18:4 19:6 21:3 | evidence: opens a row only with a new speaker or scene; alone at 16:1 it opens P28 (graded C) |

Line 87:

3. A hymn stays in the row of the scene it answers, with its speech-introduction verse. A hymn opens no parent; 19:1 opens P31 on its audition formula, not on the hymn.

Line 217:

| audition | a report of what was heard where no vision formula governs (for example 14:13, 16:1, 18:4-18:8) |

Line 255:

- A hymn split from the scene it closes. See rule 3 of the brief and §8 rule 6. Each of the ten hymns the hardness entry lists has a speech-introducing participle in its first verse or the verse before (MEASURED). The verse after each: 4:9, 5:1, 5:11, 5:14, 7:13, 11:19, 12:13, 15:5, 16:8, 19:9. Hardest: 11:15-11:18 against 11:19, and 19:1-19:8, whose four speech introductions (19:1 19:4 19:5 19:6) make four turns in one scene.

Section 8 rule 6 is in your brief; lines 93 and 229 were in your packets.

## 19:1-19:8 in the draft

### Rev.19.1-Rev.19.4, confidence medium_low

**boundary_rationale**
Just before the opening seam, 18:24 ends the strong angel's saying with καὶ πάντων τῶν ἐσφαγμένων ἐπὶ τῆς γῆς (rp:Rev.18.24) (INFERRED). Across the edge, 19:1 opens with Μετὰ ταῦτα ἤκουσα ὡς φωνὴν μεγάλην ὄχλου πολλοῦ ἐν τῷ οὐρανῷ (rp:Rev.19.1), listed as VISION_META_TAUTA at 19:1 in rev_device_inventory.json (EXTRACTED). The acclamation begins Ἁλληλούϊα (rp:Rev.19.1), the ALLELUIA of rev_device_inventory.json (EXTRACTED). Its ground is ὅτι ἔκρινεν τὴν πόρνην τὴν μεγάλην (rp:Rev.19.2), and m_w8.py's sweep of the book counts that verb form in two verses, 18:20 and 19:2 (MEASURED). A second cry follows with Καὶ δεύτερον εἴρηκεν, Ἁλληλούϊα (rp:Rev.19.3) (INFERRED). The elders fall in worship, Καὶ ἔπεσον οἱ πρεσβύτεροι οἱ εἴκοσι τέσσαρες (rp:Rev.19.4), and answer λέγοντες, Ἀμήν· Ἁλληλούϊα (rp:Rev.19.4), the AMEN and ALLELUIA listed in rev_device_inventory.json (EXTRACTED). That amen is a response by another group and closes the exchange (INFERRED). Past the closing seam, 19:5 brings a new voice with a narrative verb, Καὶ φωνὴ ἀπὸ τοῦ θρόνου ἐξῆλθεν, λέγουσα (rp:Rev.19.5), sent from the throne to call for praise (INFERRED).

**boundary_evidence_refs**
rp:Rev.18.24 [WARRANT-onset:far] the saying ends on καὶ πάντων τῶν ἐσφαγμένων ἐπὶ τῆς γῆς (INFERRED)
rp:Rev.19.1 [WARRANT-onset:near] VISION_META_TAUTA Μετὰ ταῦτα ἤκουσα ὡς φωνὴν μεγάλην ὄχλου πολλοῦ ἐν τῷ οὐρανῷ a new hearing, per rev_device_inventory.json (EXTRACTED)
rp:Rev.19.4 [WARRANT-close:near] AMEN and ALLELUIA in the elders' answer λέγοντες, Ἀμήν· Ἁλληλούϊα per rev_device_inventory.json (EXTRACTED)
rp:Rev.19.5 [WARRANT-close:far] a new voice from the throne Καὶ φωνὴ ἀπὸ τοῦ θρόνου ἐξῆλθεν, λέγουσα (INFERRED)
rp:Rev.19.2 [QUOTE] ὅτι ἔκρινεν τὴν πόρνην τὴν μεγάλην the ground of the acclamation (INFERRED)
rp:Rev.19.3 [QUOTE] Καὶ δεύτερον εἴρηκεν, Ἁλληλούϊα the second cry, ALLELUIA in rev_device_inventory.json (EXTRACTED)

**strongest_rejected_alternative**
The main rival keeps 19:1-19:8 as one throne scene of four turns, ending at the change of addressee at 19:9 (INFERRED). It is not taken because 19:5 brings a new speaker from the throne whose call 19:6 answers, a call and response that stands as a hymn row of its own (INFERRED). A narrower rival moves 19:5 into this row as the throne's reply to the elders, but 19:5 calls for the praise that 19:6 gives (INFERRED).

**device_notes**
SBLGNT reads καὶ δεύτερον ⸀εἴρηκαν (sbl:Rev.19.3) at 19:3 per Rev_sbl.txt (EXTRACTED).
WEB renders that line as “A second said” (web:Rev.19.3), and whether a second voice or a second saying is meant stays open (INFERRED).
At 19:4 SBLGNT reads καὶ ἔπεσαν οἱ πρεσβύτεροι οἱ εἴκοσι τέσσαρες (sbl:Rev.19.4) per Rev_sbl.txt (EXTRACTED).
There is no RP pilcrow at 19:5 in pmarks_Rev.json (EXTRACTED).
SBLGNT apparatus signs stand at 19:1, 19:2, 19:3 and 19:4 in pmarks_Rev.json (EXTRACTED).
Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
World English Bible (WEB); its attribution terms travel with any quotation

### Rev.19.5-Rev.19.8, confidence medium_low

**boundary_rationale**
At the verse preceding the row, 19:4 ends with the elders' response λέγοντες, Ἀμήν· Ἁλληλούϊα (rp:Rev.19.4) (INFERRED). Across the edge, 19:5 opens with a narrative verb and a new subject, Καὶ φωνὴ ἀπὸ τοῦ θρόνου ἐξῆλθεν, λέγουσα (rp:Rev.19.5), and the call is Αἰνεῖτε τὸν θεὸν ἡμῶν (rp:Rev.19.5) (INFERRED). At 19:6 the seer hears the answer, Καὶ ἤκουσα ὡς φωνὴν ὄχλου πολλοῦ (rp:Rev.19.6), listed as AUDITION at 19:6 in rev_device_inventory.json (EXTRACTED). The answer opens Ἁλληλούϊα (rp:Rev.19.6) (INFERRED). m_w8.py finds the first-person plural possessive at 19:1, 19:5 and 19:6 within 19:1-19:8 as RP prints it (MEASURED). At 19:6 Rev_sbl.txt prints no such possessive (EXTRACTED). The hymn gives its ground, ὅτι ἦλθεν ὁ γάμος τοῦ ἀρνίου (rp:Rev.19.7), and 19:8 adds Καὶ ἐδόθη αὐτῇ (rp:Rev.19.8), the KAI_EDOTHE of rev_device_inventory.json, with the gloss τὸ γὰρ βύσσινον τὰ δικαιώματα τῶν ἁγίων ἐστίν (rp:Rev.19.8) (EXTRACTED). On the far side of the closing edge, 19:9 has a change of addressee, speech now directed to the seer with Καὶ λέγει μοι, Γράψον (rp:Rev.19.9), a narrative verb of speaking (INFERRED).

**boundary_evidence_refs**
rp:Rev.19.4 [WARRANT-onset:far] the elders' response λέγοντες, Ἀμήν· Ἁλληλούϊα ends the opening exchange (INFERRED)
rp:Rev.19.5 [WARRANT-onset:near] a new voice with a narrative verb Καὶ φωνὴ ἀπὸ τοῦ θρόνου ἐξῆλθεν, λέγουσα per Rev_rp.txt (EXTRACTED)
rp:Rev.19.8 [WARRANT-close:near] KAI_EDOTHE Καὶ ἐδόθη αὐτῇ with its gloss, which the row reads as closing the hymn (INFERRED)
rp:Rev.19.9 [WARRANT-close:far] speech turned to the seer Καὶ λέγει μοι, Γράψον (INFERRED)
rp:Rev.19.6 [QUOTE] Καὶ ἤκουσα ὡς φωνὴν ὄχλου πολλοῦ the answering hearing, AUDITION in rev_device_inventory.json (EXTRACTED)
rp:Rev.19.7 [QUOTE] ὅτι ἦλθεν ὁ γάμος τοῦ ἀρνίου the ground of the hymn (INFERRED)

**strongest_rejected_alternative**
m_w8.py finds that WEB closes its quotation at the end of 19:7 in Rev_web_clean.txt (MEASURED). The main rival ends the hymn there and gives 19:8 to the narrator, but 19:8 cannot stand as a row of its own and belongs with the hymn it glosses (INFERRED). A second rival joins 19:5-19:8 to 19:1-19:4 as one throne scene (INFERRED).

**device_notes**
At 19:5 SBLGNT reads Αἰνεῖτε ⸂τῷ θεῷ⸃ ἡμῶν (sbl:Rev.19.5) where RP reads Αἰνεῖτε τὸν θεὸν ἡμῶν (rp:Rev.19.5), per Rev_sbl.txt (EXTRACTED).
RP's grammar is quoted as printed and nothing in it is corrected (INFERRED).
The speech has two possible endings, at 19:7/19:8 or at 19:8/19:9, and the row takes the later one (INFERRED).
The signal for the earlier ending is the third-person verb at the head of 19:8, Καὶ ἐδόθη αὐτῇ (rp:Rev.19.8), after the first-person plural verbs of 19:7, and the signal for the later ending is the speech formula turned to the seer at 19:9 (INFERRED).
pmarks_Rev.json has no RP pilcrow at 19:5 or 19:9 (EXTRACTED).
Sign verses on the SBLGNT face in this row are 19:5, 19:6, 19:7 and 19:8 per pmarks_Rev.json (EXTRACTED).
Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
World English Bible (WEB); its attribution terms travel with any quotation

## 19:4/19:5: what a reviewer objected, and what the judge of part 8 answered and decided

The reviewer's finding:

{"id": "L1-W8-012", "row_id": "W8-010", "field": "strongest_rejected_alternative", "kind": "CONCERN", "tier": "row", "evidence": ["book_strategy_Rev.md line 255 (boundary risk 'A hymn split from the scene it closes'): the ten listed hymns have verse-after 19:9 for one of them, and 'Hardest: ... 19:1-19:8, whose four speech introductions (19:1 19:4 19:5 19:6) make four turns in one scene' (EXTRACTED)", "book_strategy_Rev.md §2 ruling 3 (line 87) and §6 Granularity (line 229): a hymn stays in the row of the scene it answers unless its introduction verse opens it and a narrative verb closes the scene after it", "W8-010 rejects the 19:1-19:8 rival on INFERRED grounds only and does not weigh the strategy's own 'four turns in one scene'; the amen-response at 19:4 (AMEN_PAIRS 19:4, EXTRACTED) is the split's one rule-6 signal"], "exact_correction": null, "no_correction_reason": "Whether 19:1-19:8 is one row or two is the strategy's named hardest hymn case and a class question for the BOSS; a merge would move both rows' spans."}

The judge's answer to it:

{"finding_id": "L1-W8-012", "lane": "L1", "disposition": "dismissed", "ref": null, "reason": "I weighed the concern and keep the seam at 19:4/19:5. Against it: §7 calls 19:1-19:8 the hardest hymn passage because its four speech introductions (19:1 19:4 19:5 19:6) 'make four turns in one scene', and §2 ruling 3 keeps a hymn in the row of the scene it answers. For it: two of rule 6's three end signals stand exactly here, 'an amen or a response by another group' at 19:4 (AMEN_PAIRS holds 19:4 in rev_device_inventory.json, re-read) and 'a narrative verb with a new subject' at 19:5, where a voice comes out from the throne; and each row opens at a speech-introduction verse (19:1; 19:5), as rule 6 asks of a hymn row. §7 says none of these is pre-decided. The lens says the amen is 'the split's one rule-6 signal'; the new subject with its narrative verb at 19:5 is a second. Both rows are medium_low and W8-010 names the one-row reading as its rival. Nothing is wrong enough to order a merge. Full weighing in seam_decision_19_4_19_5."}

The judge's decision on the seam:

{"decision": "Keep the row seam at 19:4/19:5 (W8-010 = 19:1-19:4, W8-011 = 19:5-19:8).", "case_for_the_seam": "Two of rule 6's end signals stand here: an amen and a response by another group at 19:4 (AMEN_PAIRS 19:4), and at 19:5 a narrative verb with a new subject, a voice from the throne. Each row opens at a speech-introduction verse (19:1; 19:5), as rule 6 asks of a hymn row.", "case_against_the_seam": "§7 calls 19:1-19:8 the hardest hymn passage because its four speech introductions (19:1 19:4 19:5 19:6) 'make four turns in one scene'; §2 ruling 3 keeps a hymn in the row of the scene it answers; the acclamation word recurs through the passage and binds it (L1-W8-012).", "what_decided_it": "§7 says none of these is pre-decided, and the seam chosen is the one place in 19:1-19:8 where two of rule 6's signals coincide: the first acclamation is answered and closed by the amen of 19:4 before a new voice calls for praise at 19:5. Both rows are medium_low and W8-010 names the one-row reading as its rival.", "what_would_change_it": "An end-review ruling that 'the scene it answers' in §2 ruling 3 forbids a row seam between speech turns of
 one heavenly scene; that would merge the two rows.", "edition_or_parse_difference": "Sign verses stand at 19:1 to 19:8 on the SBLGNT face; the seam is argued from the amen and the new subject and from no word at a sign. The parse disagreement at rp:Rev.19.3:1 lies inside W8-010 and no edge rests on it.", "findings": ["L1-W8-012"]}

## What to decide

Compare your answers of step 1 with the rows, place by place. Where they agree, say so. Where they differ, one of two things follows: the rule changes, or the place is a named exception with its reason from the text. If you judge that a row boundary is wrong, put it in `boundary_changes`; nothing is applied from there without the campaign's coordinator. No outcome is preferred.

If the wording of the rule changes in any way, test 4:8/4:9 and 5:10/5:11 again against the new wording and write down what it says there.

## The two sentences you added at 12:17/13:1

Your corrections say, in the row 13:1-13:4, that the dragon 'is named again inside this row, at 13:2 ... and at 13:4', and in the row 12:13-12:17 that 'the dragon is named again after the seam, at 13:2 ... and at 13:4'. In both editions the word for dragon stands at 12:3, 12:4, 12:7 (twice), 12:9, 12:13, 12:16, 12:17, 13:2, 13:4, 13:11 (of the second beast, who speaks like a dragon), 16:13 and 20:2. Say of each sentence whether a reader could take it as a full list. Where one could, word it so that it cannot be, and give the final `old` and `new` for both corrections. Test them again on a private copy, as before.
