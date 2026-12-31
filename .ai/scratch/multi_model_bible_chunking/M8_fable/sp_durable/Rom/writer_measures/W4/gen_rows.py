"""W4 row generator (rom_writer_W4_a1#e1). Every Greek string is sliced from Rom_rp.txt / Rom_sbl.txt by token index
through rom_lib; no Greek is typed in this file. Usage: python -B gen_rows.py OUT.jsonl"""
import sys, json, re, difflib
sys.dont_write_bytecode = True
sys.path.insert(0, r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/tools")
import rom_lib as R

W = R.load_witnesses()
PM = R.load_pmarks()
ATTR = "Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary"
TRAIL = ",.;·:-—"


def k(cv):
    c, v = cv.split(":")
    return int(c), int(v)


def S(sp, cv, i, j):
    """Raw slice of whitespace tokens i..j-1 of a witness verse, trailing punctuation trimmed (still a substring)."""
    t = W[sp][k(cv)].split(" ")
    s = " ".join(t[i:j]).rstrip(TRAIL)
    assert s and s in W[sp][k(cv)], (sp, cv, i, j)
    return s


def Q(sp, cv, i, j):
    c, v = k(cv)
    return "%s (%s:Rom.%d.%d)" % (S(sp, cv, i, j), sp, c, v)


def sbl_disclosure(cv):
    """Every skeleton-level RP/SBLGNT difference in a verse, sliced from both witnesses."""
    c, v = k(cv)
    rt, st = W["rp"][(c, v)].split(" "), W["sbl"][(c, v)].split(" ")
    rk = [R.skeleton(x).strip() for x in rt]
    sk = [R.skeleton(x).strip() for x in st]
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=rk, b=sk, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        lack = i1 == i2 or j1 == j2
        if lack:                           # one side empty: widen both by one shared neighbour
            if i1 > 0 and j1 > 0:
                i1, j1 = i1 - 1, j1 - 1
            else:
                i2, j2 = i2 + 1, j2 + 1
        r = " ".join(rt[i1:i2]).rstrip(TRAIL)
        s = " ".join(st[j1:j2]).rstrip(TRAIL)
        assert r in W["rp"][(c, v)] and s in W["sbl"][(c, v)]
        out.append("RP %s (rp:Rom.%d.%d), SBLGNT reads %s (sbl:Rom.%d.%d)%s" % (
            r, c, v, s, c, v, ", where one witness prints a word the other lacks" if lack else ""))
    assert out, cv
    return "SBLGNT reads at %s otherwise than RP: " % cv + ", and ".join(out) + " (MEASURED, skeleton comparison of the two staged witnesses)."


ORDER = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
DIFF = {tuple(int(n) for n in r.split(".")[1:]) for r in PM["rp_sbl_differences"]}
SIGN = {tuple(int(n) for n in r.split(".")[1:]) for r in PM["sbl_variant_sites"]}
RPP = {tuple(int(n) for n in r.split(".")[1:]) for r in PM["rp_paragraph_starts"]}
WEBP = {tuple(int(n) for n in r.split(".")[1:]) for r in PM["web_paragraph_starts"]}


def span_vs(a, b):
    return ORDER[ORDER.index(k(a)):ORDER.index(k(b)) + 1]


def marks_note(a, b):
    """The row's mark disclosure set (strategy §4): first verse, interior, and the verse after the last."""
    vs = span_vs(a, b)
    after = ORDER[ORDER.index(vs[-1]) + 1]
    sset = vs + [after]
    fmt = lambda xs: ", ".join("%d:%d" % x for x in xs) or "none"
    p = [x for x in sset if x in RPP]
    w = [x for x in sset if x in WEBP]
    d = [x for x in vs if x in DIFF]
    s = [x for x in vs if x in SIGN]
    pil = ("RP pilcrows: at %s (EXTRACTED) (pmarks_Rom.json)." % fmt(p)) if p else         "RP pilcrows: none stands on these verses (EXTRACTED) (pmarks_Rom.json)."
    return ("Mark layers, kept apart, over the row and the verse after it (EXTRACTED) (disclosure set of strategy §4). " + pil +
            " WEB starts: at %s (EXTRACTED) (pmarks_Rom.json), translation formatting excluded from every decision. "
            "RP/SBLGNT difference verses in the span: %s (EXTRACTED) (pmarks_Rom.json). SBLGNT sign verses in the span, "
            "as bare locations: %s (EXTRACTED) (pmarks_Rom.json). A sign marks a variant site only and drives no seam "
            "(INFERRED) (rule of strategy §2)." % (fmt(w), fmt(d), fmt(s)), d)


def stem_verses(prefix, a, b, inside=False):
    hit = (lambda t: prefix in t) if inside else (lambda t: t.startswith(prefix))
    return ["%d:%d" % x for x in span_vs(a, b) if any(hit(t) for t in R.skeleton(W["rp"][x]).split())]


# ---- measured facts asserted before any row is written ----
DOUL = stem_verses("δουλ", "6:15", "6:23", inside=True)
assert DOUL == ["6:16", "6:17", "6:18", "6:19", "6:20", "6:22"], DOUL
assert S("rp", "6:15", 6, 11) == S("rp", "6:14", 8, 13)            # 6:15 repeats 6:14's antithesis byte for byte
assert stem_verses("τελο", "6:15", "6:23") == ["6:21", "6:22"]
assert R.skeleton(W["rp"][(6, 23)]).split()[-3:][1].startswith("κυρι")
assert stem_verses("αγαθ", "7:7", "7:25") == ["7:12", "7:13", "7:18", "7:19"]
assert stem_verses("ευρισκ", "7:7", "7:25") == ["7:18", "7:21"]
REFRAIN = " ".join(R.skeleton(S("rp", "7:17", 2, 12)).split())
assert REFRAIN in " ".join(R.skeleton(W["rp"][(7, 20)]).split())
PLUS = S("rp", "8:1", 8, 15)
assert PLUS in W["rp"][(8, 4)] and R.skeleton(PLUS).split()[0] not in R.skeleton(W["sbl"][(8, 1)]).split()
INIT = {"%d:%d" % x: R.skeleton(W["rp"][x]).split()[:2] for x in span_vs("8:2", "8:7")}
assert all(("γαρ" in v) or v[0] in ("ινα", "διοτι") for v in INIT.values()), INIT
SON = [s for p in ("υι", "τεκν", "κληρονομ", "συγκληρονομ") for s in stem_verses(p, "8:4", "8:17")]
assert sorted(set(SON), key=lambda x: k(x)) == ["8:14", "8:15", "8:16", "8:17"], SON
PRON2 = ["%d:%d" % x for x in span_vs("8:1", "8:17") if set(R.skeleton(W["rp"][x]).split()) & {"υμεισ", "υμιν", "υμων", "υμασ"}]
assert PRON2 == ["8:9", "8:10", "8:11"], PRON2
assert stem_verses("συμπασχ", "8:14", "8:17") == ["8:17"] and stem_verses("παθ", "8:18", "8:18") == ["8:18"]
assert stem_verses("δοξ", "8:18", "8:18") == ["8:18"] and stem_verses("συνδοξ", "8:17", "8:17") == ["8:17"]

rows = []
TW = "MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE"
TIER_LONG = re.compile(r"\((%s)\b([^()]+)\)" % TW)
BARE_TIER = re.compile(r"(?<!\()\b(%s)\b(?!\))" % TW)


def tierfix(x):
    """'(TIER, detail)' -> '(TIER) (detail)', and a bare tier word inside the detail gets its own parentheses, so that
    every annotation has the one allowed form '(TIER)' (strategy §8 rule 8)."""
    if isinstance(x, list):
        return [tierfix(y) for y in x]
    if not isinstance(x, str):
        return x
    def rep(m):
        det = m.group(2).strip(" ,:;")
        det = BARE_TIER.sub(lambda n: "(%s)" % n.group(1), det).replace("; ", ", ")
        return "(%s) (%s)" % (m.group(1), det)
    x = re.sub(r"\(([^()]*?)[;,]\s*(%s)\)" % TW, lambda m: "(%s) (%s)" % (m.group(1), m.group(2)), x)
    return TIER_LONG.sub(rep, x)


def row(span, parent, ut, conf, rat, refs, rival, lit, notes, signals, frontier):
    a, b = span
    mn, d = marks_note(a, b)
    disc = " ".join(sbl_disclosure("%d:%d" % x) for x in d)
    c1, v1 = k(a)
    c2, v2 = k(b)
    n = len(rows) + 1
    rat, refs, rival, notes, signals = (tierfix(x) for x in (rat, refs, rival, notes, signals))
    disc, mn = tierfix(disc), tierfix(mn)
    rows.append({
        "decision_id": "W4-%03d" % n, "book": "Rom", "model_id": "M8_fable", "chunk_index_in_book": n,
        "span": "Rom.%d.%d-Rom.%d.%d" % (c1, v1, c2, v2),
        "boundary_rationale": rat, "boundary_evidence_refs": refs, "strongest_rejected_alternative": rival,
        "literature_type_guess": lit, "confidence": conf, "strong_or_hebrew_tags_used": [],
        "wj_or_red_letter_considered": True, "frontier_flag_considered": frontier, "non_authorizing": True,
        "review_status": "pending", "parent_collection": parent, "unit_type": ut, "writer_part": "W4",
        "writer_decision_id": "W4-%d" % n, "writer_attempt_id": "rom_writer_W4_a1",
        "observed_substrate_signals": signals,
        "device_notes": " ".join(x for x in (notes, disc, mn,
                                             "No words-of-Jesus layer applies to this letter's text (INFERRED).",
                                             "The attribution line that follows is a licence statement, not a claim, and its first "
                                             "clause carries no tier word for that reason (INFERRED).",
                                             ATTR + " (TRANSCRIBED, rom_device_inventory.json attribution).") if x),
        "language": "G"})


P13 = "P13 (Slaves of righteousness: the second objection)"
P14 = "P14 (The law and the marriage analogy)"
P15 = "P15 (The law and the 'I')"
P16 = "P16 (Life in the Spirit)"
NOCLOSE = ("no ME_GENOITO answer, citation end, catena end, doxology, amen, benediction or addressee change stands "
           "at %s (EXTRACTED from the family verse lists of rom_device_inventory.json)")
IVOICE = ("Voice extent of the first person singular, a disclosure object (strategy §7, §8 rules 4 and 7): the text "
          "speaks as 'I' here (INFERRED from the RP verb and pronoun forms; no morphology layer is staged); its referent "
          "is divided in reception (an autobiographical reading, an Adamic reading, an Israel-under-law reading, a "
          "speech-in-character reading, and the pre- or post-conversion self), each attributed to the traditions that "
          "hold it and none adopted here (REPORTED as reception metadata, never a seam reason).")

# ---------------- W4-001 6:15-6:18 ----------------
row(("6:15", "6:18"), P13, "diatribe_exchange", "medium_low",
    "Onset, near side 6:15: the verse opens on the bare question %s (DIATRIBE_QUESTION, formula ti_oun_bare) and "
    "holds its own answer %s in the same verse (EXTRACTED, rom_device_inventory.json). Onset, far side 6:14: P12 ends "
    "on the antithesis %s (INFERRED), and %s; so the C1 closure condition is met only by the me genoito inside 6:15 "
    "itself, and the row opens at 6:15 because 6:14/6:15 is a plan parent seam graded A (strategy §5) and a parent "
    "seam is a hard row boundary (§8 rule 1) (EXTRACTED). Against the onset: the 6:15 question restates the 6:14 "
    "antithesis byte for byte, %s beside %s, so the objection is generated from the verse before (MEASURED by this "
    "lane's script). The 6:15 wording differs between the witnesses: SBLGNT reads %s where RP reads %s, and %s for "
    "the elided form (EXTRACTED difference verse and sign site; slices MEASURED); the question-and-answer shape on "
    "which the onset rests stands in both (MEASURED). Close, near side 6:18: %s completes the slave image that the "
    "counter-question %s opened at 6:16 and the thanksgiving %s carried at 6:17 (INFERRED). Close, far side 6:19: an "
    "asyndetic first-person comment on the speaker's own idiom, %s, opens and is followed by the imperative %s "
    "(INFERRED); the turn from indicative statement to that comment and an imperative is the change of voice that "
    "closes the row (INFERRED). Against the close: the slave stem runs on across it, at %s (MEASURED by this lane's "
    "script)." % (Q("rp", "6:15", 0, 2), Q("rp", "6:15", 11, 13), Q("rp", "6:14", 8, 13), NOCLOSE % "6:14",
                  Q("rp", "6:15", 6, 11), Q("rp", "6:14", 8, 13), Q("sbl", "6:15", 2, 3), Q("rp", "6:15", 2, 3),
                  Q("sbl", "6:15", 8, 9), Q("rp", "6:18", 5, 8), Q("rp", "6:16", 0, 2), Q("rp", "6:17", 0, 4),
                  Q("rp", "6:19", 0, 2), Q("rp", "6:19", 25, 26), ", ".join(DOUL)),
    ["rp:Rom.6.15 [WARRANT-onset:near] DIATRIBE_QUESTION formula ti_oun_bare, %s, with the ME_GENOITO answer in the "
     "same verse (EXTRACTED)" % S("rp", "6:15", 0, 2),
     "rp:Rom.6.14 [WARRANT-onset:far] P12 closes on an antithesis; no listed closure kind at this verse (EXTRACTED)",
     "sbl:Rom.6.15 [DISCLOSURE-note] SBLGNT verb form %s at a difference verse and sign site (EXTRACTED)" % S("sbl", "6:15", 2, 3),
     "rp:Rom.6.18 [WARRANT-close:near] the aorist statement %s ends the slave image (INFERRED)" % S("rp", "6:18", 5, 8),
     "rp:Rom.6.19 [WARRANT-close:far] asyndetic first-person comment %s, then an imperative (INFERRED)" % S("rp", "6:19", 0, 2),
     "rp:Rom.6.17 [WARRANT-rival:near] 6.16/6.17 the thanksgiving formula charis_to_theo could open a row; rejected, its de continues the slave image (INFERRED)",
     "rp:Rom.6.19-Rom.6.23 [WARRANT-rival:merge] 6.18/6.19 one row for all of P13; rejected on the asyndetic comment and imperative at 6:19 (INFERRED)"],
    "A seam at 6:16/6:17, giving the question with its counter-question (6:15-6:16) one row and the thanksgiving "
    "formula charis_to_theo at 6:17 (EXTRACTED: an epistolary_frame_control formula hit at 6:17 in both witnesses) "
    "another (INFERRED). Rejected: 6:17 opens with de and carries the slave stem of 6:16 forward (MEASURED: 6:16, "
    "6:17, 6:18), so the thanksgiving is the answer's second step and closes nothing before it (INFERRED). Second "
    "rival: one row for all of P13, 6:15-6:23, nine verses, since the slave stem runs to 6:22 (MEASURED); rejected "
    "because 6:19 opens asyndetically on a comment about the speaker's idiom and turns to the imperative (INFERRED). "
    "The row is held at medium_low because strategy §7 lists 6:11-6:15 among the regions expected to yield low or "
    "medium_low rows (EXTRACTED) and because the onset objection is built from 6:14's own words (MEASURED).",
    "diatribe: objection, me genoito answer and counter-question on slavery",
    "The second objection of the diatribe sequence: the interlocutor's question, built from the wording of the verse "
    "before, meets the me genoito of 6:15 and then an appeal to what the addressees know (INFERRED). The interlocutor's share is "
    "the question of 6:15 only (INFERRED), and the answer is in the writer's voice from the me genoito on (INFERRED, decided "
    "without any reliance on translation punctuation).",
    ["DIATRIBE_QUESTION (ti_oun_bare) at 6:15 (EXTRACTED)", "ME_GENOITO at 6:15 (EXTRACTED)",
     "ouk_oidate_any (diatribe_question_control) at 6:16 (EXTRACTED)",
     "charis_to_theo (epistolary_frame_control) at 6:17 (EXTRACTED)",
     "RP pilcrow at 6:15 (EXTRACTED)", "SBLGNT sign site and difference verse 6:15 (EXTRACTED)",
     "slave stem at 6:16-6:20 and 6:22 (MEASURED)"], True)

# ---------------- W4-002 6:19-6:23 ----------------
row(("6:19", "6:23"), P13, "argument", "medium",
    "Onset, near side 6:19: the asyndetic comment %s opens, a first-person remark on the speaker's own idiom, and "
    "the verse turns on a comparison to the imperative %s (INFERRED). Onset, far side 6:18: the row before ends on %s "
    "(INFERRED). Against the onset: the slave stem crosses the seam (MEASURED: %s), and 6:19 restates 6:18's "
    "enslavement to righteousness as a command, so the seam is a change of mood and voice rather than of subject "
    "(INFERRED). Interior: the 6:21 question %s is answered inside its own verse by %s (INFERRED; no ME_GENOITO here, "
    "EXTRACTED); 6:22 opens %s (NYNI_DE, a cal_no_onset verse; EXTRACTED), which completes the then-and-now contrast "
    "begun by %s at 6:20 and the adverb of 6:21, and its end-word picks up the one in 6:21 (MEASURED: the stem at 6:21 "
    "and 6:22), so 6:22 is a row-internal turn, tested first as the conclusion of 6:20-6:21, and opens nothing "
    "(INFERRED). Close, near side 6:23: the verse ends %s, the verse-final 'our Lord' phrase (MEASURED: the last three "
    "skeleton words of 6:23), closing-side texture that strategy §2 counts as corroborating 6:23/7:1 (EXTRACTED); the "
    "pair %s and %s closes the fruit-and-end argument on the gift of life (INFERRED). Close, far side 7:1: P14 opens on "
    "the DIATRIBE_QUESTION formula e_agnoeite with a VOCATIVE, %s (EXTRACTED), and a new subject, the law's lordship "
    "over a living person (INFERRED); 6:23/7:1 is a plan parent seam graded A (EXTRACTED)."
    % (Q("rp", "6:19", 0, 2), Q("rp", "6:19", 25, 26), Q("rp", "6:18", 5, 8), ", ".join(DOUL),
       Q("rp", "6:21", 0, 3), Q("rp", "6:21", 9, 14), Q("rp", "6:22", 0, 2), Q("rp", "6:20", 0, 2),
       Q("rp", "6:23", 16, 19), Q("rp", "6:22", 19, 21), Q("rp", "6:23", 11, 13), Q("rp", "7:1", 0, 3)),
    ["rp:Rom.6.19 [WARRANT-onset:near] asyndetic first-person comment %s with the imperative of the same verse (INFERRED)" % S("rp", "6:19", 0, 2),
     "rp:Rom.6.18 [WARRANT-onset:far] the aorist statement closing the slave image (INFERRED)",
     "rp:Rom.6.22 [WARRANT-close:interior] NYNI_DE formula %s completes the then-and-now contrast inside the row (EXTRACTED)" % S("rp", "6:22", 0, 2),
     "rp:Rom.6.23 [WARRANT-close:near] verse-final phrase %s (MEASURED)" % S("rp", "6:23", 16, 19),
     "rp:Rom.7.1 [WARRANT-close:far] DIATRIBE_QUESTION formula e_agnoeite with VOCATIVE, %s (EXTRACTED)" % S("rp", "7:1", 0, 3),
     "rp:Rom.6.22 [WARRANT-rival:near] 6.21/6.22 a NYNI_DE onset; rejected, it concludes the then-and-now contrast (INFERRED)",
     "rp:Rom.6.15-Rom.6.18 [WARRANT-rival:merge] 6.18/6.19 one row for all of P13; rejected on the asyndetic comment at 6:19 (INFERRED)"],
    "A seam at 6:21/6:22, opening a row on the NYNI_DE formula of 6:22 (EXTRACTED: 6:22 is a NYNI_DE verse and on the "
    "cal_no_onset list). Rejected: tested first as a conclusion, 6:22 completes the then-and-now contrast of 6:20-6:21 "
    "and repeats its end-word (MEASURED: the stem at 6:21 and 6:22), and 6:21 closes on no listed closure kind "
    "(EXTRACTED from the family lists), so the working rule of strategy §2 gives 6:22 no onset (INFERRED). Second "
    "rival: merging this row with 6:15-6:18 into one row for P13, rejected for the change of mood and voice at 6:19 "
    "(INFERRED), though the shared slave stem keeps that seam below high (MEASURED).",
    "argument with a hortatory turn: the two slaveries and their fruit",
    "The row carries the only imperative of P13, at 6:19 (INFERRED from the RP verb form). " + "",
    ["NYNI_DE at 6:22 (EXTRACTED)", "verse-final 'our Lord' phrase at 6:23 (MEASURED)",
     "DIATRIBE_QUESTION (e_agnoeite) with VOCATIVE at 7:1, the far side (EXTRACTED)", "then-and-now contrast 6:20-6:22 (INFERRED)"], False)

# ---------------- W4-003 7:1-7:6 ----------------
row(("7:1", "7:6"), P14, "argument", "medium",
    "Onset, near side 7:1: the DIATRIBE_QUESTION formula e_agnoeite with the VOCATIVE, %s (EXTRACTED), and a "
    "parenthesis on the hearers' knowledge of law, %s (INFERRED). Onset, far side 6:23: the verse-final 'our Lord' "
    "phrase (MEASURED); %s, so the C1 closure condition is not met by a listed kind, and the row opens here on the "
    "plan's parent seam, graded A (strategy §5; §8 rule 1) (EXTRACTED). Interior: the marriage case of 7:2-7:3 is told "
    "in the third person (INFERRED); 7:3 opens %s (INFERENTIAL ara_oun; EXTRACTED), tested first as a conclusion and "
    "read as one: it concludes the case of 7:2 (INFERRED); 7:4 opens %s (VOCATIVE adelphoi_mou; EXTRACTED), applying "
    "the case to the addressees with a consecutive particle that ties it to 7:3 (INFERRED); 7:5 %s and 7:6 %s form a "
    "then-and-now pair, and 7:6 is the NYNI_DE verse that strategy §2 names as the close of a unit (EXTRACTED). "
    "Close, near side 7:6: the verse ends on the antithesis %s (INFERRED). Close, far side 7:7: the DIATRIBE_QUESTION "
    "formula ti_oun_eroumen with its me genoito answer in the same verse (EXTRACTED) and a new question, whether the "
    "law is sin (INFERRED); 7:6/7:7 is a plan parent seam graded A (EXTRACTED)."
    % (Q("rp", "7:1", 0, 3), Q("rp", "7:1", 3, 7), NOCLOSE % "6:23", Q("rp", "7:3", 0, 2), Q("rp", "7:4", 0, 5),
       Q("rp", "7:5", 0, 2), Q("rp", "7:6", 0, 3), Q("rp", "7:6", 16, 20)),
    ["rp:Rom.7.1 [WARRANT-onset:near] DIATRIBE_QUESTION formula e_agnoeite with VOCATIVE, %s (EXTRACTED)" % S("rp", "7:1", 0, 3),
     "rp:Rom.6.23 [WARRANT-onset:far] verse-final phrase closing P13; no listed closure kind at this verse (EXTRACTED)",
     "rp:Rom.7.3 [WARRANT-close:interior] INFERENTIAL formula ara_oun %s concludes the marriage case (EXTRACTED)" % S("rp", "7:3", 0, 2),
     "rp:Rom.7.6 [WARRANT-close:near] NYNI_DE formula %s closes the then-and-now pair (EXTRACTED)" % S("rp", "7:6", 0, 3),
     "rp:Rom.7.7 [WARRANT-close:far] DIATRIBE_QUESTION formula ti_oun_eroumen with its ME_GENOITO answer (EXTRACTED)",
     "rp:Rom.7.4 [WARRANT-rival:near] 7.3/7.4 an application row opening on the VOCATIVE; rejected, no listed closure at 7:3 (INFERRED)"],
    "A seam at 7:3/7:4, giving the case (7:1-7:3) and its application (7:4-7:6) two rows (INFERRED). Rejected: 7:4 is "
    "a cal_no_onset verse (EXTRACTED) and 7:3 closes on no listed closure kind: no ME_GENOITO answer, citation end, "
    "doxology, amen or benediction stands there (EXTRACTED from the family lists), and the addressees of the 7:4 "
    "vocative are the hearers already addressed at 7:1, so there is no addressee change (INFERRED); the consecutive "
    "particle at 7:4 also ties the application to the case (INFERRED). The rival is real, and it keeps the row at "
    "medium (INFERRED).",
    "argument by legal analogy, with its application",
    "7:1, 7:3, 7:4 and 7:6 are cal_no_onset verses (EXTRACTED); each is row-internal here for the reasons given in "
    "the rationale (INFERRED). The analogy's fit (who dies, the law or the person) is an interpretive question with "
    "divided readings, reported and not decided (REPORTED as reception metadata).",
    ["DIATRIBE_QUESTION (e_agnoeite) at 7:1 (EXTRACTED)", "VOCATIVE at 7:1 and 7:4 (EXTRACTED)",
     "INFERENTIAL (ara_oun) at 7:3 (EXTRACTED)", "NYNI_DE at 7:6 (EXTRACTED)",
     "then-and-now pair 7:5-7:6 (INFERRED)", "WEB footnote verse 7:1 (EXTRACTED)"], False)

# ---------------- W4-004 7:7-7:12 ----------------
row(("7:7", "7:12"), P15, "diatribe_exchange", "medium",
    "Onset, near side 7:7: %s (DIATRIBE_QUESTION, formula ti_oun_eroumen), the question %s and the answer %s in the "
    "same verse (ME_GENOITO at 7:7) (EXTRACTED). Onset, far side 7:6: P14 ends on the NYNI_DE antithesis (EXTRACTED); "
    "%s, so the row opens on the plan's parent seam, graded A (strategy §5; §8 rule 1) (EXTRACTED). Interior: the "
    "quotation %s is introduced at 7:7 by %s, the inventory's ho_nomos_legei formula of the citation family, which "
    "hits 7:7 in both witnesses (EXTRACTED), though 7:7 is absent from the CITATION family list of "
    "citation_sweep_constants (EXTRACTED); the citation stays in the row of the argument it serves (strategy §2 "
    "ruling 2), and the citation ends with its verse, the argument's voice resuming at 7:8 with %s (INFERRED); the Old "
    "Testament wording behind it is not staged (UNAVAILABLE). 7:8-7:11 tell of sin and the commandment in past "
    "tenses (INFERRED; no morphology layer staged), with %s at 7:8 and 7:11 (MEASURED). Close, near side 7:12: %s, "
    "a consecutive conclusion that answers the 7:7 question about the law (INFERRED). Close, far side 7:13: a second "
    "question, %s, answered by %s in the same verse (EXTRACTED: ME_GENOITO at 7:13), the same question, answer and "
    "adversative shape that opened 7:7 (INFERRED); SBLGNT reads %s at 7:13 for RP's verb (EXTRACTED difference verse "
    "and sign site; slice MEASURED). Against the close: 7:13 picks up the adjective of 7:12 (MEASURED: the stem at "
    "7:12 and 7:13), and its question form stands in neither the DIATRIBE_QUESTION family nor the §2 sweep list "
    "(EXTRACTED)."
    % (Q("rp", "7:7", 0, 3), Q("rp", "7:7", 3, 6), Q("rp", "7:7", 6, 8), NOCLOSE % "7:6", Q("rp", "7:7", 28, 30),
       Q("rp", "7:7", 25, 28), Q("rp", "7:8", 0, 2), Q("rp", "7:13", 27, 30), Q("rp", "7:12", 0, 5),
       Q("rp", "7:13", 0, 6), Q("rp", "7:13", 6, 8), Q("sbl", "7:13", 4, 5)),
    ["rp:Rom.7.7 [WARRANT-onset:near] DIATRIBE_QUESTION formula ti_oun_eroumen %s with its ME_GENOITO answer (EXTRACTED)" % S("rp", "7:7", 0, 3),
     "rp:Rom.7.6 [WARRANT-onset:far] NYNI_DE antithesis closing P14 (EXTRACTED)",
     "rp:Rom.7.7 [QUOTE] citation formula ho_nomos_legei %s and its quotation, row-internal (EXTRACTED)" % S("rp", "7:7", 25, 30),
     "rp:Rom.7.12 [WARRANT-close:near] consecutive conclusion %s (INFERRED)" % S("rp", "7:12", 0, 5),
     "rp:Rom.7.13 [WARRANT-close:far] a second question with its ME_GENOITO answer, %s (EXTRACTED)" % S("rp", "7:13", 6, 8),
     "sbl:Rom.7.13 [DISCLOSURE-note] SBLGNT verb %s at a difference verse and sign site (EXTRACTED)" % S("sbl", "7:13", 4, 5),
     "rp:Rom.7.13 [WARRANT-rival:merge] 7.12/7.13 the second question joined to this row; rejected, its own me genoito shape opens (INFERRED)"],
    "A seam at 7:13/7:14 instead of 7:12/7:13, joining the second question to this row (7:7-7:13) because its "
    "answer completes the account of sin working death through the commandment, with the same phrase as 7:8 and "
    "7:11 (MEASURED), and because 7:14 turns to the present tense (INFERRED); strategy §7 names 7:13 and 7:14 as the "
    "row-seam candidates (EXTRACTED). Rejected: 7:12 closes on a consecutive conclusion that answers the 7:7 "
    "question (INFERRED), and 7:13 opens its own question with a me genoito answer and an adversative, repeating the "
    "shape of 7:7 (EXTRACTED for the me genoito at 7:13; the parallel is INFERRED); 7:14 grounds the 7:13 answer "
    "with a causal particle (INFERRED). The rival is close in weight, which holds this row at medium (INFERRED).",
    "diatribe: the law-and-sin question with a first-person account",
    IVOICE + " The 7:7 citation is introduced by a formula that strategy's provenance note reports among "
             "formula-opened quotations in neither list (REPORTED); the inventory formula hit is a fact of the inventory (EXTRACTED).",
    ["DIATRIBE_QUESTION (ti_oun_eroumen) at 7:7 (EXTRACTED)", "ME_GENOITO at 7:7 (EXTRACTED)",
     "citation formula ho_nomos_legei at 7:7 (EXTRACTED)", "RP pilcrow at 7:7 (EXTRACTED)",
     "first person singular from 7:7 (INFERRED)", "verse-division difference at 7:9-7:10 (MEASURED)"], False)

# ---------------- W4-005 7:13-7:20 ----------------
row(("7:13", "7:20"), P15, "diatribe_exchange", "medium_low",
    "Onset, near side 7:13: the question %s with its answer %s in the same verse (EXTRACTED: ME_GENOITO at 7:13); "
    "SBLGNT reads %s for RP's %s (EXTRACTED difference verse and sign site; slices MEASURED). The question form is in "
    "neither the DIATRIBE_QUESTION family nor the §2 sweep list (EXTRACTED), so C1 does not bind 7:13; the row opens "
    "on the me genoito shape that also opened 7:7 (INFERRED). Onset, far side 7:12: the consecutive conclusion %s "
    "(INFERRED). Interior: 7:14 opens %s, grounding the 7:13 answer (INFERRED), and turns to the present tense with "
    "%s, where SBLGNT reads %s (EXTRACTED difference verse and sign site; slices MEASURED). The clause %s at 7:17 "
    "returns at 7:20 with the same following words (MEASURED, skeleton match), so 7:17's NYNI_DE (EXTRACTED) is "
    "tested first as a conclusion and is one: it concludes 7:15-7:16 inside the row (INFERRED), and 7:20 closes the "
    "second cycle that 7:18 began with %s (INFERRED). Close, near side 7:20: the repeated clause %s (MEASURED as a "
    "repeat; INFERRED as a refrain). Close, far side 7:21: %s, a summary with ara that names the law it finds "
    "(INFERRED; ara alone is not an inventory INFERENTIAL member, EXTRACTED), and opens the two-laws pair of "
    "7:22-7:25 (MEASURED: those phrases stand in P15 only at 7:22, 7:23 and 7:25). Against the close: the ara of 7:21 "
    "is first a conclusion drawn from 7:14-7:20 (INFERRED), and its verb repeats the verb of 7:18 (MEASURED: the stem "
    "at 7:18 and 7:21)."
    % (Q("rp", "7:13", 0, 6), Q("rp", "7:13", 6, 8), Q("sbl", "7:13", 4, 5), Q("rp", "7:13", 4, 5),
       Q("rp", "7:12", 0, 5), Q("rp", "7:14", 0, 2), Q("rp", "7:14", 7, 10), Q("sbl", "7:14", 9, 10),
       Q("rp", "7:17", 2, 5), Q("rp", "7:18", 0, 2), Q("rp", "7:20", 8, 11), Q("rp", "7:21", 0, 4)),
    ["rp:Rom.7.13 [WARRANT-onset:near] question with ME_GENOITO answer %s (EXTRACTED)" % S("rp", "7:13", 6, 8),
     "rp:Rom.7.12 [WARRANT-onset:far] consecutive conclusion %s (INFERRED)" % S("rp", "7:12", 0, 5),
     "sbl:Rom.7.13 [DISCLOSURE-note] SBLGNT verb %s (EXTRACTED)" % S("sbl", "7:13", 4, 5),
     "sbl:Rom.7.14 [DISCLOSURE-note] SBLGNT adjective %s (EXTRACTED)" % S("sbl", "7:14", 9, 10),
     "rp:Rom.7.17 [WARRANT-close:interior] NYNI_DE formula with the repeated clause, a refrain inside the row (EXTRACTED)",
     "rp:Rom.7.20 [WARRANT-close:near] the repeated clause %s (MEASURED)" % S("rp", "7:20", 8, 11),
     "rp:Rom.7.21 [WARRANT-close:far] summary %s naming the law it finds (INFERRED)" % S("rp", "7:21", 0, 4),
     "rp:Rom.7.14 [WARRANT-rival:near] 7.13/7.14 the present-tense turn; rejected, 7:14 grounds the 7:13 answer (INFERRED)",
     "rp:Rom.7.18 [WARRANT-rival:near] 7.17/7.18 the refrain's first occurrence; rejected, 7:18 grounds 7:17 (INFERRED)"],
    "Two rivals. (a) The seam at 7:13/7:14 that strategy §7 names (EXTRACTED), on the turn from past to present tense "
    "(INFERRED): it would put 7:13 with 7:7-7:12 and open a row at 7:14; rejected because 7:14's causal particle "
    "grounds the 7:13 answer (the law is not to blame, the speaker is), so the question would be cut from the ground "
    "of its answer (INFERRED). (b) A seam at 7:17/7:18 after the refrain's first occurrence, splitting the row into "
    "two short cycles (INFERRED); rejected because 7:18 also opens with a causal particle and its dwelling verb picks "
    "up the participle of 7:17 (MEASURED: the stem at 7:17, 7:18 and 7:20). The row has eight verses, the top of "
    "§6's expected range, and it is one unit: one question, its answer and two grounding cycles closed by one "
    "repeated clause (INFERRED). Held at medium_low because both of its seams have close rivals (INFERRED).",
    "diatribe: second question and the present-tense 'I' under sin",
    IVOICE + " Rival extents of the interlocutor's share: the question of 7:13 may be the objector's or the writer's "
             "own rhetorical question (INFERRED), and the row decides neither (INFERRED).",
    ["ME_GENOITO at 7:13 (EXTRACTED)", "NYNI_DE at 7:17 (EXTRACTED)",
     "repeated clause at 7:17 and 7:20 (MEASURED)", "first person singular throughout (INFERRED)"], True)

# ---------------- W4-006 7:21-7:25 ----------------
row(("7:21", "7:25"), P15, "argument", "medium_low",
    "Onset, near side 7:21: %s, a summary that names the law the speaker finds (INFERRED). Onset, far side 7:20: the "
    "repeated clause of 7:17 closes the row before (MEASURED as a repeat). Interior: the pair %s at 7:22 and %s at "
    "7:23 is gathered up at 7:25 as %s and %s (MEASURED: in P15 these phrases stand only at 7:22, 7:23 and 7:25), a "
    "frame that binds 7:21-7:25 (INFERRED); 7:24's cry %s and question %s are answered by the thanksgiving of 7:25, "
    "%s (INFERRED), where SBLGNT reads %s (EXTRACTED difference verse and sign site; slices MEASURED); the "
    "thanksgiving_eucharisto formula hits RP only at 7:25 and is not a THANKSGIVING family member (EXTRACTED). C2 "
    "does not reach 7:24, which is neither a DIATRIBE_QUESTION verse nor on the sweep list, with no ME_GENOITO at "
    "7:24 or 7:25 (EXTRACTED), but the question stays with its answer all the same (strategy §6). Close, near side "
    "7:25: the second half opens %s (INFERENTIAL ara_oun, EXTRACTED), tested first as a conclusion and read as one: "
    "it restates the two laws of 7:22-7:23 (INFERRED); 7:25 cannot be split on the verse face and stays in P15 with "
    "both halves disclosed (strategy §7) (EXTRACTED). Close, far side 8:1: %s, ara with nun, an inferential opening "
    "the inventory does not carry (EXTRACTED from strategy §5), and the first person singular gives way to a "
    "statement about those in Christ (INFERRED); 7:25/8:1 is a plan parent seam graded B (EXTRACTED). Against the "
    "close: RP continues the first person at 8:2 with %s where SBLGNT reads %s (EXTRACTED difference verse and sign "
    "site; slices MEASURED), and the genitive phrase on sin and law returns at 8:2 as %s (MEASURED): links across the parent "
    "seam."
    % (Q("rp", "7:21", 0, 4), Q("rp", "7:22", 2, 6), Q("rp", "7:23", 17, 21), Q("rp", "7:25", 17, 19),
       Q("rp", "7:25", 22, 24), Q("rp", "7:24", 0, 3), Q("rp", "7:24", 3, 6), Q("rp", "7:25", 0, 3),
       Q("sbl", "7:25", 0, 3), Q("rp", "7:25", 9, 13), Q("rp", "8:1", 0, 4), Q("rp", "8:2", 10, 12),
       Q("sbl", "8:2", 10, 12), Q("rp", "8:2", 13, 17)),
    ["rp:Rom.7.21 [WARRANT-onset:near] summary %s (INFERRED)" % S("rp", "7:21", 0, 4),
     "rp:Rom.7.20 [WARRANT-onset:far] repeated clause closing the row before (MEASURED)",
     "rp:Rom.7.25 [WARRANT-close:near] INFERENTIAL formula ara_oun %s after the thanksgiving (EXTRACTED)" % S("rp", "7:25", 9, 11),
     "sbl:Rom.7.25 [DISCLOSURE-note] SBLGNT thanksgiving word %s (EXTRACTED)" % S("sbl", "7:25", 0, 1),
     "rp:Rom.8.1 [WARRANT-close:far] ara with nun, %s, an inferential opening outside the families (EXTRACTED)" % S("rp", "8:1", 0, 3),
     "rp:Rom.7.25 [WARRANT-rival:near] 7.24/7.25 the strategy's recorded rival seam; rejected, it would cut the cry from its thanksgiving (INFERRED)",
     "rp:Rom.7.13-Rom.7.20 [WARRANT-rival:merge] 7.20/7.21 one row 7:13-7:25; rejected for the two-laws frame of 7:21-7:25 (INFERRED)"],
    "Two rivals. (a) The seam at 7:24/7:25 that strategy §5 records against 7:25/8:1 (EXTRACTED), which within P15 "
    "would close a row on the cry of 7:24 and open one on the thanksgiving (INFERRED); rejected because the question "
    "of 7:24 would be cut from the thanksgiving that answers it (INFERRED). (b) No seam at 7:20/7:21, one row of 13 "
    "verses 7:13-7:25 (INFERRED), since the ara of 7:21 is first a conclusion of 7:14-7:20 (INFERRED); rejected "
    "because the two-laws phrases frame 7:21-7:25 alone (MEASURED). The proposal, held in parts of the reception "
    "history, that 7:25b once stood elsewhere is metadata and moves no seam (REPORTED). Strategy §7 lists 7:24-8:1 "
    "among the regions expected to yield low or medium_low rows (EXTRACTED), and the row is held at medium_low "
    "(INFERRED).",
    "argument: summary of the two laws, cry and thanksgiving",
    IVOICE + " The two halves of 7:25, the thanksgiving and the ara oun conclusion, are disclosed and not split "
             "(EXTRACTED rule of strategy §7). RP's first person at 8:2 sits in the next row's span (EXTRACTED), and its SBLGNT "
             "second-person reading is disclosed there too (EXTRACTED).",
    ["INFERENTIAL (ara_oun) at 7:25 (EXTRACTED)", "thanksgiving_eucharisto at 7:25, RP only (EXTRACTED)",
     "two-laws phrases at 7:22, 7:23, 7:25 (MEASURED)",
     "SBLGNT sign site and difference verses 7:23, 7:25 (EXTRACTED)"], True)

# ---------------- W4-007 8:1-8:8 ----------------
row(("8:1", "8:8"), P16, "argument", "medium_low",
    "Onset, near side 8:1: %s, ara with nun, an inferential opening outside the inventory families (EXTRACTED from "
    "strategy §5); tested first as a conclusion, it draws a result from what precedes, and whether that is 7:25, "
    "7:1-7:6 or the argument since 5:12 is contested and not decided here (INFERRED). Onset, far side 7:25: the ara "
    "oun conclusion that restates the two laws (INFERRED); 7:25/8:1 is a plan parent seam graded B (EXTRACTED). 8:1 "
    "is longer in RP: SBLGNT ends the verse at %s, while RP adds %s (EXTRACTED difference verse and sign site; slices "
    "MEASURED); the RP plus stands byte for byte at 8:4 as well (MEASURED), but no seam rests on it (strategy §3, §8 "
    "rule 6) and the 8:1/8:4 repetition is not used as an inclusio here (INFERRED). Interior: every verse of 8:2-8:7 "
    "opens with a causal particle, a purpose conjunction or the causal conjunction of 8:7 (MEASURED: the "
    "verse-initial words), a grounding chain under the 8:1 statement (INFERRED). Close, near side 8:8: %s closes the "
    "third-person antithesis of 8:5-8:8 (INFERRED). Close, far side 8:9: %s, the emphatic second-person plural "
    "pronoun turns the argument to the addressees (INFERRED), and second-person plural pronouns stand in 8:1-8:17 "
    "at %s only (MEASURED); SBLGNT reads %s at 8:9 for RP's %s (EXTRACTED difference verse; slices MEASURED). Against "
    "the close: 8:9 keeps the flesh word of 8:8 (INFERRED)."
    % (Q("rp", "8:1", 0, 4), Q("sbl", "8:1", 6, 8), Q("rp", "8:1", 8, 15), Q("rp", "8:8", 0, 5),
       Q("rp", "8:9", 0, 6), ", ".join(PRON2), Q("sbl", "8:9", 6, 7), Q("rp", "8:9", 6, 7)),
    ["rp:Rom.8.1 [WARRANT-onset:near] ara with nun, %s, outside the families (EXTRACTED)" % S("rp", "8:1", 0, 4),
     "rp:Rom.7.25 [WARRANT-onset:far] INFERENTIAL formula ara_oun conclusion (EXTRACTED)",
     "sbl:Rom.8.1 [DISCLOSURE-note] SBLGNT ends the verse at %s (EXTRACTED)" % S("sbl", "8:1", 6, 8),
     "rp:Rom.8.8 [WARRANT-close:near] %s closes the third-person antithesis (INFERRED)" % S("rp", "8:8", 0, 5),
     "rp:Rom.8.9 [WARRANT-close:far] emphatic second-person plural %s (INFERRED)" % S("rp", "8:9", 0, 2),
     "rp:Rom.8.5 [WARRANT-rival:near] 8.4/8.5 a turn from first person plural to third person; rejected, 8:5 grounds 8:4 (INFERRED)"],
    "A seam at 8:4/8:5, giving 8:1-8:4 and 8:5-8:8 two rows: 8:4 ends the sending sentence of 8:3-8:4 with a purpose "
    "clause in the first person plural, and 8:5 turns to the third person (INFERRED). Rejected: 8:5 opens with a "
    "causal particle that grounds 8:4 (MEASURED for the particle; the grounding is INFERRED), and the "
    "kata-sarka/kata-pneuma antithesis carries straight across (MEASURED: it stands at 8:4 and 8:5). In RP the 8:1 "
    "plus would make 8:1-8:4 look framed, but that frame rests on a reading SBLGNT lacks and cannot drive a seam "
    "(strategy §8 rule 6) (EXTRACTED). The row has eight verses, the top of §6's expected range, and it is one "
    "grounding chain (INFERRED). Strategy §7 lists 7:24-8:1 among the regions expected to yield low or medium_low "
    "rows (EXTRACTED), and the row is held at medium_low (INFERRED).",
    "argument: no condemnation and the flesh-and-Spirit antithesis",
    "The 8:1 plus is a disclosure object (strategy §8 rule 6): RP and WEB print the longer verse and SBLGNT the "
    "shorter (EXTRACTED); which manuscripts stand behind each is not staged (UNAVAILABLE). RP's first person at 8:2 "
    "continues the 'I' of P15, while SBLGNT's second person singular does not (EXTRACTED); its referent is reported, "
    "not decided (INFERRED).",
    ["inferential opening ara with nun at 8:1, outside the families (EXTRACTED)",
     "grounding chain 8:2-8:7 (MEASURED)", "SBLGNT sign sites 8:1, 8:2 (EXTRACTED)", "WEB footnote verse 8:1 (EXTRACTED)"], True)

# ---------------- W4-008 8:9-8:13 ----------------
row(("8:9", "8:13"), P16, "argument", "medium_low",
    "Onset, near side 8:9: %s, the emphatic second-person plural pronoun turns from the third-person antithesis to "
    "the addressees (INFERRED); second-person plural pronouns stand in P16 at %s only (MEASURED). Onset, far side "
    "8:8: %s closes that antithesis (INFERRED); against the onset, 8:9 keeps the flesh word of 8:8 (INFERRED). 8:9 "
    "differs between the witnesses: SBLGNT reads %s for RP's %s (EXTRACTED difference verse; slices MEASURED). "
    "Interior: conditions run through 8:9b, 8:10 and 8:11, each opened by a conditional with de (INFERRED); 8:12 "
    "opens %s (INFERENTIAL ara_oun with VOCATIVE; EXTRACTED), with an RP pilcrow at 8:12 (EXTRACTED, informs only); "
    "tested first as a conclusion, it draws the obligation from 8:9-8:11, and its sentence is completed by the paired "
    "conditions of 8:13 (INFERRED); %s, so the working rule of strategy §2 gives 8:12 no row onset (INFERRED reading "
    "of that rule). Close, near side 8:13: the paired conditions end %s (INFERRED). Close, far side 8:14: %s opens "
    "the sonship field: the son, child and heir stems stand at %s and nowhere in 8:4-8:13 (MEASURED) (INFERRED as a "
    "change of subject). Against the close: 8:14's causal particle grounds the promise of 8:13 (INFERRED)."
    % (Q("rp", "8:9", 0, 6), ", ".join(PRON2), Q("rp", "8:8", 0, 5), Q("sbl", "8:9", 6, 7), Q("rp", "8:9", 6, 7),
       Q("rp", "8:12", 0, 3), NOCLOSE % "8:11", Q("rp", "8:13", 14, 16), Q("rp", "8:14", 0, 5),
       ", ".join(sorted(set(SON), key=k))),
    ["rp:Rom.8.9 [WARRANT-onset:near] emphatic second-person plural %s (INFERRED)" % S("rp", "8:9", 0, 2),
     "rp:Rom.8.8 [WARRANT-onset:far] close of the third-person antithesis (INFERRED)",
     "rp:Rom.8.12 [WARRANT-close:interior] INFERENTIAL formula ara_oun with VOCATIVE, %s, a conclusion inside the row (EXTRACTED)" % S("rp", "8:12", 0, 3),
     "rp:Rom.8.13 [WARRANT-close:near] the paired conditions end on life (INFERRED)",
     "rp:Rom.8.14 [WARRANT-close:far] %s opens the sonship field (MEASURED)" % S("rp", "8:14", 0, 5),
     "rp:Rom.8.12 [WARRANT-rival:near] 8.11/8.12 the strategy's recorded rival seam, with an RP pilcrow (EXTRACTED); rejected, no listed closure at 8:11 (INFERRED)"],
    "A seam at 8:11/8:12, the rival that strategy §5 records (EXTRACTED), opening a row 8:12-8:17 on the INFERENTIAL "
    "ara_oun with VOCATIVE at 8:12, where an RP pilcrow also stands (EXTRACTED, informs and never decides). Rejected: "
    "8:12 is a cal_no_onset verse and 8:11 closes on no listed closure kind (EXTRACTED from the family lists); tested "
    "first as a conclusion, 8:12 concludes 8:9-8:11, and its sentence lacks its second limb until 8:13 (INFERRED). "
    "The rival is strong, and the row is held at medium_low (INFERRED).",
    "argument: the indwelling Spirit and the obligation drawn from it",
    "The working rule for cal_no_onset verses is the orchestrator's reading for Fable (INFERRED) (strategy §2), and "
    "this row applies it at 8:12 and records the rival (INFERRED).",
    ["INFERENTIAL (ara_oun) with VOCATIVE at 8:12 (EXTRACTED)", "RP pilcrow at 8:12 (EXTRACTED)",
     "second-person plural pronouns 8:9-8:11 (MEASURED)", "SBLGNT sign site 8:11 (EXTRACTED)"], True)

# ---------------- W4-009 8:14-8:17 ----------------
row(("8:14", "8:17"), P16, "argument", "medium_low",
    "Onset, near side 8:14: %s opens the sonship field (INFERRED); the son, child and heir stems stand at %s and nowhere in "
    "8:4-8:13 (MEASURED) (INFERRED as a change of subject). Onset, far side 8:13: the paired conditions end on life, "
    "%s (INFERRED); against the onset, 8:14's causal particle grounds that promise (INFERRED). SBLGNT reads %s at 8:14 "
    "for RP's %s (EXTRACTED difference verse and sign site; slices MEASURED). Interior: 8:15 contrasts two spirits "
    "and ends on the cry %s, where SBLGNT reads %s (EXTRACTED difference verse; slices MEASURED); the Aramaic word in "
    "Greek letters raises no Hebrew-witness claim (INFERRED). Close, near side 8:17: %s, the suffer-with and "
    "glorified-with pair (INFERRED). Close, far side 8:18: %s, a first-person judgment linked by a causal particle "
    "(INFERRED), with an RP pilcrow at 8:18 (EXTRACTED, informs only); 8:17/8:18 is a plan parent seam graded C, "
    "with the rivals P16 and P17 as one parent or a seam at 8:16/8:17 (EXTRACTED from strategy §5). Against the "
    "close: the suffering and glory stems of 8:18 take up the two compound verbs of 8:17 (MEASURED: at 8:17 and "
    "8:18), the strongest link across any seam of this part (INFERRED). The C10 ceiling caps this row at medium "
    "(EXTRACTED)."
    % (Q("rp", "8:14", 0, 5), ", ".join(sorted(set(SON), key=k)), Q("rp", "8:13", 14, 16), Q("sbl", "8:14", 5, 9),
       Q("rp", "8:14", 5, 9), Q("rp", "8:15", 15, 18), Q("sbl", "8:15", 15, 18), Q("rp", "8:17", 11, 16),
       Q("rp", "8:18", 0, 5)),
    ["rp:Rom.8.14 [WARRANT-onset:near] %s opens the sonship field (MEASURED)" % S("rp", "8:14", 0, 5),
     "rp:Rom.8.13 [WARRANT-onset:far] the paired conditions end on life (INFERRED)",
     "rp:Rom.8.17 [WARRANT-close:near] the compound pair %s (INFERRED)" % S("rp", "8:17", 11, 16),
     "rp:Rom.8.18 [WARRANT-close:far] first-person judgment %s with a causal particle; parent seam graded C (EXTRACTED)" % S("rp", "8:18", 0, 2),
     "rp:Rom.8.17 [WARRANT-rival:near] 8.16/8.17 the strategy's recorded rival seam (EXTRACTED); rejected, 8:17's condition hangs on 8:16 (INFERRED)",
     "rp:Rom.8.9-Rom.8.13 [WARRANT-rival:merge] 8.13/8.14 one row 8:9-8:17; rejected for the sonship field at 8:14 (INFERRED)"],
    "A seam at 8:16/8:17, the rival that strategy §5 records against 8:17/8:18 (EXTRACTED), which inside P16 would "
    "close a row at 8:16 and leave 8:17 to open the suffering-and-glory theme (INFERRED). Rejected: 8:17 opens with a "
    "condition on the children of 8:16, so it cannot open a row (INFERRED), and the parent seam at 8:17/8:18 is the "
    "plan's (EXTRACTED). A second rival, no seam at 8:13/8:14 (one row 8:9-8:17), is rejected for the sonship field "
    "that begins at 8:14 (MEASURED). Strategy §7 lists 8:16-8:18 among the regions expected to yield low or "
    "medium_low rows (EXTRACTED), and the row is held at medium_low, below the C10 ceiling (INFERRED).",
    "argument: sonship, adoption and inheritance",
    "The far seam is graded C in strategy §5 (EXTRACTED) and is the C10 ceiling of this row (EXTRACTED). The "
    "adoption and sonship language carries divided theological readings, reported and not decided (REPORTED as "
    "reception metadata).",
    ["sonship field 8:14-8:17 (MEASURED)", "RP pilcrow at 8:18, the far side (EXTRACTED)",
     "SBLGNT sign site 8:14 (EXTRACTED)", "parent seam 8:17/8:18 graded C (EXTRACTED)",
     "WEB footnote verse 8:15 (EXTRACTED)"], True)

out = sys.argv[1]
with open(out, "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(len(rows), "rows ->", out)
