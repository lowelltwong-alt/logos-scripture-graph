#!/usr/bin/env python3
"""Generator for W2_rows.jsonl (rom_writer_W2_a1#e1). Every Greek string is sliced by token index from the staged
witness files; none is typed. Writes only into this lane's OUT work directory (argv[1])."""
import json
import sys
import unicodedata

sys.dont_write_bytecode = True
B = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"


def load(n):
    d = {}
    for line in open(B + n, encoding="utf-8").read().splitlines():
        k, t = line.split("\t", 1)
        _, c, v = k.split(".")
        d[(int(c), int(v))] = t
    return d


W = {"rp": load("Rom_rp.txt"), "sbl": load("Rom_sbl.txt")}
TRAIL = ",.·;-—"


def _sl(src, c, v, i, j):
    toks = W[src][(c, v)].split(" ")
    s = " ".join(toks[i:j]).rstrip(TRAIL)
    assert s and s in W[src][(c, v)], (src, c, v, i, j, s)
    return s


def R(c, v, i, j):
    return _sl("rp", c, v, i, j)


def S(c, v, i, j):
    return _sl("sbl", c, v, i, j)


def skel_tokens(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower()
    out = []
    for t in s.split():
        out.append("".join(ch for ch in t if ch.isalpha()))
    return [t for t in out if t]


# ---- measurements made by this script (MEASURED claims in the rows) ----
stem = skel_tokens(R(2, 25, 0, 1))[0][:7]             # the circumcision stem, derived from RP 2:25's first word
circ_in_17_24 = [v for v in range(17, 25) if any(t.startswith(stem) for t in skel_tokens(W["rp"][(2, v)]))]
assert circ_in_17_24 == [], circ_in_17_24
alone = skel_tokens(R(3, 29, 4, 5))[0][:3]            # the 'alone' stem, derived from RP 3:29's own word for it
alone_28 = [t for s in ("rp", "sbl") for t in skel_tokens(W[s][(3, 28)]) if t.startswith(alone)]
assert alone_28 == [], alone_28
p27 = (W["rp"][(2, 27)][-1], W["sbl"][(2, 27)][-1])  # verse-final punctuation of 2:27 in RP and SBLGNT
assert p27 == (";", "."), p27
dash = {k: ("-" in W["rp"][k], "-" in W["sbl"][k]) for k in ((3, 5), (3, 8))}   # RP dashes, SBLGNT none
assert dash == {(3, 5): (True, False), (3, 8): (True, False)}, dash
q33 = (W["rp"][(3, 3)].split(" ")[1], W["sbl"][(3, 3)].split(" ")[1])   # question mark after the 2nd word in SBLGNT only
assert q33[0][-1].isalpha() and q33[1].endswith(";"), q33

GA = ("Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; "
      "their attribution terms travel with any quotation")
WA = "World English Bible (WEB); its attribution terms travel with any quotation"

rows = []


def row(span, parent, unit, conf, frontier, lit, rat, refs, sra, oss, notes):
    n = len(rows) + 1
    rows.append({
        "decision_id": "W2-%03d" % n, "book": "Rom", "model_id": "M8_fable", "chunk_index_in_book": n,
        "span": span, "boundary_rationale": rat, "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": sra, "literature_type_guess": lit, "confidence": conf,
        "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
        "frontier_flag_considered": frontier, "non_authorizing": True, "review_status": "pending",
        "parent_collection": parent, "unit_type": unit, "writer_part": "W2", "writer_decision_id": "W2-%d" % n,
        "writer_attempt_id": "rom_writer_W2_a1", "observed_substrate_signals": oss, "device_notes": notes,
        "language": "G"})


P05 = "P05 (Address to the one called a Jew)"
P06 = "P06 (Objections on advantage and faithfulness)"
P07 = "P07 (The charge and the catena)"
P08 = "P08 (Righteousness apart from law)"

# ---------------- W2-001 2:17-2:24 ----------------
row("Rom.2.17-Rom.2.24", P05, "diatribe_exchange", "medium_low", True,
    "diatribal address to a named interlocutor: a list of claims, accusing questions and a scriptural verdict",
    "Onset 2:16/2:17, near side: 2:16 ends the judgment clause on the gospel phrase "
    f"{R(2,16,10,17)} (rp:Rom.2.16), a close on the day of judgment (INFERRED). "
    "Far side: 2:17 turns to a second-person singular address that names its addressee, "
    f"{R(2,17,0,4)} (rp:Rom.2.17), where SBLGNT reads {S(2,17,0,5)} (sbl:Rom.2.17) at 2:17 (EXTRACTED). "
    "The seam rests on the named addressee, which RP and SBLGNT print alike, and not on the opening particle (INFERRED). "
    "An RP pilcrow stands at 2:17 (EXTRACTED), which informs only and decides nothing (INFERRED). "
    "Close 2:24/2:25, near side: the quotation of 2:24 runs to the postpositive formula "
    f"{R(2,24,11,13)} (rp:Rom.2.24) at verse end, so the citation ends with 2:24 (EXTRACTED). "
    f"Far side: 2:25 opens a new subject with {R(2,25,0,4)} (rp:Rom.2.25), a men/de conditional pair (INFERRED), "
    "and circumcision is named in none of 2:17-24 (sweep: 8 verses), as swept by this lane's script on the RP "
    "skeleton (MEASURED). "
    "Against the seam, the gar of 2:25 ties the new subject to the transgression charge of 2:23 (INFERRED). "
    f"Interior: 2:17-20 lists the addressee's claims and 2:21 resumes with {R(2,21,0,4)} (rp:Rom.2.21), "
    "whose accusing questions run through 2:23 (INFERRED). "
    f"The didask- stem of {R(2,20,2,4)} (rp:Rom.2.20) returns in that resumption, so 2:17-24 holds as one address "
    "(INFERRED).",
    ["rp:Rom.2.16 [WARRANT-onset:far] gospel phrase " + R(2, 16, 10, 13) + " ends the judgment clause (INFERRED)",
     "rp:Rom.2.17 [WARRANT-onset:near] named addressee " + R(2, 17, 0, 4) + " (INFERRED)",
     "sbl:Rom.2.17 [DISCLOSURE-device] SBLGNT reads " + S(2, 17, 0, 5) + " at the opening (EXTRACTED)",
     "rp:Rom.2.20 [ANCHOR] title " + R(2, 20, 2, 4) + " taken up by the resumption (INFERRED)",
     "rp:Rom.2.21 [WARRANT-rival:near] 2.20/2.21 resumptive " + R(2, 21, 0, 4) + " after the list (INFERRED)",
     "rp:Rom.2.23 [ANCHOR] transgression charge that the gar of the far side takes up (INFERRED)",
     "rp:Rom.2.24 [WARRANT-close:near] CITATION formula " + R(2, 24, 11, 13) + " ends the verse and the citation (EXTRACTED)",
     "rp:Rom.2.25 [WARRANT-close:far] new subject " + R(2, 25, 0, 4) + " (INFERRED)",
     "rp:Rom.2.25-Rom.2.29 [WARRANT-rival:merge] 2.24/2.25 one address to the end of the circumcision argument (INFERRED)",
     "rp:Rom.2.17 [DISCLOSURE-mark] RP pilcrow at the front seam, which informs only (EXTRACTED)"],
    "A seam at 2:20/2:21, rowing the list of claims apart from the accusing questions and the citation (INFERRED). "
    "Rejected: 2:21 opens with the resumptive oun and its participles take up the titles of 2:19-20, so the "
    "questions depend on the list (INFERRED). "
    "The rival is witness-sensitive: under the SBLGNT reading at 2:17 the list is a conditional protasis that finds "
    "no apodosis before 2:21, while under the RP reading it stands as a run of statements that a split could leave "
    "whole (INFERRED). "
    "Second rival: one row for 2:17-2:29, rejected because the citation ends at 2:24 and 2:25 turns to a new subject, "
    "and because it would run to 13 verses (INFERRED).",
    ["CITATION kathos_gegraptai at 2:24 (EXTRACTED)", "RP pilcrow at 2:17 (EXTRACTED)",
     "WEB paragraph start at 2:17 (EXTRACTED)", "SBLGNT sign site at 2:17 (EXTRACTED)",
     "RP/SBLGNT difference verse 2:17 (EXTRACTED)", "second-person singular address 2:17-2:23 (INFERRED)"],
    f"Witness difference at 2:17 (EXTRACTED): RP {R(2,17,0,2)} (rp:Rom.2.17) against SBLGNT {S(2,17,0,3)} "
    f"(sbl:Rom.2.17), and RP {R(2,17,6,8)} (rp:Rom.2.17) against SBLGNT {S(2,17,7,8)} (sbl:Rom.2.17). "
    "The extent of the anacoluthon depends on the opening particle: with the SBLGNT conditional, 2:17-20 is a "
    "protasis taken up at 2:21, and with the RP interjection it is a list of statements (INFERRED). "
    "SBLGNT sign verse in the span, as a bare location: 2:17 (EXTRACTED). "
    "Marks in the disclosure set: an RP pilcrow at 2:17 and not at 2:25 (EXTRACTED); a WEB paragraph start at "
    "2:17 and not at 2:25 (EXTRACTED); neither layer is weighed for either seam (INFERRED). "
    "The scriptural source of the 2:24 quotation is not staged, so its wording outside Romans is UNAVAILABLE here "
    "(UNAVAILABLE). "
    "Held below medium because the internal 2:20/2:21 rival turns on the witness difference at 2:17 and the far seam "
    "rests on a gar-linked change of subject (INFERRED). " + GA + ".")

# ---------------- W2-002 2:25-2:29 ----------------
row("Rom.2.25-Rom.2.29", P05, "argument", "medium", False,
    "argument on circumcision closing on a definition of the Jew by antithesis",
    "Onset 2:24/2:25, near side: the citation ends with the postpositive formula "
    f"{R(2,24,11,13)} (rp:Rom.2.24) at the close of 2:24 (EXTRACTED). "
    f"Far side: {R(2,25,0,4)} (rp:Rom.2.25) introduces circumcision, a subject named in none of 2:17-24 (sweep: 8 "
    "verses), as swept by this lane's script on the RP skeleton (MEASURED), in a men/de conditional on keeping or transgressing the law (INFERRED). "
    "Against the seam, the gar links 2:25 to the charge of 2:23, and the second-person singular addressee runs on "
    "(INFERRED). "
    f"Interior: 2:26 draws an inference with {R(2,26,0,2)} (rp:Rom.2.26), where SBLGNT reads {S(2,26,9,10)} "
    f"(sbl:Rom.2.26) for RP {R(2,26,9,10)} (rp:Rom.2.26) at 2:26 (EXTRACTED). "
    "2:27 carries the judgment that inference implies (INFERRED). "
    f"2:28-29 answer with a denied and an affirmed definition, {R(2,28,0,5)} (rp:Rom.2.28) against "
    f"{R(2,29,0,6)} (rp:Rom.2.29) (INFERRED). "
    f"Close 2:29/3:1, near side: 2:29 ends on an antithesis of praise, {R(2,29,13,23)} (rp:Rom.2.29) (INFERRED). "
    f"Far side: a DIATRIBE_QUESTION opens 3:1, {R(3,1,0,6)} (rp:Rom.3.1) (EXTRACTED), and voices the objection "
    "that the definition provokes (INFERRED). "
    "No RP pilcrow stands at 2:25 or at 3:1 (EXTRACTED).",
    ["rp:Rom.2.24 [WARRANT-onset:far] CITATION formula " + R(2, 24, 11, 13) + " ends the citation (EXTRACTED)",
     "rp:Rom.2.25 [WARRANT-onset:near] new subject " + R(2, 25, 0, 4) + " (INFERRED)",
     "rp:Rom.2.23 [ANCHOR] transgression charge the gar of 2:25 takes up, evidence against the seam (INFERRED)",
     "rp:Rom.2.26 [ANCHOR] inference " + R(2, 26, 0, 2) + " (INFERRED)",
     "sbl:Rom.2.26 [DISCLOSURE-device] SBLGNT reads " + S(2, 26, 9, 10) + " for the negative (EXTRACTED)",
     "rp:Rom.2.27 [ANCHOR] judgment implied by the inference (INFERRED)",
     "rp:Rom.2.28 [WARRANT-rival:near] 2.27/2.28 denied definition " + R(2, 28, 0, 5) + " (INFERRED)",
     "rp:Rom.2.29 [WARRANT-close:near] antithesis " + R(2, 29, 13, 23) + " (INFERRED)",
     "rp:Rom.3.1 [WARRANT-close:far] DIATRIBE_QUESTION " + R(3, 1, 0, 6) + " (EXTRACTED)",
     "rp:Rom.2.17-Rom.2.24 [WARRANT-rival:merge] 2.24/2.25 one address from the named addressee on (INFERRED)"],
    "One row for 2:17-2:29, on the ground that the second-person singular addressee runs from 2:17 to 2:27 and the "
    "gar of 2:25 continues the charge (INFERRED). "
    "Rejected because the citation ends at 2:24 and 2:25-29 is governed by a new subject that ends on its own "
    "definition of the Jew (INFERRED); the merged row would also run to 13 verses (INFERRED). "
    "A seam at 2:27/2:28, where the address gives way to a third-person definition, is weighed and rejected: 2:28 "
    "opens with gar and answers the question that 2:26-27 raise (INFERRED).",
    ["DIATRIBE_QUESTION at 3:1, the verse after the span (EXTRACTED)", "SBLGNT sign site at 2:26 (EXTRACTED)",
     "RP/SBLGNT difference verse 2:26 (EXTRACTED)", "WEB paragraph start at 3:1 (EXTRACTED)",
     "antithetic close at 2:29 (INFERRED)"],
    f"Witness difference at 2:26 (EXTRACTED): RP {R(2,26,9,10)} (rp:Rom.2.26) against SBLGNT {S(2,26,9,10)} "
    "(sbl:Rom.2.26), two forms of one negative that move no seam (INFERRED). "
    "SBLGNT sign verse in the span, as a bare location: 2:26 (EXTRACTED). "
    "Punctuation at 2:27: RP ends the verse with a question mark and SBLGNT with a full stop, as read by this lane's "
    "script on the verse-final characters (MEASURED), so whether 2:27 is a question is an edition reading that decides "
    "nothing here (INFERRED). "
    "Marks in the disclosure set: no RP pilcrow at 2:25 or at 3:1 (EXTRACTED); a WEB paragraph start at 3:1 and "
    "not at 2:25 (EXTRACTED), not weighed (INFERRED). " + GA + ".")

# ---------------- W2-003 3:1-3:4 ----------------
row("Rom.3.1-Rom.3.4", P06, "diatribe_exchange", "medium", False,
    "diatribe: objection on the Jew's advantage, answer, second question and its denial with a citation",
    "Onset 2:29/3:1, near side: 2:29 closes the circumcision argument on its antithesis of human and divine praise "
    "(INFERRED). "
    "The unit before 3:1 has closed with an addressee change: the second-person singular of 2:17-27 gives way to a "
    "third-person question about the Jew and circumcision (INFERRED). "
    f"Far side: the DIATRIBE_QUESTION {R(3,1,0,6)} (rp:Rom.3.1) opens the objection that 2:28-29 provoke "
    "(EXTRACTED). "
    f"Interior: 3:2 answers in Paul's voice, {R(3,2,0,4)} (rp:Rom.3.2) (INFERRED). "
    f"3:3 asks again, {R(3,3,0,5)} (rp:Rom.3.3), a question form the sweep found outside the family (EXTRACTED). "
    "Its answer is the me genoito at 3:4 (EXTRACTED). "
    f"Close 3:4/3:5, near side: 3:4 answers with {R(3,4,0,2)} (rp:Rom.3.4) and ends on a quotation introduced by "
    f"{R(3,4,11,13)} (rp:Rom.3.4), so the citation ends with the verse (EXTRACTED). "
    f"Far side: 3:5 opens a new conditional and asks {R(3,5,8,10)} (rp:Rom.3.5), a DIATRIBE_QUESTION (EXTRACTED). "
    "The question of 3:3 stays with its answer (INFERRED).",
    ["rp:Rom.2.29 [WARRANT-onset:far] antithetic close " + R(2, 29, 13, 23) + " (INFERRED)",
     "rp:Rom.3.1 [WARRANT-onset:near] DIATRIBE_QUESTION " + R(3, 1, 0, 6) + ", after an addressee change (EXTRACTED)",
     "rp:Rom.3.2 [ANCHOR] answer " + R(3, 2, 0, 4) + " (INFERRED)",
     "rp:Rom.3.3 [ANCHOR] question form " + R(3, 3, 0, 5) + " from the sweep list (EXTRACTED)",
     "rp:Rom.3.4 [WARRANT-close:near] ME_GENOITO answer and CITATION formula " + R(3, 4, 11, 13) + " (EXTRACTED)",
     "sbl:Rom.3.4 [DISCLOSURE-device] SBLGNT reads " + S(3, 4, 21, 22) + " in the quotation (EXTRACTED)",
     "rp:Rom.3.5 [WARRANT-close:far] DIATRIBE_QUESTION " + R(3, 5, 8, 10) + " (EXTRACTED)",
     "rp:Rom.3.5-Rom.3.8 [WARRANT-rival:merge] 3.4/3.5 one exchange through the verdict clause (INFERRED)",
     "sbl:Rom.3.2 [DISCLOSURE-mark] SBLGNT sign site; a variant site decides nothing (EXTRACTED)"],
    "One row for the whole parent, reading its chain of questions as one exchange on God's faithfulness (INFERRED). "
    "Rejected because 3:4 completes a question and answer and closes on a citation, while 3:5 opens a second "
    "objection, on God's justice, with its own DIATRIBE_QUESTION (EXTRACTED). "
    "The rival stays live: the dikai- stem of the 3:4 quotation returns in 3:5, "
    f"{R(3,4,15,16)} (rp:Rom.3.4) and {R(3,5,6,7)} (rp:Rom.3.5), a word link across the seam (INFERRED). "
    "A row ending at 3:3 is excluded because it would cut the question of 3:3 from its answer (INFERRED).",
    ["DIATRIBE_QUESTION at 3:1 and 3:5 (EXTRACTED)", "ME_GENOITO at 3:4 (EXTRACTED)",
     "CITATION kathos_gegraptai at 3:4 (EXTRACTED)", "sweep question form ti_gar at 3:3 (EXTRACTED)",
     "SBLGNT sign sites at 3:2 and 3:4 (EXTRACTED)", "RP/SBLGNT difference verse 3:4 (EXTRACTED)",
     "WEB paragraph starts at 3:1 and 3:5 (EXTRACTED)"],
    f"Witness difference at 3:4 (EXTRACTED): RP {R(3,4,21,22)} (rp:Rom.3.4) against SBLGNT {S(3,4,21,22)} "
    "(sbl:Rom.3.4), a verb-form difference inside the quotation that moves no seam (INFERRED). "
    f"SBLGNT also carries a sign before its formula, {S(3,4,11,13)} (sbl:Rom.3.4) (EXTRACTED). "
    "SBLGNT sign verses in the span, as bare locations: 3:2, 3:4 (EXTRACTED). "
    f"At 3:3 the witnesses punctuate differently, RP {R(3,3,0,5)} (rp:Rom.3.3) against SBLGNT {S(3,3,0,2)} "
    "(sbl:Rom.3.3) followed by a conditional, as read by this lane's script on the bytes (MEASURED). "
    "3:3 is not a difference verse (EXTRACTED), and the punctuation decides nothing (INFERRED). "
    "Voice extent: on one reading 3:1 and 3:3 are the objector's questions and 3:2 and 3:4 Paul's answers (INFERRED); the "
    "row states that division and decides no more than the text measures (INFERRED). "
    "Marks in the disclosure set: no RP pilcrow at 3:1 or 3:5 (EXTRACTED); WEB paragraph starts at 3:1 and 3:5 "
    "(EXTRACTED), and the 3:4/3:5 seam stands on the Greek signals without them (INFERRED). "
    "The scriptural source of the 3:4 quotation is not staged (UNAVAILABLE). " + GA + ".")

# ---------------- W2-004 3:5-3:8 ----------------
row("Rom.3.5-Rom.3.8", P06, "diatribe_exchange", "medium_low", True,
    "diatribe: objection on God's justice, denial, first-person restatement and verdict on the slander",
    "Onset 3:4/3:5, near side: the unit before 3:5 has closed, since the me genoito at 3:4 answered the question "
    "before it and the citation ends with that verse (EXTRACTED). "
    f"Far side: 3:5 opens a conditional on human wrongdoing and God's righteousness and asks {R(3,5,8,10)} "
    f"(rp:Rom.3.5), a DIATRIBE_QUESTION (EXTRACTED), then a second question, {R(3,5,10,17)} (rp:Rom.3.5), with the "
    f"aside {R(3,5,18,21)} (rp:Rom.3.5) (INFERRED). "
    f"Interior: the answer {R(3,6,0,2)} (rp:Rom.3.6) stands at 3:6 with a counter-question on God judging the world "
    "(EXTRACTED). "
    f"3:7 restates the objection in the first person singular, {R(3,7,0,10)} (rp:Rom.3.7), where SBLGNT reads "
    f"{S(3,7,0,2)} (sbl:Rom.3.7) at 3:7 (EXTRACTED). "
    f"3:8 extends it to the slander that 'we' teach doing evil for a good end, and ends on a verdict, {R(3,8,18,23)} "
    "(rp:Rom.3.8) (INFERRED). "
    "Close 3:8/3:9, near side: that verdict closes the exchange in Paul's voice (INFERRED). "
    f"Far side: 3:9 opens with the bare {R(3,9,0,2)} (rp:Rom.3.9), a DIATRIBE_QUESTION (EXTRACTED) whose question form "
    "rests on edition punctuation, and turns to a summary charge in the first person plural (INFERRED). "
    "The 3:8/3:9 seam is a parent seam graded C, with a single parent from the advantage question to the conclusion "
    "before the nyni de recorded as its rival, so this row is capped at medium and held lower (INFERRED).",
    ["rp:Rom.3.4 [WARRANT-onset:far] ME_GENOITO answer and CITATION end (EXTRACTED)",
     "rp:Rom.3.5 [WARRANT-onset:near] DIATRIBE_QUESTION " + R(3, 5, 8, 10) + " (EXTRACTED)",
     "rp:Rom.3.6 [ANCHOR] ME_GENOITO answer " + R(3, 6, 0, 2) + " (EXTRACTED)",
     "rp:Rom.3.7 [WARRANT-rival:near] 3.6/3.7 first-person restatement " + R(3, 7, 0, 2) + " (INFERRED)",
     "sbl:Rom.3.7 [DISCLOSURE-device] SBLGNT reads " + S(3, 7, 0, 2) + " for the connective (EXTRACTED)",
     "rp:Rom.3.8 [WARRANT-close:near] verdict clause " + R(3, 8, 18, 23) + " (INFERRED)",
     "rp:Rom.3.9 [WARRANT-close:far] DIATRIBE_QUESTION " + R(3, 9, 0, 2) + ", edition-punctuation dependent (EXTRACTED)",
     "rp:Rom.3.9 [DISCLOSURE-mark] RP pilcrow at the verse after the span, which informs only (EXTRACTED)"],
    "A seam at 3:6/3:7, rowing the objection and its denial apart from the first-person restatement and the "
    "slander of 3:7-8 (INFERRED). "
    "Rejected: 3:7 continues the objection of 3:5 in parallel terms (truth, lie and glory against righteousness and "
    "wrongdoing), and no device family lists 3:7 or 3:8 (EXTRACTED), so a split would part an objection from its "
    "extension (INFERRED). "
    f"The rival is witness-sensitive: RP's {R(3,7,0,2)} (rp:Rom.3.7) makes 3:7 a reason for what precedes, while "
    f"SBLGNT's {S(3,7,0,2)} (sbl:Rom.3.7) reads as a further step (INFERRED).",
    ["DIATRIBE_QUESTION at 3:5 (EXTRACTED)", "ME_GENOITO at 3:6 (EXTRACTED)",
     "DIATRIBE_QUESTION ti_oun_bare at 3:9, the verse after the span (EXTRACTED)",
     "SBLGNT sign site at 3:7 (EXTRACTED)", "RP/SBLGNT difference verse 3:7 (EXTRACTED)",
     "RP pilcrow at 3:9 (EXTRACTED)", "WEB paragraph starts at 3:5 and 3:9 (EXTRACTED)"],
    f"Witness difference at 3:7 (EXTRACTED): RP {R(3,7,0,2)} (rp:Rom.3.7) against SBLGNT {S(3,7,0,2)} "
    "(sbl:Rom.3.7), the connective on which the reason-or-step reading turns (INFERRED). "
    "SBLGNT sign verse in the span, as a bare location: 3:7 (EXTRACTED). "
    "Voice extent: the first person of 3:5 (our wrongdoing) and of 3:7 (my lie, the speaker's 'I') may be the "
    "objector's or Paul's own voice taking up the objector's terms, and the aside at 3:5 reads as Paul's (INFERRED). "
    "The row states both extents and decides neither (INFERRED). "
    "Punctuation: RP sets the aside at 3:5 and the slander clause at 3:8 between dashes and SBLGNT does not, "
    "as read by this lane's script on the bytes (MEASURED), and punctuation decides nothing (INFERRED). "
    "Marks in the disclosure set: no RP pilcrow at 3:5 (EXTRACTED); an RP pilcrow at 3:9, the verse after the span, "
    "which informs only (EXTRACTED). WEB paragraph starts at 3:5 and 3:9 (EXTRACTED), not weighed (INFERRED). " + GA + ".")

# ---------------- W2-005 3:9-3:18 ----------------
row("Rom.3.9-Rom.3.18", P07, "scripture_catena", "medium_low", True,
    "summary charge with its scriptural catena",
    "Onset 3:8/3:9, near side: the unit before 3:9 has closed, since the me genoito at 3:6 answered its objection "
    "(EXTRACTED); 3:8 then ends on Paul's verdict against the slanderers (INFERRED). "
    f"Far side: 3:9 opens with the bare {R(3,9,0,2)} (rp:Rom.3.9), a DIATRIBE_QUESTION whose question form rests on "
    f"edition punctuation (EXTRACTED), followed by {R(3,9,2,3)} (rp:Rom.3.9) and the denial {R(3,9,3,5)} "
    f"(rp:Rom.3.9), then a summary of the charge, {R(3,9,5,7)} (rp:Rom.3.9), over Jews and Greeks (INFERRED). "
    "An RP pilcrow stands at 3:9 (EXTRACTED), which informs only and decides nothing (INFERRED). "
    "The seam is a parent seam graded C, with a single parent from the advantage question recorded as its rival, so "
    "the row is capped at medium and held lower (INFERRED). "
    "Interior: the summary's infinitive clause runs into the comparative formula "
    f"{R(3,10,0,3)} (rp:Rom.3.10), so the charge and its proof form one sentence and 3:9 cannot stand apart from the "
    "formula verse (INFERRED). "
    f"Close 3:18/3:19, near side: the catena ends at 3:18 on {R(3,18,0,4)} (rp:Rom.3.18) (INFERRED). "
    "Far side: the argument's voice resumes at 3:19 with a first-person plural verb and de, "
    f"{R(3,19,0,7)} (rp:Rom.3.19), which names what the law says (INFERRED). "
    "That phrase is the ho_nomos_legei formula of the citation family at 3:19 (EXTRACTED). "
    "No seam is taken strictly inside 3:10-3:18 (INFERRED).",
    ["rp:Rom.3.8 [WARRANT-onset:far] verdict clause " + R(3, 8, 18, 23) + " after the ME_GENOITO at 3:6 (INFERRED)",
     "rp:Rom.3.6 [ANCHOR] ME_GENOITO answer to the objection (EXTRACTED)",
     "rp:Rom.3.9 [WARRANT-onset:near] DIATRIBE_QUESTION " + R(3, 9, 0, 2) + " and summary charge (EXTRACTED)",
     "rp:Rom.3.10 [WARRANT-onset:interior] CITATION formula " + R(3, 10, 0, 3) + " continues the 3:9 sentence (EXTRACTED)",
     "rp:Rom.3.18 [WARRANT-close:near] catena ends " + R(3, 18, 0, 4) + " (INFERRED)",
     "rp:Rom.3.19 [WARRANT-close:far] argument voice resumes " + R(3, 19, 0, 3) + " (INFERRED)",
     "rp:Rom.3.19-Rom.3.20 [WARRANT-rival:merge] 3.18/3.19 the conclusion held with the catena it interprets (INFERRED)",
     "sbl:Rom.3.12 [DISCLOSURE-device] SBLGNT reads " + S(3, 12, 3, 4) + " in the catena (EXTRACTED)",
     "sbl:Rom.3.11 [DISCLOSURE-mark] SBLGNT sign site; a variant site decides nothing (EXTRACTED)",
     "rp:Rom.3.9 [DISCLOSURE-mark] RP pilcrow at the front seam, which informs only (EXTRACTED)"],
    "One row for the whole parent, holding the conclusion of 3:19-20 with the catena it interprets: 3:19 refers back "
    "to what the law says, so the conclusion leans on the quotations (INFERRED). "
    "Rejected because 3:19 resumes the argument's own voice in the first person plural with de, and 3:19-20 draw the "
    "general conclusion on law and justification that the nyni de turn answers (INFERRED); the merged row would run to 12 "
    "verses (INFERRED). "
    "A second rival, opening the row at 3:10 with the formula, is excluded because 3:9 and 3:10 are one sentence "
    "(INFERRED).",
    ["DIATRIBE_QUESTION ti_oun_bare at 3:9 (EXTRACTED)", "CITATION kathos_gegraptai at 3:10 (EXTRACTED)",
     "citation formula ho_nomos_legei at 3:19, the verse after the span (EXTRACTED)",
     "RP pilcrows at 3:9 and 3:19 (EXTRACTED)", "WEB paragraph starts at 3:9 and 3:19 (EXTRACTED)",
     "SBLGNT sign sites at 3:11 and 3:12 (EXTRACTED)", "RP/SBLGNT difference verse 3:12 (EXTRACTED)"],
    f"Witness difference at 3:12 (EXTRACTED): RP {R(3,12,3,4)} (rp:Rom.3.12) against SBLGNT {S(3,12,3,4)} "
    "(sbl:Rom.3.12), a spelling difference inside the catena that moves nothing (INFERRED). "
    "SBLGNT sign verses in the span, as bare locations: 3:11, 3:12 (EXTRACTED). "
    f"The bare question at 3:9: RP prints {R(3,9,0,2)} (rp:Rom.3.9) and SBLGNT {S(3,9,0,2)} (sbl:Rom.3.9), and its "
    "force as a question depends on the punctuation of the two editions (INFERRED). "
    "The catena's scriptural sources are not staged, so their wording outside Romans is UNAVAILABLE here, and the "
    "catena's extent is read from the Romans text alone (UNAVAILABLE). "
    "Marks in the disclosure set: an RP pilcrow at 3:9 and at 3:19, the verse after the span, which inform only "
    "(EXTRACTED). WEB paragraph starts at 3:9 and 3:19 (EXTRACTED), not weighed (INFERRED). "
    "Long row of 10 verses: one unit, because 3:9-10 is one sentence and the catena is held whole with its formula "
    "verse (INFERRED). " + GA + ".")

# ---------------- W2-006 3:19-3:20 ----------------
row("Rom.3.19-Rom.3.20", P07, "argument", "medium_low", True,
    "concluding statement on the law's speech and justification",
    f"Onset 3:18/3:19, near side: the catena ends at 3:18 on {R(3,18,0,4)} (rp:Rom.3.18) (INFERRED). "
    f"Far side: the argument's voice resumes at 3:19 with {R(3,19,0,3)} (rp:Rom.3.19), a first-person plural verb "
    "and de, and turns the catena into a statement on what the law says and to whom (INFERRED). "
    "The phrase on what the law says is the ho_nomos_legei formula at 3:19 (EXTRACTED). "
    "An RP pilcrow stands at 3:19 (EXTRACTED), which informs only and decides nothing (INFERRED). "
    "Against the seam, 3:19 refers back to the quotations as the law's speech, so the conclusion depends on the "
    "catena (INFERRED). "
    f"Close 3:20/3:21, near side: 3:20 concludes with {R(3,20,0,8)} (rp:Rom.3.20) and the reason "
    f"{R(3,20,10,15)} (rp:Rom.3.20) (INFERRED). "
    f"Far side: NYNI_DE opens 3:21, {R(3,21,0,4)} (rp:Rom.3.21), a parent seam graded A (EXTRACTED).",
    ["rp:Rom.3.18 [WARRANT-onset:far] catena ends " + R(3, 18, 0, 4) + " (INFERRED)",
     "rp:Rom.3.19 [WARRANT-onset:near] argument voice resumes " + R(3, 19, 0, 3) + " with the ho_nomos_legei formula (EXTRACTED)",
     "rp:Rom.3.20 [WARRANT-close:near] conclusion " + R(3, 20, 10, 15) + " (INFERRED)",
     "rp:Rom.3.21 [WARRANT-close:far] NYNI_DE " + R(3, 21, 0, 4) + " (EXTRACTED)",
     "rp:Rom.3.9-Rom.3.18 [WARRANT-rival:merge] 3.18/3.19 the conclusion held with the catena (INFERRED)",
     "rp:Rom.3.19 [DISCLOSURE-mark] RP pilcrow at the front seam, which informs only (EXTRACTED)"],
    "Merging 3:19-20 into the catena row, one row for the parent: the backward reference of 3:19 to the law's "
    "speech supports it (INFERRED). "
    "Rejected because the voice, person and connective change at 3:19 and 3:19-20 state the general conclusion "
    "(INFERRED). "
    f"Attaching 3:19-20 to the exposition that follows is barred by the parent seam and is weak on the text: "
    f"{R(3,21,0,2)} (rp:Rom.3.21) sets the new disclosure against the charge that 3:20 concludes (INFERRED).",
    ["citation formula ho_nomos_legei at 3:19 (EXTRACTED)", "NYNI_DE at 3:21, the verse after the span (EXTRACTED)",
     "RP pilcrow at 3:19 (EXTRACTED)", "WEB paragraph starts at 3:19 and 3:21 (EXTRACTED)"],
    "The span holds no RP/SBLGNT difference verse and no SBLGNT sign site (EXTRACTED). "
    "The far edge of the catena is contested: one reading closes it at 3:18 and holds 3:19-20 apart, another reads "
    "3:19-20 as the frame that completes it (INFERRED); the row states both extents (INFERRED). "
    "Marks in the disclosure set: an RP pilcrow at 3:19, which informs only, and not at 3:21 (EXTRACTED). "
    "WEB paragraph starts at 3:19 and 3:21 (EXTRACTED), not weighed (INFERRED). " + GA + ".")

# ---------------- W2-007 3:21-3:26 ----------------
row("Rom.3.21-Rom.3.26", P08, "argument", "medium", True,
    "exposition of God's righteousness disclosed apart from law, one extended period",
    "Onset 3:20/3:21, near side: the catena ended at 3:18 and 3:19-20 drew its conclusion on knowledge of sin "
    "through law (INFERRED). "
    f"Far side: NYNI_DE opens 3:21, {R(3,21,0,7)} (rp:Rom.3.21) (EXTRACTED), with the phrase for God's righteousness "
    "that the letter's thesis uses (INFERRED). "
    "No RP pilcrow stands at 3:21 (EXTRACTED). "
    f"Interior: 3:22 restates {R(3,22,0,7)} (rp:Rom.3.22), where SBLGNT reads {S(3,22,7,11)} (sbl:Rom.3.22) at 3:22 "
    f"for the RP phrase {R(3,22,7,14)} (rp:Rom.3.22) (EXTRACTED). "
    f"3:23 grounds it with gar, 3:24 continues with the participle {R(3,24,0,2)} (rp:Rom.3.24), 3:25 with the "
    f"relative {R(3,25,0,5)} (rp:Rom.3.25), and 3:26 with {R(3,26,0,5)} (rp:Rom.3.26) and a purpose clause ending "
    f"{R(3,26,21,25)} (rp:Rom.3.26) (INFERRED). "
    "That grammatical dependence holds 3:21-26 together as one period (INFERRED). "
    "Close 3:26/3:27, near side: the purpose clause completes the period on God as just and as justifier (INFERRED). "
    f"Far side: 3:27 opens with {R(3,27,0,4)} (rp:Rom.3.27), a question form the sweep found outside the family "
    f"(EXTRACTED), answered at once by {R(3,27,4,5)} (rp:Rom.3.27), a turn from exposition to question and answer "
    "(INFERRED). "
    "The 3:21 onset follows a concluding statement rather than one of the listed closure kinds, which is carried "
    "for review (INFERRED).",
    ["rp:Rom.3.20 [WARRANT-onset:far] conclusion " + R(3, 20, 10, 15) + " (INFERRED)",
     "rp:Rom.3.18 [ANCHOR] catena ends before the conclusion (INFERRED)",
     "rp:Rom.3.19 [ANCHOR] conclusion drawn from the catena (INFERRED)",
     "rp:Rom.3.21 [WARRANT-onset:near] NYNI_DE " + R(3, 21, 0, 7) + " (EXTRACTED)",
     "rp:Rom.3.22 [ANCHOR] restatement " + R(3, 22, 0, 7) + " (INFERRED)",
     "sbl:Rom.3.22 [DISCLOSURE-device] SBLGNT reads " + S(3, 22, 7, 11) + " (EXTRACTED)",
     "rp:Rom.3.23 [ANCHOR] gar clause grounding the restatement (INFERRED)",
     "rp:Rom.3.24 [WARRANT-rival:near] 3.23/3.24 participle " + R(3, 24, 0, 2) + " continues the period (INFERRED)",
     "rp:Rom.3.25 [ANCHOR] relative clause " + R(3, 25, 0, 5) + " (INFERRED)",
     "sbl:Rom.3.25 [DISCLOSURE-device] SBLGNT reads " + S(3, 25, 5, 7) + " (EXTRACTED)",
     "rp:Rom.3.26 [WARRANT-close:near] purpose clause " + R(3, 26, 21, 25) + " completes the period (INFERRED)",
     "sbl:Rom.3.26 [DISCLOSURE-device] SBLGNT reads " + S(3, 26, 5, 8) + " (EXTRACTED)",
     "rp:Rom.3.27 [WARRANT-close:far] question form " + R(3, 27, 0, 4) + " from the sweep list (EXTRACTED)",
     "rp:Rom.3.27-Rom.3.31 [WARRANT-rival:merge] 3.26/3.27 one row for the whole parent (INFERRED)",
     "web:Rom.3.25 [DISCLOSURE-note] WEB footnote at 3:25, not used for any seam (EXTRACTED)"],
    "A seam at 3:23/3:24, setting the statement of 3:21-23 apart from the redemption clauses of 3:24-26 (INFERRED). "
    "Rejected: 3:24 continues with a participle without a change of subject, and 3:25 and 3:26 hang on it by a relative and "
    "a prepositional phrase, so the clauses depend on 3:21-23 (INFERRED). "
    "Second rival: one row for the whole parent through 3:31, rejected because 3:27 turns to questions and answers "
    "with oun (INFERRED); the merged row would run to 11 verses (INFERRED).",
    ["NYNI_DE at 3:21 (EXTRACTED)", "sweep question form at 3:27, the verse after the span (EXTRACTED)",
     "SBLGNT sign sites at 3:22, 3:25 and 3:26 (EXTRACTED)",
     "RP/SBLGNT difference verses 3:22, 3:25 and 3:26 (EXTRACTED)", "WEB footnote at 3:25 (EXTRACTED)",
     "WEB paragraph starts at 3:21 and 3:27 (EXTRACTED)"],
    "Witness differences in the span (EXTRACTED): "
    f"at 3:22 RP {R(3,22,7,14)} (rp:Rom.3.22) against SBLGNT {S(3,22,7,11)} (sbl:Rom.3.22), the shorter phrase (EXTRACTED); "
    f"at 3:25 RP {R(3,25,5,8)} (rp:Rom.3.25) against SBLGNT {S(3,25,5,7)} (sbl:Rom.3.25) (EXTRACTED); "
    f"at 3:26 RP {R(3,26,5,7)} (rp:Rom.3.26) against SBLGNT {S(3,26,5,8)} (sbl:Rom.3.26) (EXTRACTED). "
    "The three differences move no seam (INFERRED). "
    "SBLGNT sign verses in the span, as bare locations: 3:22, 3:25, 3:26 (EXTRACTED). "
    f"Divided readings, reported without adjudication: the genitive in {R(3,22,3,7)} (rp:Rom.3.22) and in "
    f"{R(3,26,21,25)} (rp:Rom.3.26) is read in some traditions as faith in Christ and in others as Christ's own "
    "faithfulness (REPORTED). "
    f"{R(3,25,4,5)} (rp:Rom.3.25) is read in some traditions as propitiation, in others as expiation, and in others "
    "as the mercy seat (REPORTED). "
    "No morphology layer is staged, so the genitive's sense is not measurable here (UNAVAILABLE). "
    "The WEB renders 3:22 as “through faith in Jesus Christ” (web:Rom.3.22), one side of that division "
    "(EXTRACTED). "
    "The WEB carries a footnote at 3:25, whose content is not used (EXTRACTED). "
    "No reading moves a seam (INFERRED). "
    "Marks in the disclosure set: no RP pilcrow at 3:21 or 3:27 (EXTRACTED); WEB paragraph starts at 3:21 and 3:27 "
    "(EXTRACTED), not weighed (INFERRED). " + GA + "; " + WA + ".")

# ---------------- W2-008 3:27-3:31 ----------------
row("Rom.3.27-Rom.3.31", P08, "diatribe_exchange", "medium_low", True,
    "diatribe on boasting, the conclusion on justification through faith, and the objection about the law",
    f"Onset 3:26/3:27, near side: the period of 3:21-26 completes on God as just and as justifier (INFERRED). "
    f"Far side: {R(3,27,0,4)} (rp:Rom.3.27), a question form the sweep found outside the DIATRIBE_QUESTION family "
    f"(EXTRACTED), is answered by {R(3,27,4,5)} (rp:Rom.3.27) and two further questions on which law (INFERRED). "
    f"Interior: 3:28 states the conclusion with {R(3,28,0,2)} (rp:Rom.3.28), where SBLGNT reads {S(3,28,0,2)} "
    "(sbl:Rom.3.28) at 3:28 (EXTRACTED). "
    "In RP the step from 3:27 to 3:28 is an inference and in SBLGNT a reason, so the link is witness-dependent "
    "(INFERRED). "
    f"3:29 asks whether God belongs to Jews alone, with {R(3,29,5,9)} (rp:Rom.3.29) where SBLGNT reads "
    f"{S(3,29,5,8)} (sbl:Rom.3.29) at 3:29 (EXTRACTED). "
    f"3:30 answers from the oneness of God, {R(3,30,0,4)} (rp:Rom.3.30), where SBLGNT reads {S(3,30,0,1)} "
    "(sbl:Rom.3.30) at 3:30 (EXTRACTED). "
    f"Close 3:31/4:1, near side: 3:31 asks {R(3,31,0,6)} (rp:Rom.3.31) and answers {R(3,31,6,8)} (rp:Rom.3.31), so "
    "the question ends with its answer inside the row (EXTRACTED). "
    "The me genoito at 3:31 closes the exchange (EXTRACTED). "
    f"Far side: 4:1 opens with {R(4,1,0,4)} (rp:Rom.4.1), a DIATRIBE_QUESTION that names a new subject (EXTRACTED). "
    "Against this close, the claim of 3:31 that law is upheld can be read as the heading of the Abraham argument, "
    "which makes 3:30/3:31 a rival seam (INFERRED). "
    "The row ends where its question and the me genoito at 3:31 stand together and the parent ends (INFERRED).",
    ["rp:Rom.3.26 [WARRANT-onset:far] purpose clause " + R(3, 26, 21, 25) + " completes the period (INFERRED)",
     "rp:Rom.3.27 [WARRANT-onset:near] question form " + R(3, 27, 0, 4) + " from the sweep list (EXTRACTED)",
     "rp:Rom.3.28 [ANCHOR] conclusion " + R(3, 28, 0, 2) + " (INFERRED)",
     "sbl:Rom.3.28 [DISCLOSURE-device] SBLGNT reads " + S(3, 28, 0, 2) + " for the connective (EXTRACTED)",
     "sbl:Rom.3.29 [DISCLOSURE-device] SBLGNT reads " + S(3, 29, 5, 8) + " (EXTRACTED)",
     "sbl:Rom.3.30 [DISCLOSURE-device] SBLGNT reads " + S(3, 30, 0, 1) + " (EXTRACTED)",
     "rp:Rom.3.31 [WARRANT-close:near] question with its ME_GENOITO answer " + R(3, 31, 6, 8) + " (EXTRACTED)",
     "sbl:Rom.3.31 [DISCLOSURE-device] SBLGNT reads " + S(3, 31, 8, 11) + " (EXTRACTED)",
     "rp:Rom.4.1 [WARRANT-close:far] DIATRIBE_QUESTION " + R(4, 1, 0, 4) + " with a new subject (EXTRACTED)",
     "rp:Rom.3.31 [WARRANT-rival:near] 3.30/3.31 the upholding of law as the heading of what follows (INFERRED)",
     "rp:Rom.3.29 [WARRANT-rival:near] 3.28/3.29 the Jews-and-Gentiles questions after the conclusion (INFERRED)",
     "rp:Rom.3.21-Rom.3.26 [WARRANT-rival:merge] 3.26/3.27 one row for the whole parent (INFERRED)"],
    "Ending the row at 3:30 and taking 3:31 as the opening of what follows, reading "
    "“we establish the law” (web:Rom.3.31) as the thesis the Abraham argument proves (INFERRED). "
    "Rejected here because 3:31 is a question answered within the same verse, and no row may cross the parent seam "
    "at 3:31/4:1, so the rival is carried for review (INFERRED). "
    "A second rival, a seam at 3:28/3:29 setting the conclusion apart from the Jews-and-Gentiles questions, is "
    "rejected because 3:29 opens with the disjunctive e and argues the conclusion's scope (INFERRED).",
    ["sweep question forms at 3:27 and 3:31 (EXTRACTED)", "ME_GENOITO at 3:31 (EXTRACTED)",
     "DIATRIBE_QUESTION ti_oun_eroumen at 4:1, the verse after the span (EXTRACTED)",
     "SBLGNT sign sites at 3:28, 3:29, 3:30 and 3:31 (EXTRACTED)",
     "RP/SBLGNT difference verses 3:28, 3:29, 3:30 and 3:31 (EXTRACTED)",
     "WEB paragraph starts at 3:27, 3:31 and 4:1 (EXTRACTED)"],
    "Witness differences in the span (EXTRACTED): "
    f"at 3:28 RP {R(3,28,0,4)} (rp:Rom.3.28) against SBLGNT {S(3,28,0,4)} (sbl:Rom.3.28), connective and word order (EXTRACTED); "
    f"at 3:29 RP {R(3,29,5,9)} (rp:Rom.3.29) against SBLGNT {S(3,29,5,8)} (sbl:Rom.3.29) (EXTRACTED); "
    f"at 3:30 RP {R(3,30,0,1)} (rp:Rom.3.30) against SBLGNT {S(3,30,0,1)} (sbl:Rom.3.30) (EXTRACTED); "
    f"at 3:31 RP {R(3,31,8,11)} (rp:Rom.3.31) against SBLGNT {S(3,31,8,11)} (sbl:Rom.3.31), two forms of one verb (EXTRACTED). "
    "SBLGNT sign verses in the span, as bare locations: 3:28, 3:29, 3:30, 3:31 (EXTRACTED). "
    "Reception of 3:28 is divided: some traditions read it as justification by faith alone, and others read works "
    "of law as markers of covenant identity (REPORTED); the row adjudicates neither (INFERRED). "
    "Neither witness at 3:28 carries a word for 'alone', as swept by this lane's script on the skeleton of 3:28 (MEASURED). "
    "The question at 3:31 keeps its answer in the same verse, so the row ends on a question verse whose answer it "
    "holds (EXTRACTED); this is a known tension between the question-with-answer test and the parent's end, carried for review "
    "(INFERRED). "
    f"Beyond the span, 4:1 is a difference verse, RP {R(4,1,0,6)} (rp:Rom.4.1) against SBLGNT {S(4,1,0,7)} "
    "(sbl:Rom.4.1) (EXTRACTED). "
    "Marks in the disclosure set: no RP pilcrow at 3:27, 3:31 or 4:1 (EXTRACTED); WEB paragraph starts at 3:27, "
    "3:31 and 4:1 (EXTRACTED), and the WEB start at 3:31 coincides with the rival seam and is not weighed "
    "(INFERRED). " + GA + "; " + WA + ".")

out = sys.argv[1]
with open(out, "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("wrote", len(rows), "rows to", out)
