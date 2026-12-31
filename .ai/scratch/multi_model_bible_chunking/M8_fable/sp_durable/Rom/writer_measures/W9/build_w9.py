"""Builder for W9 rows (rom_writer_W9_a1#e1). Every Greek string is sliced from Rom_rp.txt / Rom_sbl.txt by
(verse, word index) through rom_lib.load_witnesses(); nothing Greek is typed in this file."""
import sys, json, re
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
sys.path.insert(0, SP + r"\tools")
import rom_lib as R
from pathlib import Path

OUT = Path(sys.argv[1])
W = R.load_witnesses()
PM = R.load_pmarks()
SIGNS = {tuple(int(n) for n in r.split(".")[1:]) for r in PM["sbl_variant_sites"]}
DIFF = {tuple(int(n) for n in r.split(".")[1:]) for r in PM["rp_sbl_differences"]}
ATTR = ("Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; "
        "their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel "
        "with any quotation.")


def g(src, c, v, i, j=None):
    words = W[src][(c, v)].split(" ")
    s = " ".join(words[i:j])
    assert s and s in W[src][(c, v)], (src, c, v, i, j)
    return s


def Q(src, c, v, i, j=None):
    return '"%s" (%s:Rom.%d.%d)' % (g(src, c, v, i, j), src, c, v)


def span_vs(a, b):
    out = []
    c, v = a
    while True:
        out.append((c, v))
        if (c, v) == b:
            return out
        v += 1
        if v > R.LAST_VERSE[c]:
            c, v = c + 1, 1


def signs_line(a, b):
    vs = [x for x in span_vs(a, b) if x in SIGNS]
    if not vs:
        return "No SBLGNT sign site lies in this span (EXTRACTED, pmarks_Rom.json sbl_variant_sites)."
    return ("SBLGNT sign-site verses in this span, as bare locations: %s (EXTRACTED, pmarks_Rom.json "
            "sbl_variant_sites); a sign marks a variant site only and drives no seam here (INFERRED)."
            % ", ".join("%d:%d" % x for x in vs))


def diff_list(a, b):
    return [x for x in span_vs(a, b) if x in DIFF]


# per-verse disclosure of the SBLGNT reading at each RP/SBLGNT difference verse: (rp slice, sbl slice, gloss)
DISC = {
    (15, 23): ((15, 23, -3, None), (15, 23, -3, None), "the adjective for the many years differs"),
    (15, 24): ((15, 24, 6, 9), (15, 24, 3, 8), "RP prints a main clause of coming to Rome after the Spain clause, "
               "which SBLGNT lacks, and SBLGNT goes straight on to the hope clause and ends the verse on a dash"),
    (15, 27): ((15, 27, 3, 6), (15, 27, 3, 6), "word order of the copula and pronoun"),
    (15, 28): ((15, 28, -3, None), (15, 28, -2, None), "the article before the place name"),
    (15, 29): ((15, 29, 8, 13), (15, 29, 7, 10), "RP's longer genitive chain against SBLGNT's shorter one"),
    (15, 31): ((15, 31, 8, 12), (15, 31, 8, 11), "RP repeats the purpose conjunction and SBLGNT does not"),
    (15, 32): ((15, 32, 0, 4), (15, 32, 0, 4), "finite verb in RP, participle in SBLGNT"),
    (16, 1): ((16, 1, 7, 9), (16, 1, 7, 10), "SBLGNT adds a particle before the service noun"),
    (16, 2): ((16, 2, -3, None), (16, 2, -3, None), "word order of the closing pronouns"),
    (16, 5): ((16, 5, 13, 16), (16, 5, 13, 16), "the region named for the first fruits differs"),
    (16, 6): ((16, 6, -2, None), (16, 6, -2, None), "first against second person plural pronoun"),
    (16, 7): ((16, 7, 18, 21), (16, 7, 18, 21), "the perfect verb form differs"),
    (16, 8): ((16, 8, 1, 2), (16, 8, 1, 2), "the form of the name differs"),
    (16, 14): ((16, 14, 2, 5), (16, 14, 2, 5), "the order of three names differs"),
    (16, 16): ((16, 16, 5, None), (16, 16, 5, None), "SBLGNT adds a word for all before the churches' genitive"),
    (16, 17): ((16, 17, -4, None), (16, 17, -4, None), "imperative in RP, indicative form in SBLGNT"),
    (16, 18): ((16, 18, 3, 8), (16, 18, 3, 7), "RP prints the personal name in the title and SBLGNT does not"),
    (16, 19): ((16, 19, 7, 12), (16, 19, 7, 11), "word order and the article in the rejoicing clause"),
    (16, 21): ((16, 21, 0, 2), (16, 21, 0, 2), "plural greeting verb in RP, singular in SBLGNT"),
    (16, 23): ((16, 23, 6, 10), (16, 23, 6, 10), "word order in the phrase on the entire church"),
}


def diff_notes(a, b):
    out = []
    for x in diff_list(a, b):
        r, s, gloss = DISC[x]
        out.append("At %d:%d RP reads %s and SBLGNT reads %s: %s, as I gloss it (INFERRED), listed in pmarks_Rom.json rp_sbl_differences (EXTRACTED), "
                   "both slices cut from the witness files by this lane's builder (MEASURED)." % (x[0], x[1], Q("rp", *r), Q("sbl", *s), gloss))
    return " ".join(out)


rows = []


def row(span, rationale, refs, rejected, ltype, conf, parent, unit, signals, notes, frontier):
    rows.append({
        "decision_id": None, "book": "Rom", "model_id": "M8_fable", "chunk_index_in_book": None,
        "span": span, "boundary_rationale": rationale, "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected, "literature_type_guess": ltype, "confidence": conf,
        "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
        "frontier_flag_considered": frontier, "non_authorizing": True, "review_status": "pending",
        "parent_collection": parent, "unit_type": unit, "writer_part": "W9", "writer_decision_id": None,
        "writer_attempt_id": "rom_writer_W9_a1", "observed_substrate_signals": signals,
        "device_notes": notes + " " + ATTR, "language": "G"})


P35 = "P35 (Travel plans and the appeal for prayer)"
P36 = "P36 (Commendation of Phoebe)"
P37 = "P37 (Greetings to named persons)"
P38 = "P38 (Warning and benediction)"
P39 = "P39 (Greetings from companions and the grace)"

# ---------------- W9-001 15:22-15:29 ----------------
row("Rom.15.22-Rom.15.29",
    "Onset, near side: 15:21 closes on a citation formula with its quotation, %s (EXTRACTED, CITATION family verse "
    "list holds 15:21), and the quotation ends at that verse because 15:22 returns to Paul's own first person "
    "(INFERRED from the RP bytes), so the citation ends at 15:21. Onset, far side: 15:22 opens %s, a dio inferential "
    "followed by a first-person statement of hindrance to coming to Rome (TRAVEL family verse list holds 15:22) "
    "(EXTRACTED), the grammatical reading being mine (INFERRED). Against the onset: the dio ties the hindrance to the "
    "preaching ambition of 15:20-21 across the seam, as strategy section 5 records for this parent seam (EXTRACTED, "
    "book_strategy_Rom.md section 5). An RP pilcrow stands at 15:22 and informs only (EXTRACTED, pmarks_Rom.json). "
    "Interior: the itinerary runs through two nyni de turns, %s and %s (NYNI_DE verse list holds 15:23 and 15:25, "
    "EXTRACTED), the Jerusalem service of 15:25-27, and the return to the Spain plan at 15:28, %s, an oun conclusion "
    "that resumes the 15:24 plan (INFERRED). Close, near side: 15:29 ends on the arrival verb %s, which completes "
    "the itinerary at Rome (INFERRED). Close, far side: 15:30 opens the APPEAL formula with VOCATIVE, %s (APPEAL "
    "and VOCATIVE verse lists hold 15:30, EXTRACTED), a turn from reporting plans to asking for action (INFERRED); "
    "the strategy names 15:30 a row candidate inside P35 (EXTRACTED, strategy section 7). 15:23, 15:24, 15:28 and "
    "15:29 are RP/SBLGNT difference verses and the SBLGNT readings are named in device_notes (EXTRACTED)."
    % (Q("rp", 15, 21, 1, 3), Q("rp", 15, 22, 0, 3), Q("rp", 15, 23, 0, 2), Q("rp", 15, 25, 0, 3),
       Q("rp", 15, 28, 0, 3), Q("rp", 15, 29, -1), Q("rp", 15, 30, 0, 4)),
    ["rp:Rom.15.21 (citation formula %s; the citation ends here) (EXTRACTED)" % g("rp", 15, 21, 1, 3),
     "rp:Rom.15.22 (dio with TRAVEL statement %s; onset) (EXTRACTED)" % g("rp", 15, 22, 0, 3),
     "rp:Rom.15.23 (NYNI_DE %s, row-internal turn) (EXTRACTED)" % g("rp", 15, 23, 0, 2),
     "rp:Rom.15.25 (NYNI_DE %s with TRAVEL, row-internal turn) (EXTRACTED)" % g("rp", 15, 25, 0, 3),
     "rp:Rom.15.28 (oun conclusion %s resuming the Spain plan) (INFERRED)" % g("rp", 15, 28, 0, 3),
     "rp:Rom.15.29 (close on the arrival verb %s) (INFERRED)" % g("rp", 15, 29, -1),
     "rp:Rom.15.30 (APPEAL formula with VOCATIVE %s; far side of the close) (EXTRACTED)" % g("rp", 15, 30, 0, 4),
     "sbl:Rom.15.24 (SBLGNT lacks RP's clause of coming after the Spain clause and ends the verse on a dash; "
     "disclosed, not argued) (EXTRACTED)"],
    "A row seam at 15:24/15:25: the nyni de at 15:25 heads its verse and turns from the Spain plan to the Jerusalem "
    "journey (NYNI_DE verse list) (EXTRACTED), the turn being my reading (INFERRED). Rejected because 15:25 is on the cal_no_onset "
    "list and the row before has not closed there: no citation end, doxology, amen, benediction or change of "
    "addressee stands at 15:24 (EXTRACTED from those families' verse lists), and 15:28 returns to the Spain plan of "
    "15:24 with an oun conclusion, so 15:25-27 reads as an inserted explanation inside one itinerary (INFERRED). "
    "SBLGNT ends 15:24 on a dash, which is edition punctuation and decides nothing (EXTRACTED). A second "
    "rival, one row for the whole parent 15:22-15:33, is rejected because the appeal formula at 15:30 is a stronger "
    "onset signal than any inside 15:22-29 (INFERRED).",
    "epistolary travel notice (apostolic parousia)", "medium", P35, "travel_notice",
    ["TRAVEL (15:22, 15:23, 15:24, 15:25, 15:28)", "NYNI_DE (15:23, 15:25)", "CITATION (15:21, near side)",
     "APPEAL and VOCATIVE (15:30, far side)", "RP pilcrow at 15:22 and at 15:30", "SBLGNT sign sites",
     "RP/SBLGNT difference verses"],
    "Mark disclosure set (EXTRACTED, pmarks_Rom.json): an RP pilcrow at 15:22, the front seam (EXTRACTED), and at 15:30, the verse "
    "after the row (EXTRACTED), with no interior pilcrow (EXTRACTED). The WEB extract also starts a new paragraph at 15:22 and at 15:30 "
    "(EXTRACTED), and neither mark type drives or corroborates the seam, per strategy section 8 rule 3 (EXTRACTED). "
    + signs_line((15, 22), (15, 29)) + " " + diff_notes((15, 22), (15, 29))
    + " The 15:23-24 sentence is grammatically incomplete in both witnesses (INFERRED), as no morphology layer is staged (UNAVAILABLE); "
    "RP supplies a main verb inside 15:24 that SBLGNT lacks, which is a disclosure object and moves no seam (INFERRED). "
    "Parallels with travel narratives elsewhere are metadata only, per strategy section 7 (EXTRACTED), and none is staged (UNAVAILABLE). "
    "The dio at 15:22 is a non-family inferential outside the cal_no_onset list (EXTRACTED, strategy section 2).",
    False)

# ---------------- W9-002 15:30-15:33 ----------------
row("Rom.15.30-Rom.15.33",
    "Onset, far side: 15:30 opens with the APPEAL formula and VOCATIVE, %s (APPEAL and VOCATIVE verse lists hold "
    "15:30, EXTRACTED), and asks the addressees to strive with Paul in prayer, %s (INFERRED reading of the bytes). "
    "Onset, near side and C1: 15:30 is on the cal_no_onset list (EXTRACTED), and the row before closes on the "
    "arrival verb of 15:29, the end of the itinerary (INFERRED); that is not one of the closure kinds the device-onset "
    "rule names, since no citation end, doxology, amen, benediction or change of addressee stands at 15:29 "
    "(EXTRACTED from those families' verse lists), so the seam rests on the strategy's naming of 15:30 as a row "
    "candidate (EXTRACTED, strategy section 7) and goes to Fable (see unresolved items). An RP pilcrow stands at "
    "15:30 and informs only (EXTRACTED, pmarks_Rom.json). Interior: two purpose clauses, %s and %s, carry the "
    "content of the prayer (INFERRED); 15:31 and 15:32 are difference verses whose SBLGNT readings are named in "
    "device_notes (EXTRACTED). Close, near side: 15:33 is the peace benediction with amen (EXTRACTED), %s (PEACE_BENEDICTION "
    "and DOXOLOGY_AMEN verse lists hold 15:33, EXTRACTED). Close, far side: 16:1 opens the COMMENDATION formula, %s "
    "(EXTRACTED), on a new subject, Phoebe (INFERRED). This seam is the parent seam 15:33/16:1 (EXTRACTED, plan)."
    % (Q("rp", 15, 30, 0, 4), Q("rp", 15, 30, 16, 21), Q("rp", 15, 31, 0, 2), Q("rp", 15, 32, 0, 4),
       Q("rp", 15, 33, 0), Q("rp", 16, 1, 0, 4)),
    ["rp:Rom.15.30 (APPEAL formula with VOCATIVE %s; onset) (EXTRACTED)" % g("rp", 15, 30, 0, 4),
     "rp:Rom.15.29 (near side: the itinerary ends on %s; not a listed C1 closure) (INFERRED)" % g("rp", 15, 29, -1),
     "rp:Rom.15.33 (PEACE_BENEDICTION with amen %s; close) (EXTRACTED)" % g("rp", 15, 33, 0, 5),
     "rp:Rom.16.1 (COMMENDATION formula %s; far side of the close) (EXTRACTED)" % g("rp", 16, 1, 0, 4)],
    "One row 15:30-15:32 with 15:33 as its own one-verse benediction row: 15:33 holds the peace benediction and its "
    "amen and nothing else (EXTRACTED from the verse lists), and on my reading nothing else stands in the verse (INFERRED). Rejected because a "
    "benediction is a closing_candidate family, tested as the last verse of a unit and never as an opening "
    "(EXTRACTED, rom_device_inventory.json how_these_are_used), and the prayer request of 15:30-32 has no other close "
    "(INFERRED). The merge rival, one row 15:22-15:33, is rejected in W9-001 (INFERRED).",
    "closing appeal for prayer with peace benediction", "medium", P35, "closing_appeal",
    ["APPEAL (15:30)", "VOCATIVE (15:30)", "PEACE_BENEDICTION (15:33)", "DOXOLOGY_AMEN (15:33)",
     "COMMENDATION (16:1, far side)", "RP pilcrow at 15:30", "SBLGNT sign sites", "RP/SBLGNT difference verses"],
    "Mark disclosure set (EXTRACTED, pmarks_Rom.json): an RP pilcrow at 15:30, the front seam (EXTRACTED), with no interior pilcrow (EXTRACTED). 16:1, the verse after the row, carries no RP pilcrow "
    "(EXTRACTED). The WEB extract starts paragraphs at 15:30 and 16:1 (EXTRACTED), and no mark drives the seam (INFERRED). "
    + signs_line((15, 30), (15, 33)) + " " + diff_notes((15, 30), (15, 33))
    + " The amen at 15:33 is printed by both witnesses (EXTRACTED, DOXOLOGY_AMEN RP and SBLGNT verse lists). "
    "C1 is met here in form only: the closure named is a negative finding, and the seam's warrant is the strategy's "
    "row-candidate disposition plus the appeal formula itself (INFERRED); for Fable.",
    True)

# ---------------- W9-003 16:1-16:2 ----------------
row("Rom.16.1-Rom.16.2",
    "Onset, near side: 15:33 closes on the peace benediction with amen (PEACE_BENEDICTION and DOXOLOGY_AMEN verse "
    "lists hold 15:33, EXTRACTED). Onset, far side: 16:1 opens the COMMENDATION formula, %s (COMMENDATION verse list "
    "holds 16:1, EXTRACTED), naming a new subject and the purpose of the commendation (INFERRED). No RP pilcrow "
    "stands at 16:1 (EXTRACTED, pmarks_Rom.json). Interior: 16:2 states the requested reception with a purpose "
    "clause and grounds it with a gar clause, %s (INFERRED). Close, near side: the gar clause ends the commendation "
    "on Paul's own relation to her, %s (INFERRED). Close, far side: 16:3 opens the GREETING imperative, %s "
    "(GREETING verse list holds 16:3, EXTRACTED), a change of speech act from commending one person to directing "
    "greetings (INFERRED); an RP pilcrow stands at 16:3 and informs only (EXTRACTED). 16:1 and 16:2 are difference "
    "verses whose SBLGNT readings are named in device_notes (EXTRACTED)."
    % (Q("rp", 16, 1, 0, 4), Q("rp", 16, 2, 17, 20), Q("rp", 16, 2, -3), Q("rp", 16, 3, 0, 4)),
    ["rp:Rom.16.1 (COMMENDATION formula %s; onset) (EXTRACTED)" % g("rp", 16, 1, 0, 4),
     "rp:Rom.15.33 (near side: PEACE_BENEDICTION with amen) (EXTRACTED)",
     "rp:Rom.16.2 (close: the grounding gar clause %s) (INFERRED)" % g("rp", 16, 2, 17, 20),
     "rp:Rom.16.3 (far side: GREETING imperative %s) (EXTRACTED)" % g("rp", 16, 3, 0, 4)],
    "Joining 16:1-2 to the greetings as one row 16:1-16:16, on the ground that a commendation is part of the "
    "letter-closing sequence (INFERRED). Rejected because 16:1-2 is its own parent and a row never straddles the "
    "parent seam 16:2/16:3 (EXTRACTED, plan), and on the bytes the speech act changes at 16:3 from commendation to "
    "greeting imperatives (INFERRED).",
    "letter of commendation (epistolary)", "high", P36, "commendation",
    ["COMMENDATION (16:1)", "PEACE_BENEDICTION and DOXOLOGY_AMEN (15:33, near side)",
     "GREETING (16:3, far side)", "RP pilcrow at 16:3 (far side)", "SBLGNT sign sites",
     "RP/SBLGNT difference verses", "divided reception at 16:1-2"],
    "Mark disclosure set (EXTRACTED, pmarks_Rom.json): no RP pilcrow at 16:1 and none inside (EXTRACTED). An RP pilcrow stands at 16:3, "
    "the verse after the row (EXTRACTED). The WEB extract starts a paragraph at 16:1 and at 16:3, and carries a footnote mark "
    "at 16:1 (EXTRACTED), and neither drives the seam (INFERRED). "
    + signs_line((16, 1), (16, 2)) + " " + diff_notes((16, 1), (16, 2))
    + " Reception is divided on the service noun at 16:1 and on the patron noun %s at 16:2: some readings take "
    "them as titles of an office or a formal patronage and others as general terms of service and help (REPORTED as "
    "a divided reading in strategy section 8 rule 7), and because no reception source is staged the attribution to "
    "particular traditions is not available here (UNAVAILABLE). This row adjudicates neither reading and no seam rests on either (INFERRED)."
    % Q("rp", 16, 2, 20, 21),
    False)

# ---------------- W9-004 16:3-16:15 ----------------
row("Rom.16.3-Rom.16.15",
    "Onset, near side: 16:2 ends the commendation on its grounding gar clause (INFERRED) at the parent seam 16:2/16:3 "
    "(EXTRACTED, plan). Onset, far side: 16:3 opens the second-person GREETING imperative, %s (GREETING verse list "
    "holds 16:3, EXTRACTED); an RP pilcrow stands at 16:3 and informs only (EXTRACTED, pmarks_Rom.json). Interior: "
    "the same imperative heads or recurs in every verse from 16:5 to 16:15 (GREETING verse list holds 16:3 and 16:5 "
    "to 16:15, EXTRACTED), each with a named person or household and a short relation tag (INFERRED); 16:4 is a "
    "relative clause on Prisca and Aquila and carries a thanksgiving verb, %s, inside that clause, which opens "
    "nothing (INFERRED), and the formula hit is listed in rom_device_inventory.json (EXTRACTED) and its role here is my reading (INFERRED). Close, near side: "
    "16:15 ends the run of greetings to named persons with a group, %s (INFERRED). Close, far side: 16:16 changes "
    "the kind of greeting, to a reciprocal command, %s, and then a third-person greeting from the churches, %s "
    "(INFERRED from the RP bytes), the reciprocal phrase being the inventory's philema_hagion formula at 16:16 "
    "(EXTRACTED). Strategy section 6 names 16:16 as the place where the greeting changes kind (EXTRACTED). 16:5, 16:6, "
    "16:7, 16:8 and 16:14 are difference verses whose SBLGNT readings are named in device_notes (EXTRACTED). This "
    "row is 13 verses, above the expected two to eight: it is one unit because the single imperative formula runs "
    "unbroken and no text signal inside it changes the kind of greeting (INFERRED)."
    % (Q("rp", 16, 3, 0, 4), Q("rp", 16, 4, 12, 14), Q("rp", 16, 15, -5), Q("rp", 16, 16, 0, 5),
       Q("rp", 16, 16, 5)),
    ["rp:Rom.16.3 (GREETING imperative %s; onset) (EXTRACTED)" % g("rp", 16, 3, 0, 4),
     "rp:Rom.16.4 (thanksgiving_eucharisto formula hit %s inside a relative clause; row-internal) (EXTRACTED)"
     % g("rp", 16, 4, 12, 14),
     "rp:Rom.16.15 (close: last greeting to named persons) (INFERRED)",
     "rp:Rom.16.16 (far side: reciprocal command and third-person greeting %s) (EXTRACTED)" % g("rp", 16, 16, 0, 5)],
    "A row seam at 16:7/16:8: the greetings of 16:3-7 carry long relation clauses that tie the persons to Paul's own "
    "history (fellow workers, the first convert of a region, kin and fellow prisoners), while 16:8-15 carry short "
    "tags (INFERRED from the RP bytes). Rejected because the change is one of length and content, not of formula or "
    "speech act, and strategy section 6 warns that splitting the greeting run except where the kind of greeting "
    "changes is an over-split (EXTRACTED, strategy section 6). The merge rival, one row for the whole parent "
    "16:3-16:16, is weighed in W9-005 (INFERRED).",
    "greeting list (epistolary closing)", "medium", P37, "greeting_list",
    ["GREETING (16:3, 16:5-16:15)", "thanksgiving_eucharisto formula hit (16:4, row-internal)",
     "RP pilcrow at 16:3", "SBLGNT sign sites", "RP/SBLGNT difference verses", "divided reception at 16:7"],
    "Mark disclosure set (EXTRACTED, pmarks_Rom.json): an RP pilcrow at 16:3, the front seam, with no interior RP pilcrow and "
    "none at 16:16 (EXTRACTED). The WEB extract starts a paragraph at 16:3 only in this span and carries a footnote mark at "
    "16:14 (EXTRACTED), and neither drives a seam (INFERRED). "
    + signs_line((16, 3), (16, 15)) + " " + diff_notes((16, 3), (16, 15))
    + " The accusative name at 16:7 reads %s in RP and %s in SBLGNT (EXTRACTED); the accent decides whether "
    "the name is read as feminine or masculine, and the phrase %s is read by some as counting the pair among the "
    "apostles and by others as saying the apostles held them in esteem (REPORTED as a divided reading in strategy "
    "sections 7 and 8), and because no reception source is staged the attribution to particular traditions is not "
    "available here (UNAVAILABLE). This row adjudicates neither and no seam rests on it (INFERRED). The 13-verse length is answered in "
    "boundary_rationale (INFERRED)."
    % (Q("rp", 16, 7, 3, 4), Q("sbl", 16, 7, 3, 4), Q("rp", 16, 7, 12, 16)),
    False)

# ---------------- W9-005 16:16-16:16 ----------------
row("Rom.16.16-Rom.16.16",
    "One-verse row, justified: 16:16 is where the greeting changes kind (EXTRACTED, strategy section 6). Onset, near "
    "side: 16:15 ends the second-person greetings to named persons (INFERRED). Onset, far side: 16:16 opens a "
    "reciprocal command, %s (the inventory's philema_hagion formula, EXTRACTED), whose object is the addressees "
    "themselves rather than named third parties (INFERRED), and adds a third-person greeting sent by the churches, "
    "%s (greeting_aspazontai formula hit at 16:16, EXTRACTED). Close, near side: the churches' greeting ends the "
    "greeting run (INFERRED). Close, far side: 16:17 opens the APPEAL formula with VOCATIVE (EXTRACTED) at the parent "
    "seam 16:16/16:17 (EXTRACTED, plan). 16:16 is a difference verse and the SBLGNT reading is named in device_notes "
    "(EXTRACTED)." % (Q("rp", 16, 16, 0, 5), Q("rp", 16, 16, 5)),
    ["rp:Rom.16.16 (reciprocal command %s; onset of a new kind of greeting) (EXTRACTED)" % g("rp", 16, 16, 0, 5),
     "rp:Rom.16.15 (near side: last greeting to named persons) (INFERRED)",
     "rp:Rom.16.17 (far side: APPEAL formula with VOCATIVE %s) (EXTRACTED)" % g("rp", 16, 17, 0, 4)],
    "The merge rival: one row 16:3-16:16, the whole parent, since 16:16 still carries the same imperative verb as "
    "16:3-15 and the parent's far end is 16:16 (EXTRACTED, GREETING verse list and plan). This is a strong rival: "
    "a one-verse row other than a doxology, benediction or thesis is a review prompt (strategy section 6, "
    "EXTRACTED), and the reciprocal command can be read as the closing item of one greeting run (INFERRED). It is "
    "rejected only because the verse changes the object of the imperative and adds a third-person greeting, the "
    "change of kind that strategy section 6 names (INFERRED); hence medium_low.",
    "greeting (holy-kiss command and greeting from the churches)", "medium_low", P37, "greeting_list",
    ["GREETING (16:16)", "philema_hagion formula (16:16)", "greeting_aspazontai formula (16:16)",
     "APPEAL and VOCATIVE (16:17, far side)", "RP pilcrow at 16:17 (far side)", "SBLGNT sign sites",
     "RP/SBLGNT difference verses"],
    "Mark disclosure set (EXTRACTED, pmarks_Rom.json): no RP pilcrow at 16:16 (EXTRACTED). An RP pilcrow stands at 16:17, the verse "
    "after the row (EXTRACTED). The WEB extract starts a paragraph at 16:17 (EXTRACTED), and neither drives a seam (INFERRED). "
    + signs_line((16, 16), (16, 16)) + " " + diff_notes((16, 16), (16, 16))
    + " One-verse row: its justification is in boundary_rationale and its rival is held at medium_low (INFERRED).",
    True)

# ---------------- W9-006 16:17-16:20 ----------------
row("Rom.16.17-Rom.16.20",
    "Onset, far side: 16:17 opens the APPEAL formula with VOCATIVE, %s (APPEAL and VOCATIVE verse lists hold 16:17, "
    "EXTRACTED), on a new subject, a warning against those who cause divisions (INFERRED); an RP pilcrow stands at "
    "16:17 and informs only (EXTRACTED, pmarks_Rom.json). Onset, near side and C1: 16:17 is on the cal_no_onset list "
    "(EXTRACTED); the row before ends the greeting run at 16:16 (INFERRED), which is not one of the closure kinds the "
    "device-onset rule names, since no doxology, amen or benediction stands at 16:16 (EXTRACTED from those families' "
    "verse lists) and the addressees do not change (INFERRED); the parent seam 16:16/16:17 is the plan's, graded A "
    "on the appeal formula (EXTRACTED, strategy section 5). Interior: 16:18 grounds the warning with %s and 16:19 "
    "with %s (INFERRED). Close, near side: 16:20 holds the peace benediction, %s, and then the grace benediction, %s "
    "(PEACE_BENEDICTION and GRACE_BENEDICTION verse lists hold 16:20, EXTRACTED). Close, far side: 16:21 opens a "
    "third-person GREETING, %s (EXTRACTED), from Paul's companions, a change of speaker (INFERRED), at the parent "
    "seam 16:20/16:21 (EXTRACTED, plan). 16:17, 16:18 and 16:19 are difference verses whose SBLGNT readings are "
    "named in device_notes (EXTRACTED)."
    % (Q("rp", 16, 17, 0, 4), Q("rp", 16, 18, 0, 3), Q("rp", 16, 19, 0, 4), Q("rp", 16, 20, 0, 8),
       Q("rp", 16, 20, 14, 16), Q("rp", 16, 21, 0, 2)),
    ["rp:Rom.16.17 (APPEAL formula with VOCATIVE %s; onset) (EXTRACTED)" % g("rp", 16, 17, 0, 4),
     "rp:Rom.16.16 (near side: end of the greeting run; not a listed C1 closure) (INFERRED)",
     "rp:Rom.16.20 (PEACE_BENEDICTION and GRACE_BENEDICTION; close) (EXTRACTED)",
     "rp:Rom.16.21 (far side: third-person GREETING %s) (EXTRACTED)" % g("rp", 16, 21, 0, 2)],
    "A one-verse benediction row at 16:20, with 16:17-16:19 as the appeal row: strategy section 7 speaks of the "
    "16:20 row (EXTRACTED), and the verse holds benediction formulae (EXTRACTED). Rejected because 16:20 does not hold "
    "a benediction alone: its first clause is a future promise that the adversary will be crushed under the "
    "addressees' feet (INFERRED reading of the RP bytes), which answers the warning of 16:17-19, and a closing_"
    "candidate family is tested as the last verse of a unit, never as an opening (EXTRACTED, rom_device_inventory.json "
    "how_these_are_used). The grace clause after RP's mid-verse pilcrow cannot be split on the verse face (EXTRACTED, "
    "strategy section 7).",
    "closing warning (paraenetic appeal) with benedictions", "medium", P38, "closing_appeal",
    ["APPEAL (16:17)", "VOCATIVE (16:17)", "PEACE_BENEDICTION (16:20)", "GRACE_BENEDICTION (16:20)",
     "GREETING (16:21, far side)", "RP pilcrow at 16:17", "RP mid-verse pilcrow at 16:20", "SBLGNT sign sites",
     "RP/SBLGNT difference verses"],
    "Mark disclosure set (EXTRACTED, pmarks_Rom.json): an RP pilcrow at 16:17 (front seam), an RP mid-verse pilcrow "
    "inside 16:20 before the grace clause (interior), and an RP pilcrow at 16:21 (the verse after the row). The WEB "
    "extract starts paragraphs at 16:17 and 16:21 and carries a mid-verse start at 16:20 (EXTRACTED), and no mark drives "
    "a seam, so the 16:20 grace clause stays in this row (INFERRED). "
    + signs_line((16, 17), (16, 20)) + " " + diff_notes((16, 17), (16, 20))
    + " 16:20 is a sign site but not a difference verse (EXTRACTED, pmarks_Rom.json).",
    True)

# ---------------- W9-007 16:21-16:24 ----------------
row("Rom.16.21-Rom.16.24",
    "Onset, near side: 16:20 closes on the peace and grace benedictions (EXTRACTED, both verse lists hold 16:20). "
    "Onset, far side: 16:21 opens a third-person GREETING from Paul's companions, %s (GREETING verse list holds "
    "16:21, EXTRACTED), a change of speaker from Paul's own appeal (INFERRED); an RP pilcrow stands at 16:21 and "
    "informs only (EXTRACTED, pmarks_Rom.json). Interior: 16:22 shifts to the first person of the scribe, %s "
    "(greeting_aspazomai formula hit) (EXTRACTED), a change of voice on my reading (INFERRED), and 16:23 returns to the third "
    "person, %s (EXTRACTED). Close, near side: 16:24 is the grace benediction with amen (EXTRACTED), %s (GRACE_BENEDICTION and "
    "DOXOLOGY_AMEN verse lists hold 16:24, EXTRACTED). Close, far side: 16:24 is the last verse that every staged "
    "witness prints (EXTRACTED, strategy section 3 and pmarks_Rom.json web_empty_verse_markers); the WEB line after "
    "it is an empty marker that opens no verse, and this row cites nothing after 16:24 (EXTRACTED). 16:21 and 16:23 "
    "are difference verses whose SBLGNT readings are named in device_notes (EXTRACTED)."
    % (Q("rp", 16, 21, 0, 4), Q("rp", 16, 22, 0, 4), Q("rp", 16, 23, 0, 3), Q("rp", 16, 24, 0)),
    ["rp:Rom.16.21 (third-person GREETING %s; onset) (EXTRACTED)" % g("rp", 16, 21, 0, 2),
     "rp:Rom.16.20 (near side: PEACE_BENEDICTION and GRACE_BENEDICTION) (EXTRACTED)",
     "rp:Rom.16.22 (first-person greeting of the scribe %s; row-internal voice change) (INFERRED)"
     % g("rp", 16, 22, 0, 4),
     "rp:Rom.16.24 (GRACE_BENEDICTION with amen; close, the last verse every staged witness prints) (EXTRACTED)"],
    "A one-verse benediction row at 16:24, with 16:21-16:23 as the greeting row: 16:24 holds the grace benediction "
    "and its amen alone (EXTRACTED from the verse lists), and on my reading nothing else stands in it (INFERRED), which is the case strategy "
    "section 6 allows for a one-verse benediction row (EXTRACTED). Rejected because a closing_candidate family is "
    "tested as the last verse of a unit and never as an opening (EXTRACTED, rom_device_inventory.json "
    "how_these_are_used), and the companions' greetings have no other close (INFERRED). A second rival, a one-verse "
    "row at 16:22 for the scribe's first-person greeting, is rejected as an over-split: the voice changes but the "
    "greeting formula and the speech act do not (INFERRED).",
    "closing greetings from companions with grace benediction", "medium", P39, "greeting_list",
    ["GREETING (16:21, 16:22, 16:23)", "GRACE_BENEDICTION (16:24)", "DOXOLOGY_AMEN (16:24)",
     "PEACE_BENEDICTION and GRACE_BENEDICTION (16:20, near side)", "RP pilcrow at 16:21", "SBLGNT sign sites",
     "RP/SBLGNT difference verses", "WEB empty verse marker after 16:24"],
    "Mark disclosure set (EXTRACTED, pmarks_Rom.json): an RP pilcrow at 16:21, the front seam, with no interior pilcrow (EXTRACTED), "
    "and nothing follows 16:24 in RP or SBLGNT (EXTRACTED). The WEB extract starts a paragraph at 16:21 (EXTRACTED), and it drives "
    "nothing (INFERRED). " + signs_line((16, 21), (16, 24)) + " " + diff_notes((16, 21), (16, 24))
    + " SBLGNT prints 16:24 inside a critical-sign span with a further sign before its amen (EXTRACTED), %s, while RP prints it "
    "without signs (EXTRACTED bytes); 16:24 is a sign site, not a difference verse (EXTRACTED, pmarks_Rom.json), and "
    "the sign span is a disclosure object that moves no seam (strategy section 8 rule 6, EXTRACTED). The WEB extract "
    "carries an empty verse marker with a footnote after 16:24, and it is not a verse and is not cited here (EXTRACTED, "
    "pmarks_Rom.json web_empty_verse_markers). The closing doxology is rowed at P32 on the RP and WEB placement (EXTRACTED), and its "
    "other placements in other witnesses are cross-tradition metadata, unstaged (UNAVAILABLE)."
    % Q("sbl", 16, 24, 0),
    False)

TIERFIX = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)(?: for [^(),]*)?, ([^()]*)\)")

TW = r"(?:MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)"
PAREN = re.compile(r"\(([^()\"]*)\)")


def paren_fix(m):
    inner = m.group(1)
    tiers = re.findall(r"\b" + TW + r"\b", inner)
    if len(tiers) != 1 or inner.strip() == tiers[0]:
        return m.group(0)
    rest = re.sub(r"\s*,?\s*\b" + TW + r"\b\s*,?\s*", " ", inner).replace(";", ",").strip(" ,")
    return "(%s) (%s)" % (rest, tiers[0]) if rest else "(%s)" % tiers[0]


def fix(x):
    if isinstance(x, str):
        x = TIERFIX.sub(lambda m: "(%s%s) (%s)" % ("from " if re.match(r"(pmarks|book_strategy|strategy|plan|rom_)", m.group(2)) else "", m.group(2), m.group(1)), x)
        return PAREN.sub(paren_fix, x)
    if isinstance(x, list):
        return [fix(y) for y in x]
    return x

for r in rows:
    for k in list(r):
        if k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "boundary_evidence_refs"):
            r[k] = fix(r[k])
    r["observed_substrate_signals"] = [s + " (EXTRACTED)" for s in r["observed_substrate_signals"]]

for n, r in enumerate(rows, 1):
    r["decision_id"] = "W9-%03d" % n
    r["writer_decision_id"] = "W9-%d" % n
    r["chunk_index_in_book"] = n
with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    for r in rows:
        fh.write(json.dumps(r, ensure_ascii=False) + "\n")
print("wrote", len(rows), "rows to", OUT)
