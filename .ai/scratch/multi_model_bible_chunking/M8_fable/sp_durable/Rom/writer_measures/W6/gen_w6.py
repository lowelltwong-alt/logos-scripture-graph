"""Generate W6 candidate rows (Romans 9:30-11:32). Every Greek string is sliced by word index from the pinned
witness files (never typed). Writes work/W6_rows.work.jsonl (LF only). Run with python -B, PYTHONDONTWRITEBYTECODE=1."""
import json, sys, os, importlib.util
SP = r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
spec = importlib.util.spec_from_file_location("rom_lib", SP + "tools/rom_lib.py")
R = importlib.util.module_from_spec(spec); sys.modules["rom_lib"] = R; spec.loader.exec_module(R)
WIT = R.load_witnesses()
HERE = os.path.dirname(os.path.abspath(__file__))
TRAIL = ",.;:\u00b7\u0387"
QUOTES = []


def g(cv, i, j=None, w="rp"):
    c, v = (int(x) for x in cv.split(":"))
    toks = WIT[w][(c, v)].split(" ")
    sl = toks[i:] if i < 0 else toks[i:(i if j is None else j) + 1]
    text = " ".join(sl).rstrip(TRAIL)
    assert text and text in WIT[w][(c, v)], (cv, i, j, w)
    QUOTES.append((w, cv, text))
    return '"%s" (%s:Rom.%d.%d)' % (text, w, c, v)


ATTR = ("Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), "
        "secondary (EXTRACTED).")
PT = {"P21": "P21 (Righteousness by faith and Israel's hearing)", "P22": "P22 (The remnant)",
      "P23": "P23 (The stumble and the olive tree)", "P24": "P24 (The mystery)"}
rows = []


def row(span, parent, unit, conf, frontier, rat, refs, sra, ltg, sig, notes):
    n = len(rows) + 1
    a, b = span.split("-")
    ca, va = a.split(":"); cb, vb = b.split(":")
    rows.append({
        "decision_id": "W6-%03d" % n, "book": "Rom", "model_id": "M8_fable", "chunk_index_in_book": n,
        "span": "Rom.%s.%s-Rom.%s.%s" % (ca, va, cb, vb), "boundary_rationale": rat,
        "boundary_evidence_refs": refs, "strongest_rejected_alternative": sra, "literature_type_guess": ltg,
        "confidence": conf, "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
        "frontier_flag_considered": frontier, "non_authorizing": True, "review_status": "pending",
        "parent_collection": PT[parent], "unit_type": unit, "writer_part": "W6", "writer_decision_id": "W6-%d" % n,
        "writer_attempt_id": "rom_writer_W6_a1", "observed_substrate_signals": sig, "device_notes": notes + " " + ATTR,
        "language": "G"})


# ---------------- P21 ----------------
row("9:30-9:33", "P21", "diatribe_exchange", "medium_low", True,
    f"Onset, near side: 9:29 closes the 9:25-29 catena on the citation formula {g('9:29',1,3)} (EXTRACTED), and its "
    f"quoted conditional runs to the verse end, {g('9:29',-5)}, so a citation ends before this row (INFERRED). "
    f"Onset, far side: 9:30 opens with the DIATRIBE_QUESTION formula {g('9:30',0,2)} at the verse head (EXTRACTED), "
    f"and Paul answers it at once with a statement contrasting the nations and Israel (INFERRED). An RP pilcrow "
    f"stands at 9:30 and informs only (EXTRACTED). Close, near side: 9:32 asks {g('9:32',0,1)} and answers with the "
    f"stumbling clause {g('9:32',11,16)} (INFERRED), which 9:33 grounds with {g('9:33',0,1)} (EXTRACTED). The row ends "
    f"where that citation ends, on {g('9:33',-2)} (INFERRED). Close, far side: 10:1 turns to the vocative "
    f"{g('10:1',0)} and a first-person wish and prayer, a change of addressee and of voice (INFERRED). The opening "
    f"seam 9:29/9:30 is graded C in strategy §5, so C10 caps this row at medium (EXTRACTED). It is held at "
    f"medium_low because 10:2-10:4 keep Israel's failure as their subject through clauses opened by gar (INFERRED).",
    ["rp:Rom.9.29 (CITATION kathos_proeireken, the catena's last formula; citation ends at the verse end) (EXTRACTED)",
     "rp:Rom.9.30 (DIATRIBE_QUESTION ti_oun_eroumen at the verse head, onset) (EXTRACTED)",
     "rp:Rom.9.30 (RP pilcrow at the verse start, informing only) (EXTRACTED)",
     "rp:Rom.9.33 (CITATION kathos_gegraptai, the citation that closes the row) (EXTRACTED)",
     "rp:Rom.10.1 (VOCATIVE adelphoi_any across the far seam, addressee change) (EXTRACTED)"],
    f"The strategy records the rival seam 9:33/10:1 at parent level, and its nearest row form is one row for "
    f"9:30-10:4, taking 10:1 as a turn inside one account of Israel's failure (EXTRACTED). In its favour, 10:2 and "
    f"10:3 open with gar and 10:3 returns to the righteousness noun of 9:30-9:31 (INFERRED). By this lane's sweep that "
    f"noun stands in 9:30, 9:31, 10:3, 10:4, 10:5, 10:6 and 10:10 (MEASURED). Rejected because 9:33 completes a "
    f"citation and 10:1 brings a vocative with a move from argued third person to first-person prayer, which the "
    f"device-onset rule counts as a row onset after a citation end (INFERRED). A seam at 9:31/9:32 was also weighed "
    f"and rejected: the question of 9:32 asks the cause of 9:31 and cannot stand apart from it (INFERRED).",
    "diatribal question answered in Paul's voice and grounded by the stone citation",
    ["DIATRIBE_QUESTION ti_oun_eroumen heads 9:30 (EXTRACTED)",
     "CITATION kathos_proeireken in the context verse 9:29 (EXTRACTED)",
     "CITATION kathos_gegraptai at 9:33 (EXTRACTED)",
     "VOCATIVE adelphoi_any beyond the far seam at 10:1 (EXTRACTED)",
     "RP pilcrow at 9:30, informing only (EXTRACTED)",
     "difference verses 9:31, 9:32, 9:33, each also a sign site (EXTRACTED)"],
    f"At 9:31 SBLGNT reads {g('9:31',5,8,'sbl')} where RP prints {g('9:31',5,9)} (EXTRACTED). At 9:32 SBLGNT reads "
    f"{g('9:32',8,10,'sbl')}, without the law noun and the connective of RP {g('9:32',6,12)} (EXTRACTED). At 9:33 "
    f"SBLGNT reads {g('9:33',11,13,'sbl')} where RP prints {g('9:33',11,14)} (EXTRACTED). No seam of this row rests "
    f"on those words: both witnesses print the question formula, the cause question and the citation formula "
    f"(INFERRED). Sign sites, as bare locations: 9:31, 9:32, 9:33 (EXTRACTED). The prophetic wording behind the "
    f"stone citation is not staged, so its source is metadata only (UNAVAILABLE). WEB carries footnotes at 9:29 and "
    f"9:33 (EXTRACTED).")

row("10:1-10:4", "P21", "personal_statement", "medium_low", True,
    f"Onset, near side: the stone citation ends at 9:33 with {g('9:33',-2)}, so a citation ends before this row "
    f"(INFERRED). The CITATION family records kathos_gegraptai at 9:33 (EXTRACTED). Onset, far side: 10:1 opens with "
    f"the vocative {g('10:1',0)} and Paul's first-person wish and prayer, a move from the argued third person of "
    f"9:30-9:32 to an address to the hearers (INFERRED). The VOCATIVE family records 10:1, and 10:1 stands on the "
    f"strategy's device-onset list (EXTRACTED), and the closure it needs on the near side is here the citation end at "
    f"9:33 (INFERRED). No RP pilcrow "
    f"stands at 10:1 (EXTRACTED). Interior: 10:2 opens {g('10:2',0,2)}, Paul's testimony about Israel, and 10:3 "
    f"grounds it with {g('10:3',0,1)}, so the first person and its grounds form one unit (INFERRED). Close, near "
    f"side: 10:4 states a verbless maxim, {g('10:4',0,3)}, ending on {g('10:4',-3)}, which gathers the row's "
    f"contrast between a righteousness sought and one received (INFERRED). Close, far side: 10:5 opens with the "
    f"CITATION formula moses_graphei, {g('10:5',0,2)} (EXTRACTED), and an exposition of written texts begins there "
    f"(INFERRED). Because 10:2, 10:3, 10:4 and 10:5 all open with gar, the close is a judgment rather than a measured "
    f"break, and the row is held at medium_low (INFERRED).",
    ["rp:Rom.9.33 (CITATION kathos_gegraptai; the citation ends at the verse end, the closure before the onset) (EXTRACTED)",
     "rp:Rom.10.1 (VOCATIVE adelphoi_any at the verse head with a first-person prayer, onset) (EXTRACTED)",
     "rp:Rom.10.4 (verbless maxim closing the gar-chain of 10:2-10:4) (INFERRED)",
     "rp:Rom.10.5 (CITATION moses_graphei beyond the far seam) (EXTRACTED)"],
    f"Rival A: end this row at 10:3 and open the next at 10:4, reading the maxim as the heading that 10:5-10:13 "
    f"unfold, since its closing words return in 10:11 with {g('10:11',4,6)} (INFERRED). Rejected because 10:4 grounds "
    f"10:3 with gar and answers its ignorance, while 10:5 is the first verse after 9:33 that brings a written text "
    f"(INFERRED). Rival B: 10:1-10:2 alone, since strategy §6 names that span for the personal_statement type "
    f"(EXTRACTED). Rejected because 10:3 grounds 10:2 and has no onset signal of its own (INFERRED). Rival C: the "
    f"single row 9:30-10:4 weighed at W6-001 (INFERRED).",
    "first-person wish and testimony with its grounds, closed by a maxim on the law and Christ",
    ["VOCATIVE adelphoi_any opens 10:1 (EXTRACTED)",
     "CITATION kathos_gegraptai ends the row before, at 9:33 (EXTRACTED)",
     "CITATION moses_graphei opens the row after, at 10:5 (EXTRACTED)",
     "no RP pilcrow in 10:1-10:5 (EXTRACTED)",
     "witness-difference verses 10:1 and 10:3, both carrying SBLGNT signs (EXTRACTED)"],
    f"At 10:1 SBLGNT reads {g('10:1',13,16,'sbl')} where RP prints {g('10:1',14,19)}, so the named object of the "
    f"prayer is RP's alone (EXTRACTED). SBLGNT also lacks the article that RP repeats after the prayer noun in 10:1 "
    f"(EXTRACTED). At 10:3 SBLGNT reads {g('10:3',6,9,'sbl')} where RP prints {g('10:3',6,10)} (EXTRACTED). The "
    f"vocative on which the onset rests stands in both witnesses (INFERRED). SBLGNT critical signs in this span stand "
    f"at 10:1 and 10:3 (EXTRACTED). The noun heading 10:4 carries a divided reading, termination in some traditions "
    f"and goal or fulfilment in others, and this row adjudicates neither (INFERRED). No reception source is staged "
    f"(UNAVAILABLE). The divided reading moves no seam (INFERRED). WEB carries a footnote at 10:4 (EXTRACTED).")

row("10:5-10:13", "P21", "scriptural_exposition", "medium_low", True,
    f"Onset, near side: 10:4 closes the gar-chain begun at 10:2 on a verbless maxim ending {g('10:4',-3)} "
    f"(INFERRED). Onset, far side: 10:5 brings the first written text after 9:33, {g('10:5',0,2)} (EXTRACTED), and "
    f"10:6 sets against it {g('10:6',0,4)}, so the row opens on two righteousnesses voiced through scripture "
    f"(INFERRED). The strategy's §2 sweep adds citation forms at 10:6 and 10:8, and strategy §7 holds 10:5 with its "
    f"expositions in one row (EXTRACTED). Interior: the comment formula {g('10:6',18,19)} recurs in 10:6, 10:7 and "
    f"10:8, and 10:8 ends on {g('10:8',17,24)} (INFERRED). Its content is stated by {g('10:9',0,2)} at the head of "
    f"10:9 (INFERRED). 10:10 pairs {g('10:10',0,2)} with {g('10:10',5,7)}, and 10:11, 10:12 and 10:13 ground the "
    f"promise with gar (INFERRED). By this lane's sweep the universal adjective stands in 10:11, 10:12 and 10:13 "
    f"(MEASURED). Close, near side: 10:13 ends the run with a promise of rescue for anyone who invokes the Lord, "
    f"given without a formula (INFERRED). The CITATION family lists no formula at 10:13 (EXTRACTED). Close, far "
    f"side: 10:14 opens {g('10:14',0,2)}, a question form the strategy's sweep lists at 10:14 (EXTRACTED). By this "
    f"lane's sweep the interrogative of manner opens three questions in 10:14 and one in 10:15 (MEASURED). The row "
    f"runs to nine verses as one unit: 10:9 states what 10:8 calls preached, and 10:10-10:13 ground 10:9 clause by "
    f"clause, so no verse inside has a closure on its near side and an onset on its far side (INFERRED).",
    ["rp:Rom.10.5 (CITATION moses_graphei at the verse head, first written text after 9:33, onset) (EXTRACTED)",
     "rp:Rom.10.6 (sweep citation form, the counter-voice of faith) (EXTRACTED)",
     "rp:Rom.10.8 (sweep citation form with its comment clause) (EXTRACTED)",
     "rp:Rom.10.11 (CITATION legei_he_graphe inside the row, grounding 10:10) (EXTRACTED)",
     "rp:Rom.10.14 (sweep question form beyond the far seam) (EXTRACTED)"],
    f"Rival A: a seam at 10:8/10:9, ending one row on the exposition of the quoted text and opening the next on the "
    f"confession (INFERRED). Rejected because {g('10:9',0,2)} most naturally states the content of the word preached "
    f"in 10:8, though a causal sense of the conjunction would loosen that tie, and its sense is not measured here "
    f"(INFERRED). Rival B: a seam at 10:10/10:11, taking the citation of 10:11 as a new proof (INFERRED). Rejected "
    f"because strategy §2 rules that a citation formula opens no row, and 10:11 grounds 10:10 with gar (EXTRACTED). "
    f"Rival C: open the row at 10:4, weighed at W6-002 (INFERRED).",
    "scriptural exposition with interleaved comments, a confession and its scriptural grounds",
    ["CITATION moses_graphei at 10:5 (EXTRACTED)",
     "CITATION legei_he_graphe at 10:11 (EXTRACTED)",
     "strategy sweep citation forms at 10:6 and 10:8 (EXTRACTED)",
     "sweep question form at 10:14 beyond the row (EXTRACTED)",
     "difference verse 10:5, sign sites 10:5 and 10:9 (EXTRACTED)"],
    f"Contested voice extent, stated and not decided: in 10:6-10:8 the speaker is the personified righteousness from "
    f"faith, and its words may be read as the quoted text alone with the three comment clauses as Paul's glosses, or "
    f"as one voice carrying quotation and comment together (INFERRED). The text behind the quotation is not staged, "
    f"so the quotation's extent against its source cannot be measured (UNAVAILABLE). At 10:5 the witnesses place the "
    f"conjunction differently: RP prints {g('10:5',0,8)}, while SBLGNT reads {g('10:5',3,5,'sbl')} with the "
    f"conjunction before the noun (EXTRACTED). SBLGNT ends that verse {g('10:5',-3,None,'sbl')} where RP ends "
    f"{g('10:5',-3)} (EXTRACTED). The conjunction's place changes where the quoted words begin, so the extent of the "
    f"10:5 quotation differs between the witnesses, and no seam rests on it (INFERRED). SBLGNT signs within the span "
    f"stand at 10:5 and 10:9, the latter not a difference verse (EXTRACTED). The confession in 10:9 is a confessional "
    f"formula recorded as a feature of this row, not as a unit type (INFERRED). The row exceeds eight verses and is "
    f"kept whole for the reason given in the rationale (INFERRED).")

row("10:14-10:17", "P21", "argument", "medium", False,
    f"Onset, near side: 10:13 closes the exposition on an unformulated promise to anyone who invokes the Lord, and "
    f"the universal adjective that runs through 10:11-10:13 stops there by this lane's sweep (MEASURED). Onset, far "
    f"side: 10:14 opens {g('10:14',0,2)}, a question form in the strategy's sweep list (EXTRACTED). The particle takes "
    f"up the invoking verb of 10:13 and starts a chain running back from invoking to believing, hearing, preaching and "
    f"sending (INFERRED). That link across the seam is recorded as evidence against it (INFERRED). Interior: the "
    f"chain's last question in 10:15 is grounded by {g('10:15',6,7)} and a quotation about the feet of messengers "
    f"(EXTRACTED). 10:16 turns with {g('10:16',0,3)} and grounds the turn with {g('10:16',6,8)} (EXTRACTED). An RP "
    f"pilcrow stands at 10:16 and informs only (EXTRACTED). Close, near side: 10:17 draws the conclusion "
    f"{g('10:17',0,4)}, gathering the chain (INFERRED). By this lane's sweep the hearing stem stands in 10:14, 10:16, "
    f"10:17 and also 10:18, so the stem crosses the far seam too (MEASURED). Close, far side: 10:18 opens "
    f"{g('10:18',0,4)}, a fresh first-person question form that the strategy's sweep lists at 10:18 and that heads "
    f"the catena strategy C4 names as 10:18-10:21 (EXTRACTED).",
    ["rp:Rom.10.14 (sweep question form at the verse head with an inferential particle, onset) (EXTRACTED)",
     "rp:Rom.10.15 (CITATION kathos_gegraptai grounding the chain) (EXTRACTED)",
     "rp:Rom.10.16 (CITATION esaias_legei_krazei after an adversative turn) (EXTRACTED)",
     "rp:Rom.10.16 (RP pilcrow at the verse start, informing only) (EXTRACTED)",
     "rp:Rom.10.17 (conclusion opened by the inferential particle ara, close) (INFERRED)",
     "rp:Rom.10.18 (sweep question form heading the catena, beyond the far seam) (EXTRACTED)"],
    f"Rival: a seam at 10:15/10:16, closing one row on the citation that grounds the question chain and opening the "
    f"next on the adversative turn of 10:16 (INFERRED). An RP pilcrow stands at 10:16 (EXTRACTED). Rejected because "
    f"10:16-10:17 would hold two verses whose conclusion in 10:17 answers the hearing of 10:14 as much as the report "
    f"of 10:16, so the conclusion closes the whole chain (INFERRED). A second rival joins 10:14-10:21 as one row on "
    f"the hearing theme, which the stem sweep supports (MEASURED). Rejected because 10:18 opens a new question form "
    f"with its own catena (INFERRED).",
    "chain of questions with scriptural grounds and an inferential conclusion",
    ["sweep question form at 10:14 (EXTRACTED)",
     "CITATION kathos_gegraptai at 10:15 (EXTRACTED)",
     "CITATION esaias_legei_krazei at 10:16 (EXTRACTED)",
     "RP pilcrow at 10:16, which no seam here follows (EXTRACTED)",
     "differing verses 10:14, 10:15, 10:17, all with SBLGNT signs (EXTRACTED)"],
    f"At 10:14 SBLGNT reads {g('10:14',0,2,'sbl')} where RP prints {g('10:14',0,2)}, and each of the three verbs "
    f"differs in the same way (EXTRACTED). The mood label for that difference is this lane's reading (INFERRED). At "
    f"10:15 SBLGNT reads {g('10:15',0,2,'sbl')} and {g('10:15',12,15,'sbl')}, lacking the peace phrase that RP "
    f"prints in {g('10:15',12,14)} (EXTRACTED). At 10:17 SBLGNT closes on {g('10:17',8,10,'sbl')} where RP closes on "
    f"{g('10:17',8,10)} (EXTRACTED). The conclusion that closes the row stands in both witnesses, and the genitive "
    f"that differs does not move the seam (INFERRED). SBLGNT sign verses here: 10:14, 10:15, 10:17 (EXTRACTED). The "
    f"sources of the two quotations are not staged (UNAVAILABLE).")

row("10:18-10:21", "P21", "scripture_catena", "medium", False,
    f"Onset, near side: 10:17 closes the hearing chain with the conclusion {g('10:17',0,4)} (INFERRED). Onset, far "
    f"side: 10:18 opens {g('10:18',0,4)}, a first-person question form in the strategy's sweep list (EXTRACTED), "
    f"answered by {g('10:18',5)} and an unformulated quotation about a sound reaching the whole earth (INFERRED). "
    f"Strategy C4 names 10:18-10:21 as a catena, and this row keeps all of it, so no seam falls inside it "
    f"(EXTRACTED). Interior: 10:19 repeats the frame, {g('10:19',0,5)}, and brings {g('10:19',6,8)} (EXTRACTED). "
    f"10:20 adds {g('10:20',0,4)} (EXTRACTED), and 10:21 turns the last quotation toward Israel with "
    f"{g('10:21',0,4)} (INFERRED). Close, near side: the catena ends at 10:21 on {g('10:21',-5)}, the parent's last "
    f"quoted words (INFERRED). Close, far side: 11:1 opens {g('11:1',0,1)} with a question that the ME_GENOITO "
    f"formula answers in the same verse, the parent seam 10:21/11:1 graded B in strategy §5 (EXTRACTED). No RP "
    f"pilcrow stands at 10:18 or at 11:1 (EXTRACTED).",
    ["rp:Rom.10.18 (sweep question form at the verse head, catena onset) (EXTRACTED)",
     "rp:Rom.10.19 (CITATION moses_legei after the repeated question frame) (EXTRACTED)",
     "rp:Rom.10.20 (CITATION esaias_legei_krazei) (EXTRACTED)",
     "rp:Rom.10.21 (last quotation of the catena; the catena ends at the verse end) (INFERRED)",
     "rp:Rom.11.1 (lego oun with the ME_GENOITO answer, parent seam beyond the far side) (EXTRACTED)"],
    f"Rival: open the row at 10:19 and leave 10:18 as the last step of the hearing chain, since its question reuses "
    f"the hearing verb (INFERRED). Rejected because 10:18 brings its own question form and its own quotation, and "
    f"strategy C4 counts 10:18 as the catena's first verse (EXTRACTED). A second rival splits 10:18 from 10:19-10:21 "
    f"at the repeated question frame (INFERRED). Rejected because the frame repeats inside one catena and nothing "
    f"between the two frames returns to Paul's own argument (INFERRED).",
    "two dialogical questions answered by a run of quotations",
    ["sweep question forms at 10:18 and 10:19 (EXTRACTED)",
     "CITATION moses_legei at 10:19 (EXTRACTED)",
     "CITATION esaias_legei_krazei at 10:20 (EXTRACTED)",
     "ME_GENOITO at 11:1 beyond the row (EXTRACTED)",
     "variant and difference verses 10:19 and 10:20 (EXTRACTED)"],
    f"At 10:19 SBLGNT reads {g('10:19',2,5,'sbl')}, the name before the negated verb where RP puts it after, and it "
    f"prints an elided preposition in the quoted line (EXTRACTED). At 10:20 SBLGNT reads {g('10:20',5,7,'sbl')}, "
    f"with a preposition that RP lacks (EXTRACTED). Both witnesses print the two question frames and the speaker "
    f"formulae of 10:19-10:21, so the seams rest on no differing word (INFERRED). Signs in SBLGNT, bare: 10:19, "
    f"10:20 (EXTRACTED). The 10:18 quotation carries no formula, so a formula census cannot find it (UNAVAILABLE). "
    f"The sources behind the four quotations are not staged (UNAVAILABLE).")

# ---------------- P22 ----------------
row("11:1-11:4", "P22", "diatribe_exchange", "medium_low", True,
    f"Onset, near side: the catena of 10:18-10:21 ends at 10:21 on its last quoted line, so a catena ends before "
    f"this row (INFERRED). Onset, far side: 11:1 opens {g('11:1',0,1)}, the lego oun formula that strategy §5 counts "
    f"at grade B (EXTRACTED). Its question is answered in the same verse by {g('11:1',9,10)} (EXTRACTED). Paul then "
    f"offers himself as evidence with {g('11:1',11,15)} (INFERRED). No RP pilcrow stands at 11:1 (EXTRACTED). "
    f"Interior: 11:2 restates the answer with {g('11:2',0,3)} and adds the DIATRIBE_QUESTION formula "
    f"{g('11:2',9,11)} (EXTRACTED), which brings in the Elijah text with {g('11:2',14,17)} (EXTRACTED). Because 11:2 "
    f"continues the answer to 11:1, its question formula opens no row (INFERRED). Close, near side: 11:4 quotes the "
    f"divine reply after {g('11:4',0,5)}, a citation form the strategy's sweep lists at 11:4 (EXTRACTED). The quoted "
    f"reply ends with the verse, so a citation ends here (INFERRED). Close, far side: 11:5 resumes the argument's "
    f"own voice with {g('11:5',0,6)}, applying the precedent to the present time (INFERRED). The inferential particle "
    f"of 11:5, tested first as a conclusion, does conclude the precedent, so the seam is a judgment and the row is "
    f"held at medium_low (INFERRED).",
    ["rp:Rom.10.21 (the 10:18-10:21 catena ends, the closure before the onset) (INFERRED)",
     "rp:Rom.11.1 (lego oun with ME_GENOITO in the same verse, onset) (EXTRACTED)",
     "rp:Rom.11.2 (DIATRIBE_QUESTION e_ouk_oidate and CITATION legei_he_graphe, row-internal) (EXTRACTED)",
     "rp:Rom.11.4 (sweep citation form; the citation ends at the verse end, close) (EXTRACTED)",
     "rp:Rom.11.5 (the argument's voice resumes with an inferential particle, far side) (INFERRED)"],
    f"Rival A: one row 11:1-11:6, ending on the antithesis of grace and works, with W6-007 then opening at the "
    f"question of 11:7 (INFERRED). Rejected because strategy §2 rules the bare question at 11:7 row-internal, its "
    f"question status resting on edition punctuation, so it cannot open a row (EXTRACTED). Rival B: one row for the "
    f"whole parent 11:1-11:10 (INFERRED). Rejected because 11:5 resumes Paul's voice after a citation ends and moves "
    f"from the precedent to the present remnant (INFERRED).",
    "objection answered by Paul's own case and a scriptural precedent",
    ["lego_oun opens 11:1 with ME_GENOITO in the same verse (EXTRACTED)",
     "DIATRIBE_QUESTION e_ouk_oidate at 11:2 (EXTRACTED)",
     "CITATION legei_he_graphe at 11:2 (EXTRACTED)",
     "strategy sweep citation form at 11:4 (EXTRACTED)",
     "no RP pilcrow between 10:17 and 11:12 (EXTRACTED)",
     "SBLGNT readings differ and signs stand at 11:2 and 11:3 (EXTRACTED)"],
    f"At 11:2 SBLGNT closes on {g('11:2',-3,None,'sbl')} and lacks the participle that RP prints at the end of the "
    f"verse, {g('11:2',-1)} (EXTRACTED). At 11:3 SBLGNT reads {g('11:3',5,8,'sbl')} where RP prints "
    f"{g('11:3',5,9)} (EXTRACTED). The citation's extent, from the prayer of 11:3 to the reply of 11:4, is the same "
    f"in both witnesses, and no seam rests on the differing words (INFERRED). Sign verses in SBLGNT for this row: "
    f"11:2, 11:3 (EXTRACTED). The remnant and election carry divided reception, reported neutrally and not "
    f"adjudicated (INFERRED). No reception source is staged (UNAVAILABLE).")

row("11:5-11:10", "P22", "argument", "medium_low", True,
    f"Onset, near side: the Elijah citation ends at 11:4 with the quoted divine reply (INFERRED). Onset, far side: "
    f"11:5 resumes the argument's own voice with {g('11:5',0,6)}, turning from the precedent to the present and "
    f"naming {g('11:5',7,10)} (INFERRED). Interior: 11:6 sets the grace term against works with {g('11:6',0,5)}, "
    f"words both witnesses print (EXTRACTED). 11:7 asks {g('11:7',0,1)}, the bare question that strategy §2 rules "
    f"row-internal because its question status rests on edition punctuation (EXTRACTED). It answers that "
    f"{g('11:7',8,11)} while {g('11:7',12,15)} (INFERRED). By this lane's sweep the election stem stands in 11:5 and "
    f"11:7 and nowhere else in 11:1-11:10, which binds 11:5 to 11:7 across the bare question (MEASURED). 11:8 grounds "
    f"the hardening with {g('11:8',0,1)} and 11:9 adds {g('11:9',0,2)}, the 11:8-11:10 catena that strategy C4 names, "
    f"kept whole with its introducing verse (EXTRACTED). Close, near side: the catena ends at 11:10 on "
    f"{g('11:10',-3)} (INFERRED). Close, far side: 11:11 opens {g('11:11',0,1)} with a question that the ME_GENOITO "
    f"formula answers in the same verse, the parent seam 11:10/11:11 graded B in strategy §5 (EXTRACTED). The opening "
    f"seam rests on a resumption after a citation, with an inferential particle that also reads as a conclusion of "
    f"11:1-11:4, so the row is held at medium_low (INFERRED).",
    ["rp:Rom.11.5 (the argument's voice resumes after the citation ends at 11:4, onset) (INFERRED)",
     "rp:Rom.11.7 (DIATRIBE_QUESTION ti_oun_bare, row-internal by strategy §2) (EXTRACTED)",
     "rp:Rom.11.8 (CITATION kathos_gegraptai, the catena's introducing verse) (EXTRACTED)",
     "rp:Rom.11.9 (CITATION david_legei inside the catena) (EXTRACTED)",
     "rp:Rom.11.10 (the catena ends at the verse end, close) (INFERRED)",
     "rp:Rom.11.11 (lego oun with ME_GENOITO, parent seam beyond the far side) (EXTRACTED)"],
    f"Rival: 11:7-11:10 alone, opening at the question of 11:7 after the closing antithesis of 11:6 (INFERRED). "
    f"Rejected because strategy §2 disposes the bare question at 11:7 as row-internal texture (EXTRACTED), and "
    f"because the election noun of 11:5 is answered by the elect of 11:7 (MEASURED). A second rival joins 11:5-11:6 "
    f"to W6-006 as the conclusion of the Elijah precedent (INFERRED). Rejected because 11:5 names the "
    f"present time and a new term, the remnant chosen by grace, which 11:7-11:10 then unfold (INFERRED).",
    "application of a precedent to the present remnant, with a hardening catena",
    ["DIATRIBE_QUESTION ti_oun_bare at 11:7, held inside the row (EXTRACTED)",
     "CITATION kathos_gegraptai at 11:8 (EXTRACTED)",
     "CITATION david_legei at 11:9 (EXTRACTED)",
     "election stem at 11:5 and 11:7 by this lane's sweep (MEASURED)",
     "11:6 a difference verse, sign sites 11:6 and 11:8 (EXTRACTED)"],
    f"At 11:6 RP prints a longer verse: after the shared clause it adds {g('11:6',12,18)} and a further clause, "
    f"which SBLGNT lacks, ending instead on {g('11:6',10,11,'sbl')} (EXTRACTED). The row's seams rest on the shared "
    f"clause only (INFERRED). SBLGNT critical signs stand at 11:6 and also at 11:8, a verse whose words the "
    f"witnesses share (EXTRACTED). 11:7 is a DIATRIBE_QUESTION site in the inventory, held inside the row by the strategy's §2 "
    f"disposition (EXTRACTED). The sources behind the 11:8-11:10 catena are not staged (UNAVAILABLE).")

# ---------------- P23 ----------------
row("11:11-11:15", "P23", "diatribe_exchange", "medium_low", True,
    f"Onset, near side: the 11:8-11:10 catena ends at 11:10 with {g('11:10',-3)}, so a catena ends before this row "
    f"(INFERRED). Onset, far side: 11:11 opens {g('11:11',0,5)} and answers at once with {g('11:11',6,7)} "
    f"(EXTRACTED). It then states the purpose {g('11:11',-4)} (INFERRED). No RP pilcrow stands at 11:11 (EXTRACTED). "
    f"Interior: 11:12 argues from lesser to greater, ending {g('11:12',-5)} (INFERRED). 11:13 changes addressee with "
    f"{g('11:13',0,4)} (INFERRED), and an RP pilcrow stands at 11:13 (EXTRACTED). 11:14 takes up the jealousy verb of "
    f"11:11 with {g('11:14',0,2)} (INFERRED). By this lane's sweep that stem stands in 11:11 and 11:14 (MEASURED). "
    f"Close, near side: 11:15 repeats the lesser-to-greater frame of 11:12, from {g('11:15',0,4)} to "
    f"{g('11:15',-3)}, so 11:13-11:14 stand inside a frame that the row closes (INFERRED). Close, far side: 11:16 "
    f"opens new imagery with {g('11:16',0,4)} and brings the root and branch vocabulary that runs to 11:24 "
    f"(INFERRED). By this lane's sweep the branch stem first stands at 11:16 (MEASURED).",
    ["rp:Rom.11.10 (the 11:8-11:10 catena ends, the closure before the onset) (INFERRED)",
     "rp:Rom.11.11 (lego oun with ME_GENOITO in the same verse, onset) (EXTRACTED)",
     "rp:Rom.11.13 (addressee change to the nations, row-internal) (INFERRED)",
     "rp:Rom.11.13 (RP pilcrow at the verse start, informing only) (EXTRACTED)",
     "rp:Rom.11.15 (the lesser-to-greater frame of 11:12 repeated, close) (INFERRED)",
     "rp:Rom.11.16 (new root and branch imagery beyond the far seam) (INFERRED)"],
    f"Rival A, recorded by strategy §5 at parent level: a seam at 11:12/11:13, where the addressee turns to the "
    f"nations and an RP pilcrow stands (EXTRACTED). Rejected for this row because 11:15 restates the frame of 11:12, "
    f"so 11:13-11:14 read as an address set inside that frame, and because RP joins 11:13 to 11:12 with a grounding "
    f"particle (INFERRED). SBLGNT reads a different particle there, which would loosen the join (EXTRACTED). Rival B: "
    f"carry 11:16 into this row as the ground of the hope in 11:15 (INFERRED). Rejected because 11:16 opens the root "
    f"and branch imagery that W6-009 and W6-010 unfold (INFERRED).",
    "objection with its denial, an address to the nations, and a lesser-to-greater frame",
    ["lego_oun opens 11:11 (EXTRACTED)",
     "ME_GENOITO answers inside 11:11 (EXTRACTED)",
     "RP pilcrow at 11:13 inside the row (EXTRACTED)",
     "jealousy stem at 11:11 and 11:14 by this lane's sweep (MEASURED)",
     "SBLGNT differs at 11:13 and 11:15, its sign at 11:13 (EXTRACTED)"],
    f"At 11:13 SBLGNT reads {g('11:13',0,4,'sbl')} where RP prints {g('11:13',0,4)}, and SBLGNT adds a further "
    f"particle in the next clause (EXTRACTED). The rival seam at 11:12/11:13 rests partly on that particle, so both "
    f"readings are disclosed and neither is preferred (INFERRED). At 11:15 SBLGNT spells the noun "
    f"{g('11:15',7,9,'sbl')} where RP has {g('11:15',7,9)} (EXTRACTED). That is a spelling difference and moves "
    f"nothing (INFERRED). Sign verse of the span: 11:13 only (EXTRACTED). The reception of Israel's stumble and "
    f"fullness is divided and is named here as metadata only, not adjudicated (INFERRED). No reception source is "
    f"staged (UNAVAILABLE).")

row("11:16-11:21", "P23", "diatribe_exchange", "medium_low", True,
    f"Onset, near side: 11:15 closes the lesser-to-greater frame begun at 11:12 with {g('11:15',-3)} (INFERRED). "
    f"Onset, far side: 11:16 opens {g('11:16',0,4)} and continues {g('11:16',8,15)}, the premise of the olive image "
    f"(INFERRED). By this lane's sweep the branch stem stands in 11:16, 11:17, 11:18, 11:19 and 11:21, and the root "
    f"stem in 11:16, 11:17 and 11:18 (MEASURED). Interior: 11:17 turns to a singular addressee, {g('11:17',6,9)}, "
    f"and 11:18 warns {g('11:18',0,3)} (INFERRED). 11:19 brings the DIATRIBE_OBJECTOR formula {g('11:19',0,1)} with "
    f"the objector's words {g('11:19',2,6)} (EXTRACTED). It opens no row, because the row before it has closed by "
    f"none of the closures the device-onset rule requires (INFERRED). 11:20 answers in Paul's voice with "
    f"{g('11:20',0)} and the command {g('11:20',9,12)} (INFERRED). Close, near side: 11:21 grounds the command with a "
    f"threat ending {g('11:21',-4)}, which closes the warning to the singular addressee (INFERRED). Close, far side: "
    f"11:22 opens {g('11:22',0,5)}, an imperative with an inferential particle that names the two terms the next "
    f"verses apply (INFERRED). That onset is weak, since an inferential is tested first as a conclusion and 11:22 "
    f"does conclude 11:17-11:21, so the row is held at medium_low (INFERRED).",
    ["rp:Rom.11.16 (new root and branch imagery opened by a conditional, onset) (INFERRED)",
     "rp:Rom.11.17 (singular addressee introduced, row-internal) (INFERRED)",
     "rp:Rom.11.19 (DIATRIBE_OBJECTOR ereis_oun, row-internal) (EXTRACTED)",
     "rp:Rom.11.21 (threat closing the warning, close) (INFERRED)",
     "rp:Rom.11.22 (inferential imperative beyond the far seam) (INFERRED)"],
    f"Rival A: one row 11:16-11:24 for the whole olive image, since the branch, root and graft stems run through it "
    f"by this lane's sweep (MEASURED), and the singular addressee continues to 11:24 (INFERRED). Rejected, narrowly, "
    f"because 11:22 sets out two terms that 11:22-11:24 apply in turn to the addressee and to the broken branches, "
    f"while 11:17-11:21 hold the warning against boasting with its objection and answer (INFERRED). Rival B: a row "
    f"seam at 11:18/11:19 at the objector formula (INFERRED). Rejected because no closure of the kinds the strategy's "
    f"device-onset rule names stands at 11:18 (EXTRACTED). Rival C: 11:16 joined to W6-008, weighed there "
    f"(INFERRED).",
    "apostrophe to a grafted wild branch, with an objector's line and its rebuttal",
    ["DIATRIBE_OBJECTOR ereis_oun at 11:19 (EXTRACTED)",
     "branch and root stems across 11:16-11:21 by this lane's sweep (MEASURED)",
     "no RP pilcrow from 11:14 to 11:24 (EXTRACTED)",
     "SBLGNT readings differ at 11:17, 11:18, 11:20 and 11:21 (EXTRACTED)",
     "SBLGNT signs at 11:17, 11:20 and 11:21 (EXTRACTED)"],
    f"Contested voice extent, stated and not decided: the objector's words in 11:19 are read here as running to the "
    f"end of that verse, with Paul's reply beginning at the adverb that opens 11:20, and no rival extent is measurable "
    f"from the bytes (INFERRED). At 11:17 SBLGNT reads {g('11:17',15,18,'sbl')} where RP prints {g('11:17',15,19)} "
    f"(EXTRACTED). At 11:18 SBLGNT ends {g('11:18',-4,None,'sbl')} against RP {g('11:18',-4)}, an elision difference "
    f"(EXTRACTED). At 11:20 SBLGNT reads {g('11:20',9,11,'sbl')} where RP prints the compound {g('11:20',9,10)} "
    f"(EXTRACTED). At 11:21 SBLGNT reads {g('11:21',-3,None,'sbl')} without the particle RP prints in "
    f"{g('11:21',-4)} (EXTRACTED). The close rests on the threat clause, which both witnesses print apart from that "
    f"particle (INFERRED). SBLGNT critical signs, bare: 11:17, 11:20, 11:21 (EXTRACTED).")

row("11:22-11:24", "P23", "argument", "low", True,
    f"Onset, near side: 11:21 closes the warning to the singular addressee with its threat (INFERRED). Onset, far "
    f"side: 11:22 opens {g('11:22',0,5)}, naming two terms that this verse and the next apply in turn, severity to "
    f"the fallen and kindness to the addressee on the condition {g('11:22',15,16)} (INFERRED). 11:23 answers that "
    f"condition with its opposite for the broken branches, {g('11:23',3,5)}, so the verb of continuing binds 11:22 to "
    f"11:23 (INFERRED). Close, near side: 11:24 grounds the hope of regrafting with a lesser-to-greater question, "
    f"{g('11:24',15,17)}, ending {g('11:24',-3)} (INFERRED). By this lane's sweep the graft stem stands in 11:23 and "
    f"11:24 (MEASURED). Close, far side: 11:25 opens the DISCLOSURE formula {g('11:25',0,4)} with the vocative "
    f"{g('11:25',5)} (EXTRACTED). That is an addressee change from the singular reader to a plural one, at the parent "
    f"seam 11:24/11:25 graded A in strategy §5 (EXTRACTED). The opening rests only on an inferential imperative that "
    f"also concludes 11:17-11:21, so the row is held at low (INFERRED). An RP pilcrow stands at 11:25, across the far "
    f"seam, and informs only (EXTRACTED).",
    ["rp:Rom.11.22 (inferential imperative naming two terms, onset) (INFERRED)",
     "rp:Rom.11.23 (the opposite condition for the broken branches) (INFERRED)",
     "rp:Rom.11.24 (lesser-to-greater question closing the olive image, close) (INFERRED)",
     "rp:Rom.11.25 (DISCLOSURE formula with VOCATIVE, parent seam beyond the far side) (EXTRACTED)"],
    f"Rival: no seam at 11:21/11:22, so one row 11:16-11:24, weighed at W6-009 (INFERRED). It is the nearest rival "
    f"and not much weaker, since the conclusion of 11:22 draws on 11:17-11:21 and 11:24 still addresses the singular "
    f"reader (INFERRED). A second rival opens the row at 11:23, where the subject turns to the broken branches with "
    f"{g('11:23',0,2)} (INFERRED). Rejected because the condition of 11:23 answers the condition of 11:22 (INFERRED).",
    "conclusion drawn from the olive image, with paired conditions and a lesser-to-greater question",
    ["graft stem at 11:23 and 11:24 by this lane's sweep (MEASURED)",
     "DISCLOSURE disclosure_ou_thelo_agnoein beyond the row, at 11:25 (EXTRACTED)",
     "VOCATIVE adelphoi_any at 11:25 (EXTRACTED)",
     "RP pilcrow at 11:25, the verse after the row (EXTRACTED)",
     "11:22 and 11:23 are SBLGNT sign sites and difference verses (EXTRACTED)"],
    f"At 11:22 SBLGNT reads {g('11:22',14,15,'sbl')} and {g('11:22',16,17,'sbl')}, where RP prints the forms in "
    f"{g('11:22',14,16)} (EXTRACTED). The case and tense labels for those forms are this lane's reading (INFERRED). At "
    f"11:23 SBLGNT opens {g('11:23',0,1,'sbl')} and reads {g('11:23',2,4,'sbl')}, against RP {g('11:23',0,2)} and "
    f"{g('11:23',3,5)}, and it orders the clause of divine ability differently (EXTRACTED). The conditional pair that "
    f"binds 11:22 to 11:23 stands in both witnesses, in different verb forms (INFERRED). Signs, bare locations: "
    f"11:22, 11:23 (EXTRACTED). Low confidence is held deliberately: this row and W6-009 carry a question for the end "
    f"review on whether the olive image should stand as one row (INFERRED).")

# ---------------- P24 ----------------
row("11:25-11:27", "P24", "argument", "medium", False,
    f"Onset, near side: 11:24 closes the olive image with a lesser-to-greater question to the singular reader "
    f"(INFERRED). Onset, far side: 11:25 opens the DISCLOSURE formula {g('11:25',0,4)} with the VOCATIVE "
    f"{g('11:25',5)} (EXTRACTED). The move from the singular of 11:17-11:24 to the plural brothers is an addressee "
    f"change (INFERRED). The disclosure names {g('11:25',6,8)} (INFERRED). An RP pilcrow stands at 11:25 and informs "
    f"only (EXTRACTED). Interior: 11:26 states {g('11:26',0,4)} and grounds it with {g('11:26',5,6)} (EXTRACTED). "
    f"Close, near side: the quotation runs into 11:27, whose first-person divine speech ends {g('11:27',-5)} "
    f"(INFERRED). Strategy §7 records that the citation at 11:26 runs into 11:27 and that 11:28 resumes the argument "
    f"(EXTRACTED). Close, far side: 11:28 resumes the argument's own voice without a connective, {g('11:28',0,3)}, "
    f"with a second-person plural pronoun (INFERRED).",
    ["rp:Rom.11.25 (DISCLOSURE disclosure_ou_thelo_agnoein with VOCATIVE, addressee change, onset) (EXTRACTED)",
     "rp:Rom.11.25 (RP pilcrow at the verse start, informing only) (EXTRACTED)",
     "rp:Rom.11.26 (CITATION kathos_gegraptai inside the row) (EXTRACTED)",
     "rp:Rom.11.27 (first-person divine speech; the citation ends at the verse end, close) (INFERRED)",
     "rp:Rom.11.28 (asyndetic antithesis, the argument's voice resumes beyond the far seam) (INFERRED)"],
    f"Rival: one row for the whole parent 11:25-11:32, taking 11:28-11:32 as the exposition of the mystery that the "
    f"citation confirms (INFERRED). Rejected because the citation ends at 11:27 and 11:28 opens without a connective "
    f"in the argument's own voice, a text-signalled onset beyond a citation end (INFERRED). A second rival ends the "
    f"row at 11:26 with the citation formula among its last words (INFERRED). Rejected because strategy §6 keeps a "
    f"citation with the argument it serves, and the quotation runs into 11:27 (EXTRACTED).",
    "disclosure of a mystery confirmed by a scriptural quotation",
    ["disclosure_ou_thelo_agnoein heads 11:25 (EXTRACTED)",
     "VOCATIVE adelphoi_any inside 11:25 (EXTRACTED)",
     "kathos_gegraptai at 11:26 (EXTRACTED)",
     "RP pilcrow at 11:25 (EXTRACTED)",
     "sign and difference verses 11:25, 11:26 (EXTRACTED)"],
    f"At 11:25 SBLGNT reads {g('11:25',9,13,'sbl')} without the preposition RP prints in {g('11:25',9,14)} "
    f"(EXTRACTED). At 11:26 SBLGNT reads {g('11:26',10,12,'sbl')} without the conjunction of RP {g('11:26',10,13)} "
    f"(EXTRACTED). Neither difference touches the disclosure formula, the citation formula or the citation's end "
    f"(INFERRED). SBLGNT critical signs at 11:25 and 11:26 (EXTRACTED). The 'all Israel' clause carries divided "
    f"reception, whose readings belong to their traditions as metadata and are not adjudicated (INFERRED). No "
    f"reception source is staged, and the source behind the 11:26-11:27 quotation is not staged either "
    f"(UNAVAILABLE). WEB carries a footnote at 11:25 (EXTRACTED).")

row("11:28-11:32", "P24", "argument", "medium", False,
    f"Onset, near side: the citation ends at 11:27 with first-person divine speech (INFERRED). Onset, far side: 11:28 "
    f"opens without a connective, {g('11:28',0,3)} set against {g('11:28',7,10)}, in the argument's own voice with a "
    f"second-person plural pronoun (INFERRED). No RP pilcrow stands at 11:28 (EXTRACTED). Interior: 11:29 grounds it "
    f"with {g('11:29',0,1)}, and 11:30-11:31 pair {g('11:30',0,3)} with {g('11:31',0,2)} (INFERRED). By this lane's "
    f"sweep the mercy stem stands in 11:30, 11:31 and 11:32, and the disobedience stem in the same three verses "
    f"(MEASURED). Close, near side: 11:32 sums up with {g('11:32',0,7)} and the purpose clause {g('11:32',-4)} "
    f"(INFERRED). Close, far side: 11:33 opens an exclamation without a connective, {g('11:33',0,2)}, and the "
    f"doxology parent P25 follows at a parent seam graded B in strategy §5 (EXTRACTED). An RP pilcrow stands at 11:33 "
    f"and informs only (EXTRACTED).",
    ["rp:Rom.11.27 (the citation ends at the verse end, the closure before the onset) (INFERRED)",
     "rp:Rom.11.28 (asyndetic antithesis in the argument's own voice, onset) (INFERRED)",
     "rp:Rom.11.32 (summary purpose clause, close) (INFERRED)",
     "rp:Rom.11.33 (exclamation opening the doxology parent beyond the far seam) (EXTRACTED)",
     "rp:Rom.11.33 (RP pilcrow at the verse start, informing only) (EXTRACTED)"],
    f"Rival: no seam at 11:27/11:28, weighed at W6-011 (INFERRED). A second rival carries the row on to 11:36 with "
    f"the doxology, as the strategy's rival part plan would end W6 there (EXTRACTED). Rejected because 11:33 is a "
    f"parent seam in the plan and a row never straddles one (EXTRACTED).",
    "antithetical exposition closing on a summary of mercy to all",
    ["nyn_de inside 11:30, a transition control form (EXTRACTED)",
     "mercy and disobedience stems at 11:30-11:32 by this lane's sweep (MEASURED)",
     "RP pilcrow at 11:33 across the far seam (EXTRACTED)",
     "differences and signs at 11:30, 11:31 (EXTRACTED)"],
    f"At 11:30 SBLGNT reads {g('11:30',0,2,'sbl')} without the adverbial conjunction of RP {g('11:30',0,3)} "
    f"(EXTRACTED). At 11:31 SBLGNT reads {g('11:31',-5,None,'sbl')} with a temporal adverb that RP lacks in "
    f"{g('11:31',-4)} (EXTRACTED). The comparison pair and the closing purpose clause stand in both witnesses "
    f"(INFERRED). Sign sites 11:30, 11:31 (EXTRACTED). Israel's place in 11:28-11:32 carries divided reception, "
    f"named as metadata and not adjudicated (INFERRED). No reception source is staged (UNAVAILABLE).")

out = os.path.join(HERE, "W6_rows.work.jsonl")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
with open(os.path.join(HERE, "quotes_used.txt"), "w", encoding="utf-8", newline="\n") as f:
    for w, cv, t in QUOTES:
        f.write("%s\t%s\t%s\n" % (w, cv, t))
print(len(rows), "rows;", len(QUOTES), "quotes ->", out)
