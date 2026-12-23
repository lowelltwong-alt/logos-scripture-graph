import json
import re
import sys

sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W1_e2\work"


def load(n):
    return dict(l.rstrip("\n").split("\t", 1) for l in open(SP + "\\" + n, encoding="utf-8") if "\t" in l)


T = {"rp": load("Heb_rp.txt"), "sbl": load("Heb_sbl.txt")}
AG = json.load(open(SP + r"\heb_device_inventory.json", encoding="utf-8"))["attribution"]["greek"]


def g(w, v, i, j, ref=True):
    """tokens i..j (exclusive) of verse v, sliced from the witness bytes; trailing edition punctuation cut"""
    k = "Heb." + v
    s = " ".join(T[w][k].split(" ")[i:j]).rstrip(",.·;")
    assert s and s in T[w][k], (w, v, i, j)
    return '"' + s + '"' + (" (%s:%s)" % (w, k) if ref else "")


def R(v, i, j, ref=True):
    return g("rp", v, i, j, ref)


def S(v, i, j, ref=True):
    return g("sbl", v, i, j, ref)


PT = {"P01": "Exordium: one period on God speaking in a Son",
      "P02": "The Son above the angels: the catena and its closing question",
      "P03": "First warning: the word spoken through angels and the salvation spoken through the Lord",
      "P04": "The world to come: Psalm 8 and the Son made like his brothers"}
rows = []


def row(span, rat, refs, rej, lit, conf, tags, frontier, pid, ut, sig, notes, lxx, creason):
    n = len(rows) + 1
    rows.append({
        "decision_id": "W1-%03d" % n, "book": "Heb", "model_id": "M8_fable", "chunk_index_in_book": n, "span": span,
        "boundary_rationale": " ".join(rat), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": " ".join(rej), "literature_type_guess": lit, "confidence": conf,
        "strong_or_hebrew_tags_used": tags, "wj_or_red_letter_considered": True, "frontier_flag_considered": frontier,
        "non_authorizing": True, "review_status": "pending", "parent_collection": "%s (%s)" % (pid, PT[pid]),
        "unit_type": ut, "writer_part": "W1", "writer_decision_id": "W1-%d" % n,
        "writer_attempt_id": "heb_writer_W1_a1", "observed_substrate_signals": sig,
        "device_notes": " ".join(notes) + " " + AG, "language": "G", "lxx_vs_mt": lxx,
        "confidence_reason": " ".join(creason)})


# 1:1-1:4 ------------------------------------------------------------------------------------------------------------
row("Heb.1.1-Heb.1.4",
    ["Opening side: the letter begins at 1:1, so this edge is the start of the book (EXTRACTED).",
     "The subject is named near the head of the period, " + R("1.1", 4, 6) + ", and the parsed text gives the main "
     "verb of speaking, in RP's 1:1, as an aorist indicative (REPORTED).",
     "The Son closes RP's 1:1, and three relative clauses hang on him: two in 1:2 and one that begins 1:3 with "
     + R("1.3", 0, 1) + " (INFERRED).",
     "The finite verb of 1:3 is " + R("1.3", 26, 27) + ", and the participle " + R("1.4", 2, 3) + " depends on it, so "
     "1:4 belongs to the sentence that 1:1 starts (INFERRED).",
     "Closing side: 1:4 ends the period on the name the Son has inherited, " + R("1.4", 9, 11) + " (INFERRED).",
     "Far side of 1:4/1:5: " + R("1.5", 0, 6) + " puts a CITATION formula at the head of 1:5 (EXTRACTED), and statement "
     "gives way to a question that brings in quoted speech (INFERRED).",
     "Evidence against this seam: the connective gar makes the question of 1:5 the ground for 1:4 (INFERRED).",
     "The angel word G0032 stands on both sides, at 1:4 and 1:5, a hook that sits on the seam beside the citation "
     "formula and places neither verse (MEASURED).",
     "At the allocation seam 1:1/1:2 the RP and SBLGNT texts put nine words on different sides, so a boundary there "
     "would cut different Greek in each (EXTRACTED)."],
    ["web:Heb.1.1-Heb.1.4 (the opening period as one unit) (INFERRED)",
     "rp:Heb.1.1 (subject named near the head of the period; start of the book) (EXTRACTED)",
     "rp:Heb.1.2 (two relative clauses on the Son) (INFERRED)",
     "rp:Heb.1.3 (relative clause with the finite verb " + R("1.3", 26, 27, False) + ") (INFERRED)",
     "rp:Heb.1.4 (dependent participle; closes on the inherited name) (INFERRED)",
     "rp:Heb.1.5 (CITATION formula at the head of the verse after the seam) (EXTRACTED)",
     "sbl:Heb.1.2 (holds the nine words that RP prints in 1:1) (EXTRACTED)",
     "sbl:Heb.1.3 (word order and pronouns differ from RP) (EXTRACTED)"],
    ["A boundary at 1:2/1:3, giving 1:1-1:2 on God's speaking and 1:3-1:4 on the Son (INFERRED).",
     "For it: the subject of the finite verbs passes from God in 1:1 and 1:2 to the Son in 1:3 (INFERRED).",
     "Against it: the parsed text gives the word that begins 1:3 as a relative pronoun (REPORTED), so 1:3 has no "
     "antecedent unless 1:1-1:2 stand with it (INFERRED).",
     "A boundary at 1:3/1:4, sending 1:4 forward to the angel quotations, fails on the same ground: the participle of "
     "1:4 leans on the finite verb of 1:3 (INFERRED)."],
    "periodic exordium", "high", ["G0032", "G2816", "G2980", "G5287"], False, "P01", "exordium_period",
    ["cit_speaker_theos at 1:1 (EXTRACTED)", "CITATION at 1:5, the verse after the close (EXTRACTED)",
     "allocation seam 1:1|1:2, inside the span (EXTRACTED)", "no RP pilcrow in 1:1-1:5 (EXTRACTED)"],
    ["Allocation seam 1:1/1:2: RP ends 1:1 with " + R("1.1", 12, 21) + " and SBLGNT opens its 1:2 with "
     + S("1.2", 0, 9) + " (MEASURED).",
     "SBLGNT sign sites in the span: 1:2 and 1:3 (EXTRACTED).",
     "At 1:2 RP has " + R("1.2", 7, 10) + " where SBLGNT reads " + S("1.2", 16, 19) + " (MEASURED).",
     "At 1:3 RP has " + R("1.3", 19, 21) + " where SBLGNT reads " + S("1.3", 18, 20) + " (MEASURED).",
     "In the same verse the words for sins and for making stand in opposite orders, and RP prints a pronoun after the "
     "words for power and for sins where SBLGNT lacks it (MEASURED).",
     "The two parsed editions label " + R("1.3", 32, 33) + " differently, neuter in RP's and masculine in SBLGNT's; "
     "this unit chooses neither and rests nothing on it (REPORTED).",
     "The sense of G5287 at 1:3 is a divided reading: Abbott-Smith lists substance for this verse, and assurance or "
     "confidence for 3:14 and 11:1 (REPORTED); no edge here depends on it (INFERRED).",
     "The verb of speaking G2980 stands twice in RP's 1:1 and returns at 2:2, 2:3 and 2:5 (MEASURED)."],
    "",
    ["High confidence: the front edge is the start of the book (EXTRACTED).",
     "The back edge has a signal on both faces, the period's end on the inherited name and a CITATION formula at the "
     "head of 1:5 (INFERRED).",
     "The gar of 1:5 and the angel hook are the evidence against, and they show a transition rather than one sentence "
     "(INFERRED).",
     "That 1:1-1:4 is one sentence is a reading of its syntax, with edition punctuation left out of account "
     "(INFERRED)."])

# 1:5-1:14 -----------------------------------------------------------------------------------------------------------
row("Heb.1.5-Heb.1.14",
    ["Opening side: the plan sets a parent seam before 1:5, where P02 begins (EXTRACTED).",
     "The near side, 1:4, shows no listed closure: it ends the opening period on the inherited name (INFERRED).",
     "Far side of 1:4/1:5: " + R("1.5", 0, 6) + " is a CITATION formula at the head of its verse (EXTRACTED), set in a "
     "question about the angels (INFERRED).",
     "Evidence against that seam: gar ties the question to 1:4, and the angel word G0032 stands at 1:4 and 1:5 "
     "(MEASURED).",
     "Interior: seven introductions chain the quoted texts, two in 1:5 and one each at 1:6, 1:7, 1:8, 1:10 and 1:13 "
     "(REPORTED).",
     "The chain runs between two matching questions, " + R("1.5", 0, 6) + " and " + R("1.13", 0, 7) + ", and the particle "
     "G4218 stands in the letter in RP 2 times, at 1:5 and 1:13 (MEASURED).",
     "The question of 1:13 repeats the one that opened the unit, so the frame is complete there, and 1:14 draws the "
     "result in the author's own voice with the angels of 1:13 as its subject (INFERRED).",
     "The introductions " + R("1.7", 1, 5) + " and " + R("1.8", 0, 4) + " answer each other, so 1:7 and 1:8 stay "
     "together (INFERRED).",
     "Ten verses are held as one unit because the question asked in 1:5 waits for its repeat in 1:13, and the texts "
     "between are steps in one comparison of the Son with the angels (INFERRED).",
     "Closing side: 1:14 ends the catena with a question on the angels' service, and its verb G2816 echoes the "
     "inheriting of 1:4 beside that question (INFERRED).",
     "Far side of 1:14/2:1: " + R("2.1", 0, 3) + " is an INFERENTIAL transition at the head of 2:1 (EXTRACTED), and the "
     "parsed RP text gives the pronoun there as first person plural (REPORTED), so the hearers come into view "
     "(INFERRED).",
     "The warning of 2:1-2:4 beyond this edge has 1:5-1:14 for its ground, and the next exhortation after it is 3:1-3:6 "
     "(INFERRED).",
     "No RP pilcrow stands at 1:5 or at 2:1 (EXTRACTED)."],
    ["web:Heb.1.5-Heb.1.14 (the catena with its closing question as one unit) (INFERRED)",
     "rp:Heb.1.4 (near side: the period ends on the inherited name) (INFERRED)",
     "rp:Heb.1.5 (CITATION onset at the head of the verse; the frame question is asked) (EXTRACTED)",
     "rp:Heb.1.6 (CITATION introduction) (EXTRACTED)",
     "rp:Heb.1.7 (CITATION introduction, paired with the one at 1:8) (EXTRACTED)",
     "rp:Heb.1.8 (introduction with no verb of saying, paired with 1:7) (INFERRED)",
     "rp:Heb.1.10 (introduction with no verb of saying) (INFERRED)",
     "rp:Heb.1.13 (CITATION; the frame question returns) (EXTRACTED)",
     "rp:Heb.1.14 (closing question in the author's voice) (INFERRED)",
     "rp:Heb.2.1 (INFERENTIAL at the head of the verse after the seam) (EXTRACTED)",
     "web:Heb.2.1-Heb.2.4 (the warning beyond the close) (INFERRED)",
     "web:Heb.3.1-Heb.3.6 (the next exhortation) (INFERRED)",
     "sbl:Heb.1.8 (wording differs from RP inside the quoted text) (EXTRACTED)",
     "sbl:Heb.1.12 (wording differs from RP inside the quoted text) (EXTRACTED)"],
    ["A boundary at 1:12/1:13, giving 1:5-1:12 and 1:13-1:14 (INFERRED).",
     "For it: a quoted text ends at 1:12, a new introduction stands at 1:13, and 1:13-1:14 set the seated Son beside "
     "the angels who are sent (INFERRED).",
     "Against it: 1:13 asks again what 1:5 asked, so the cut would part the two ends of one frame (INFERRED), and the "
     "formula word of 1:13 is the sixth word of its verse, not at its head (MEASURED).",
     "A cut into 1:5-1:6, 1:7-1:12 and 1:13-1:14 gives the pieces their own topics, the Son, the angels with the Son, and the "
     "enthroned Son with the angels (INFERRED).",
     "Against that: 1:7 begins with a plain connective, " + R("1.7", 0, 2) + ", and carries on the verb of saying from "
     "1:6, so nothing there ends a unit (INFERRED).",
     "A boundary at 1:13/1:14 would leave the closing question of 1:14 without the angels it speaks of (INFERRED)."],
    "catena of scriptural proof texts framed by two questions", "medium",
    ["G0032", "G2046", "G2816", "G3004", "G3010", "G3011", "G4218"], True, "P02", "scripture_catena",
    ["CITATION at 1:5, 1:6, 1:7 and 1:13 (EXTRACTED)", "INFERENTIAL at 1:9, inside a quoted text, so no onset (EXTRACTED)",
     "kai palin at 1:5 (MEASURED)", "INFERENTIAL at 2:1, the verse after the close (EXTRACTED)",
     "no RP pilcrow in 1:5-2:1 (EXTRACTED)"],
    ["SBLGNT sign sites in the span: 1:8 and 1:12 (EXTRACTED).",
     "At 1:8 RP has " + R("1.8", 14, 18) + " where SBLGNT reads " + S("1.8", 14, 20) + " (MEASURED).",
     "At 1:12 SBLGNT prints " + S("1.12", 5, 7) + ", which RP lacks (MEASURED).",
     "Both differences lie inside quoted texts, and no edge rests on them (INFERRED).",
     "The quoted texts are commonly identified as Psalm 2 and 2 Samuel 7 in 1:5, Deuteronomy 32 or Psalm 97 in 1:6, "
     "Psalm 104 in 1:7, Psalm 45 in 1:8-1:9, Psalm 102 in 1:10-1:12 and Psalm 110 in 1:13 (INFERRED).",
     "The Psalm 2 text of 1:5 is quoted again at 5:5 (REPORTED).",
     "Extent: each quoted text stops where the next introduction begins, and the one in 1:13 stops before 1:14, where "
     "the author resumes (INFERRED).",
     "The words dia touto in 1:9 belong to the quoted psalm and open nothing (INFERRED).",
     "The parsed RP text files the verb of saying in 1:13 under G2046 and SBLGNT's edition files it with G3004, an "
     "editor's convention and no textual difference (REPORTED).",
     "The adjective for the angels' service, G3010, stands 1 time in RP's New Testament, at 1:14 (MEASURED), and "
     "answers the noun G3011 of 1:7 (INFERRED)."],
    "LXX-vs-MT: at 1:6, book_strategy_Heb.md states that the book's hardness entry names this verse for a divergence, "
    "without giving the Old Testament wordings (REPORTED). LXX-vs-MT: at 1:5, 1:7, 1:8-1:9, 1:10-1:12 and 1:13 no Old "
    "Testament text is held for comparison (UNAVAILABLE).",
    ["Medium confidence: both outer edges carry a device at the head of the verse after the seam, a CITATION formula at "
     "1:5 and an INFERENTIAL transition at 2:1 (EXTRACTED).",
     "What stays open is the inside: 1:12/1:13 is a live rival, because the second question can be read as a fresh start "
     "as well as a return (INFERRED).",
     "The case for one unit rests on the two questions and the introductions, not on the quoted wording, so the "
     "unavailable Old Testament texts do not lower it (INFERRED)."])

# 2:1-2:4 ------------------------------------------------------------------------------------------------------------
row("Heb.2.1-Heb.2.4",
    ["Opening side: the plan sets a parent seam before 2:1, where P03 begins, and 1:14 closes the catena with a question "
     "(INFERRED).",
     "Far side: " + R("2.1", 0, 3) + " is an INFERENTIAL transition at the head of 2:1 (EXTRACTED).",
     "Tested first as a conclusion, it takes its force from 1:5-1:14 but states a new duty for writer and hearers "
     "together, so exposition turns to exhortation here (INFERRED).",
     "The parsed text gives the impersonal verb of 2:1 as a present indicative, with an infinitive of paying heed, G4337 "
     "(REPORTED).",
     "Interior: 2:2-2:4 give the ground of that duty by arguing from the lesser case to the greater, from the word that "
     "came by angels to the salvation now neglected (INFERRED).",
     "The WARNING form " + R("2.3", 0, 3) + " stands in 2:3 (EXTRACTED).",
     "Closing side: the genitive phrase " + R("2.4", 0, 3) + " leans on the confirming named in 2:3, so 2:4 completes "
     "the sentence and the warning (INFERRED).",
     "Far side of 2:4/2:5: " + R("2.5", 0, 4) + " starts a statement with a new verb, and " + R("2.5", 8, 11)
     + " announces what the author now speaks about (INFERRED).",
     "An RP pilcrow stands at 2:5, the verse after the seam, and it informs and does not decide (EXTRACTED).",
     "Evidence against this close: gar joins 2:5 to the warning, and the angel word of 2:2 returns at 2:5, a hook that "
     "the announced subject of 2:5 outweighs (INFERRED).",
     "Both sides of the warning: the exposition that motivates it is 1:5-1:14 (INFERRED).",
     "What comes next is more exposition, 2:5-2:18, which ends in reassurance about help for the tested, and the next exhortation is 3:1-3:6 (INFERRED)."],
    ["web:Heb.2.1-Heb.2.4 (the warning as one unit) (INFERRED)",
     "web:Heb.1.5-Heb.1.14 (the exposition that motivates the warning) (INFERRED)",
     "web:Heb.2.5-Heb.2.18 (the exposition that follows, ending in reassurance) (INFERRED)",
     "web:Heb.3.1-Heb.3.6 (the next exhortation) (INFERRED)",
     "rp:Heb.1.14 (near side: the catena closes with a question) (INFERRED)",
     "rp:Heb.2.1 (INFERENTIAL onset at the head of the verse) (EXTRACTED)",
     "sbl:Heb.2.1 (the words for us and for heeding stand in the other order) (EXTRACTED)",
     "rp:Heb.2.2 (the lesser case: the word that came by angels) (INFERRED)",
     "rp:Heb.2.3 (WARNING form) (EXTRACTED)",
     "rp:Heb.2.4 (dependent genitive phrase; the warning ends) (INFERRED)",
     "rp:Heb.2.5 (RP pilcrow on the verse after the seam) (EXTRACTED)"],
    ["A close at 2:5/2:6, taking 2:5 as the end of the warning (INFERRED).",
     "For it: gar and the angel word tie 2:5 to 2:2 (INFERRED), and a CITATION formula stands at the head of 2:6 "
     "(EXTRACTED).",
     "Against it: the verb of subjecting in 2:5, G5293, is the verb that the psalm and its comment use 3 times in 2:8 "
     "(MEASURED), so 2:5 states the claim that the quotation serves (INFERRED).",
     "A cut at 2:1/2:2 was also weighed, and it would part the duty from its ground, which gar supplies (INFERRED)."],
    "hortatory warning argued from the lesser to the greater", "medium",
    ["G0032", "G0191", "G0949", "G0950", "G3901", "G4337", "G5293"], False, "P03", "warning",
    ["INFERENTIAL at 2:1 (EXTRACTED)", "WARNING at 2:3 (EXTRACTED)",
     "subj1pl_governed at 2:1, so not a hortatory onset (EXTRACTED)",
     "RP pilcrow at 2:5, the verse after the close (EXTRACTED)"],
    ["SBLGNT sign site in the span: 2:1 (EXTRACTED).",
     "At 2:1 RP has " + R("2.1", 4, 6) + " where SBLGNT reads " + S("2.1", 4, 6) + ", and the two spell the verb of "
     "drifting with a double and a single letter (MEASURED).",
     "Abbott-Smith gives G4337 at 2:1 the sense of turning the mind to something (REPORTED), and the verb stands 2 times "
     "in the letter in RP, at 2:1 and 7:13 (MEASURED).",
     "G3901 stands 1 time in RP's New Testament, at 2:1 (MEASURED), and Abbott-Smith gives it as drifting or slipping "
     "away (REPORTED).",
     "Hearing, G0191, stands at 2:1 and 2:3, and the firmness pair G0949 and G0950 at 2:2 and 2:3 (MEASURED); these "
     "words bind the four verses (INFERRED).",
     "RP ends the question inside 2:3 and SBLGNT at the close of 2:4; this is edition punctuation and bears no weight "
     "here (MEASURED).",
     "The passage is read here as a warning without deciding what neglect would forfeit (INFERRED)."],
    "",
    ["Medium confidence: the front edge is strong, with a question closing 1:14 and an INFERENTIAL transition heading "
     "2:1 (INFERRED).",
     "The back edge is the weaker one, because 2:5 goes on with gar and the angel word, and it rests on the announced "
     "subject and the new verb (INFERRED).",
     "The unity of 2:1-2:4 is firmer than either edge, since 2:2, 2:3 and 2:4 lean in turn on the verse before "
     "(INFERRED)."])

# 2:5-2:9 ------------------------------------------------------------------------------------------------------------
row("Heb.2.5-Heb.2.9",
    ["Opening side: 2:4 completes the warning of 2:1-2:4 with a dependent phrase on God's own testimony (INFERRED).",
     "Far side of 2:4/2:5: " + R("2.5", 0, 4) + " makes a fresh denial about the angels, and " + R("2.5", 8, 11)
     + " names the author's subject (INFERRED).",
     "An RP pilcrow at 2:5 informs and does not decide (EXTRACTED).",
     "Evidence against: gar and the angel word look back to 2:2 across the seam (INFERRED).",
     "The warning on the near side has 1:5-1:14 for its ground, and the exhortation that follows comes at 3:1-3:6, after "
     "this exposition (INFERRED).",
     "Interior: " + R("2.6", 0, 5) + " is a CITATION formula at the head of 2:6 (EXTRACTED), and it brings in the psalm "
     "that bears on the claim of 2:5 (INFERRED).",
     "The verb of subjecting, G5293, holds claim, quotation and comment together: in RP it stands at 2:5 and 3 times in "
     "2:8 (MEASURED).",
     "The quotation ends inside 2:8, where the author begins to explain the quoted verb with " + R("2.8", 6, 10)
     + " (INFERRED), where SBLGNT, after the same preposition, reads "
     + S("2.8", 7, 10) + " (MEASURED).",
     "The verse 2:9 stays with the psalm: it takes up four quoted words of 2:7 in order, " + R("2.9", 2, 6) + ", and its "
     "verbs G1642 and G4737 stand 2 times each in the letter in RP, at 2:7 and 2:9 (MEASURED).",
     "With " + R("2.9", 7, 8) + " it answers the not-yet that closes 2:8, so the comment reaches its point there "
     "(INFERRED).",
     "Closing side: 2:9 ends on the purpose of the death of Jesus, the one whom the psalm's words now describe "
     "(INFERRED).",
     "Far side of 2:9/2:10: " + R("2.10", 0, 3) + " starts a new statement with its own main verb, about God and the "
     "many sons (INFERRED).",
     "The first person plural stops at this seam: the parsed RP text has such verbs at 2:5, 2:8 and 2:9 (REPORTED), and a "
     "script sweep of its labels finds 0 in 2:10-2:18 (MEASURED).",
     "Evidence against this close: gar again, with the suffering word G3804 and the glory word G1391 on both sides, "
     "hooks that the change of subject outweighs (INFERRED)."],
    ["web:Heb.2.5-Heb.2.9 (claim, psalm and comment as one unit) (INFERRED)",
     "web:Heb.2.1-Heb.2.4 (the warning on the near side) (INFERRED)",
     "web:Heb.1.5-Heb.1.14 (the ground of that warning) (INFERRED)",
     "web:Heb.3.1-Heb.3.6 (the next exhortation) (INFERRED)",
     "rp:Heb.2.5 (RP pilcrow on the verse that opens the unit) (EXTRACTED)",
     "rp:Heb.2.6 (CITATION at the head of the verse) (EXTRACTED)",
     "rp:Heb.2.7 (quoted words that 2:9 takes up) (INFERRED)",
     "rp:Heb.2.8 (the quotation ends and the comment begins inside the verse) (INFERRED)",
     "sbl:Heb.2.8 (the comment's opening words stand in another order) (EXTRACTED)",
     "rp:Heb.2.9 (comment on the quoted words; names Jesus) (INFERRED)",
     "sbl:Heb.2.9 (one word differs in the closing clause) (EXTRACTED)",
     "rp:Heb.2.10 (new main verb and subject after the seam) (INFERRED)",
     "web:Heb.2.10-Heb.2.18 (no first person plural verb in the parsed RP text) (REPORTED)"],
    ["A boundary at 2:8/2:9, giving 2:5-2:8 and letting 2:9 open what follows (INFERRED).",
     "For it: 2:9 turns with de to Jesus, whom the letter names here for the first of 14 times in RP (MEASURED), and its "
     "suffering and glory pass into 2:10 (INFERRED).",
     "Against it: the verse is built from the psalm's own words, and 2:8 would stop on an unmet expectation (INFERRED).",
     "One unit 2:5-2:18 was weighed too: it would keep the angel denials of 2:5 and 2:16 together, at the cost of folding "
     "several new starts into fourteen verses (INFERRED)."],
    "psalm quotation with comment on its words", "medium",
    ["G0032", "G1263", "G1391", "G1642", "G2424", "G3625", "G3804", "G4737", "G5293"], False, "P04",
    "quotation_with_exposition",
    ["CITATION at 2:6 (EXTRACTED)", "nyn_de at 2:8, inside the comment (EXTRACTED)",
     "subj1pl_all_forms at 2:8, the verb of seeing (EXTRACTED)", "RP pilcrow at 2:5 (EXTRACTED)"],
    ["SBLGNT sign sites in the span: 2:7, 2:8 and 2:9 (EXTRACTED).",
     "At 2:9 RP has " + R("2.9", 18, 21) + " where SBLGNT reads " + S("2.9", 18, 21) + " (MEASURED); grace of God or "
     "apart from God is a disputed reading, and no edge rests on it (INFERRED).",
     "In 2:8 RP prints a pronoun after the verb that starts the comment, and SBLGNT lacks it (MEASURED).",
     "At 2:7 the two texts have the same words, and SBLGNT marks a variant site at the end of the verse (EXTRACTED).",
     "Both print the short form of 2:7, which ends on the crowning; a longer form is reported elsewhere and stands in "
     "neither of them (REPORTED).",
     "Rival extents of the quotation: it can be taken to the end of its line on subjection in 2:8, as here, or the "
     "comment can be thought to start with the words on the present in the same verse; both fall inside this unit "
     "(INFERRED).",
     "Whether the phrase on being lowered a little means degree or time is a divided reading, and no edge rests on it "
     "(INFERRED).",
     "The word for world, G3625, stands 2 times in the letter in RP, at 1:6 and 2:5 (MEASURED).",
     "Abbott-Smith lists 2:5 and 2:8 under the sense of putting in subjection for G5293 (REPORTED).",
     "The quoted text is identified as Psalm 8 (REPORTED)."],
    "LXX-vs-MT: at 2:7, book_strategy_Heb.md states that the book's hardness entry names this verse for a divergence, "
    "without giving the Old Testament wordings (REPORTED). LXX-vs-MT: at 2:6 and 2:8 no Old Testament text is held for "
    "comparison (UNAVAILABLE).",
    ["Medium confidence: the unit has a clear shape, a claim in 2:5, a psalm introduced at 2:6 and a comment that ends by "
     "naming Jesus in 2:9 (INFERRED).",
     "Both edges are crossed by gar and by shared words, so they rest on a change of subject rather than on a closing "
     "formula (INFERRED).",
     "The placing of 2:9 rests on words repeated within the Greek of the letter (MEASURED), and it needs no Old "
     "Testament text (INFERRED)."])

# 2:10-2:13 ----------------------------------------------------------------------------------------------------------
row("Heb.2.10-Heb.2.13",
    ["Opening side: 2:9 finishes the comment on the psalm by naming Jesus and the purpose of his death (INFERRED).",
     "Far side of 2:9/2:10: " + R("2.10", 0, 3) + " brings a new main verb, which the parsed text gives as an imperfect "
     "indicative (REPORTED), and its theme is what suits God in leading many sons (INFERRED).",
     "Family words run through the unit: sons in 2:10, brothers in 2:11 and 2:12, children in 2:13 (MEASURED).",
     "Evidence against this opening: gar offers the verse as a reason for 2:9, and the suffering word G3804 stands at "
     "2:9 and 2:10 (MEASURED).",
     "Interior: 2:11 grounds 2:10 with gar, and " + R("2.12", 0, 1) + ", a CITATION form at the head of 2:12 (EXTRACTED), "
     "is a participle (REPORTED) hanging on 2:11, so the quoted text of 2:12 belongs to the claim about brothers "
     "(INFERRED).",
     "Two further texts follow in 2:13, each brought in by " + R("2.13", 0, 2) + " (MEASURED).",
     "Closing side: the third quotation ends with 2:13, " + R("2.13", 12, 19) + " (INFERRED).",
     "Far side of 2:13/2:14: " + R("2.14", 0, 4) + " resumes the author's voice, and the speaker of the quoted lines "
     "gives way to a statement about him (INFERRED).",
     "Evidence against this close: 2:14 picks the word for children, G3813, out of the text just quoted, so the argument "
     "goes on from the quotation it leaves (INFERRED)."],
    ["web:Heb.2.10-Heb.2.13 (the claim about the sons with its three supporting texts) (INFERRED)",
     "rp:Heb.2.9 (near side: the comment on the psalm ends) (INFERRED)",
     "rp:Heb.2.10 (new main verb and theme at the head of the verse) (INFERRED)",
     "rp:Heb.2.11 (ground of 2:10; the claim that the quoted texts support) (INFERRED)",
     "rp:Heb.2.12 (CITATION form, dependent on 2:11) (EXTRACTED)",
     "rp:Heb.2.13 (two further quoted texts; the third quotation ends) (INFERRED)",
     "rp:Heb.2.14 (the author's voice resumes after the seam) (INFERRED)",
     "sbl:Heb.2.14 (a sign verse beyond the close; the pair flesh and blood is reversed) (EXTRACTED)"],
    ["No cut at 2:13/2:14: one unit 2:10-2:18 (INFERRED).",
     "For it: 2:14 reasons from a word of the text quoted in 2:13, the brothers of 2:11 and 2:12 come back at 2:17, and "
     "suffering frames the whole from 2:10 to 2:18 (INFERRED).",
     "Against it: three quoted texts have ended, 2:14 starts a fresh causal sentence, and its claim, that he shared "
     "their flesh and blood, is not what the texts were brought to prove (INFERRED).",
     "The two readings are close in strength, and the choice for a cut favours the smaller unit that can stand by itself "
     "(INFERRED)."],
    "christological argument supported by proof texts", "medium_low",
    ["G0037", "G0080", "G0747", "G3804", "G3813", "G3825", "G4241"], True, "P04", "exposition",
    ["CITATION at 2:12 (EXTRACTED)", "kai palin 2 times in 2:13 (MEASURED)",
     "no device family listed at 2:10 or 2:14 (EXTRACTED)", "no RP pilcrow in 2:10-2:14 (EXTRACTED)"],
    ["No SBLGNT sign site and no difference verse falls in 2:10-2:13 (EXTRACTED).",
     "The seam at 2:13/2:14 touches 2:14, a sign site where SBLGNT has the pair flesh and blood in the other order "
     "(EXTRACTED).",
     "The type is exposition because the quoted lines support a claim already made in 2:11; none of them governs the "
     "argument as the psalm governs 2:5-2:9 (INFERRED).",
     "Extents: one quoted text fills 2:12 after its introduction, and 2:13 holds two short texts, parted by a second "
     "introduction (INFERRED).",
     "The quoted texts are commonly identified as Psalm 22 in 2:12 and Isaiah 8 in 2:13 (INFERRED).",
     "Their speaker is the Son, by the sequence of 2:11 and 2:12; that is a reading of the argument (INFERRED).",
     "Abbott-Smith gives G4241 at 2:10 the sense of being fitting (REPORTED), and the verb stands 2 times in the letter "
     "in RP, at 2:10 and 7:26 (MEASURED).",
     "For G0747 at 2:10 Abbott-Smith lists both founder and leader (REPORTED); the sense stays open here (INFERRED)."],
    "LXX-vs-MT: at 2:12 and 2:13 no Old Testament text is held for comparison (UNAVAILABLE).",
    ["Lower confidence: the weak point is 2:13/2:14, where a quotation ends but the next sentence argues from a word "
     "inside it (INFERRED).",
     "That argument touches quoted wording whose Old Testament form is not held (UNAVAILABLE).",
     "The front edge is firmer, with a new verb and theme and the end of the first person plural after 2:9, though gar "
     "crosses it (INFERRED).",
     "If 2:10-2:18 were taken as one unit, the loss would be a long unit and not a wrong one (INFERRED)."])

# 2:14-2:18 ----------------------------------------------------------------------------------------------------------
row("Heb.2.14-Heb.2.18",
    ["Opening side: the run of quoted texts stops at 2:13, so a quotation ends immediately before this unit (INFERRED).",
     "Far side of 2:13/2:14: " + R("2.14", 0, 4) + " joins a causal conjunction to the connective oun, and the author "
     "speaks again in the third person (INFERRED).",
     "Tested as a conclusion to 2:10-2:13, oun borrows the children as a premise, while the main clause makes a new "
     "claim, that he shared in the same things, with a twofold purpose in 2:14 and 2:15 (INFERRED).",
     "Interior: " + R("2.16", 0, 4) + " gives the ground in 2:16 (INFERRED).",
     "In 2:17 " + R("2.17", 0, 2) + " puts an INFERENTIAL form at the head of the verse (EXTRACTED), read here as the "
     "conclusion of 2:14-2:16, since being made like the brothers restates the sharing of 2:14 (INFERRED).",
     "Closing side: 2:18 grounds 2:17 with gar and ends on his power to help the tested, " + R("2.18", 6, 10)
     + " (INFERRED).",
     "Far side of 2:18/3:1: " + R("3.1", 0, 3) + " sets INFERENTIAL and VOCATIVE forms at the head of 3:1 (EXTRACTED), "
     "and the parsed RP text gives an imperative in the second person plural (REPORTED), so the author turns from "
     "statement to direct address (INFERRED).",
     "Evidence against this close: the high-priest word G0749 of 2:17 returns at 3:1 and the faithful word G4103 at 3:2, "
     "hooks which the vocative and the change of mood outweigh (INFERRED).",
     "No RP pilcrow stands at 2:14 or at 3:1 (EXTRACTED)."],
    ["web:Heb.2.14-Heb.2.18 (the sharing of flesh and blood, its purpose and its conclusion) (INFERRED)",
     "web:Heb.2.10-Heb.2.13 (the claim and texts on the near side) (INFERRED)",
     "rp:Heb.2.13 (near side: the third quotation ends) (INFERRED)",
     "rp:Heb.2.14 (causal conjunction with oun; the author's voice resumes) (INFERRED)",
     "sbl:Heb.2.14 (the pair flesh and blood stands in the other order) (EXTRACTED)",
     "rp:Heb.2.15 (second half of the purpose) (INFERRED)",
     "rp:Heb.2.16 (ground; a further denial about angels) (INFERRED)",
     "rp:Heb.2.17 (INFERENTIAL at the head of the verse, read as the conclusion) (EXTRACTED)",
     "rp:Heb.2.18 (ground of 2:17; ends on help for the tested) (INFERRED)",
     "rp:Heb.3.1 (INFERENTIAL with VOCATIVE at the head of the verse after the seam) (EXTRACTED)",
     "rp:Heb.3.2 (the faithful word carried over the seam) (MEASURED)",
     "rp:Heb.2.5 (a denial about angels that 2:16 echoes) (INFERRED)"],
    ["A boundary at 2:16/2:17, letting 2:17-2:18 stand alone as the announcement of the high priest (INFERRED).",
     "For it: an INFERENTIAL form heads 2:17 (EXTRACTED), and " + R("2.16", 0, 4) + " can be heard as an echo of "
     + R("2.5", 0, 3) + " that rounds off the matter of the angels (INFERRED).",
     "The counts lean the same way: after 2:16 the angel word is next found at 12:22 in RP, and the high-priest word "
     "enters the letter at 2:17 (MEASURED).",
     "Against it: tested first as a conclusion, 2:17 fits, because its likeness to the brothers and its purpose clause "
     "repeat the shape of 2:14-2:15, and two verses would be left without the ground they conclude from (INFERRED).",
     "The other live rival is to join 2:10-2:13 to this unit (INFERRED)."],
    "christological argument ending in the announcement of the high priest", "medium_low",
    ["G0032", "G0080", "G0749", "G1893", "G1949", "G2433", "G3606", "G3767", "G3813", "G4103"], True, "P04",
    "exposition",
    ["INFERENTIAL at 2:17 (EXTRACTED)", "INFERENTIAL and VOCATIVE at 3:1, the verse after the close (EXTRACTED)",
     "lex_archiereus at 2:17 and 3:1 (EXTRACTED)", "no RP pilcrow in 2:14-3:1 (EXTRACTED)"],
    ["SBLGNT sign site in the span: 2:14 (EXTRACTED).",
     "At 2:14 RP has " + R("2.14", 5, 8) + " where SBLGNT reads " + S("2.14", 5, 8) + " (MEASURED); the order of the "
     "pair bears on no edge (INFERRED).",
     "The sense of G2433 at 2:17 is a divided reading, propitiation or expiation: Abbott-Smith gives both renderings for "
     "this verse (REPORTED), and this unit takes no side (INFERRED).",
     "Abbott-Smith treats G1949 at 2:16 as a figurative use of taking hold (REPORTED), and the verb stands in RP 2 times "
     "in 2:16 and 1 time at 8:9 (MEASURED).",
     "Abbott-Smith lists 2:17 and 3:1 together under the causal sense of G3606 (REPORTED).",
     "The two parsed editions label one word of 3:1 differently; the vocative cited here is RP's label for the address "
     "to the brothers (REPORTED)."],
    "",
    ["Lower confidence: the back edge is strong, with an INFERENTIAL form and a VOCATIVE heading 3:1 (EXTRACTED).",
     "The front edge is the weak one, because 2:14 argues from the children just quoted in 2:13 and oun looks back as "
     "much as forward (INFERRED).",
     "The inner rival at 2:16/2:17 has real support in the angel and high-priest counts, so two of this unit's decisions "
     "are contested at once (INFERRED)."])

open(W + r"\W1_copy.jsonl", "w", encoding="utf-8", newline="\n").write(
    "\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n")
for r in rows:
    print(r["decision_id"], r["span"], r["confidence"])
    print("   ", sorted(set(re.findall(r'\\"([^"]*)\\" \(((?:rp|sbl):Heb[^)]*)\)', json.dumps(r, ensure_ascii=False))),
                        key=lambda x: x[1]))
