# W2-003, 2:12-2:17: THE PASSAGE'S ROW, every field
decision_id: W2-003
book: Rev
model_id: M8_fable
chunk_index_in_book: 3
span: Rev.2.12-Rev.2.17
boundary_rationale: Onset near side: 2:12 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Περγάμῳ ἐκκλησίας γράψον (rp:Rev.2.12), then Τάδε λέγει (rp:Rev.2.12), the LETTER_OPENING and TADE_LEGEI pair, per rev_device_inventory.json (EXTRACTED). Onset far side: 2:11 ends the prior proclamation with Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.2.11), per rev_device_inventory.json (EXTRACTED). Close near side: 2:17 carries Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.2.17) and Τῷ νικῶντι (rp:Rev.2.17), HEARING with VICTOR, per rev_device_inventory.json (EXTRACTED). Close far side: 2:18 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Θυατείροις ἐκκλησίας γράψον (rp:Rev.2.18), per rev_device_inventory.json (EXTRACTED). Six verses make one unit within the four-to-seven range for a proclamation, per book_strategy_Rev.md (EXTRACTED).
boundary_evidence_refs:
  - rp:Rev.2.12 [WARRANT-onset:near] LETTER_OPENING commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Περγάμῳ ἐκκλησίας γράψον, then TADE_LEGEI Τάδε λέγει, per rev_device_inventory.json (EXTRACTED)
  - rp:Rev.2.11 [WARRANT-onset:far] HEARING Ὁ ἔχων οὖς ἀκουσάτω closes the prior proclamation, per rev_device_inventory.json (EXTRACTED)
  - rp:Rev.2.17 [WARRANT-close:near] HEARING Ὁ ἔχων οὖς ἀκουσάτω with VICTOR Τῷ νικῶντι, per rev_device_inventory.json (EXTRACTED)
  - rp:Rev.2.18 [WARRANT-close:far] LETTER_OPENING commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Θυατείροις ἐκκλησίας γράψον, per rev_device_inventory.json (EXTRACTED)
  - rp:Rev.2.13 [DISCLOSURE-device] OIDA at the head of the verse, per rev_device_inventory.json (EXTRACTED)
  - rp:Rev.2.14 [DISCLOSURE-device] ALLA_ECHO Ἀλλ’ ἔχω κατὰ σοῦ, per rev_device_inventory.json (EXTRACTED)
  - sbl:Rev.2.14 [DISCLOSURE-note] SBLGNT reads ἀλλὰ ἔχω κατὰ σοῦ at the ALLA_ECHO turn, per Rev_sbl.txt (EXTRACTED)
  - rp:Rev.2.16 [DISCLOSURE-device] REPENT Μετανόησον, per rev_device_inventory.json (EXTRACTED)
  - rp:Rev.2.14 [WARRANT-rival:near] 2.13/2.14 ALLA_ECHO turn, rejected as splitting one argument (INFERRED)
  - web:Rev.2.12-Rev.2.17 [DISCLOSURE-note] the marks, signs and footnotes of the span are disclosed in device_notes, per pmarks_Rev.json (EXTRACTED)
strongest_rejected_alternative: The chief rival splits at 2:13/2:14, where ALLA_ECHO turns from praise to charge, per rev_device_inventory.json (EXTRACTED). The turn reads Ἀλλ’ ἔχω κατὰ σοῦ (rp:Rev.2.14), which SBLGNT prints as ἀλλὰ ἔχω κατὰ σοῦ (sbl:Rev.2.14), per Rev_rp.txt and Rev_sbl.txt (EXTRACTED). Rejected because the charge leads straight into Μετανόησον (rp:Rev.2.16), the call that answers it, so the halves would split one argument (INFERRED).
literature_type_guess: prophetic proclamation to one assembly, in letter form
confidence: high
strong_or_hebrew_tags_used: []
wj_or_red_letter_considered: true
frontier_flag_considered: false
non_authorizing: true
review_status: pending
parent_collection: P06 (To the assembly in Pergamum)
unit_type: proclamation
writer_part: W2
writer_decision_id: W2-003
writer_attempt_id: rev_writer_W2_a1
observed_substrate_signals:
  - LETTER_OPENING 2:12
  - LETTER_COMMISSION 2:12
  - TADE_LEGEI 2:12
  - GRAPSON 2:12
  - OIDA 2:13
  - ALLA_ECHO 2:14
  - REPENT 2:16
  - VICTOR 2:17
  - HEARING 2:17
  - RP pilcrow verse-start 2:12
  - RP pilcrow mid-verse 2:12
  - RP pilcrow verse-start 2:18 (next verse)
  - SBLGNT signs 2:13 2:14 2:15 2:17
  - WEB footnotes 2:15 2:17
device_notes: RP pilcrow at 2:12, verse-start, per pmarks_Rev.json (EXTRACTED).
That mark agrees with the seam the formulas set before 2:12 and decides nothing alone (INFERRED).
RP pilcrow at 2:12, mid-verse at recorded offset 48, before the TADE_LEGEI words, per pmarks_Rev.json (EXTRACTED).
That interior mark sets the commission apart from the speech it introduces and opens no row (INFERRED).
RP pilcrow at 2:18, verse-start, on the verse after this row, per pmarks_Rev.json (EXTRACTED).
It agrees with the closing seam and decides nothing alone (INFERRED).
SBLGNT sign verses in this span: 2:13, 2:14, 2:15, 2:17, per pmarks_Rev.json (EXTRACTED).
WEB footnote markers stand at 2:15, 2:17 and are not words of the text, per pmarks_Rev.json (EXTRACTED).
WEB paragraphing, footnote sites and quotation marks are not weighed at these seams, per book_strategy_Rev.md (EXTRACTED).
Series register, Proclamations line: the opening verse 2:12 stands in the LETTER_OPENING list, per book_strategy_Rev.md (EXTRACTED).
The text gives the proclamation no ordinal (INFERRED).
A words-of-Jesus layer was considered: dump3.py counted 0 wj markers in Rev_web_clean.txt (MEASURED).
Greek witnesses:
Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
World English Bible (WEB); its attribution terms travel with any quotation
language: G
