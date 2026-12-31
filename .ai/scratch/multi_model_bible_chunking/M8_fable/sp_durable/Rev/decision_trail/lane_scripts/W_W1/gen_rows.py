"""Generator for W1_rows.jsonl (rev_writer_W1_a1#e1). Every Greek string is sliced by word index from Rev_rp.txt or
Rev_sbl.txt through rev_lib.load_witnesses(); this file contains no Greek letter. Every WEB quotation is asserted
present in the cited WEB verse by rev_lib.web_quote_found. Writes LF-only UTF-8 to the path given as argv[1]."""
import json
import sys

sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as R  # noqa: E402

W = R.load_witnesses()
INV = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
AG = INV["attribution"]["greek"]
AE = INV["attribution"]["english"]
TAIL = ",.;:\u00b7\u0387\u2014"
QUOTES = []


def sl(face, c, v, i, j):
    words = W[face][(c, v)].split()
    s = " ".join(words[i:j]).rstrip(TAIL)
    assert s and s in W[face][(c, v)], (face, c, v, i, j, s)
    QUOTES.append((face, c, v, s))
    return s


def q(face, c, v, i, j):
    return "\u201c" + sl(face, c, v, i, j) + "\u201d"


def e(c, v, text):
    assert R.web_quote_found(text, [W["web"][(c, v)]]), (c, v, text)
    QUOTES.append(("web", c, v, text))
    return "\u201c" + text + "\u201d"


ATTR = AG + ". " + AE + "."
rows = []


def row(n, span, parent, ut, conf, rationale, refs, sra, ltg, wj, frontier, signals, notes):
    rows.append({
        "decision_id": "W1-%03d" % n, "book": "Rev", "model_id": "M8_fable", "chunk_index_in_book": n,
        "span": span, "boundary_rationale": " ".join(rationale), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": " ".join(sra), "literature_type_guess": ltg, "confidence": conf,
        "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": wj, "frontier_flag_considered": frontier,
        "non_authorizing": True, "review_status": "pending", "parent_collection": parent, "unit_type": ut,
        "writer_part": "W1", "writer_decision_id": "W1-%d" % n, "writer_attempt_id": "rev_writer_W1_a1",
        "observed_substrate_signals": signals, "device_notes": " ".join(notes + [ATTR]), "language": "G"})


P01 = "P01 (Title and first beatitude)"
P02 = "P02 (Epistolary opening, doxology and two sayings)"
P03 = "P03 (The seer's commission and the first vision)"
NOWJ = "No words-of-Jesus layer is staged for this book, since rev_lib.py sets WJ_SPACE_VERSES empty (EXTRACTED)."

# ---------------------------------------------------------------- W1-001  1:1-1:3  title
row(1, "Rev.1.1-Rev.1.3", P01, "title", "high", [
    f"Onset, near side: the book's first verse opens with the title phrase {q('rp',1,1,0,3)} (rp:Rev.1.1), and no device family of the inventory's pairs names 1:1 per rev_device_inventory.json (EXTRACTED).",
    "There is no far side to the onset, because 1:1 is the first verse of Rev_web_clean.txt and of Rev_rp.txt (EXTRACTED).",
    f"Close, near side: 1:3 is a beatitude, {q('rp',1,3,0,3)} (rp:Rev.1.3), BEATITUDE per rev_device_inventory.json (EXTRACTED).",
    f"Its objects point back to the book the title names, {q('rp',1,3,6,10)} (rp:Rev.1.3), and it ends on the reason clause {q('rp',1,3,16,20)} (rp:Rev.1.3) (INFERRED).",
    f"That clause answers the time words of the title verse, {q('rp',1,1,12,17)} (rp:Rev.1.1), so the three verses hold one frame about the book itself (INFERRED).",
    f"Close, far side: 1:4 opens with the EPISTOLARY_FRAME prescript {q('rp',1,4,0,4)} (rp:Rev.1.4) and its salutation {q('rp',1,4,8,12)} (rp:Rev.1.4) per rev_device_inventory.json (EXTRACTED).",
    f"The person changes there: 1:1-1:2 speak of the seer in the third person, {q('rp',1,1,24,28)} (rp:Rev.1.1), while 1:4 names him as sender and addresses hearers in the second person, {q('rp',1,4,9,10)} (rp:Rev.1.4) (INFERRED).",
    "RP pilcrow at 1:4, the verse after this row's last, per pmarks_Rev.json (EXTRACTED), and it agrees with the seam without deciding it (INFERRED).",
    "The seam 1:3/1:4 is a parent seam graded B in book_strategy_Rev.md §5 (EXTRACTED).",
    "Confidence is high because the opening is the book's edge and the closing seam carries a formula on its far side, a change of person and addressee, and a closing reason clause on its near side (INFERRED).",
], [
    f"rp:Rev.1.1 [WARRANT-onset:near] the book's first verse, headed by the title phrase {q('rp',1,1,0,3)}, and no device family of the inventory's pairs names 1:1 per rev_device_inventory.json (EXTRACTED)",
    f"rp:Rev.1.3 [WARRANT-close:near] the beatitude ends on the reason clause {q('rp',1,3,16,20)} (INFERRED)",
    f"rp:Rev.1.4 [WARRANT-close:far] EPISTOLARY_FRAME prescript {q('rp',1,4,0,4)} at the head of the verse per rev_device_inventory.json (EXTRACTED)",
    f"rp:Rev.1.3 [DISCLOSURE-device] BEATITUDE {q('rp',1,3,0,3)} heads the verse, and with no speech formula at its head it opens no row under cal_no_onset per strategy_plan_Rev.json (EXTRACTED)",
    "rp:Rev.1.4 [DISCLOSURE-mark] RP pilcrow at 1:4 per pmarks_Rev.json (EXTRACTED)",
], [
    "Rejected: a seam at 1:2/1:3 that would let the beatitude open the epistolary unit, since the inventory labels BEATITUDE an onset candidate per rev_device_inventory.json (EXTRACTED).",
    "It fails on the bytes: no speech formula heads 1:3, so under the plan's cal_no_onset rule a beatitude opens no row there per strategy_plan_Rev.json (EXTRACTED).",
    "The beatitude's objects also point back to the book the title names, and the prescript formula stands at 1:4 per rev_device_inventory.json (EXTRACTED).",
    "A one-verse row for 1:3 is rejected too, because book_strategy_Rev.md §6 and §7 state that the beatitude closes the title and is no row of its own (EXTRACTED).",
], "superscription (title) closed by a beatitude", False, False,
    ["title phrase at 1:1, no device family", "BEATITUDE 1:3 (closing the title)", "EPISTOLARY_FRAME 1:4 (far side)",
     "RP pilcrow 1:4 (verse after the row)"], [
    "SBLGNT sign verses in this span: none, per pmarks_Rev.json (EXTRACTED).",
    "RP and SBLGNT print the same skeleton at 1:1, 1:2 and 1:3, none of which stands in rp_sbl_differences of pmarks_Rev.json (EXTRACTED).",
    "RP pilcrow at 1:4, the verse after this row's last, per pmarks_Rev.json (EXTRACTED).",
    "No RP pilcrow at 1:1, 1:2 or 1:3 per pmarks_Rev.json (EXTRACTED).",
    "This row concludes nothing from the absence of a pilcrow at a chapter's first verse, per book_strategy_Rev.md §4 (REPORTED).",
    "WEB paragraph starts and WEB footnote markers are never evidence for this row, per book_strategy_Rev.md §8 rule 9 (EXTRACTED).",
])

# ---------------------------------------------------------------- W1-002  1:4-1:6  epistolary_frame
row(2, "Rev.1.4-Rev.1.6", P02, "epistolary_frame", "medium", [
    f"Onset, near side: 1:4 opens with the EPISTOLARY_FRAME prescript {q('rp',1,4,0,4)} (rp:Rev.1.4) and its salutation {q('rp',1,4,8,12)} (rp:Rev.1.4) per rev_device_inventory.json (EXTRACTED).",
    "RP pilcrow at 1:4 per pmarks_Rev.json (EXTRACTED), and it agrees with the seam without deciding it (INFERRED).",
    f"Onset, far side: the title's beatitude ends on {q('rp',1,3,16,20)} (rp:Rev.1.3) and names no addressee (INFERRED).",
    "The seam 1:3/1:4 is a parent seam graded B in book_strategy_Rev.md §5 (EXTRACTED).",
    f"Close, near side: the doxology {q('rp',1,6,10,21)} (rp:Rev.1.6) ends on {q('rp',1,6,21,22)} (rp:Rev.1.6), DOXOLOGY and AMEN of the closing-candidate families per rev_device_inventory.json (EXTRACTED).",
    "An amen is one of the end signals that book_strategy_Rev.md §8 rule 6 names (EXTRACTED).",
    f"Close, far side: 1:7 opens with {q('rp',1,7,0,5)} (rp:Rev.1.7), a fresh announcement about a third person with no speech-introducing form (INFERRED).",
    "No RP pilcrow at 1:7 per pmarks_Rev.json (EXTRACTED), so this close rests on the amen and on the turn from praise to announcement, which is a reading of the verse (INFERRED).",
    "The seam 1:6/1:7 lies inside P02 per strategy_plan_Rev.json (EXTRACTED).",
    "The unit_type follows book_strategy_Rev.md §6, which gives epistolary_frame to the prescript and salutation with its doxology in P02 (EXTRACTED).",
    "Confidence is medium because the close has no RP mark and two rivals stay open (INFERRED).",
], [
    f"rp:Rev.1.4 [WARRANT-onset:near] EPISTOLARY_FRAME prescript {q('rp',1,4,0,4)} and salutation {q('rp',1,4,8,12)} per rev_device_inventory.json (EXTRACTED)",
    f"rp:Rev.1.3 [WARRANT-onset:far] the beatitude closes the title on {q('rp',1,3,16,20)} (INFERRED)",
    f"rp:Rev.1.6 [WARRANT-close:near] DOXOLOGY {q('rp',1,6,10,16)} and AMEN {q('rp',1,6,21,22)} per rev_device_inventory.json (EXTRACTED)",
    f"rp:Rev.1.7 [WARRANT-close:far] a fresh third-person announcement, {q('rp',1,7,0,2)}, with no speech formula (INFERRED)",
    "rp:Rev.1.4 [DISCLOSURE-mark] RP pilcrow at 1:4 per pmarks_Rev.json (EXTRACTED)",
    f"sbl:Rev.1.5 [DISCLOSURE-note] SBLGNT prints {q('sbl',1,5,22,28)} per Rev_sbl.txt (EXTRACTED)",
], [
    "Rejected: 1:4-1:7 as one row, which the RP paragraphing would allow, since RP pilcrows stand at 1:4 and 1:8 and no RP pilcrow at 1:7 per pmarks_Rev.json (EXTRACTED).",
    "It is not taken because the amen of 1:6 closes the doxology and 1:7 opens a fresh announcement in another mode (INFERRED).",
    f"Rejected also: 1:4-1:8 as one row on the divine title {q('rp',1,4,14,22)} (rp:Rev.1.4), which stands again at 1:8 as DIVINE_TITLE_HO_ON per rev_device_inventory.json (EXTRACTED).",
    "It is not taken because the amens of 1:6 and 1:7 and the first-person speech formula of 1:8 each mark an end or a new voice inside that frame (INFERRED).",
], "epistolary prescript, salutation and doxology", False, False,
    ["EPISTOLARY_FRAME 1:4", "DIVINE_TITLE_HO_ON 1:4 (and 1:8)", "DOXOLOGY 1:6", "AMEN 1:6",
     "RP pilcrow 1:4", "SBLGNT signs at 1:4, 1:5, 1:6", "witness differences at 1:4 and 1:5"], [
    "SBLGNT sign verses in this span: 1:4, 1:5, 1:6, per pmarks_Rev.json (EXTRACTED).",
    "RP pilcrow at 1:4 per pmarks_Rev.json (EXTRACTED).",
    "No RP pilcrow at 1:5, 1:6 or 1:7 per pmarks_Rev.json (EXTRACTED).",
    "Both 1:4 and 1:5 stand in rp_sbl_differences of pmarks_Rev.json (EXTRACTED).",
    f"At 1:4 RP prints {q('rp',1,4,12,16)} (rp:Rev.1.4) where SBLGNT prints {q('sbl',1,4,12,15)} (sbl:Rev.1.4), without the noun, per Rev_rp.txt and Rev_sbl.txt (EXTRACTED).",
    f"At 1:5 RP prints {q('rp',1,5,22,28)} (rp:Rev.1.5) and SBLGNT prints {q('sbl',1,5,22,28)} (sbl:Rev.1.5), per Rev_rp.txt and Rev_sbl.txt (EXTRACTED).",
    f"The WEB, {e(1,5,'washed us from our sins')} (web:Rev.1.5), follows RP's verb here, as book_strategy_Rev.md §3 reports (REPORTED), and the reading bears on no seam of this row (INFERRED).",
    "At 1:6 SBLGNT sets a pair of signs around two words of the doxology's duration phrase while RP and SBLGNT agree on the skeleton, per pmarks_Rev.json (EXTRACTED).",
    "The content of that variant site is (UNAVAILABLE), since no apparatus is staged.",
    "The RP words quoted at 1:4 and 1:5 as seam evidence stand contiguously and without a sign in SBLGNT's verses, per Rev_sbl.txt (EXTRACTED).",
])

# ---------------------------------------------------------------- W1-003  1:7  oracle
row(3, "Rev.1.7-Rev.1.7", P02, "oracle", "medium_low", [
    f"Onset, near side: 1:7 opens with {q('rp',1,7,0,5)} (rp:Rev.1.7), an announcement about a third person that follows the doxology with no speech-introducing form (INFERRED).",
    f"Onset, far side: 1:6 ends the doxology on {q('rp',1,6,21,22)} (rp:Rev.1.6), AMEN and DOXOLOGY per rev_device_inventory.json (EXTRACTED).",
    f"Close, near side: the verse ends on {q('rp',1,7,23,25)} (rp:Rev.1.7), AMEN per rev_device_inventory.json (EXTRACTED), and an amen is an end signal under book_strategy_Rev.md §8 rule 6 (EXTRACTED).",
    f"Close, far side: 1:8 turns to the first person, {q('rp',1,8,0,7)} (rp:Rev.1.8), and names its speaker with the formula {q('rp',1,8,7,11)} (rp:Rev.1.8) (INFERRED).",
    "A change of grammatical person is also an end signal under book_strategy_Rev.md §8 rule 6 (EXTRACTED).",
    "RP pilcrow at 1:8 per pmarks_Rev.json (EXTRACTED), and it agrees with the close without deciding it (INFERRED).",
    "This row holds one verse, outside the one-verse candidates of book_strategy_Rev.md §6 (EXTRACTED).",
    "Its warrant stands on both faces: the amen of 1:6 before it, its own closing amen, and the first-person turn with a speech formula in 1:8 after it (INFERRED).",
    "book_strategy_Rev.md §6 names 1:7 among the oracle examples (EXTRACTED), though the verse speaks of a third person and so fits that type's first-person wording loosely (INFERRED).",
    "Confidence is held at medium_low, as book_strategy_Rev.md §7 expects for 1:7 (EXTRACTED), because the speaker and the verse's attachment stay contested (INFERRED).",
], [
    f"rp:Rev.1.7 [WARRANT-onset:near] {q('rp',1,7,0,5)} heads the verse, a third-person announcement with no speech formula (INFERRED)",
    f"rp:Rev.1.6 [WARRANT-onset:far] AMEN {q('rp',1,6,21,22)} closes the doxology per rev_device_inventory.json (EXTRACTED)",
    f"rp:Rev.1.7 [WARRANT-close:near] AMEN {q('rp',1,7,23,25)} ends the verse per rev_device_inventory.json (EXTRACTED)",
    f"rp:Rev.1.8 [WARRANT-close:far] ALPHA_OMEGA {q('rp',1,8,0,7)} in the first person with the speech formula {q('rp',1,8,7,11)} per rev_device_inventory.json (EXTRACTED)",
    "rp:Rev.1.8 [DISCLOSURE-mark] RP pilcrow at 1:8 per pmarks_Rev.json (EXTRACTED)",
], [
    "Rejected: 1:4-1:7, keeping 1:7 with the epistolary opening, since no speech formula introduces a new voice at 1:7 and RP sets no pilcrow at 1:7 per pmarks_Rev.json (EXTRACTED).",
    f"It is weaker than the row taken, because the amen of 1:6 closes the doxology and 1:7 opens a fresh announcement with {q('rp',1,7,0,1)} (rp:Rev.1.7) (INFERRED).",
    f"Rejected also: 1:7-1:8 as one row of two sayings, which their shared verb of coming would favour, {q('rp',1,7,1,2)} (rp:Rev.1.7) beside {q('rp',1,8,17,19)} (rp:Rev.1.8) (INFERRED).",
    "It is not taken because the amen ending 1:7, the change to the first person and the speech formula inside 1:8 each mark an end or a new voice, and RP sets a pilcrow at 1:8 per pmarks_Rev.json (EXTRACTED).",
], "prophetic announcement closed by a double affirmation", True, True,
    ["AMEN 1:6 (far side of the onset)", "AMEN 1:7", "ALPHA_OMEGA 1:8 (far side of the close)",
     "RP pilcrow 1:8 (verse after the row)", "speech formula inside 1:8"], [
    f"Speaker: contested (John or God) (INFERRED). Signal: {q('rp',1,7,0,2)} (rp:Rev.1.7) heads the verse with no speech formula and no first-person self-naming, sliced from Rev_rp.txt (EXTRACTED).",
    f"John is a candidate because no new voice is introduced after the doxology, which speaks in the first person plural, {q('rp',1,6,2,3)} (rp:Rev.1.6) (INFERRED).",
    f"God is a candidate because the next verse names {q('rp',1,8,8,11)} (rp:Rev.1.8) as the speaker of a saying that takes up the verb of coming (INFERRED).",
    "Neither candidate rests on a signal inside 1:7, so the voice is written contested under book_strategy_Rev.md §8 rule 7 (EXTRACTED).",
    "SBLGNT sign verses in this span: none, per pmarks_Rev.json (EXTRACTED).",
    "1:7 does not stand in rp_sbl_differences of pmarks_Rev.json (EXTRACTED).",
    "No RP pilcrow at 1:7 per pmarks_Rev.json (EXTRACTED).",
    "RP pilcrow at 1:8, the verse after this row, per pmarks_Rev.json (EXTRACTED).",
    "For 1:7 the commentary literature reports wording drawn from Daniel and Zechariah (REPORTED), extent not measured.",
    "Under book_strategy_Rev.md §8 rule 8 such an allusion is never seam evidence (EXTRACTED).",
    "The WEB carries a footnote marker at 1:7 per pmarks_Rev.json web_footnote_verses (EXTRACTED), and it is never evidence here (INFERRED).",
    NOWJ,
])

# ---------------------------------------------------------------- W1-004  1:8  oracle
row(4, "Rev.1.8-Rev.1.8", P02, "oracle", "medium_low", [
    f"Onset, near side: 1:8 opens in the first person, {q('rp',1,8,0,7)} (rp:Rev.1.8), ALPHA_OMEGA per rev_device_inventory.json (EXTRACTED).",
    f"It names its speaker inside the verse with {q('rp',1,8,7,11)} (rp:Rev.1.8), a speech formula (INFERRED).",
    "RP pilcrow at 1:8 per pmarks_Rev.json (EXTRACTED).",
    f"Onset, far side: 1:7 ends on {q('rp',1,7,23,25)} (rp:Rev.1.7), AMEN per rev_device_inventory.json (EXTRACTED), and speaks of its subject in the third person (INFERRED).",
    f"Close, near side: the saying ends on the title {q('rp',1,8,19,21)} (rp:Rev.1.8) (INFERRED).",
    f"Close, far side: 1:9 opens with the KAGO_IOANNES formula {q('rp',1,9,0,2)} (rp:Rev.1.9) per rev_device_inventory.json (EXTRACTED).",
    "That is a new first-person self-naming that begins narrative, and RP sets a pilcrow at 1:9 per pmarks_Rev.json (EXTRACTED).",
    "The seam 1:8/1:9 is a parent seam graded B in book_strategy_Rev.md §5 (EXTRACTED), whose against cell names the pilcrow at 1:8 (EXTRACTED).",
    "Here that RP mark falls on this row's own first verse, so it bears on the seam 1:7/1:8 and not against 1:8/1:9 (INFERRED).",
    "This row holds one verse, outside the one-verse candidates of book_strategy_Rev.md §6 (EXTRACTED).",
    "Its warrant stands on both faces: before it an amen and a turn to the first person with a speech formula, and after it a new self-naming and a parent seam (INFERRED).",
    "book_strategy_Rev.md §6 names 1:8 among the oracle examples (EXTRACTED).",
    "Confidence is held at medium_low, as book_strategy_Rev.md §7 expects for 1:8 (EXTRACTED), because whether the sayings of 1:7 and 1:8 form one unit stays open (INFERRED).",
], [
    f"rp:Rev.1.8 [WARRANT-onset:near] first-person {q('rp',1,8,0,7)} with the speech formula {q('rp',1,8,7,11)} inside the verse, ALPHA_OMEGA per rev_device_inventory.json (EXTRACTED)",
    f"rp:Rev.1.7 [WARRANT-onset:far] AMEN {q('rp',1,7,23,25)} per rev_device_inventory.json (EXTRACTED)",
    f"rp:Rev.1.8 [WARRANT-close:near] the saying ends on the title {q('rp',1,8,19,21)} (INFERRED)",
    f"rp:Rev.1.9 [WARRANT-close:far] KAGO_IOANNES {q('rp',1,9,0,2)} at the head of the verse per rev_device_inventory.json (EXTRACTED)",
    "rp:Rev.1.8 [DISCLOSURE-mark] RP pilcrow at 1:8 per pmarks_Rev.json (EXTRACTED)",
    "rp:Rev.1.9 [DISCLOSURE-mark] RP pilcrow at 1:9 per pmarks_Rev.json (EXTRACTED)",
], [
    f"Rejected: 1:7-1:8 as one row of two sayings, joined by the verb of coming, {q('rp',1,7,1,2)} (rp:Rev.1.7) beside {q('rp',1,8,17,19)} (rp:Rev.1.8) (INFERRED).",
    "It is not taken because 1:7 closes on an amen, 1:8 changes the grammatical person and carries its own speech formula, and RP sets a pilcrow at 1:8 per pmarks_Rev.json (EXTRACTED).",
    "Rejected also: 1:4-1:8 as one row on the divine title that stands at 1:4 and 1:8, DIVINE_TITLE_HO_ON per rev_device_inventory.json (EXTRACTED).",
    "It is not taken because the amen of 1:6 closes the doxology before the sayings begin (INFERRED).",
], "divine first-person self-declaration with a speech formula", True, True,
    ["ALPHA_OMEGA 1:8", "DIVINE_TITLE_HO_ON 1:8 (and 1:4)", "AMEN 1:7 (far side of the onset)",
     "KAGO_IOANNES 1:9 (far side of the close)", "RP pilcrow 1:8", "RP pilcrow 1:9 (verse after the row)"], [
    f"Speaker: God (INFERRED). Signal: {q('rp',1,8,7,11)} (rp:Rev.1.8), a speech formula naming the speaker inside the verse, sliced from Rev_rp.txt (EXTRACTED).",
    "The self-designation alone does not fix the speaker, since ALPHA_OMEGA also stands at 21:6 and 22:13 per rev_device_inventory.json (EXTRACTED), so the row rests on the speech formula (INFERRED).",
    f"The title {q('rp',1,8,11,19)} (rp:Rev.1.8) repeats the title of 1:4, DIVINE_TITLE_HO_ON per rev_device_inventory.json (EXTRACTED).",
    "SBLGNT sign verses in this span: none, per pmarks_Rev.json (EXTRACTED).",
    "RP and SBLGNT print the same skeleton at 1:8, which does not stand in rp_sbl_differences of pmarks_Rev.json (EXTRACTED).",
    "RP pilcrow at 1:8 per pmarks_Rev.json (EXTRACTED).",
    "RP pilcrow at 1:9, the verse after this row, per pmarks_Rev.json (EXTRACTED).",
    "The WEB carries footnote markers at 1:8 per pmarks_Rev.json web_footnote_verses (EXTRACTED), and they are never evidence here (INFERRED).",
    NOWJ,
])

# ---------------------------------------------------------------- W1-005  1:9-1:11  audition
row(5, "Rev.1.9-Rev.1.11", P03, "audition", "medium", [
    f"Onset, near side: 1:9 opens with the KAGO_IOANNES formula {q('rp',1,9,0,2)} (rp:Rev.1.9) per rev_device_inventory.json (EXTRACTED).",
    f"A first-person narrative verb follows in the same verse, {q('rp',1,9,17,21)} (rp:Rev.1.9) (INFERRED).",
    "RP pilcrow at 1:9 per pmarks_Rev.json (EXTRACTED).",
    f"Onset, far side: 1:8 ends a saying on {q('rp',1,8,19,21)} (rp:Rev.1.8), whose speaker a speech formula names, so 1:9 changes speaker and mode, from saying to narrative (INFERRED).",
    "The seam 1:8/1:9 is a parent seam graded B in book_strategy_Rev.md §5 (EXTRACTED).",
    f"Inside the row, EN_PNEUMATI stands at 1:10 in {q('rp',1,10,0,3)} (rp:Rev.1.10) per rev_device_inventory.json (EXTRACTED).",
    "Under the plan's cal_no_onset rule it opens nothing by itself and corroborates P03, per strategy_plan_Rev.json (EXTRACTED).",
    f"AUDITION follows in the same verse, {q('rp',1,10,7,9)} (rp:Rev.1.10), per rev_device_inventory.json (EXTRACTED).",
    f"The voice's speech opens at 1:11 with the legein form {q('rp',1,11,0,1)} (rp:Rev.1.11) (INFERRED).",
    f"Close, near side: the command {q('rp',1,11,1,6)} (rp:Rev.1.11), GRAPSON per rev_device_inventory.json (EXTRACTED), ends on the list of seven cities, {q('rp',1,11,28,31)} (rp:Rev.1.11) (INFERRED).",
    f"Close, far side: 1:12 returns to first-person narrative, {q('rp',1,12,2,6)} (rp:Rev.1.12), and book_strategy_Rev.md §8 rule 6 names a narrative verb in the first person as an end signal of a speech (EXTRACTED).",
    "The report turns there from what was heard to what was seen (INFERRED).",
    "Against the close: the voice of 1:10 stays the object of the verb at 1:12, and there is no RP pilcrow at 1:12 per pmarks_Rev.json (EXTRACTED).",
    "So 1:11/1:12 is a row seam inside one scene, held at medium (INFERRED).",
    "Unit type: audition fits, because nothing is reported as seen before 1:12 (INFERRED).",
    "The inventory files the en_pneumati formula under its vision formula family per rev_device_inventory.json (EXTRACTED), so a reader may hold that a vision formula governs the row and type it vision_report (INFERRED).",
], [
    f"rp:Rev.1.9 [WARRANT-onset:near] KAGO_IOANNES {q('rp',1,9,0,2)} at the head of the verse per rev_device_inventory.json (EXTRACTED)",
    f"rp:Rev.1.8 [WARRANT-onset:far] the saying ends on {q('rp',1,8,19,21)} (INFERRED)",
    f"rp:Rev.1.10 [WARRANT-onset:interior] EN_PNEUMATI {q('rp',1,10,0,3)} and AUDITION {q('rp',1,10,7,9)} per rev_device_inventory.json, corroboration that opens nothing by itself (EXTRACTED)",
    f"rp:Rev.1.11 [WARRANT-close:near] the command ends on the list of cities, {q('rp',1,11,28,31)} (INFERRED)",
    f"rp:Rev.1.12 [WARRANT-close:far] the first-person narrative verb {q('rp',1,12,2,6)} turns from hearing to seeing (INFERRED)",
    "rp:Rev.1.9 [DISCLOSURE-mark] RP pilcrow at 1:9 per pmarks_Rev.json (EXTRACTED)",
], [
    f"Rejected: 1:9-1:16 as one row, holding the heard voice and the seen figure together, because 1:12 makes the voice the object of the seer's turning, {q('rp',1,12,4,8)} (rp:Rev.1.12) (INFERRED).",
    f"It is not taken because the voice's speech ends at 1:11 and 1:12 opens with a first-person narrative verb, an end signal under book_strategy_Rev.md §8 rule 6 (EXTRACTED), and because the report turns there to sight, {q('rp',1,12,11,13)} (rp:Rev.1.12) (INFERRED).",
    "The two commands to write at 1:11 and 1:19, GRAPSON per rev_device_inventory.json (EXTRACTED), frame the parent and are not a reason for a single row of twelve verses (INFERRED).",
], "first-person setting and heard commission", False, True,
    ["KAGO_IOANNES 1:9", "EN_PNEUMATI 1:10 (corroboration)", "AUDITION 1:10", "GRAPSON 1:11",
     "RP pilcrow 1:9", "SBLGNT signs at 1:9, 1:10"], [
    "SBLGNT sign verses in this span: 1:9, 1:10, per pmarks_Rev.json (EXTRACTED).",
    "RP pilcrow at 1:9 per pmarks_Rev.json (EXTRACTED).",
    "No RP pilcrow at 1:10, 1:11 or 1:12 per pmarks_Rev.json (EXTRACTED).",
    "Both 1:9 and 1:10 stand in rp_sbl_differences of pmarks_Rev.json (EXTRACTED).",
    "The RP words quoted at 1:9 and 1:10 as seam evidence stand contiguously and without a sign in SBLGNT's verses, per Rev_sbl.txt (EXTRACTED).",
    f"At 1:10 SBLGNT prints {q('sbl',1,10,9,12)} (sbl:Rev.1.10) where RP prints {q('rp',1,10,9,12)} (rp:Rev.1.10), an order difference per Rev_rp.txt and Rev_sbl.txt (EXTRACTED) that bears on no seam of this row (INFERRED).",
    "The other wording differences of 1:9 fall outside the words quoted here, per Rev_rp.txt and Rev_sbl.txt (EXTRACTED).",
    "This row carries a question for Fable's end review on audition against vision_report as its unit_type (INFERRED).",
])

# ---------------------------------------------------------------- W1-006  1:12-1:16  vision_report
row(6, "Rev.1.12-Rev.1.16", P03, "vision_report", "medium", [
    f"Onset, near side: 1:12 opens with first-person narrative verbs, {q('rp',1,12,2,6)} (rp:Rev.1.12) and {q('rp',1,12,11,16)} (rp:Rev.1.12), and the report turns from hearing to seeing (INFERRED).",
    f"Onset, far side: 1:11 ends the voice's command on the list of cities, {q('rp',1,11,28,31)} (rp:Rev.1.11) (INFERRED).",
    "No RP pilcrow at 1:12 per pmarks_Rev.json (EXTRACTED).",
    f"The seer's verb {q('rp',1,12,12,13)} (rp:Rev.1.12) is no VISION formula here, since the inventory lists no VISION pair at 1:12 per rev_device_inventory.json (EXTRACTED).",
    f"Inside the row, 1:13-1:16 describe what the seer saw, {e(1,13,'one like a son of man')} (web:Rev.1.13), in participles and verbless clauses, and the next first-person finite verb stands at 1:17 (INFERRED).",
    "No morphology layer is staged, so these grammatical labels are readings of the bytes (INFERRED).",
    f"Close, near side: the description ends on {q('rp',1,16,22,30)} (rp:Rev.1.16) (INFERRED).",
    f"Close, far side: 1:17 opens {q('rp',1,17,0,5)} (rp:Rev.1.17), a temporal clause and a first-person narrative verb of a new action (INFERRED).",
    f"The figure's speech then begins in that verse with {q('rp',1,17,18,19)} (rp:Rev.1.17) (INFERRED).",
    "No RP pilcrow at 1:17 per pmarks_Rev.json (EXTRACTED).",
    "Both edges are row seams inside P03, which strategy_plan_Rev.json sets at 1:9-1:20 (EXTRACTED).",
    "Confidence is medium because neither edge carries an RP mark and each rests on a narrative verb (INFERRED).",
], [
    f"rp:Rev.1.12 [WARRANT-onset:near] first-person narrative verbs {q('rp',1,12,2,6)} and {q('rp',1,12,11,13)} turn the report from hearing to seeing (INFERRED)",
    f"rp:Rev.1.11 [WARRANT-onset:far] the command ends on {q('rp',1,11,28,31)} (INFERRED)",
    f"rp:Rev.1.16 [WARRANT-close:near] the description ends on {q('rp',1,16,22,30)} (INFERRED)",
    f"rp:Rev.1.17 [WARRANT-close:far] {q('rp',1,17,0,5)}, a first-person narrative verb of a new action (INFERRED)",
    f"sbl:Rev.1.13 [DISCLOSURE-note] SBLGNT prints {q('sbl',1,13,5,8)} per Rev_sbl.txt (EXTRACTED)",
], [
    f"Rejected: 1:12-1:20 as one row, since the seer's reaction at 1:17 looks back to the sight, {q('rp',1,17,1,4)} (rp:Rev.1.17), and RP sets no pilcrow at 1:17 per pmarks_Rev.json (EXTRACTED).",
    "It is not taken because the description of 1:13-1:16 closes before a new narrative verb and a new speaker's words begin at 1:17, and book_strategy_Rev.md §8 rule 6 counts such a verb as an end signal (EXTRACTED).",
    "Rejected also: 1:9-1:16, for the reason the row for 1:9-1:11 gives (INFERRED).",
], "first-person vision report: the figure described", False, False,
    ["first-person narrative verbs 1:12", "eidon at 1:12 (no VISION pair)", "description 1:13-1:16",
     "first-person narrative verb 1:17 (far side)", "SBLGNT signs at 1:12, 1:13, 1:15, 1:16"], [
    "SBLGNT sign verses in this span: 1:12, 1:13, 1:15, 1:16, per pmarks_Rev.json (EXTRACTED).",
    "No RP pilcrow at 1:12, 1:13, 1:14, 1:15, 1:16 or 1:17 per pmarks_Rev.json (EXTRACTED).",
    "Of this span, 1:12, 1:13, 1:15 and 1:16 stand in rp_sbl_differences of pmarks_Rev.json (EXTRACTED).",
    f"At 1:12 RP prints {q('rp',1,12,0,3)} (rp:Rev.1.12) and SBLGNT prints {q('sbl',1,12,0,2)} (sbl:Rev.1.12), without the adverb, per Rev_rp.txt and Rev_sbl.txt (EXTRACTED).",
    f"At 1:13 RP prints {q('rp',1,13,6,9)} (rp:Rev.1.13) and SBLGNT prints {q('sbl',1,13,5,8)} (sbl:Rev.1.13), a difference of case in the noun (INFERRED), per Rev_rp.txt and Rev_sbl.txt (EXTRACTED).",
    "The RP words quoted at 1:12 and 1:16 as seam evidence stand contiguously and without a sign in SBLGNT's verses, per Rev_sbl.txt (EXTRACTED).",
    "This row names the figure by the text's words and identifies it with no person (INFERRED).",
])

# ---------------------------------------------------------------- W1-007  1:17-1:20  interpretation
row(7, "Rev.1.17-Rev.1.20", P03, "interpretation", "medium", [
    f"Onset, near side: 1:17 opens {q('rp',1,17,0,5)} (rp:Rev.1.17), a temporal clause and a first-person narrative verb of a new action (INFERRED).",
    f"The figure's speech begins in the same verse with the legein form {q('rp',1,17,18,19)} (rp:Rev.1.17) and the words {q('rp',1,17,19,21)} (rp:Rev.1.17) (INFERRED).",
    f"Onset, far side: the description ends at 1:16 on {q('rp',1,16,22,30)} (rp:Rev.1.16) (INFERRED).",
    "No RP pilcrow at 1:17 per pmarks_Rev.json (EXTRACTED).",
    f"Inside the row the speaker names himself in the first person, {q('rp',1,17,21,28)} (rp:Rev.1.17) (INFERRED).",
    f"He renews the command to write, {q('rp',1,19,0,4)} (rp:Rev.1.19), GRAPSON per rev_device_inventory.json (EXTRACTED), and explains {q('rp',1,20,0,5)} (rp:Rev.1.20) (INFERRED).",
    f"AMEN stands at 1:18 in RP and not in SBLGNT per rev_device_inventory.json witness_disagreements (EXTRACTED), and with the DOXOLOGY duration phrase of 1:18 it stands inside a speech that goes on, {q('rp',1,18,16,20)} (rp:Rev.1.18), so it closes nothing here (INFERRED).",
    f"Close, near side: the explanation ends {q('rp',1,20,30,33)} (rp:Rev.1.20) (INFERRED).",
    f"Close, far side: 2:1 opens with the LETTER_OPENING commission {q('rp',2,1,0,7)} (rp:Rev.2.1) per rev_device_inventory.json (EXTRACTED).",
    f"TADE_LEGEI follows in that verse, {q('rp',2,1,7,9)} (rp:Rev.2.1), after the RP pilcrow mid-verse at 2:1 per pmarks_Rev.json (EXTRACTED).",
    "A verse-start RP pilcrow is absent at 2:1 per pmarks_Rev.json (EXTRACTED).",
    f"Against the close: the speech begun at 1:17 runs on into 2:1 with no narrative verb between, and 2:1 takes up the stars of 1:16 and 1:20, {q('rp',2,1,9,14)} (rp:Rev.2.1) (INFERRED).",
    "So the parent seam 1:20/2:1, graded B in book_strategy_Rev.md §5 (EXTRACTED), rests on the commission formula on its far side, and book_strategy_Rev.md §7 expects medium there (EXTRACTED).",
    "Unit type: interpretation is chosen because the row ends on the explanation that book_strategy_Rev.md §6 gives as that type's example at 1:20 (EXTRACTED).",
    "The row also holds the figure's first-person self-declaration, which the type oracle would name, so the type is contested (INFERRED).",
], [
    f"rp:Rev.1.17 [WARRANT-onset:near] {q('rp',1,17,0,5)} heads the verse, then {q('rp',1,17,18,19)} opens the figure's speech (INFERRED)",
    f"rp:Rev.1.16 [WARRANT-onset:far] the description ends on {q('rp',1,16,22,30)} (INFERRED)",
    f"rp:Rev.1.19 [WARRANT-close:interior] GRAPSON {q('rp',1,19,0,4)} renews the command to write per rev_device_inventory.json (EXTRACTED)",
    f"rp:Rev.1.20 [WARRANT-close:near] the explanation ends {q('rp',1,20,30,33)} (INFERRED)",
    f"rp:Rev.2.1 [WARRANT-close:far] LETTER_OPENING commission {q('rp',2,1,0,7)} at the head of the verse per rev_device_inventory.json (EXTRACTED)",
    "rp:Rev.2.1 [DISCLOSURE-mark] RP pilcrow mid-verse at 2:1 before TADE_LEGEI per pmarks_Rev.json (EXTRACTED)",
], [
    "Rejected: a seam at 1:19/1:20 that would give the explanation a one-verse interpretation row, since book_strategy_Rev.md §6 names 1:20 as that type's example (EXTRACTED).",
    f"It is not taken because 1:20 opens with no new speaker and no narrative verb, and its first words {q('rp',1,20,0,2)} (rp:Rev.1.20) continue the command of 1:19 as its object (INFERRED).",
    "Rejected also: 1:12-1:20 as one row, for the reason the row for 1:12-1:16 gives (INFERRED).",
], "seer's reaction, the figure's first-person speech, commission and explanation", True, True,
    ["first-person narrative verb 1:17", "legein form 1:17 (speech begins)", "AMEN 1:18 (RP only, interior)",
     "DOXOLOGY duration phrase 1:18 (interior)", "GRAPSON 1:19", "LETTER_OPENING 2:1 (far side)",
     "RP pilcrow mid-verse 2:1", "SBLGNT signs at 1:18, 1:19, 1:20"], [
    "SBLGNT sign verses in this span: 1:18, 1:19, 1:20, per pmarks_Rev.json (EXTRACTED).",
    "No RP pilcrow at 1:17, 1:18, 1:19 or 1:20 per pmarks_Rev.json (EXTRACTED).",
    "RP pilcrow mid-verse at 2:1, recorded at offset 41 before TADE_LEGEI, per pmarks_Rev.json (EXTRACTED).",
    "A verse-start RP pilcrow is absent at 2:1 per pmarks_Rev.json (EXTRACTED).",
    "Of this span, 1:18 and 1:20 stand in rp_sbl_differences of pmarks_Rev.json (EXTRACTED).",
    f"At 1:18 RP prints {q('rp',1,18,13,16)} (rp:Rev.1.18) where SBLGNT prints {q('sbl',1,18,13,15)} (sbl:Rev.1.18), per Rev_rp.txt and Rev_sbl.txt (EXTRACTED).",
    f"At 1:20 RP prints {q('rp',1,20,5,7)} (rp:Rev.1.20) and SBLGNT prints {q('sbl',1,20,5,7)} (sbl:Rev.1.20), per Rev_rp.txt and Rev_sbl.txt (EXTRACTED).",
    "The RP words quoted at 1:18 and 1:20 as seam evidence stand contiguously and without a sign in SBLGNT's verses, per Rev_sbl.txt (EXTRACTED).",
    "At 1:19 SBLGNT carries a sign while RP and SBLGNT agree on the skeleton, per pmarks_Rev.json (EXTRACTED), and that variant site's content is (UNAVAILABLE).",
    "At 2:1 SBLGNT carries a sign inside the commission words quoted above while RP and SBLGNT agree on the skeleton, per pmarks_Rev.json (EXTRACTED), and that variant site's content is (UNAVAILABLE).",
    f"The strategy reports that 4:1 repeats the last two words of 1:19, {q('rp',1,19,11,13)} (rp:Rev.1.19), per book_strategy_Rev.md §1 (REPORTED), a corroboration that moves no seam of this part (INFERRED).",
    "This row names the speaker by the text's words, the figure of 1:13, and identifies it with no person (INFERRED).",
    "The WEB carries footnote markers at 1:18 and 1:20 per pmarks_Rev.json web_footnote_verses (EXTRACTED), and they are never evidence here (INFERRED).",
    NOWJ,
])

out = sys.argv[1]
with open(out, "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
with open(out + ".quotes.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump([list(x) for x in QUOTES], f, ensure_ascii=False)
print("rows", len(rows), "quotes", len(QUOTES))
