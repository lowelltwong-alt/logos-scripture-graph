# gen_w3.py - builds W3_rows.jsonl (attempt rom_writer_W3_a1, execution rom_writer_W3_a1#e1). Writes only into OUT\work.
# Every Greek string is sliced by word index from Rom_rp.txt / Rom_sbl.txt through rom_lib; none is typed.
import sys, json, re, difflib, importlib.util
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
T = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools")
spec = importlib.util.spec_from_file_location("rom_lib", T / "rom_lib.py")
R = importlib.util.module_from_spec(spec); sys.modules["rom_lib"] = R; spec.loader.exec_module(R)
OUTF = Path(sys.argv[1])
W = R.load_witnesses(); RP, SB = W["rp"], W["sbl"]
PM = R.load_pmarks()
k = lambda r: tuple(int(n) for n in (r if isinstance(r, str) else r["ref"]).split(".")[1:])
RPPIL = {k(x) for x in PM["rp_paragraph_starts"]}
SIGNS = {k(x) for x in PM["sbl_variant_sites"]}
DIFF = {k(x) for x in PM["rp_sbl_differences"]}
ORDER = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
ATTR = "Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary"


def G(face, c, v, i, j=None):
    t = (RP if face == "rp" else SB)[(c, v)]
    ws = t.split(" ")
    s = " ".join(ws[i:j] if j is not None else ws[i:])
    assert s and s in t, (face, c, v, i, j)
    return '%s:Rom.%d.%d "%s"' % (face, c, v, s)


def rng(a, b):
    return ORDER[ORDER.index(a):ORDER.index(b) + 1]


def cvs(xs):
    return ", ".join("%d:%d" % x for x in xs)


SBL_LEAD = ["where SBLGNT reads", "and SBLGNT reads", "against which SBLGNT reads"]


def disclose(x, n):
    """Short byte-sliced RP and SBLGNT windows around the first skeleton difference of verse x."""
    rw, sw = RP[x].split(" "), SB[x].split(" ")
    rk = [R.skeleton(w).strip() for w in rw]; sk = [R.skeleton(w).strip() for w in sw]
    ops = [o for o in difflib.SequenceMatcher(None, rk, sk, autojunk=False).get_opcodes() if o[0] != "equal"]
    assert ops, x
    _, i1, i2, j1, j2 = ops[0]
    a, b = max(0, i1 - 1), min(len(rw), max(i2, i1 + 1) + 1)
    c, d = max(0, j1 - 1), min(len(sw), max(j2, j1 + 1) + 1)
    b, d = min(b, a + 6), min(d, c + 6)
    more = "" if len(ops) == 1 else ", with %d further difference site(s) in the verse" % (len(ops) - 1)
    return "%d:%d: %s %s %s%s (EXTRACTED, sliced)." % (x[0], x[1], G("rp", x[0], x[1], a, b), SBL_LEAD[n % 3],
                                                     G("sbl", x[0], x[1], c, d), more)


MARK_LEAD = [("SBLGNT critical-sign verses of this span, listed as bare locations: ", "RP/SBLGNT difference verses of this span: "),
             ("Sign sites (SBLGNT, variant marking only, never a seam driver) in the span: ", "Verses where RP and SBLGNT wording differ on the skeleton: "),
             ("Bare locations of the SBLGNT signs inside the row: ", "Difference verses held by the row: ")]


def marks(span, n):
    vs = rng(*span)
    after = ORDER[ORDER.index(span[1]) + 1]
    s, d = [x for x in vs if x in SIGNS], [x for x in vs if x in DIFF]
    L = MARK_LEAD[n % 3]
    out = []
    out.append((L[0] + cvs(s) + " (EXTRACTED, " + SRC_S[n % 3] + ").") if s else
               NOSIGN[n % 3])
    out.append((L[1] + cvs(d) + " (EXTRACTED, " + SRC_D[n % 3] + "), " + EACH[n % 3]) if d else
               NODIFF[n % 3])
    pil = [x for x in vs + [after] if x in RPPIL]
    out.append(("RP pilcrow in this row's disclosure set (first verse, interior, verse after the last): " + cvs(pil) +
                " (EXTRACTED); it informs and decides nothing (INFERRED).") if pil else NOPIL[n % 3])
    for i, x in enumerate(d):
        out.append(disclose(x, n + i))
    return out, s, d


TIERS = "MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE"
TPAREN = re.compile(r"\((" + TIERS + r")([^()]*)\)")
NOPIL = ["The row's disclosure set (its first verse, interior verses and the verse after its last) holds no RP pilcrow (EXTRACTED).",
         "No RP pilcrow falls on the first verse, inside, or on the verse after the last of this row (EXTRACTED).",
         "RP pilcrows: none at the front seam, none inside, none at the end seam (EXTRACTED)."]


def tier(s):
    def rep(m):
        rest = m.group(2).lstrip(" ,:;")
        rest = re.sub(r"\b(" + TIERS + r")\b", r"(\1)", rest)
        return "(%s) [%s]" % (m.group(1), rest) if rest else "(%s)" % m.group(1)
    return TPAREN.sub(rep, s)


ATTR_NOTE = ["The attribution line closing these notes is a licence statement, not a claim (EXTRACTED).",
             "What follows is the licence attribution, which asserts nothing about the text (EXTRACTED).",
             "Licence attribution, carried as the brief requires and claiming nothing (EXTRACTED):"]

SRC_S = ["pmarks_Rom.json sbl_variant_sites", "the variant-site key of the pmarks file", "sign list read by script from pmarks_Rom.json"]
SRC_D = ["pmarks_Rom.json rp_sbl_differences", "the difference key of the pmarks file", "difference list read by script from pmarks_Rom.json"]
EACH = ["each disclosed below (EXTRACTED).", "and every one is sliced in both witnesses below (EXTRACTED).", "with both readings shown after this list (EXTRACTED)."]
NOSIGN = ["No verse of the span is an SBLGNT sign site (EXTRACTED, pmarks_Rom.json sbl_variant_sites).",
          "The span holds no SBLGNT critical sign (EXTRACTED, the variant-site key of the pmarks file).",
          "SBLGNT signs inside this row: none (EXTRACTED, sign list read by script from pmarks_Rom.json)."]
NODIFF = ["No verse of the span is an RP/SBLGNT difference verse (EXTRACTED, pmarks_Rom.json rp_sbl_differences).",
          "RP and SBLGNT print the same skeleton wording in every verse here (EXTRACTED, the difference key of the pmarks file).",
          "Difference verses inside this row: none (EXTRACTED, difference list read by script from pmarks_Rom.json)."]

ROWS = []


def row(span, parent, unit, conf, lit, rationale, refs, rival, signals, notes, frontier):
    n = len(ROWS)
    m, s, d = marks(span, n)
    dn = tier(" ".join(notes + m)) + " " + ATTR_NOTE[n % 3] + " " + ATTR
    rationale, rival, signals = tier(rationale), tier(rival), [tier(x) for x in signals]
    ROWS.append({
        "decision_id": "W3-%03d" % (n + 1), "book": "Rom", "model_id": "M8_fable", "chunk_index_in_book": n + 1,
        "span": "Rom.%d.%d-Rom.%d.%d" % (span[0] + span[1]),
        "boundary_rationale": rationale, "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rival, "literature_type_guess": lit, "confidence": conf,
        "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
        "frontier_flag_considered": frontier, "non_authorizing": True, "review_status": "pending",
        "parent_collection": parent, "unit_type": unit, "writer_part": "W3", "writer_decision_id": "W3-%d" % (n + 1),
        "writer_attempt_id": "rom_writer_W3_a1", "observed_substrate_signals": signals, "device_notes": dn,
        "language": "G"})


P09, P10, P11, P12 = "P09 (Abraham)", "P10 (Peace and hope of the justified)", "P11 (Adam and Christ)", \
    "P12 (Dead to sin: the first objection)"

# ---------------------------------------------------------------- P09 4:1-4:25
row(((4, 1), (4, 3)), P09, "diatribe_exchange", "medium_low", "diatribe question answered from Scripture",
    "Onset 4:1, near side: the verse opens with the DIATRIBE_QUESTION formula ti_oun_eroumen, " + G("rp", 4, 1, 0, 3) +
    ", and names a new subject, Abraham (EXTRACTED, rom_device_inventory.json; subject reading INFERRED). Far side: the row "
    "before closes on the me genoito answer of 3:31, " + G("rp", 3, 31, 6, 11) + ", so the question opens after an "
    "objection has been answered (EXTRACTED); 4:1 is a cal_no_onset verse and that completed answer is the closure C1 asks "
    "for (EXTRACTED, strategy_plan_Rom.json). The 3:31/4:1 seam is the plan's parent seam (A), with the rival 3:30/3:31 "
    "recorded by the plan (EXTRACTED, book_strategy_Rom.md section 5). Close 4:3, near side: the question of 4:1 and the "
    "denial of 4:2 are answered by the CITATION formula and its quotation, " + G("rp", 4, 3, 0, 5) + " then " +
    G("rp", 4, 3, 5, 10) + ", and the quotation ends with the verse (EXTRACTED for the formula; extent INFERRED). Far side: "
    "4:4 opens with a dative participle and de, " + G("rp", 4, 4, 0, 3) + ", a gloss on the quotation's reckoning verb "
    "rather than a new question (INFERRED); the reckoning stem runs on through 4:3-4:6 and 4:8 (MEASURED by this lane's "
    "skeleton sweep), so the far side links forward and the close is weak (INFERRED).",
    ["rp:Rom.4.1 [WARRANT-onset:near] DIATRIBE_QUESTION formula ti_oun_eroumen heads the verse (EXTRACTED)",
     "rp:Rom.3.31 [WARRANT-onset:far] ME_GENOITO answer completes the objection before the seam (EXTRACTED)",
     "rp:Rom.4.3 [WARRANT-close:near] CITATION formula legei_he_graphe with its quotation (EXTRACTED)",
     "rp:Rom.4.4 [WARRANT-close:far] dative participle gloss on the quoted verb; a forward link (INFERRED)",
     "rp:Rom.4.4-Rom.4.8 [WARRANT-rival:merge] 4.3/4.4 forward merge to the end of the David citation, weighed and declined (INFERRED)",
     "rp:Rom.3.30-Rom.4.4 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "One row 4:1-4:8, closing where the David citation of 4:7-4:8 ends: the quotation at 4:3 is glossed by 4:4-4:5 and "
    "corroborated by a second CITATION formula at 4:6, " + G("rp", 4, 6, 0, 4) + ", so 4:1-4:8 forms one question, "
    "answer and exposition (INFERRED). Rejected because the granularity rule asks for the smallest unit with an onset and a "
    "closure, and the question with its scriptural answer closes at 4:3 (INFERRED); the merge stays the main rival and "
    "goes to review (INFERRED).",
    ["DIATRIBE_QUESTION (4:1)", "ME_GENOITO (3:31, far side)", "CITATION (4:3)",
     "sweep question form (4:3, book_strategy_Rom.md section 2)", "SBLGNT sign sites 4:1, 4:2", "difference verses 4:1, 4:2"],
    ["Voice: the question of 4:1 is put in the first person plural and answered in Paul's voice, and no interlocutor's words "
     "are marked off here (INFERRED). The quoted source of 4:3 is named in prose only, and its Hebrew and Greek scriptural "
     "forms are not staged (UNAVAILABLE). 4:3 is in the sweep's question-form list, not the family (EXTRACTED, "
     "book_strategy_Rom.md section 2), and no me genoito stands at 4:3 or 4:4, so ending here meets C2 (EXTRACTED)."],
    True)

row(((4, 4), (4, 8)), P09, "scriptural_exposition", "medium_low", "exposition of a quoted text with a second scriptural witness",
    "Onset 4:4, near side: two parallel dative participles with de, " + G("rp", 4, 4, 0, 3) + ", with its negated counterpart opening the next verse, " + G("rp", 4, 5, 0, 4) +
    ", set the one who works against the one who does not, applying the reckoning verb of the 4:3 quotation (INFERRED). "
    "Far side: 4:3 ends on its quotation, so a citation has closed before the seam (EXTRACTED for the CITATION formula at 4:3; "
    "extent INFERRED). The seam is weak because 4:4 glosses 4:3 directly (INFERRED). Close 4:8, near side: the second "
    "CITATION formula, " + G("rp", 4, 6, 0, 4) + ", introduces a beatitude pair at 4:7-4:8 that ends with " +
    G("rp", 4, 8, 4, 8) + " (EXTRACTED for the formula; extent INFERRED), so the citation ends at the verse's end (INFERRED). "
    "Far side: 4:9 takes up the beatitude noun with a demonstrative and oun, " + G("rp", 4, 9, 0, 4) + ", and turns to a new "
    "question about circumcision (INFERRED).",
    ["rp:Rom.4.4 [WARRANT-onset:near] dative participle pair opens the gloss on the quoted verb (INFERRED)",
     "rp:Rom.4.3 [WARRANT-onset:far] CITATION formula legei_he_graphe; its quotation ends the verse (EXTRACTED)",
     "rp:Rom.4.6 [WARRANT-close:interior] CITATION formula david_legei introduces the beatitudes (EXTRACTED)",
     "rp:Rom.4.8 [WARRANT-close:near] the beatitude quotation ends; citation ends with the verse (INFERRED)",
     "rp:Rom.4.9 [WARRANT-close:far] demonstrative with oun resumes the beatitude noun in a new question (INFERRED)",
     "rp:Rom.4.3-Rom.4.9 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "Opening the row at 4:6 instead, so that 4:1-4:5 holds question, quotation and gloss, and 4:6-4:8 holds the David "
    "citation alone (INFERRED). Rejected: 4:6 opens with a comparative, " + G("rp", 4, 6, 0, 2) + ", that ties the citation "
    "to the gloss of 4:4-4:5, and a citation stays in the row of the argument it serves (INFERRED; strategy section 6 rule, "
    "EXTRACTED). The merge 4:1-4:8 is the other rival, recorded at W3-001 (INFERRED).",
    ["CITATION (4:6)", "CITATION (4:3, far side)", "SBLGNT sign site 4:8", "difference verse 4:8"],
    ["The quoted psalm source of 4:7-4:8 is named in prose only, and no scriptural Hebrew or Greek source is staged "
     "(UNAVAILABLE). The beatitude pair carries no formula of its own, and its start is taken from the 4:6 formula (EXTRACTED) "
     "and its end from the return of Paul's own question at 4:9 (INFERRED)."],
    True)

row(((4, 9), (4, 12)), P09, "scriptural_exposition", "medium", "question and answer on the timing of the reckoning",
    "Onset 4:9, near side: a demonstrative with oun, " + G("rp", 4, 9, 0, 4) + ", resumes the beatitude of 4:6-4:8 and puts an "
    "alternative question on circumcision and uncircumcision (INFERRED; no DIATRIBE_QUESTION family hit at 4:9, EXTRACTED). "
    "The verse then restates the 4:3 quotation, " + G("rp", 4, 9, 15, 22) + " (EXTRACTED, sliced). Far side: 4:8 ends the "
    "beatitude citation (INFERRED). Interior: 4:10 asks how and answers itself, " + G("rp", 4, 10, 9, 15) +
    " (EXTRACTED, sliced; 4:10 is in the sweep question list, book_strategy_Rom.md section 2, EXTRACTED). Close 4:12, near "
    "side: the father clauses of 4:11-4:12 end on " + G("rp", 4, 12, -3) + ", which completes the answer that Abraham is "
    "father of both groups (INFERRED). Far side: 4:13 opens with a negated gar clause, " + G("rp", 4, 13, 0, 6) +
    ", that brings in a new term, the promise, together with law (INFERRED; the promise stem first stands at 4:13 in "
    "chapter 4, MEASURED). The gar of 4:13 is a link across the seam and counts against it (INFERRED).",
    ["rp:Rom.4.9 [WARRANT-onset:near] demonstrative with oun opens an alternative question (INFERRED)",
     "rp:Rom.4.8 [WARRANT-onset:far] the beatitude citation ends before the seam (INFERRED)",
     "rp:Rom.4.10 [WARRANT-close:interior] question formula of the sweep list, answered in the same verse (EXTRACTED)",
     "rp:Rom.4.12 [WARRANT-close:near] the father clauses close on Abraham (INFERRED)",
     "rp:Rom.4.13 [WARRANT-close:far] negated gar clause introduces the promise and law (INFERRED)",
     "rp:Rom.4.8-Rom.4.13 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "A seam at 4:10/4:11, isolating the question and its self-answer in 4:9-4:10 and starting a row on the "
    "circumcision sign at 4:11 (INFERRED). Rejected: 4:11 opens with kai and continues the answer of 4:10 without a new subject, "
    "and the purpose clauses of 4:11-4:12 complete that answer (INFERRED).",
    ["sweep question form (4:10)", "SBLGNT sign sites 4:9, 4:11, 4:12", "difference verses 4:9, 4:11, 4:12"],
    ["The 4:9 question carries no inventory formula, and its question status rests on the alternative construction (INFERRED), "
     "not on edition punctuation, which decides nothing (EXTRACTED, strategy section 8 rule 3). The restated quotation in "
     "4:9 carries an introducing verb, not a CITATION family formula (EXTRACTED: 4:9 is in no CITATION list)."],
    False)

row(((4, 13), (4, 17)), P09, "scriptural_exposition", "medium_low", "argument on promise and law closed by a citation",
    "Onset 4:13, near side: a negated gar clause sets promise against law, " + G("rp", 4, 13, 0, 6) + " (EXTRACTED, sliced); "
    "the promise stem stands at 4:13, 4:14, 4:16, 4:20 and 4:21 and the law stem at 4:13-4:16 (MEASURED). Far side: 4:12 "
    "closes the father clauses on Abraham (INFERRED). Interior: the INFERENTIAL dia touto heads 4:16, " +
    G("rp", 4, 16, 0, 4) + " (EXTRACTED); tested first as a conclusion, it draws the inference from 4:13-4:15 and opens no row "
    "(EXTRACTED for the family; reading INFERRED). Close 4:17, near side: the CITATION formula kathos_gegraptai, " +
    G("rp", 4, 17, 0, 3) + ", brings a quotation that sits inside the relative clause begun in 4:16, and the verse ends on a "
    "divine predication, " + G("rp", 4, 17, -6) + " (EXTRACTED for the formula; syntax INFERRED). Far side: 4:18 opens "
    "with a relative pronoun, " + G("rp", 4, 18, 0, 6) + ", and turns from the promise-and-law argument to a portrait of "
    "Abraham hoping against hope (INFERRED). The relative pronoun is a syntactic link across the seam and counts against "
    "it (INFERRED).",
    ["rp:Rom.4.13 [WARRANT-onset:near] negated gar clause sets promise against law (INFERRED)",
     "rp:Rom.4.12 [WARRANT-onset:far] father clauses close on Abraham (INFERRED)",
     "rp:Rom.4.16 [WARRANT-close:interior] INFERENTIAL formula dia_touto read as a conclusion (EXTRACTED)",
     "rp:Rom.4.17 [WARRANT-close:near] CITATION formula kathos_gegraptai; divine predication ends the verse (EXTRACTED)",
     "rp:Rom.4.18 [WARRANT-close:far] relative pronoun opens the portrait of Abraham's hope (INFERRED)",
     "rp:Rom.4.16 [WARRANT-rival:near] 4.15/4.16 INFERENTIAL dia touto as a row onset (EXTRACTED)",
     "rp:Rom.4.15 [WARRANT-rival:far] 4.15/4.16 the law-and-wrath maxim behind the rival onset (INFERRED)",
     "rp:Rom.4.12-Rom.4.18 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "A row onset at 4:16 on dia touto, with 4:13-4:15 as one row and 4:16-4:22 as the next (INFERRED). Rejected: 4:16 is a "
    "cal_no_onset verse and the row before it would close on the law-and-wrath maxim of 4:15, which is no closure of the "
    "kinds C1 lists (EXTRACTED, strategy_plan_Rom.json), and the inference is tested first as a conclusion of 4:13-4:15 "
    "(EXTRACTED, strategy section 2 rule). A merged 4:13-4:22 runs to ten verses (INFERRED).",
    ["INFERENTIAL (4:16)", "CITATION (4:17)", "SBLGNT sign sites 4:13, 4:15", "difference verses 4:13, 4:15"],
    ["The quotation in 4:17 stands inside a parenthesis on the RP and SBLGNT punctuation, and punctuation is edition evidence "
     "and decides nothing (EXTRACTED, strategy section 8 rule 3), and the syntactic tie of 4:16 to 4:17 is read from the "
     "relative clause (INFERRED). The quoted source is named in prose only (UNAVAILABLE as a staged text)."],
    True)

row(((4, 18), (4, 22)), P09, "scriptural_exposition", "medium_low", "narrative portrait of faith closed by an inferential conclusion",
    "Onset 4:18, near side: a relative pronoun turns to Abraham's hope, " + G("rp", 4, 18, 0, 6) + ", and the verse carries a "
    "citation introduced by " + G("rp", 4, 18, -8, -5) + " (EXTRACTED, sliced; that formula is in the sweep list, not the "
    "family, book_strategy_Rom.md section 2, EXTRACTED). Far side: 4:17 closes on its citation and a divine predication "
    "(INFERRED). The onset is a relative clause and therefore weak (INFERRED). Close 4:22, near side: dio heads the verse, " +
    G("rp", 4, 22, 0, 6) + ", and tested first as a conclusion it concludes 4:18-4:21 by repeating the wording of the 4:3 "
    "quotation (EXTRACTED, sliced; dio at 4:22 is a non-family inferential, strategy section 2, EXTRACTED; reading "
    "INFERRED). Far side: 4:23 turns from Abraham to the readers, " + G("rp", 4, 23, 0, 6) + " (EXTRACTED, sliced), a change "
    "of reference group that the first person plural of 4:24-4:25 confirms (MEASURED: the plural pronoun first stands at "
    "4:24 inside 4:23-4:25).",
    ["rp:Rom.4.18 [WARRANT-onset:near] relative pronoun opens the hope portrait; sweep citation formula (EXTRACTED)",
     "rp:Rom.4.17 [WARRANT-onset:far] citation and divine predication close the row before (INFERRED)",
     "rp:Rom.4.22 [WARRANT-close:near] dio concludes and repeats the quotation of 4:3 (INFERRED)",
     "rp:Rom.4.23 [WARRANT-close:far] the writing is applied beyond Abraham (INFERRED)",
     "rp:Rom.4.23-Rom.4.25 [WARRANT-rival:merge] 4.22/4.23 the merge that keeps the reckoning wording together (INFERRED)",
     "rp:Rom.4.17-Rom.4.23 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "Merging 4:18-4:25 into one row on the shared reckoning wording of 4:22-4:24 (MEASURED: the reckoning stem stands at "
    "4:22, 4:23 and 4:24). Rejected: 4:23 opens a contrast, not this one alone but also us, and moves the reference from "
    "Abraham to the readers (INFERRED); the merged row would hold eight verses with two subjects (INFERRED).",
    ["CITATION-like formula kata_to_eiremenon (4:18, sweep list)", "dio non-family inferential (4:22)",
     "SBLGNT sign sites 4:19, 4:22", "difference verses 4:19, 4:20, 4:22"],
    ["4:22 is a difference verse whose dio clause carries this row's close: RP prints kai after dio and SBLGNT does not, "
     "and both print dio (EXTRACTED, sliced below), so the close stands on either witness (INFERRED). 4:19 carries the "
     "negative particle in RP that SBLGNT lacks (EXTRACTED, sliced below); the reading moves no seam (INFERRED)."],
    True)

row(((4, 23), (4, 25)), P09, "argument", "medium", "application to the readers closed by a confessional formula",
    "Onset 4:23, near side: " + G("rp", 4, 23, 0, 6) + " sets a contrast that 4:24 completes with " + G("rp", 4, 24, 0, 4) +
    " (EXTRACTED, sliced), moving the reckoning from Abraham to the readers (INFERRED). Far side: 4:22 concludes with dio and "
    "the quotation's wording (INFERRED). Close 4:25, near side: a relative-clause confessional formula in two balanced "
    "members, " + G("rp", 4, 25, 0, 6) + " and " + G("rp", 4, 25, 6) + " (EXTRACTED, sliced; formula status REPORTED by "
    "the strategy's hardness entry, INFERRED here). Far side: 5:1 resumes the last noun of 4:25 with an aorist participle "
    "and oun, " + G("rp", 5, 1, 0, 4) + ", and turns to the first person plural of peace with God (INFERRED); the plan sets "
    "the parent seam 4:25/5:1 here and grades it B (EXTRACTED, book_strategy_Rom.md section 5). The word link across the "
    "seam counts against it (INFERRED).",
    ["rp:Rom.4.23 [WARRANT-onset:near] contrast clause applies the writing beyond Abraham (INFERRED)",
     "rp:Rom.4.22 [WARRANT-onset:far] dio conclusion of the row before (INFERRED)",
     "rp:Rom.4.25 [WARRANT-close:near] relative-clause confessional formula closes the parent (REPORTED)",
     "web:Rom.5.1 [WARRANT-close:far] the participle resumes the justification noun; parent seam graded B (EXTRACTED)",
     "rp:Rom.4.22-Rom.5.1 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "No seam at 4:25/5:1, carrying the row on into 5:1-5:2 on the word link of the justification stem (MEASURED: that stem "
    "stands in 4:25 and 5:1). Rejected: 4:25/5:1 is a parent seam of the plan and a hard row boundary (EXTRACTED, strategy "
    "section 8 rule 1); which of 5:1, 5:12 or 6:1 is the macro hinge is a class question for Fable, not this row's "
    "(EXTRACTED, strategy section 1).",
    ["confessional formula (4:25)", "first person plural turn (4:24-4:25)"],
    ["Reception note: readings of the two members of 4:25 differ by tradition and are not adjudicated here (INFERRED). "
     "The macro hinge at 5:1 is disclosed, not decided (EXTRACTED, strategy section 1)."],
    True)

# ---------------------------------------------------------------- P10 5:1-5:11
row(((5, 1), (5, 5)), P10, "argument", "medium", "statement of the benefits of justification with a climactic chain",
    "Onset 5:1, near side: " + G("rp", 5, 1, 0, 6) + " opens on an aorist participle of the justification stem with oun and "
    "a first person plural verb (EXTRACTED, sliced; grammatical labels INFERRED); no inventory device opens here "
    "(EXTRACTED). Far side: 4:25 closes P09 on its confessional formula (REPORTED, strategy section 5). The parent seam is "
    "graded B and is one of the contested macro hinges (EXTRACTED, book_strategy_Rom.md sections 1 and 5). Interior: the "
    "OU_MONON_DE climax at 5:3 heads a chain from affliction to hope (EXTRACTED for the family; chain INFERRED). Close 5:5, "
    "near side: the chain ends with the gift of the Spirit, " + G("rp", 5, 5, -6) + " (EXTRACTED, sliced). Far side: 5:6 "
    "opens with gar and a new statement about Christ dying for the ungodly, " + G("rp", 5, 6, 0, 3) + " (EXTRACTED, "
    "sliced); the gar is a link across the seam and counts against it (INFERRED).",
    ["rp:Rom.5.1 [WARRANT-onset:near] participle with oun opens a first person plural statement (INFERRED)",
     "rp:Rom.4.25 [WARRANT-onset:far] confessional formula closes the parent before (REPORTED)",
     "rp:Rom.5.3 [WARRANT-close:interior] OU_MONON_DE formula heads the chain to hope (EXTRACTED)",
     "rp:Rom.5.5 [WARRANT-close:near] the chain ends on the gift of the Spirit (INFERRED)",
     "rp:Rom.5.6 [WARRANT-close:far] gar clause turns to Christ's death for the ungodly (INFERRED)",
     "rp:Rom.4.25-Rom.5.6 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "A row 5:1-5:11 for the whole parent, read as one statement framed by boasting at 5:2-5:3 and 5:11 (MEASURED: the boast "
    "stem stands at 5:2, 5:3 and 5:11). Rejected: the eleven verses hold two sub-movements, the chain ending in 5:5 and "
    "the death-for-the-ungodly argument from 5:6, and the granularity rule asks for the smaller unit (INFERRED).",
    ["OU_MONON_DE (5:3)", "hope stem (5:2, 5:4, 5:5)", "SBLGNT sign sites 5:1, 5:3"],
    ["5:1 is an SBLGNT sign site, not a difference verse (EXTRACTED, pmarks_Rom.json); both staged witnesses print the "
     "same verb form, and the indicative-or-hortatory question is metadata, not decided here (EXTRACTED, strategy section 3). "
     "The hope-and-love inclusio with 8:18-39 that a check lane reported stays with Fable and promotes no seam (REPORTED, "
     "strategy section 1)."],
    True)

row(((5, 6), (5, 8)), P10, "argument", "medium_low", "argument on Christ's death for the weak, framed by a repeated verb",
    "Onset 5:6, near side: " + G("rp", 5, 6, 0, 3) + " opens a statement about Christ's death for the ungodly (EXTRACTED, "
    "sliced). Far side: 5:5 ends the chain on the gift of the Spirit (INFERRED). The gar ties 5:6 to the love named in 5:5 "
    "and weakens the seam (INFERRED). Interior: 5:6 and 5:8 both end on the same verb, " + G("rp", 5, 6, -3) + " closing 5:6, and at the close of the second verse named, " +
    G("rp", 5, 8, -4) + " (MEASURED: the last skeleton word of both verses is the same aorist), an inclusio round the "
    "maxim of 5:7 (INFERRED). Close 5:8, near side: Christ's death on behalf of the speakers is named as the proof of God's love (INFERRED). Far side: 5:9 "
    "opens an a fortiori inference with oun, " + G("rp", 5, 9, 0, 3) + " (EXTRACTED, sliced); the phrase much more stands "
    "at 5:10, 5:15 and 5:17 as well (MEASURED), so the a fortiori form opens a new step (INFERRED).",
    ["rp:Rom.5.6 [WARRANT-onset:near] gar clause on Christ's death for the ungodly (INFERRED)",
     "rp:Rom.5.5 [WARRANT-onset:far] the chain ends on the gift of the Spirit (INFERRED)",
     "rp:Rom.5.8 [WARRANT-close:near] verse-final aorist repeats that of 5:6, an inclusio (MEASURED)",
     "rp:Rom.5.9 [WARRANT-close:far] a fortiori inference with oun opens the next step (INFERRED)",
     "rp:Rom.5.5-Rom.5.9 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "A row 5:6-5:11 running to the OU_MONON_DE close of the parent, on the ground that 5:9-5:10 argue from the death named "
    "in 5:6-5:8 (INFERRED). Rejected: the repeated verse-final verb of 5:6 and 5:8 closes a frame (MEASURED, INFERRED as a "
    "frame) and 5:9 opens with an inferential form that starts a new step (INFERRED); the merge stays the main rival "
    "(INFERRED).",
    ["verse-final repeated aorist (5:6, 5:8)", "SBLGNT sign site 5:6", "difference verse 5:6"],
    ["5:6 is a difference verse at this row's onset: RP opens with the particle pair and the name, and SBLGNT prints the "
     "pair inside a sign span and repeats the adverb later in the verse (EXTRACTED, sliced below); the onset rests on the "
     "subject change, which both print (INFERRED)."],
    True)

row(((5, 9), (5, 11)), P10, "argument", "medium", "a fortiori argument closed by a climactic boast",
    "Onset 5:9, near side: " + G("rp", 5, 9, 0, 3) + " draws an a fortiori inference (EXTRACTED, sliced; reading INFERRED). "
    "Far side: 5:8 closes the frame of the repeated verse-final verb (MEASURED). Interior: 5:10 repeats the a fortiori "
    "form and brings in reconciliation (MEASURED: the reconciliation stem stands at 5:10 and 5:11 only within 5:1-5:11). "
    "Close 5:11, near side: the OU_MONON_DE climax, " + G("rp", 5, 11, 0, 3) + ", ends on the reconciliation now received, " +
    G("rp", 5, 11, -6) + " (EXTRACTED, sliced). Far side: 5:12 opens with the INFERENTIAL dia touto and a comparison, " +
    G("rp", 5, 12, 0, 6) + " (EXTRACTED); the plan sets the parent seam 5:11/5:12 here and grades it A (EXTRACTED, "
    "book_strategy_Rom.md section 5).",
    ["rp:Rom.5.9 [WARRANT-onset:near] a fortiori inference with oun (INFERRED)",
     "rp:Rom.5.8 [WARRANT-onset:far] the frame of the repeated aorist closes (MEASURED)",
     "rp:Rom.5.11 [WARRANT-close:near] OU_MONON_DE climax closes the parent on reconciliation (EXTRACTED)",
     "rp:Rom.5.12 [WARRANT-close:far] INFERENTIAL formula dia_touto opens P11; parent seam graded A (EXTRACTED)",
     "rp:Rom.5.8-Rom.5.12 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "A seam at 5:10/5:11, taking 5:11 as a one-verse climactic row (INFERRED). Rejected: OU_MONON_DE is texture, never an "
    "onset (EXTRACTED, strategy section 2), and 5:11 continues the reconciliation of 5:10 (MEASURED stem, INFERRED link); a "
    "one-verse row is allowed only for a doxology, a benediction or the thesis (EXTRACTED, strategy section 6).",
    ["OU_MONON_DE (5:11)", "a fortiori form (5:9, 5:10)", "INFERENTIAL (5:12, far side)"],
    ["No verse of this row carries a witness difference or sign (EXTRACTED). The boast stem returns at 5:11 from 5:2-5:3 "
     "(MEASURED), a frame for the parent that corroborates its close and decides nothing alone (INFERRED)."],
    False)

# ---------------------------------------------------------------- P11 5:12-5:21
C1_LIST = ("C1 list check (EXTRACTED, strategy section 10): no me genoito answer, citation end, doxology, amen, "
           "benediction or addressee change stands on the near side of this seam, so the closure named here lies outside "
           "the C1 list and this onset rests on the plan's own seam or on the text signals named; it goes to Fable "
           "(INFERRED).")
row(((5, 12), (5, 14)), P11, "argument", "medium_low", "comparison begun and broken off, with an explanatory parenthesis",
    "Onset 5:12, near side: the INFERENTIAL dia touto heads the verse with a comparison clause, " + G("rp", 5, 12, 0, 6) +
    " (EXTRACTED for the family; clause reading INFERRED); an RP pilcrow stands at 5:12 and informs only (EXTRACTED). Far "
    "side: 5:11 closes P10 on the OU_MONON_DE climax (EXTRACTED for the family), the closure the plan's parent table names "
    "for this A seam (EXTRACTED, book_strategy_Rom.md section 5). " + C1_LIST + " Close 5:14, near side: the comparison of "
    "5:12 is left without its apodosis (INFERRED), 5:13 explains the universal sin with gar (INFERRED), and 5:14 ends on "
    "the typological statement " + G("rp", 5, 14, -5) + " (EXTRACTED, sliced), which closes the parenthesis by naming Adam "
    "as type (INFERRED). Far side: 5:15 opens a negated comparison, " + G("rp", 5, 15, 0, 5) + " (EXTRACTED, sliced), "
    "turning from likeness to unlikeness (INFERRED).",
    ["rp:Rom.5.12 [WARRANT-onset:near] INFERENTIAL formula dia_touto with an unfinished comparison (EXTRACTED)",
     "rp:Rom.5.11 [WARRANT-onset:far] OU_MONON_DE formula closes the parent before (EXTRACTED)",
     "rp:Rom.5.14 [WARRANT-close:near] typological statement closes the parenthesis (INFERRED)",
     "rp:Rom.5.15 [WARRANT-close:far] negated comparison turns to unlikeness (INFERRED)",
     "rp:Rom.5.18 [WARRANT-rival:near] 5.17/5.18 the comparison resumed with ara oun (EXTRACTED)",
     "rp:Rom.5.17 [WARRANT-rival:far] 5.17/5.18 the third a fortiori comparison behind the rival seam (INFERRED)",
     "rp:Rom.5.11-Rom.5.15 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "One row 5:12-5:17, reading the parenthesis as 5:13-5:17 so that the broken comparison is resumed at 5:18 (EXTRACTED as "
    "the strategy's named alternative, section 7). Rejected on balance: 5:14 closes on the type statement and 5:15 opens "
    "a run of negated comparisons that is a sub-unit of its own (INFERRED); the 5:13-5:14 and 5:13-5:17 extents are both "
    "live and the choice is not measurable here (INFERRED).",
    ["INFERENTIAL (5:12)", "RP pilcrow (5:12) (EXTRACTED)", "comparison wording (5:12, 5:15, 5:18, 5:19, 5:21)", "difference verse 5:14"],
    ["Anacoluthon: 5:12 ends on a dash in both witnesses, which is edition punctuation and decides nothing (EXTRACTED, "
     "strategy section 7); the text signal is the comparison opened at 5:12 whose apodosis is not in the verse (INFERRED). "
     "The rival extents of the parenthesis, to 5:14 or to 5:17, are stated and not decided (INFERRED). Reception note: the "
     "phrase " + G("rp", 5, 12, -4, -2) + " is read causally in some traditions and as a relative phrase referring to the "
     "one man in others, the latter associated with the Latin interpretive tradition (ASSUMED); no reception source is "
     "staged and the readings are attributed, not adjudicated (UNAVAILABLE). Comparison wording: the hosper stem stands at "
     "5:12, 5:19 and 5:21 and the houtos stem at 5:12, 5:15, 5:18, 5:19 and 5:21 (MEASURED)."],
    True)

row(((5, 15), (5, 17)), P11, "argument", "medium_low", "series of contrasts between trespass and gift",
    "Onset 5:15, near side: " + G("rp", 5, 15, 0, 9) + " opens a negated comparison of trespass and gift (EXTRACTED, "
    "sliced). Far side: 5:14 ends on the type statement that closes the parenthesis (INFERRED). Interior: 5:16 repeats the "
    "negated comparison, " + G("rp", 5, 16, 0, 3) + " (EXTRACTED, sliced). Close 5:17, near side: a third conditional with "
    "the a fortiori phrase, " + G("rp", 5, 17, 12, 14) + ", closes the series on the coming reign of the recipients of grace, " +
    G("rp", 5, 17, -5) + " (EXTRACTED, sliced; reading INFERRED). Far side: 5:18 resumes the comparison of 5:12 with the "
    "INFERENTIAL ara oun, " + G("rp", 5, 18, 0, 6) + " (EXTRACTED for the family).",
    ["rp:Rom.5.15 [WARRANT-onset:near] negated comparison of trespass and gift (INFERRED)",
     "rp:Rom.5.14 [WARRANT-onset:far] type statement closes the parenthesis (INFERRED)",
     "rp:Rom.5.17 [WARRANT-close:near] third a fortiori conditional closes the series (INFERRED)",
     "rp:Rom.5.18 [WARRANT-close:far] INFERENTIAL formula ara_oun resumes the comparison (EXTRACTED)",
     "rp:Rom.5.14-Rom.5.18 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "Joining 5:15-5:17 to 5:12-5:14 as one parenthesis 5:13-5:17 inside a row 5:12-5:17 (EXTRACTED as the strategy's named "
    "alternative, section 7). Rejected on balance for the reasons given at W3-010 (INFERRED); this is the region the "
    "strategy expects to be held medium_low (EXTRACTED, section 7).",
    ["a fortiori form (5:15, 5:17)", "comparison wording (5:15, 5:16)"],
    ["No verse of this row is a sign site or a difference verse (EXTRACTED). The negated comparison form of 5:15-5:16 is "
     "this lane's grammatical reading, with no morphology layer staged (INFERRED)."],
    True)

row(((5, 18), (5, 21)), P11, "argument", "medium_low", "resumed comparison and summary on law, sin and grace",
    "Onset 5:18, near side: the INFERENTIAL ara oun heads the verse and resumes the broken comparison of 5:12 in full form, " +
    G("rp", 5, 18, 0, 6) + " (EXTRACTED for the family; resumption INFERRED). Tested first as a conclusion, ara oun "
    "concludes the comparison begun at 5:12 rather than the contrasts of 5:15-5:17, so it opens the closing step (INFERRED). "
    "Far side: 5:17 closes the series of contrasts on its third a fortiori conditional (INFERRED). " + C1_LIST +
    " Close 5:21, near side: the purpose clause ends on the verse-final 'our Lord' phrase, " + G("rp", 5, 21, -6) +
    " (MEASURED by the strategy's generator, section 2; sliced here). Far side: 6:1 opens the DIATRIBE_QUESTION ti_oun_eroumen, " +
    G("rp", 6, 1, 0, 3) + " (EXTRACTED), and the plan sets the parent seam 5:21/6:1 here, grade A (EXTRACTED, "
    "book_strategy_Rom.md section 5).",
    ["rp:Rom.5.18 [WARRANT-onset:near] INFERENTIAL formula ara_oun resumes the comparison of 5:12 (EXTRACTED)",
     "rp:Rom.5.17 [WARRANT-onset:far] third a fortiori conditional closes the contrasts (INFERRED)",
     "rp:Rom.5.21 [WARRANT-close:near] verse-final our-Lord phrase closes the parent (REPORTED)",
     "rp:Rom.6.1 [WARRANT-close:far] DIATRIBE_QUESTION formula ti_oun_eroumen opens P12 (EXTRACTED)",
     "rp:Rom.5.20 [WARRANT-rival:near] 5.19/5.20 law brought in as a new subject (INFERRED)",
     "rp:Rom.5.19 [WARRANT-rival:far] 5.19/5.20 the explanatory comparison behind the rival seam (INFERRED)",
     "rp:Rom.5.17-Rom.6.1 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "A seam at 5:19/5:20, isolating the law clause of 5:20-5:21 as its own row (INFERRED). Rejected: 5:20-5:21 is two "
    "verses tied by a purpose clause to the reign language of 5:14 and 5:17 (MEASURED: the reign stem stands at 5:14, "
    "5:17, 5:21 and 6:12), and it completes the comparison series rather than opening a subject of its own (INFERRED).",
    ["INFERENTIAL (5:18)", "verse-final 'our Lord' phrase (5:21)", "comparison wording (5:18, 5:19, 5:21)",
     "DIATRIBE_QUESTION (6:1, far side)"],
    ["Reception note: the scope of the two universal phrases in 5:18 is read differently across traditions and is not "
     "adjudicated (ASSUMED); no reception source is staged (UNAVAILABLE). No verse of this row is a sign site or a "
     "difference verse (EXTRACTED)."],
    True)

# ---------------------------------------------------------------- P12 6:1-6:14
row(((6, 1), (6, 4)), P12, "diatribe_exchange", "medium", "objection, me genoito answer and explanation from baptism",
    "Onset 6:1, near side: the DIATRIBE_QUESTION ti_oun_eroumen, " + G("rp", 6, 1, 0, 3) + ", puts an objection drawn from "
    "the grace-abounding clause that ends P11, " + G("rp", 6, 1, 3, 10) + " (EXTRACTED, sliced); the question is answered by the ME_GENOITO of 6:2, " +
    G("rp", 6, 2, 0, 2) + " (EXTRACTED). Far side: 5:21 closes P11 on the verse-final 'our Lord' phrase (MEASURED by the "
    "strategy's generator, section 2). " + C1_LIST + " Interior: 6:3 is a DIATRIBE_QUESTION, " + G("rp", 6, 3, 0, 3) +
    ", that answers the counter-question of 6:2 from baptism and opens no row of its own here (EXTRACTED for the family; "
    "reading INFERRED). Close 6:4, near side: oun draws the conclusion of burial with him, " + G("rp", 6, 4, 0, 3) +
    ", and the verse ends on its purpose clause, " + G("rp", 6, 4, -3) + " (EXTRACTED, sliced). Far side: 6:5 opens a "
    "conditional with gar, " + G("rp", 6, 5, 0, 4) + ", on union with the form of his death (EXTRACTED, sliced); the gar "
    "is a link across the seam and counts against it (INFERRED). The baptism stem stands at 6:3 and 6:4 only within 6:1-6:14 "
    "(MEASURED).",
    ["rp:Rom.6.1 [WARRANT-onset:near] DIATRIBE_QUESTION formula ti_oun_eroumen puts the objection (EXTRACTED)",
     "rp:Rom.5.21 [WARRANT-onset:far] verse-final our-Lord phrase closes the parent before (REPORTED)",
     "rp:Rom.6.2 [WARRANT-close:interior] ME_GENOITO formula answers the question of 6:1 (EXTRACTED)",
     "rp:Rom.6.4 [WARRANT-close:near] oun conclusion and purpose clause close the baptism explanation (INFERRED)",
     "rp:Rom.6.5 [WARRANT-close:far] gar conditional turns to union with the form of death (INFERRED)",
     "rp:Rom.6.3 [WARRANT-rival:near] 6.2/6.3 DIATRIBE_QUESTION e_agnoeite as a row onset (EXTRACTED)",
     "rp:Rom.6.2 [WARRANT-rival:far] 6.2/6.3 the completed answer behind the rival onset (EXTRACTED)",
     "rp:Rom.5.21-Rom.6.5 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "A row 6:1-6:2 for the question with its answer, and a row opening at 6:3 on the DIATRIBE_QUESTION e_agnoeite, whose "
    "near side would then be a completed me genoito answer as C1 asks (EXTRACTED, strategy_plan_Rom.json). Rejected: 6:2 "
    "ends on a counter-question that 6:3-6:4 answer, so cutting at 6:2/6:3 would part a question from its answer "
    "(INFERRED; strategy section 6 rule, EXTRACTED). This seam is the main rival (INFERRED).",
    ["DIATRIBE_QUESTION (6:1, 6:3)", "ME_GENOITO (6:2)", "baptism stem (6:3, 6:4)", "SBLGNT sign site 6:1",
     "difference verse 6:1"],
    ["6:1 is a difference verse whose question carries this row's onset: RP prints an indicative-looking verb and SBLGNT a "
     "subjunctive-looking one inside a sign (EXTRACTED, sliced below; mood labels INFERRED); both print the formula that "
     "opens the row (EXTRACTED). C2: no row ends at 6:1, and the answer at 6:2 stays in this row (EXTRACTED)."],
    False)

row(((6, 5), (6, 10)), P12, "argument", "medium", "paired conditionals on dying and living with Christ",
    "Onset 6:5, near side: " + G("rp", 6, 5, 0, 4) + " opens the first of two conditionals on union with his death and "
    "resurrection (EXTRACTED, sliced). Far side: 6:4 closes on the purpose clause about a new manner of life (INFERRED). "
    "Interior: 6:7 states a maxim, " + G("rp", 6, 7, 0, 7) + ", and 6:8 opens the second conditional, " + G("rp", 6, 8, 0, 5) +
    " (EXTRACTED, sliced), parallel to 6:5 (INFERRED). Close 6:10, near side: the paired relative clauses end on " +
    G("rp", 6, 10, -6) + " (EXTRACTED, sliced), completing the death-and-life pair said of Christ (INFERRED). Far side: 6:11 "
    "turns to the second person plural with " + G("rp", 6, 11, 0, 4) + " (EXTRACTED, sliced); within 6:1-6:14 the second "
    "person plural pronouns first stand at 6:11 (MEASURED).",
    ["rp:Rom.6.5 [WARRANT-onset:near] first gar conditional on union with his death (INFERRED)",
     "rp:Rom.6.4 [WARRANT-onset:far] purpose clause closes the baptism explanation (INFERRED)",
     "rp:Rom.6.10 [WARRANT-close:near] paired relative clauses close on life toward God (INFERRED)",
     "rp:Rom.6.11 [WARRANT-close:far] turn to the second person plural; first such pronoun in the parent (MEASURED)",
     "rp:Rom.6.8 [WARRANT-rival:near] 6.7/6.8 the second conditional as a row onset (INFERRED)",
     "rp:Rom.6.7 [WARRANT-rival:far] 6.7/6.8 the maxim behind the rival onset (INFERRED)",
     "rp:Rom.6.4-Rom.6.11 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "Two rows 6:5-6:7 and 6:8-6:10, each a conditional closed by a statement, the first by the maxim of 6:7 (INFERRED). "
    "Rejected: the two conditionals are a matched pair on the same subject, dying and living with Christ, and neither "
    "half closes with a change of voice, addressee or subject (INFERRED).",
    ["paired conditionals (6:5, 6:8)", "maxim (6:7)", "death stem (6:2-6:5, 6:7-6:10)"],
    ["No verse of this row is a sign site or a difference verse (EXTRACTED). The death stem stands at 6:2-6:5 and 6:7-6:10 "
     "(MEASURED), so the subject runs across the 6:4/6:5 seam and the seam rests on the new conditional form (INFERRED)."],
    False)

row(((6, 11), (6, 14)), P12, "paraenesis", "medium_low", "application in the second person with imperatives",
    "Onset 6:11, near side: " + G("rp", 6, 11, 0, 4) + " applies the death-and-life pair of 6:10 to the readers with a "
    "second person plural imperative (EXTRACTED, sliced; mood label INFERRED); within 6:1-6:14 the second person plural "
    "pronouns first stand at 6:11 (MEASURED). Far side: 6:10 closes the paired relative clauses on life toward God "
    "(INFERRED). The comparative adverb that opens 6:11 links it to 6:10 and counts against the seam (INFERRED). Interior: "
    "6:12 opens with a prohibition and oun, " + G("rp", 6, 12, 0, 3) + " (EXTRACTED, sliced), where an RP pilcrow stands "
    "and informs only (EXTRACTED). Close 6:14, near side: the antithesis " + G("rp", 6, 14, 5) + " (EXTRACTED, sliced) ends "
    "the parent (INFERRED). Far side: 6:15 opens the DIATRIBE_QUESTION in its bare form with its own ME_GENOITO, " +
    G("rp", 6, 15, 0, 2) + " and " + G("rp", 6, 15, -2) + " (EXTRACTED); the plan sets the parent seam 6:14/6:15 there, "
    "grade A, and W4 rows its far side (EXTRACTED, book_strategy_Rom.md sections 5 and 9).",
    ["rp:Rom.6.11 [WARRANT-onset:near] second person plural imperative applies 6:10 to the readers (INFERRED)",
     "rp:Rom.6.10 [WARRANT-onset:far] paired relative clauses close the row before (INFERRED)",
     "rp:Rom.6.12 [WARRANT-close:interior] prohibition with oun; RP pilcrow mark informs only (EXTRACTED)",
     "rp:Rom.6.14 [WARRANT-close:near] the antithesis closes the parent (INFERRED)",
     "rp:Rom.6.15 [WARRANT-close:far] DIATRIBE_QUESTION formula ti_oun_bare with ME_GENOITO opens P13 (EXTRACTED)",
     "rp:Rom.6.12 [WARRANT-rival:near] 6.11/6.12 prohibition with oun as a row onset (INFERRED)",
     "rp:Rom.6.11 [WARRANT-rival:far] 6.11/6.12 the application verse behind the rival onset (INFERRED)",
     "rp:Rom.6.10-Rom.6.15 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"],
    "Ending the row before at 6:11 and opening this one at 6:12, where a prohibition with oun stands and an RP pilcrow "
    "informs (EXTRACTED for the pilcrow; reading INFERRED). Rejected on balance: the strategy reads the verse-final 'our "
    "Lord' phrase of 6:11 as row-internal (EXTRACTED, section 2), and the second person plural begins at 6:11, not 6:12 "
    "(MEASURED); 6:12 is a non-family inferential onset that is not on the C1 list (EXTRACTED, strategy section 2). The "
    "rival stays live and the region 6:11-6:15 is expected medium_low (EXTRACTED, section 7).",
    ["second person plural turn (6:11)", "RP pilcrow (6:12) (EXTRACTED)", "non-family oun onset (6:12)",
     "verse-final 'our Lord' phrase (6:11, RP only)", "SBLGNT sign sites 6:11, 6:12, 6:13",
     "difference verses 6:11, 6:12, 6:13, 6:14"],
    ["6:11 is a difference verse on which the rival seam turns: RP ends the verse on the 'our Lord' phrase and SBLGNT ends "
     "it on the name with a sign and has no such phrase, " + G("rp", 6, 11, -6) + " at the end of the RP verse and " + G("sbl", 6, 11, -3) + " at the end of the SBLGNT one (EXTRACTED, sliced), so the strategy's verse-final phrase at "
     "6:11 is an RP-only signal (INFERRED). 6:14 is a difference verse whose closing antithesis this row rests on: RP prints "
     "the elided adversative and SBLGNT the full form (EXTRACTED, sliced below); the antithesis stands in both (INFERRED)."],
    True)

# ---------------------------------------------------------------- write
with OUTF.open("w", encoding="utf-8", newline="\n") as f:
    for r in ROWS:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
cov = [x for r in ROWS for x in rng(*[tuple(int(n) for n in p.split(".")[1:]) for p in r["span"].split("-")])]
assert cov == rng((4, 1), (6, 14)), "tiling"
print("rows", len(ROWS), "verses", len(cov), "->", OUTF)
