import sys, json, importlib.util
TOOLS = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools"
spec = importlib.util.spec_from_file_location("rom_lib", TOOLS + r"\rom_lib.py")
rl = importlib.util.module_from_spec(spec); sys.modules["rom_lib"] = rl; spec.loader.exec_module(rl)
W = rl.load_witnesses()


def _s(face, c, v, i, j):
    line = W[face][(c, v)]
    q = " ".join(line.split(" ")[i:j + 1])
    q = q.rstrip(" .;·,")
    assert q in line, (face, c, v, i, j)
    return q


def R(c, v, i, j):
    return _s("rp", c, v, i, j)


def S(c, v, i, j):
    return _s("sbl", c, v, i, j)


ATTR = ("Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary (TRANSCRIBED). "
        "World English Bible (WEB) is the English face (TRANSCRIBED).")
OUT = sys.argv[1]

rows = []


def row(span, pc, ut, conf, frontier, lit, rat, refs, alt, sig, notes):
    rows.append(dict(span=span, parent_collection=pc, unit_type=ut, confidence=conf,
                     frontier_flag_considered=frontier, literature_type_guess=lit, boundary_rationale=rat,
                     boundary_evidence_refs=refs, strongest_rejected_alternative=alt,
                     observed_substrate_signals=sig, device_notes=notes))


P30 = "P30 (Receiving the weak: food and days)"
P31 = "P31 (No stumbling block)"
P32 = "P32 (Doxology (RP and WEB placement))"
P33 = "P33 (The strong bear with the weak; the catena)"
P34 = "P34 (Paul's ministry to the nations)"

# ---------------- W8-001 14:1-14:4
row("Rom.14.1-Rom.14.4", P30, "paraenesis", "medium", False,
    "Pauline paraenesis: a command to receive the weak, with an address to the one who judges",
    "Opening edge, near side: 13:14 ends the preceding exhortation with a prohibition, " + R(13, 14, 6, 13) +
    " (rp:Rom.13.14) (INFERRED), and belongs to the preceding parent (EXTRACTED); 13:14/14:1 is a parent seam graded B (EXTRACTED). "
    "Opening edge, far side: 14:1 names a new group as the object of the command, " + R(14, 1, 0, 5) +
    " (rp:Rom.14.1), joined by de (INFERRED); no RP pilcrow stands at 14:1 (EXTRACTED). "
    "Closing edge, near side: 14:4 turns to a second-person singular address of the one judging, " + R(14, 4, 0, 6) +
    " (rp:Rom.14.4), taking up the verb of 14:3, " + R(14, 3, 13, 14) + " (rp:Rom.14.3), and the verse answers its own "
    "question with the standing of the servant before his master (INFERRED); the question stays with its answer "
    "inside 14:4 (INFERRED). "
    "Closing edge, far side: 14:5 opens without a connective on the same correlative frame as 14:2, " + R(14, 5, 0, 3) +
    " (rp:Rom.14.5) beside " + R(14, 2, 0, 3) + " (rp:Rom.14.2), and moves the object from food to days (INFERRED). "
    "At 14:3 SBLGNT reads " + S(14, 3, 7, 10) + " (sbl:Rom.14.3) where RP reads " + R(14, 3, 7, 10) +
    " (rp:Rom.14.3) (EXTRACTED); at 14:4 SBLGNT reads " + S(14, 4, 15, 18) + " (sbl:Rom.14.4) where RP reads " + R(14, 4, 15, 19) +
    " (rp:Rom.14.4) (EXTRACTED); neither difference bears on either edge, which rest on wording both witnesses print (INFERRED).",
    ["rp:Rom.13.14 (prohibition ending the preceding exhortation; preceding parent, parent seam graded B) (EXTRACTED)",
     "rp:Rom.14.1 (new object group with de; no RP pilcrow) (EXTRACTED)",
     "rp:Rom.14.2 (correlative frame on food) (INFERRED)",
     "rp:Rom.14.3 (judging verb taken up in 14:4; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.4 (second-person singular address answered in the verse; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.5 (correlative frame resumed on days; SBLGNT sign site) (EXTRACTED)"],
    "One row for 14:1-14:9, with no edge at 14:4/14:5: 14:6 returns to eating beside days, and the lordship ground of "
    "14:7-9 answers the claim of 14:3 that God has received the eater, so the food subject runs past 14:4 (INFERRED). "
    "Rejected because 14:4 closes its own question with an answer and 14:5 restarts the correlative frame on a new "
    "object, a text signal on both sides (INFERRED).",
    ["paraenetic imperatives at 14:1 and 14:3 (INFERRED)",
     "second-person singular address at 14:4 (INFERRED; the APOSTROPHE family carries no verse here) (EXTRACTED)",
     "RP/SBLGNT difference verses 14:3, 14:4 (EXTRACTED)", "SBLGNT sign sites 14:3, 14:4 (EXTRACTED)",
     "no RP pilcrow at 14:1 or 14:5 (EXTRACTED)"],
    "SBLGNT sign sites in the span, as bare locations: 14:3, 14:4 (EXTRACTED). RP/SBLGNT difference verses in the "
    "span: 14:3, 14:4 (EXTRACTED). At 14:4 RP names God as the one able to make the servant stand, while SBLGNT prints "
    "a verb form and the noun for Lord inside signs (EXTRACTED); the master of the servant is a "
    "reading the row records and does not decide (INFERRED). 13:14 is itself an RP/SBLGNT difference verse "
    "(EXTRACTED), outside the span; SBLGNT opens it with the unelided adversative (EXTRACTED). " + ATTR)

# ---------------- W8-002 14:5-14:9
row("Rom.14.5-Rom.14.9", P30, "argument", "medium_low", True,
    "Pauline argument from the lordship of Christ over the living and the dead",
    "Opening edge, near side: 14:4 closes the opening address with its answer, " + R(14, 4, 15, 21) +
    " (rp:Rom.14.4) (INFERRED). Opening edge, far side: 14:5 restarts the correlative frame of 14:2 on a new object, "
    + R(14, 5, 0, 5) + " (rp:Rom.14.5), with a third-person imperative of full conviction (INFERRED). "
    "Closing edge, near side: 14:7-9 run a chain of gar clauses in the first person plural, " + R(14, 7, 0, 4) +
    " (rp:Rom.14.7), ending on the purpose clause of 14:9, " + R(14, 9, 10, 15) +
    " (rp:Rom.14.9), which grounds the lordship claim of 14:6 and 14:8 (INFERRED). "
    "Closing edge, far side: 14:10 turns from the first person plural back to a second-person singular address and "
    "to the judging and despising verbs of 14:3, " + R(14, 10, 0, 6) + " (rp:Rom.14.10) (INFERRED). "
    "The subject change at 14:5 is partial, since 14:6 takes up eating again beside days (INFERRED), which is why the "
    "row is held below medium (INFERRED). At 14:6 SBLGNT reads " + S(14, 6, 0, 5) + " (sbl:Rom.14.6) and lacks the clause "
    + R(14, 6, 6, 14) + " (rp:Rom.14.6) (EXTRACTED); at 14:9 SBLGNT reads " + S(14, 9, 3, 6) +
    " (sbl:Rom.14.9) where RP reads " + R(14, 9, 3, 9) + " (rp:Rom.14.9) (EXTRACTED). The closing edge rests on the "
    "purpose clause, which both witnesses print, and the opening edge on the day object, which both print (INFERRED).",
    ["rp:Rom.14.4 (answer closing the opening address; SBLGNT sign site) (INFERRED)",
     "rp:Rom.14.5 (correlative frame on days; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.6 (eating resumes beside days; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.7 (gar chain in the first person plural) (INFERRED)",
     "rp:Rom.14.8 (lordship of the living and the dying in the first person plural) (INFERRED)",
     "rp:Rom.14.9 (purpose clause on lordship over dead and living; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.10 (second-person singular address resumes; RP/SBLGNT difference verse) (EXTRACTED)"],
    "An edge at 14:6/14:7, giving 14:5-6 on days and food and 14:7-12 on lordship and judgment: 14:7 is a gar clause "
    "that grounds 14:6, a link across the candidate edge, so it opens no unit of its own (INFERRED). A second rival, "
    "one row 14:1-14:9, is recorded at 14:1-14:4 (INFERRED).",
    ["gar chain 14:7-9 (INFERRED)", "first person plural 14:7-9 (INFERRED)",
     "RP/SBLGNT difference verses 14:6, 14:9 (EXTRACTED)", "SBLGNT sign sites 14:5, 14:6, 14:9 (EXTRACTED)",
     "no device family hit in 14:5-14:9 (EXTRACTED)"],
    "SBLGNT sign sites in the span, as bare locations: 14:5, 14:6, 14:9 (EXTRACTED). RP/SBLGNT difference verses: "
    "14:6, 14:9 (EXTRACTED); 14:5 is a sign site and not a difference verse (EXTRACTED). The days of 14:5-6 are a "
    "divided reading in reception (REPORTED); their referent is not staged "
    "here (UNAVAILABLE), and the row adjudicates no reading and moves no edge on it (INFERRED). " + ATTR)

# ---------------- W8-003 14:10-14:12
row("Rom.14.10-Rom.14.12", P30, "diatribe_exchange", "medium_low", True,
    "Pauline address to the one who judges, grounded on a citation and closed by an inference",
    "Opening edge, near side: 14:9 ends the gar chain on " + R(14, 9, 10, 15) + " (rp:Rom.14.9) (INFERRED). "
    "Opening edge, far side: 14:10 is an addressee change from the first person plural to a second-person singular "
    "address with two questions, " + R(14, 10, 0, 6) + " (rp:Rom.14.10), answered by the judgment seat clause in the "
    "same verse (INFERRED). "
    "Closing edge, near side: the citation formula " + R(14, 11, 0, 1) + " (rp:Rom.14.11) (CITATION) (EXTRACTED) "
    "introduces the quotation that runs to the end of 14:11; the citation ends there, and the argument's own voice "
    "resumes at 14:12 with " + R(14, 12, 0, 3) + " (rp:Rom.14.12), the INFERENTIAL ara oun, which in this row is "
    "tested as a conclusion and read as one: it draws the account owed to God from the quoted bowing and confessing "
    "(INFERRED). SBLGNT reads " + S(14, 12, 0, 6) + " (sbl:Rom.14.12), with a bare ara and no dative after the verb "
    "(EXTRACTED); the ara oun family hit at 14:12 stands in RP and not in SBLGNT (EXTRACTED), and the concluding force "
    "is carried by ara in both witnesses (INFERRED). "
    "Closing edge, far side: 14:13 opens with a first-person plural hortatory, " + R(14, 13, 0, 3) +
    " (rp:Rom.14.13), which continues the judging of 14:10-12 on the same subject: evidence against the edge "
    "(INFERRED); the edge is the parent seam 14:12/14:13, graded B (EXTRACTED), and an RP pilcrow stands at 14:13 "
    "(EXTRACTED); it informs and decides nothing (INFERRED).",
    ["rp:Rom.14.9 (end of the gar chain; SBLGNT sign site; RP/SBLGNT difference verse) (INFERRED)",
     "rp:Rom.14.10 (addressee change to second-person singular; RP/SBLGNT difference verse; SBLGNT sign site) (INFERRED)",
     "rp:Rom.14.11 (CITATION formula gegraptai gar and legei kyrios; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.12 (INFERENTIAL ara oun in RP, not in SBLGNT; tested as a conclusion; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.13 (hortatory oun continuing the judging; RP pilcrow (EXTRACTED); parent seam graded B) (EXTRACTED)",
     "rp:Rom.14.1-Rom.14.23 (rival recorded in the book plan: one parent for 14:1-14:23) (REPORTED)"],
    "The rows 14:10-14:13, taking the hortatory of 14:13 as the conclusion of the judgment argument, together with "
    "the plan rival that holds 14:1-14:23 as one parent (REPORTED): the hortatory oun ties 14:13 to 14:10-12 "
    "(INFERRED). Rejected here because 14:12 already closes on an inference after the citation and 14:13 turns the "
    "judging verb to a new object, the stumbling block, " + R(14, 13, 4, 7) + " (rp:Rom.14.13) (INFERRED); the parent "
    "seam is a hard edge for this row (EXTRACTED).",
    ["addressee change at 14:10 (INFERRED)", "CITATION gegraptai_gar and legei_kyrios at 14:11 (EXTRACTED)",
     "INFERENTIAL ara_oun at 14:12, RP and not SBLGNT (EXTRACTED)",
     "RP/SBLGNT difference verses 14:10, 14:12 (EXTRACTED)", "SBLGNT sign sites 14:10, 14:11, 14:12 (EXTRACTED)",
     "RP pilcrow at 14:13 on the far side (EXTRACTED)"],
    "SBLGNT sign sites in the span, as bare locations: 14:10, 14:11, 14:12 (EXTRACTED). RP/SBLGNT difference verses: "
    "14:10, 14:12 (EXTRACTED). At 14:10 SBLGNT reads " + S(14, 10, 18, 21) + " (sbl:Rom.14.10) where RP reads "
    + R(14, 10, 18, 21) + " (rp:Rom.14.10) (EXTRACTED); the owner of the judgment seat moves no edge (INFERRED). "
    "Voice extent: the quotation of 14:11 runs from the oath formula to the end of the verse in both witnesses "
    "(INFERRED); its scriptural source wording is not staged (UNAVAILABLE). 14:12 stands in the plan's device-onset "
    "list, and here it closes rather than opens (INFERRED). " + ATTR)

# ---------------- W8-004 14:13-14:19
row("Rom.14.13-Rom.14.19", P31, "paraenesis", "medium_low", True,
    "Pauline paraenesis against putting a stumbling block before a brother",
    "Opening edge, near side: 14:12 concludes the judgment argument with an inference, " + R(14, 12, 0, 3) +
    " (rp:Rom.14.12), where SBLGNT reads a bare " + S(14, 12, 0, 0) + " (sbl:Rom.14.12) (EXTRACTED). "
    "Opening edge, far side: 14:13 turns the verb of judging to a new object, " + R(14, 13, 4, 15) +
    " (rp:Rom.14.13) (INFERRED); the hortatory oun is a link back to 14:10-12 and is recorded as evidence against the "
    "edge (INFERRED); an RP pilcrow stands at 14:13 (EXTRACTED) and informs only. "
    "Closing edge, near side: 14:19 opens with the INFERENTIAL ara oun (EXTRACTED, in both witnesses), "
    + R(14, 19, 0, 5) + " (rp:Rom.14.19), which, tested as a conclusion first, draws the peace of 14:17 and the "
    "upbuilding of one another into a first-person plural hortatory that answers the hortatory of 14:13 (INFERRED). "
    "Closing edge, far side: 14:20 opens without a connective on a prohibition, " + R(14, 20, 0, 7) +
    " (rp:Rom.14.20), and restates the principle of 14:14 as " + R(14, 20, 8, 10) + " (rp:Rom.14.20), the start of a "
    "second cycle on the same case (INFERRED). "
    "At 14:15 SBLGNT reads " + S(14, 15, 0, 1) + " (sbl:Rom.14.15) where RP reads " + R(14, 15, 0, 1) +
    " (rp:Rom.14.15) (EXTRACTED): in SBLGNT 14:15 grounds 14:14, in RP it turns against it; both readings lie inside "
    "the row and move no edge (INFERRED).",
    ["rp:Rom.14.1-Rom.14.23 (rival recorded in the book plan: one parent for 14:1-14:23) (REPORTED)",
     "rp:Rom.14.12 (ara oun conclusion before the edge; SBLGNT reads bare ara) (EXTRACTED)",
     "rp:Rom.14.13 (hortatory oun; new object of judging; RP pilcrow (EXTRACTED); parent seam graded B) (EXTRACTED)",
     "rp:Rom.14.14 (first-person statement of principle; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.15 (connective differs; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.17 (gar ground naming peace) (INFERRED)",
     "rp:Rom.14.18 (RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.19 (INFERENTIAL ara oun tested as a conclusion) (EXTRACTED)",
     "rp:Rom.14.20 (asyndetic prohibition restating the principle) (INFERRED)"],
    "Rows 14:13-14:18 and 14:19-14:23, taking ara oun at 14:19 as the onset of a new exhortation: rejected because no "
    "closure of the kinds the device-onset list asks for (a me genoito answer, an ended citation, a doxology, an amen, "
    "a benediction or an addressee change) stands at 14:18 no closing family hits at 14:18 (EXTRACTED), and because the "
    "verse reads as a conclusion of 14:17-18 (INFERRED). The plan rival 14:1-14:23 as one parent is recorded at "
    "14:10-14:12 (REPORTED).",
    ["hortatory first person plural at 14:13 and 14:19 (INFERRED)", "INFERENTIAL ara_oun at 14:19 (EXTRACTED)",
     "RP pilcrow at 14:13 (EXTRACTED)", "RP/SBLGNT difference verses 14:14, 14:15, 14:18 (EXTRACTED)",
     "SBLGNT sign sites 14:14, 14:15, 14:18 (EXTRACTED)"],
    "SBLGNT sign sites in the span, as bare locations: 14:14, 14:15, 14:18 (EXTRACTED). RP/SBLGNT difference verses: "
    "14:14, 14:15, 14:18 (EXTRACTED). At 14:14 SBLGNT reads " + S(14, 14, 9, 10) + " (sbl:Rom.14.14) where RP reads "
    + R(14, 14, 9, 10) + " (rp:Rom.14.14) (EXTRACTED); at 14:18 SBLGNT reads " + S(14, 18, 2, 3) +
    " (sbl:Rom.14.18) where RP reads " + R(14, 18, 2, 3) + " (rp:Rom.14.18) (EXTRACTED); neither bears on an edge "
    "(INFERRED). 14:14 carries a divided reading in reception (REPORTED); its "
    "readings are not staged (UNAVAILABLE) and the row adjudicates no reading (INFERRED). 14:19 stands in the plan's "
    "device-onset list and here closes rather than opens (INFERRED). " + ATTR)

# ---------------- W8-005 14:20-14:23
row("Rom.14.20-Rom.14.23", P31, "paraenesis", "medium_low", True,
    "Pauline paraenesis in prohibitions and maxims on eating and faith",
    "Opening edge, near side: 14:19 concludes the preceding exhortation with ara oun, " + R(14, 19, 0, 5) +
    " (rp:Rom.14.19) (INFERRED). Opening edge, far side: 14:20 opens without a connective on a prohibition, "
    + R(14, 20, 0, 7) + " (rp:Rom.14.20), echoing the prohibition of 14:15 and restating the principle of 14:14 "
    "(INFERRED). "
    "Closing edge, near side: 14:23 ends on a general maxim, " + R(14, 23, 10, 17) + " (rp:Rom.14.23) (INFERRED); "
    "14:23 is an SBLGNT sign site, not a difference verse (EXTRACTED). "
    "Closing edge, far side: 14:24 opens the doxology formula " + R(14, 24, 0, 4) +
    " (rp:Rom.14.24) (DOXOLOGY family to_de_dynameno) (EXTRACTED), and an RP pilcrow stands at 14:24 (EXTRACTED), "
    "which informs and decides nothing; the edge is the parent seam 14:23/14:24, graded B (EXTRACTED). SBLGNT prints "
    "no 14:24 (EXTRACTED); its chapter 14 ends at 14:23 (EXTRACTED). "
    "Inside the row, 14:22 turns to a second-person singular address (INFERRED); RP prints it as a question, " + R(14, 22, 0, 2) +
    " (rp:Rom.14.22), while SBLGNT reads " + S(14, 22, 0, 3) + " (sbl:Rom.14.22) as a relative clause (EXTRACTED); "
    "14:22 is in neither the DIATRIBE_QUESTION family nor the question sweep (EXTRACTED), and the row rests no edge on "
    "the question form (INFERRED).",
    ["rp:Rom.14.19 (ara oun conclusion before the edge) (EXTRACTED)",
     "rp:Rom.14.20 (asyndetic prohibition) (INFERRED)",
     "rp:Rom.14.21 (maxim on meat and wine; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.22 (second-person address; question in RP, relative clause in SBLGNT; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.23 (closing maxim; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.14.24 (WEB 14:24) (DOXOLOGY to_de_dynameno on the far side; RP pilcrow (EXTRACTED); parent seam graded B; SBLGNT prints no such verse) (EXTRACTED)"],
    "Rows 14:19-14:23 (ara oun as onset) and, inside the row, an edge at 14:21/14:22 at the second-person address: the "
    "first is rejected at 14:13-14:19 (INFERRED); the second because 14:22-23 pair the blessed one who does not judge himself "
    "with the doubter who stands condemned when eating (INFERRED), which continues the eating case of 14:20-21 (INFERRED).",
    ["asyndetic prohibition at 14:20 (INFERRED)", "maxims at 14:21 and 14:23 (INFERRED)",
     "RP/SBLGNT difference verse 14:22 (EXTRACTED)", "SBLGNT sign sites 14:21, 14:22, 14:23 (EXTRACTED)",
     "DOXOLOGY to_de_dynameno and RP pilcrow at 14:24 on the far side (EXTRACTED)"],
    "SBLGNT sign sites in the span, as bare locations: 14:21, 14:22, 14:23 (EXTRACTED). RP/SBLGNT difference verse: "
    "14:22 (EXTRACTED). Rival voice reading: 14:22 can be read as an objector's claim or as Paul's own address (INFERRED); the "
    "row records both and decides neither (INFERRED). " + ATTR)

# ---------------- W8-006 14:24-14:26
row("Rom.14.24-Rom.14.26", P32, "doxology", "high", True,
    "Closing doxology to the God able to establish, ending on amen",
    "Opening edge, near side: 14:23 ends on the maxim " + R(14, 23, 10, 17) + " (rp:Rom.14.23) (INFERRED). "
    "Opening edge, far side: 14:24 opens the doxology formula " + R(14, 24, 0, 4) + " (rp:Rom.14.24) (DOXOLOGY "
    "to_de_dynameno) (EXTRACTED); an RP pilcrow stands at 14:24 (EXTRACTED) and informs only; parent seam graded B "
    "(EXTRACTED). "
    "Closing edge, near side: 14:26 names the addressee of praise, " + R(14, 26, 0, 2) + " (rp:Rom.14.26) (DOXOLOGY "
    "mono_sopho_theo) (EXTRACTED), and ends " + R(14, 26, 6, 12) + " (rp:Rom.14.26) (DOXOLOGY ho_he_doxa and "
    "DOXOLOGY_AMEN) (EXTRACTED). "
    "Closing edge, far side: 15:1 resumes the strong and weak subject of 14:1-23, " + R(15, 1, 0, 4) +
    " (rp:Rom.15.1) (INFERRED); the parent seam 14:26/15:1 is graded A (EXTRACTED). "
    "The three verses are one sentence held by the dative participle of 14:24 until its relative doxology and amen "
    "(INFERRED), so no inner edge is possible. SBLGNT prints no such verse at this place and none of 14:24-26 "
    "anywhere (EXTRACTED); the row quotes RP and is absent from SBLGNT (EXTRACTED).",
    ["rp:Rom.14.23 (closing maxim on the near side) (INFERRED)",
     "rp:Rom.14.24 (WEB 14:24) (DOXOLOGY to_de_dynameno; RP pilcrow (EXTRACTED); SBLGNT prints no such verse) (EXTRACTED)",
     "rp:Rom.14.25 (WEB 14:25) (continuation of the participle phrase; SBLGNT prints no such verse) (INFERRED)",
     "rp:Rom.14.26 (WEB 14:26) (DOXOLOGY mono_sopho_theo and ho_he_doxa; DOXOLOGY_AMEN; WEB footnote verse; SBLGNT prints no such verse) (EXTRACTED)",
     "rp:Rom.15.1 (strong and weak subject resumed on the far side; parent seam graded A) (INFERRED)"],
    "Joining 14:24-14:26 to 14:13-14:23 as the close of the preceding parent, since 15:1 resumes the subject of chapter 14 and the "
    "doxology stands between two halves of one subject (INFERRED): rejected because the doxology formula and its amen "
    "are a closed unit of their own (EXTRACTED) and the textual placement question is metadata that moves no edge "
    "(INFERRED).",
    ["DOXOLOGY to_de_dynameno at 14:24 (EXTRACTED)", "DOXOLOGY mono_sopho_theo and ho_he_doxa at 14:26 (EXTRACTED)",
     "DOXOLOGY_AMEN at 14:26 (EXTRACTED)", "RP pilcrow at 14:24 (EXTRACTED)",
     "WEB footnote at 14:26 (EXTRACTED)", "SBLGNT absence of 14:24, 14:25, 14:26 (EXTRACTED)"],
    "Disclosure: SBLGNT prints no such verse at this place (EXTRACTED); the staged SBLGNT text is absent at 14:24, 14:25 and "
    "14:26 and prints the doxology nowhere (EXTRACTED). The WEB carries an empty verse marker after 16:24 whose "
    "footnote, as reported in the doxology note of the marks file, says the Textus Receptus places these verses at "
    "the end of the letter (REPORTED); the footnote text itself is not in the cleaned extract (UNAVAILABLE). Other "
    "placements of the doxology in other witnesses and editions are cross-tradition metadata, stated here in prose "
    "and never used as evidence for or against an edge (INFERRED). No SBLGNT sign site and no RP/SBLGNT difference "
    "verse lies in the span, because SBLGNT prints none of it (EXTRACTED). The row is graded on its device evidence, "
    "not on its textual status (INFERRED). " + ATTR)

# ---------------- W8-007 15:1-15:6
row("Rom.15.1-Rom.15.6", P33, "paraenesis", "medium_low", True,
    "Pauline paraenesis to the strong, grounded on Christ's example and a citation, closed by a wish-prayer",
    "Opening edge, near side: 14:26 closes the doxology on " + R(14, 26, 12, 12) + " (rp:Rom.14.26) (DOXOLOGY_AMEN) "
    "(EXTRACTED). Opening edge, far side: 15:1 states the obligation of the strong in the first person plural, "
    + R(15, 1, 0, 9) + " (rp:Rom.15.1) (INFERRED); no RP pilcrow stands at 15:1 (EXTRACTED). "
    "Inside the row, the citation formula of 15:3, " + R(15, 3, 8, 9) + " (rp:Rom.15.3) (CITATION kathos_gegraptai, "
    "EXTRACTED), introduces a quotation that ends with 15:3, and the argument's voice resumes at 15:4 with " +
    R(15, 4, 0, 2) + " (rp:Rom.15.4), a comment on what was written (INFERRED); the citation stays with the argument "
    "it serves (INFERRED). "
    "Closing edge, near side: 15:5-6 are a wish addressed to God, " + R(15, 5, 0, 9) + " (rp:Rom.15.5), whose purpose "
    "clause ends on glorifying God, " + R(15, 6, 5, 9) + " (rp:Rom.15.6) (INFERRED), the optative being a grammatical "
    "label with no morphology layer staged (INFERRED); the wish takes up the endurance and encouragement nouns of 15:4 "
    "(INFERRED) and belongs to no device family (EXTRACTED). "
    "Closing edge, far side: 15:7 opens with dio and repeats the imperative of 14:1, " + R(15, 7, 0, 2) +
    " (rp:Rom.15.7) beside " + R(14, 1, 5, 5) + " (rp:Rom.14.1) (INFERRED); dio at 15:7 is a verse-head inferential "
    "outside the device families (REPORTED). "
    "At 15:3 SBLGNT reads " + S(15, 3, 10, 15) + " (sbl:Rom.15.3) where RP reads " + R(15, 3, 10, 15) +
    " (rp:Rom.15.3) (EXTRACTED); at 15:4 SBLGNT reads " + S(15, 4, 3, 7) + " (sbl:Rom.15.4) where RP reads " +
    R(15, 4, 3, 7) + " (rp:Rom.15.4) (EXTRACTED); neither bears on an edge (INFERRED).",
    ["rp:Rom.14.26 (WEB 14:26) (DOXOLOGY_AMEN on the near side) (EXTRACTED)",
     "rp:Rom.15.1 (obligation of the strong; no RP pilcrow (EXTRACTED); parent seam graded A) (EXTRACTED)",
     "rp:Rom.15.3 (CITATION kathos_gegraptai; RP/SBLGNT difference verse) (EXTRACTED)",
     "rp:Rom.15.4 (comment on scripture; the argument's voice resumes; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.15.5 (wish-prayer; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.15.6 (purpose clause ending on glorifying God) (INFERRED)",
     "rp:Rom.15.7 (dio with the imperative of 14:1; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)"],
    "Rows 15:1-15:7 and 15:8-15:13, taking 15:7 as the conclusion of 15:1-6: the glory phrase of 15:7 takes up the "
    "glorifying of 15:6 (INFERRED), and dio is tested first as a conclusion. Rejected because the wish of 15:5-6 "
    "already closes, and 15:7 restates the opening command of 14:1, which reads as the head of a final step whose "
    "comparison with Christ is expounded by 15:8-9a (INFERRED). A second rival, 15:1-15:4 and 15:5-15:6 with the wish "
    "alone, is rejected because the wish takes up the nouns of 15:4 (INFERRED).",
    ["DOXOLOGY_AMEN at 14:26 on the near side (EXTRACTED)", "CITATION kathos_gegraptai at 15:3 (EXTRACTED)",
     "wish-prayer at 15:5-6, outside the families (INFERRED)", "RP/SBLGNT difference verses 15:3, 15:4 (EXTRACTED)",
     "SBLGNT sign sites 15:4, 15:5 (EXTRACTED)", "no RP pilcrow at 15:1 or 15:7 (EXTRACTED)"],
    "SBLGNT sign sites in the span, as bare locations: 15:4, 15:5 (EXTRACTED). RP/SBLGNT difference verses: 15:3, "
    "15:4 (EXTRACTED). Voice extent: the quotation in 15:3 runs from the plural reproaches to the end of the verse "
    "(INFERRED); its scriptural source wording is not staged (UNAVAILABLE). The 15:6/15:7 edge lies in a region the "
    "book plan expects to be uncertain (REPORTED). " + ATTR)

# ---------------- W8-008 15:7-15:13
row("Rom.15.7-Rom.15.13", P33, "scripture_catena", "medium_low", True,
    "Pauline command and christological statement supported by a catena of quotations, closed by a wish-prayer",
    "Opening edge, near side: the wish of 15:5-6 closes the preceding exhortation on " + R(15, 6, 5, 9) +
    " (rp:Rom.15.6) (INFERRED). Opening edge, far side: 15:7 opens with dio and the command of 14:1, " +
    R(15, 7, 0, 7) + " (rp:Rom.15.7) (INFERRED); tested first as a conclusion, the verse also concludes the whole "
    "discussion from 14:1 by repeating its imperative, an inclusio (INFERRED), and its comparison with Christ is taken "
    "up by " + R(15, 8, 0, 5) + " (rp:Rom.15.8), so 15:7-9a forms one statement that the quotations support "
    "(INFERRED). "
    "Closing edge, near side: the catena opens on the formula of 15:9, " + R(15, 9, 8, 9) + " (rp:Rom.15.9) "
    "(CITATION kathos_gegraptai) (EXTRACTED), continues with " + R(15, 10, 0, 2) + " (rp:Rom.15.10) and " +
    R(15, 11, 0, 1) + " (rp:Rom.15.11) (sweep citation forms) (REPORTED), and with " + R(15, 12, 0, 3) +
    " (rp:Rom.15.12) (CITATION esaias_legei_krazei) (EXTRACTED); the catena ends at 15:12 on " + R(15, 12, 14, 17) +
    " (rp:Rom.15.12), and the argument's voice resumes at 15:13 in a wish benediction, " + R(15, 13, 0, 6) +
    " (rp:Rom.15.13), whose noun of hope takes up the verb of hoping that ends the catena (INFERRED). "
    "Closing edge, far side: 15:14 turns to the addressees with a vocative and a first-person statement, " +
    R(15, 14, 0, 3) + " (rp:Rom.15.14) (VOCATIVE adelphoi_mou) (EXTRACTED); an RP pilcrow stands at 15:14 (EXTRACTED) "
    "and informs only; parent seam graded A (EXTRACTED). "
    "At 15:8 SBLGNT reads " + S(15, 8, 0, 2) + " (sbl:Rom.15.8) where RP reads " + R(15, 8, 0, 3) +
    " (rp:Rom.15.8) (EXTRACTED): with gar the statement explains 15:7 and binds the two verses more tightly, with de "
    "it can be read as a fresh step; the row keeps 15:7 and 15:8 together in both readings (INFERRED).",
    ["rp:Rom.15.6 (wish-prayer closing the preceding exhortation) (INFERRED)",
     "rp:Rom.15.7 (dio with the command of 14:1; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.15.8 (statement on Christ; connective differs; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.15.9 (CITATION kathos_gegraptai opening the catena; INFERENTIAL dia touto inside the quotation; RP/SBLGNT difference verse) (EXTRACTED)",
     "rp:Rom.15.10 (citation form kai palin legei; sweep form) (REPORTED)",
     "rp:Rom.15.11 (citation form kai palin; sweep form; RP/SBLGNT difference verse; SBLGNT sign site) (REPORTED)",
     "rp:Rom.15.12 (CITATION esaias_legei_krazei; the catena ends) (EXTRACTED)",
     "rp:Rom.15.13 (wish benediction; the argument's voice resumes) (INFERRED)",
     "rp:Rom.15.14 (VOCATIVE adelphoi_mou on the far side; RP pilcrow (EXTRACTED); parent seam graded A) (EXTRACTED)"],
    "An edge at 15:7/15:8, closing 15:1-15:7 on the dio command and opening 15:8-15:13 on " + R(15, 8, 0, 1) +
    " (rp:Rom.15.8): rejected because SBLGNT reads gar there (EXTRACTED) and in RP the statement of 15:8 expounds the "
    "comparison clause of 15:7 (INFERRED). A second rival makes 15:13 a one-verse benediction row: rejected because "
    "the wish of 15:5-6 stays inside its row, and 15:13 is tied to the catena by the hope word link (INFERRED).",
    ["CITATION kathos_gegraptai at 15:9 and esaias_legei_krazei at 15:12 (EXTRACTED)",
     "sweep citation forms at 15:10 and 15:11 (REPORTED)",
     "INFERENTIAL dia_touto at 15:9, inside the quoted text (EXTRACTED)",
     "wish-prayer at 15:13, outside the families (INFERRED)",
     "RP/SBLGNT difference verses 15:7, 15:8, 15:9, 15:11 (EXTRACTED)",
     "SBLGNT sign sites 15:7, 15:8, 15:11 (EXTRACTED)", "RP pilcrow at 15:14 on the far side (EXTRACTED)"],
    "SBLGNT sign sites in the span, as bare locations: 15:7, 15:8, 15:11 (EXTRACTED). RP/SBLGNT difference verses: "
    "15:7, 15:8, 15:9, 15:11 (EXTRACTED). At 15:7 SBLGNT reads " + S(15, 7, 9, 12) + " (sbl:Rom.15.7) where RP reads "
    + R(15, 7, 9, 11) + " (rp:Rom.15.7) (EXTRACTED). At 15:9 SBLGNT reads the dative plural without the final nu "
    "(sbl:Rom.15.9) (EXTRACTED). At 15:11 SBLGNT reads " + S(15, 11, 2, 7) + " (sbl:Rom.15.11) where RP reads " +
    R(15, 11, 2, 7) + " (rp:Rom.15.11) (EXTRACTED). The INFERENTIAL dia touto hit at 15:9, " + R(15, 9, 10, 12) +
    " (rp:Rom.15.9), is the quotation's own connective and not the argument's (INFERRED); 15:9 stands in the plan's "
    "device-onset list and opens nothing here, since it continues the infinitive construction of 15:8 (INFERRED). "
    "Voice extent: each quotation runs from its formula to the end of its verse, and the end of the catena at 15:12 "
    "is where the argument's own voice resumes (INFERRED); the scriptural source wording is not staged (UNAVAILABLE). "
    + ATTR)

# ---------------- W8-009 15:14-15:21
row("Rom.15.14-Rom.15.21", P34, "apostolic_statement", "medium", True,
    "Pauline statement on his writing and his ministry to the nations, closed by a citation",
    "Opening edge, near side: 15:13 closes the preceding parent on a wish benediction, " + R(15, 13, 0, 6) + " (rp:Rom.15.13) "
    "(INFERRED). Opening edge, far side: 15:14 turns from the wish to Paul's own address to the readers, " +
    R(15, 14, 0, 8) + " (rp:Rom.15.14) (VOCATIVE adelphoi_mou) (EXTRACTED), with a change of subject to his confidence "
    "about them and his reason for writing (INFERRED); an RP pilcrow stands at 15:14 (EXTRACTED) and informs only; "
    "parent seam graded A (EXTRACTED). "
    "Closing edge, near side: 15:20 states the aim of preaching where Christ was not named, and 15:21 grounds it with "
    + R(15, 21, 0, 2) + " (rp:Rom.15.21) (CITATION kathos_gegraptai) (EXTRACTED); the citation ends with 15:21 "
    "(INFERRED). "
    "Closing edge, far side: 15:22 opens " + R(15, 22, 0, 2) + " (rp:Rom.15.22), a dio kai that ties the hindrance to "
    "15:20-21 and is recorded as evidence against the edge (INFERRED), and turns to travel with " + R(15, 22, 5, 8) +
    " (rp:Rom.15.22) (TRAVEL travel_elthein_pros_hymas) (EXTRACTED); an RP pilcrow stands at 15:22 (EXTRACTED) and "
    "informs only; parent seam graded B (EXTRACTED). "
    "Inside the row, 15:15 carries a second vocative in RP, " + R(15, 15, 0, 4) + " (rp:Rom.15.15), while SBLGNT reads "
    + S(15, 15, 0, 5) + " (sbl:Rom.15.15) with no vocative (EXTRACTED); 15:15 stands in the plan's device-onset list, "
    "and no row opens there because 15:14 holds no closure of the listed kinds (INFERRED). At 15:14 SBLGNT reads " +
    S(15, 14, 18, 21) + " (sbl:Rom.15.14) where RP reads " + R(15, 14, 18, 21) + " (rp:Rom.15.14) (EXTRACTED); the "
    "onset words both witnesses print (EXTRACTED).",
    ["rp:Rom.15.13 (wish benediction closing the preceding parent) (INFERRED)",
     "rp:Rom.15.14 (VOCATIVE adelphoi_mou with a first-person statement; RP pilcrow (EXTRACTED); RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.15.15 (vocative in RP, not in SBLGNT; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.15.16 (priestly service to the nations; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.15.17 (inferential oun on the boast; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.15.18 (gar grounding the boast; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.15.19 (signs and the extent of the preaching; RP/SBLGNT difference verse; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.15.20 (aim of preaching; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.15.21 (CITATION kathos_gegraptai; the citation ends; SBLGNT sign site) (EXTRACTED)",
     "rp:Rom.15.22 (dio kai and TRAVEL travel_elthein_pros_hymas on the far side; RP pilcrow (EXTRACTED); parent seam graded B) (EXTRACTED)"],
    "Rows 15:14-15:16 and 15:17-15:21, with an edge before " + R(15, 17, 0, 2) + " (rp:Rom.15.17): rejected because "
    "the boast of 15:17 rests on the grace and priestly service of 15:15-16 and is grounded by the gar of 15:18, so "
    "the oun reads as a step inside one statement (INFERRED). The plan rival that draws the outer edge at 15:13 is recorded "
    "(REPORTED) and moves no edge of this row.",
    ["VOCATIVE adelphoi_mou at 15:14 and adelphoi at 15:15, the second in RP and not SBLGNT (EXTRACTED)",
     "CITATION kathos_gegraptai at 15:21 (EXTRACTED)", "TRAVEL at 15:22 on the far side (EXTRACTED)",
     "RP pilcrows at 15:14 and 15:22 (EXTRACTED)",
     "RP/SBLGNT difference verses 15:14, 15:15, 15:16, 15:17, 15:18, 15:19 (EXTRACTED)",
     "SBLGNT sign sites 15:14, 15:15, 15:16, 15:17, 15:18, 15:19, 15:20, 15:21 (EXTRACTED)"],
    "SBLGNT sign sites in the span, as bare locations: 15:14, 15:15, 15:16, 15:17, 15:18, 15:19, 15:20, 15:21 "
    "(EXTRACTED). RP/SBLGNT difference verses: 15:14, 15:15, 15:16, 15:17, 15:18, 15:19 (EXTRACTED). At 15:16 SBLGNT "
    "reads the name order reversed inside signs (sbl:Rom.15.16) (EXTRACTED); at 15:17 SBLGNT reads " +
    S(15, 17, 0, 3) + " (sbl:Rom.15.17) where RP reads " + R(15, 17, 0, 2) + " (rp:Rom.15.17) (EXTRACTED); at 15:18 "
    "SBLGNT reads the verb and object in the other order inside signs (sbl:Rom.15.18) (EXTRACTED); at 15:19 SBLGNT "
    "reads the noun for Spirit with no genitive of God (sbl:Rom.15.19) (EXTRACTED). None of these bears on an edge "
    "(INFERRED). Voice extent: the quotation in 15:21 runs from the relative clause to the end of the verse "
    "(INFERRED); its scriptural source wording is not staged (UNAVAILABLE). The row is eight verses, one statement "
    "from the confidence of 15:14 to the citation of 15:21 (INFERRED). " + ATTR)

out = []
for n, r in enumerate(rows, 1):
    d = {"decision_id": "W8-%03d" % n, "book": "Rom", "model_id": "M8_fable", "chunk_index_in_book": n,
         "span": r["span"], "boundary_rationale": r["boundary_rationale"],
         "boundary_evidence_refs": r["boundary_evidence_refs"],
         "strongest_rejected_alternative": r["strongest_rejected_alternative"],
         "literature_type_guess": r["literature_type_guess"], "confidence": r["confidence"],
         "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": True,
         "frontier_flag_considered": r["frontier_flag_considered"], "non_authorizing": True,
         "review_status": "pending", "parent_collection": r["parent_collection"], "unit_type": r["unit_type"],
         "writer_part": "W8", "writer_decision_id": "W8-%d" % n, "writer_attempt_id": "rom_writer_W8_a1",
         "observed_substrate_signals": r["observed_substrate_signals"], "device_notes": r["device_notes"],
         "language": "G"}
    out.append(json.dumps(d, ensure_ascii=False))
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("wrote", len(out))
