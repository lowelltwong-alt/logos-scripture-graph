"""W6 row generator (rev_writer_W6_a1). Every Greek and English quotation is sliced by word index from the staged
witnesses (rev_lib.load_witnesses); nothing is typed. Departure and attribution lines are copied from their JSON files.
usage: python -B build_w6.py OUT.jsonl"""
import sys, json, re, unicodedata
sys.dont_write_bytecode = True
SPREV = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
sys.path.insert(0, SPREV + r"\tools")
import rev_lib as R

W = R.load_witnesses()
RP, SB, WEB = W["rp"], W["sbl"], W["web"]
PM = R.load_pmarks()
INV = json.loads(open(SPREV + r"\rev_device_inventory.json", encoding="utf-8").read())
CSC = INV["citation_sweep_constants"]
DEP = {e["ref"]: e["disclosure_line"] for e in
       json.loads(open(SPREV + r"\rev_web_departures.v1.json", encoding="utf-8").read())["departure_list"]}
ATG, ATE = INV["attribution"]["greek"], INV["attribution"]["english"]
K = lambda r: tuple(int(n) for n in r.split(".")[1:])
SIGNS = {K(r) for r in PM["sbl_variant_sites"]}
DIFF = {K(r) for r in PM["rp_sbl_differences"]}
PIL = {K(r) for r in PM["rp_paragraph_starts"]}
ORDER = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
POS = {x: i for i, x in enumerate(ORDER)}
def rng(a, b): return ORDER[POS[a]:POS[b] + 1]
QLOG, ROWQ = [], {}
TRAIL = ",.;·\u0387\u00b7\u037e"

def G(face, c, v, i, n):
    t = W[face][(c, v)]
    s = " ".join(t.split(" ")[i:i + n]).rstrip(TRAIL)
    assert s and s in t and len(t.split(" ")) >= i + n, (face, c, v, i, n)
    QLOG.append((face, c, v, s))
    return s
def Q(face, c, v, i, n): return "%s (%s:Rev.%d.%d)" % (G(face, c, v, i, n), face, c, v)
def QE(c, v, i, n):
    t = WEB[(c, v)]
    s = " ".join(t.split(" ")[i:i + n]).rstrip(",.!;")
    assert s and s in t and "[fn]" not in s, (c, v, i, n)
    QLOG.append(("web", c, v, s))
    return "“%s” (web:Rev.%d.%d)" % (s, c, v)
def cv(x): return "%d:%d" % x
def lst(xs):
    xs = [cv(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
def tok(t, face, c, v): return [w.rstrip(TRAIL) for w in W[face][(c, v)].split(" ")].count(t)

# ---------------- MEASURED facts (asserted) ----------------
PART = rng((11, 15), (13, 18))
OPHTHE = G("rp", 12, 1, 3, 1)
oph = [x for x in PART if tok(OPHTHE, "rp", *x)]
assert oph == [(11, 19), (12, 1), (12, 3)], oph
EDOTHE = G("rp", 13, 5, 1, 1)
n_ed = sum(tok(EDOTHE, "rp", *x) for x in rng((13, 5), (13, 7)))
assert n_ed == 4, n_ed
EREM = G("rp", 12, 6, 4, 3)
erem = [x for x in PART if EREM in RP[x]]
assert erem == [(12, 6), (12, 14)], erem
POIEI = G("rp", 13, 16, 1, 1)
poi = [x for x in PART if tok(POIEI, "rp", *x)]
assert poi == [(13, 12), (13, 13), (13, 16)], poi
EBL = G("rp", 12, 9, 1, 1)
ebl = [x for x in rng((12, 7), (12, 17)) if tok(EBL, "rp", *x)]
assert ebl == [(12, 9), (12, 10), (12, 13)], ebl
SEIS = G("sbl", 11, 19, 29, 1).strip("⸀⸁⸂⸃⸄⸅")
assert SEIS in SB[(11, 19)] and SEIS not in RP[(11, 19)]
EMOUS = G("rp", 13, 14, 3, 1)
assert EMOUS in RP[(13, 14)] and EMOUS not in SB[(13, 14)]
THEO = sorted(tuple(p) for p in CSC["THEOPHANY_CATALOGUE_PAIRS"])
assert (11, 19) in THEO
def signs_in(a, b): return [x for x in rng(a, b) if x in SIGNS]
assert signs_in((11, 15), (11, 19)) == [(11, 15), (11, 16), (11, 18), (11, 19)]
assert (12, 18) in SIGNS, "sbl 12:18 sign site"
print("MEASURED ok:", oph, n_ed, erem, poi, ebl, THEO)

def sign_sentence(a, b, extra=""):
    return "SBLGNT sign verses in this span (pmarks_Rev.json): %s%s (EXTRACTED)." % (lst(signs_in(a, b)), extra)
def dep(ref): return "The departure list rev_web_departures.v1.json carries this line for %s, copied verbatim (EXTRACTED). %s" % (ref, DEP[ref])
ATTR = ATG + ". " + ATE + "."
P20 = "P20 (The seventh trumpet, the hymn, the temple opened (transition))"
P21 = "P21 (The woman, the dragon and the war in heaven)"
P22 = "P22 (The beast from the sea)"
P23 = "P23 (The beast from the earth)"
J = " ".join

rows = []
QLOG.clear()
def add(span, parent, unit, conf, ltg, frontier, br, refs, sra, signals, notes):
    n = len(rows) + 1
    ROWQ["W6-%03d" % n] = QLOG[:]
    QLOG.clear()
    rows.append({"decision_id": "W6-%03d" % n, "book": "Rev", "model_id": "M8_fable", "chunk_index_in_book": n,
                 "span": span, "boundary_rationale": J(br), "boundary_evidence_refs": refs,
                 "strongest_rejected_alternative": J(sra), "literature_type_guess": ltg, "confidence": conf,
                 "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
                 "frontier_flag_considered": frontier, "non_authorizing": True, "review_status": "pending",
                 "parent_collection": parent, "unit_type": unit, "writer_part": "W6",
                 "writer_decision_id": "W6-%d" % n, "writer_attempt_id": "rev_writer_W6_a1",
                 "observed_substrate_signals": signals, "device_notes": J(notes), "language": "G"})

# ---------------- W6-001 11:15-11:19 ----------------
add("Rev.11.15-Rev.11.19", P20, "septet_member", "medium_low",
    "numbered septet member with heavenly voices, the elders' hymn and a theophany close", True,
    [f"Onset at 11:15: the trumpet formula with the text's own ordinal, {Q('rp',11,15,0,5)}, opens the verse in Rev_rp.txt (EXTRACTED).",
     f"The verse before it ends on the notice {Q('rp',11,14,0,5)}, which rev_device_inventory.json lists as WOE_DEPARTED (EXTRACTED).",
     "pmarks_Rev.json records an RP pilcrow at 11:15 (EXTRACTED).", "From that mark I conclude that RP's paragraphing agrees with this onset (INFERRED).",
     f"The row keeps together the voices that answer the trumpet, {Q('rp',11,15,7,5)}, the elders' worship, {Q('rp',11,16,21,4)}, and their thanksgiving, {Q('rp',11,17,0,3)}, which runs to {Q('rp',11,18,38,6)}, as Rev_rp.txt prints them (EXTRACTED).",
     f"11:19 then turns to a narrative verb with a new subject, {Q('rp',11,19,0,6)}, and ends with the storm catalogue {Q('rp',11,19,21,10)}, where SBLGNT prints {Q('sbl',11,19,21,12)}, as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED).",
     "Seen from 11:18, the catalogue gives 11:19 a closing shape, and book_strategy_Rev.md ends the transition parent 8:1-8:5 on the same family at 8:5 (INFERRED).",
     "Seen from 12:1, 11:19 shares its verb with the two sign verses that follow (INFERRED).", f"build_w6.py sweeps RP over 11:15-13:18 and finds that verb at {len(oph)} verses, {lst(oph)} (MEASURED).",
     f"The row holds 11:19 with 11:15-11:18 because the catalogue closes the verse and 12:1 opens a new participant, {Q('rp',12,1,7,4)}, under its own formula, and which way 11:19 faces stays open for Fable (INFERRED).",
     "pmarks_Rev.json records an RP pilcrow at 11:19 (EXTRACTED).", "From that interior mark I conclude that RP's paragraphing offers a seam inside the row at 11:18/11:19, which this row weighs as its rival (INFERRED)."],
    [f"rp:Rev.11.15 [WARRANT-onset:near] TRUMPET with the text's ordinal, {G('rp',11,15,0,5)}, opens the verse in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.11.14 [WARRANT-onset:far] the WOE_DEPARTED notice {G('rp',11,14,0,5)} closes the verse before, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.11.19 [WARRANT-close:near] the THEOPHANY_CATALOGUE {G('rp',11,19,21,10)} ends the verse, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.12.1 [WARRANT-close:far] SIGN_OPHTHE with a new participant, {G('rp',12,1,0,7)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.11.19 [WARRANT-rival:near] 11.18/11.19 the temple verse {G('rp',11,19,0,6)} weighed as a row of its own or as facing forward, left to Fable (INFERRED)",
     "rp:Rev.11.16-Rev.11.18 [QUOTE] the elders' worship and thanksgiving, quoted in the rationale from Rev_rp.txt (EXTRACTED)",
     f"sbl:Rev.11.19 [DISCLOSURE-note] SBLGNT prints the catalogue with two more words inside its signs, {G('sbl',11,19,21,12)}, in Rev_sbl.txt (EXTRACTED)"],
    [f"Rival seam 11:18/11:19: 11:19 as a one-verse row, or 11:19 joined to 12:1, because the verb of {Q('rp',11,19,9,6)} returns in {Q('rp',12,1,0,4)}, as Rev_rp.txt prints it (EXTRACTED).",
     "book_strategy_Rev.md records this seam in §5 as the rival for the parent that opens at 12:1, and in §2 asks that the transition verses be argued from both sides (EXTRACTED).",
     "Declined because 11:19 ends on the catalogue while 12:1 brings the woman under a new formula (INFERRED).",
     "The rival stays live, and the frontier flag is set for that reason (INFERRED)."],
    ["TRUMPET 11:15 with ordinal", "DOXOLOGY 11:15 off the head of the verse", "PANTOKRATOR_TITLE 11:17",
     "THEOPHANY_CATALOGUE 11:19", "RP pilcrow 11:15", "RP pilcrow 11:19", "WOE_DEPARTED 11:14 before the row",
     "SBLGNT signs 11:15 11:16 11:18 11:19"],
    [f"Series register (book_strategy_Rev.md §5): 11:15 is the seventh trumpet, and the text gives the ordinal as {Q('rp',11,15,2,1)} (EXTRACTED).",
     f"The notice at 11:14 also announces {Q('rp',11,14,5,7)}, where SBLGNT prints {Q('sbl',11,14,5,7)}, as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED).",
     "The series register in book_strategy_Rev.md records no notice that a third woe has passed (EXTRACTED).", "Where the third woe stands is left undecided here, as §8 rule 12 of book_strategy_Rev.md asks (EXTRACTED).",
     f"rev_device_inventory.json lists TRUMPET and DOXOLOGY at 11:15, PANTOKRATOR_TITLE at 11:17 and THEOPHANY_CATALOGUE at {lst(THEO)} (EXTRACTED).",
     f"The title stands as {Q('rp',11,17,3,5)} in Rev_rp.txt (EXTRACTED).",
     "rev_device_inventory.json lists DOXOLOGY as a closing candidate, and its formula stands inside 11:15 after the head of the verse, so the onset holds (EXTRACTED).",
     sign_sentence((11, 15), (11, 19)),
     "The staging holds SBLGNT's text without its apparatus, so what a sign records is UNAVAILABLE beyond the SBLGNT wording quoted here (UNAVAILABLE).",
     f"The WEB's {QE(11,19,23,2)} follows SBLGNT's {Q('sbl',11,19,28,2)}, as Rev_web_clean.txt and Rev_sbl.txt print them (EXTRACTED).", "build_w6.py finds that noun absent from RP 11:19 (MEASURED).", "The row rests no seam on that reading (INFERRED).",
     ATTR])

# ---------------- W6-002 12:1-12:6 ----------------
add("Rev.12.1-Rev.12.6", P21, "sign_narrative", "medium",
    "sign narrative: the woman, the dragon, the birth and the flight", True,
    [f"Onset at 12:1: the formula {Q('rp',12,1,0,7)} brings a new participant, {Q('rp',12,1,7,4)}, as Rev_rp.txt prints it (EXTRACTED).",
     f"The verse before ends the storm catalogue on {Q('rp',11,19,28,3)}, so the seam falls between the end of a list and a fresh subject (INFERRED).",
     "pmarks_Rev.json records no RP pilcrow at 12:1 (EXTRACTED).",
     "§8 rule 9 of book_strategy_Rev.md asks that nothing be concluded from a missing mark at a chapter's first verse, whose cause is UNAVAILABLE in this staging (UNAVAILABLE).",
     f"The row then follows the labor, {Q('rp',12,2,7,2)}, the second formula {Q('rp',12,3,0,7)}, the dragon set against the woman, {Q('rp',12,4,17,10)}, the birth, {Q('rp',12,5,0,2)}, the child's removal, {Q('rp',12,5,13,5)}, and the flight, {Q('rp',12,6,0,7)}, in Rev_rp.txt (EXTRACTED).",
     f"The text's own time words close the flight, {Q('rp',12,6,19,4)}, in Rev_rp.txt (EXTRACTED).",
     f"Close after 12:6: 12:7 opens a new event with new participants, {Q('rp',12,7,0,6)} and {Q('rp',12,7,6,6)}, in Rev_rp.txt (EXTRACTED).",
     "pmarks_Rev.json records an RP pilcrow at 12:7 (EXTRACTED).", "From that mark I conclude that RP's paragraphing agrees with this close (INFERRED)."],
    [f"rp:Rev.12.1 [WARRANT-onset:near] SIGN_OPHTHE {G('rp',12,1,0,7)} with a new participant, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.11.19 [WARRANT-onset:far] the storm catalogue ends the verse, {G('rp',11,19,28,3)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.12.6 [WARRANT-close:near] the flight ends on the text's time words, {G('rp',12,6,19,4)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.12.7 [WARRANT-close:far] a new event with new participants, {G('rp',12,7,0,6)}, in Rev_rp.txt (EXTRACTED)",
     "rp:Rev.12.2-Rev.12.5 [QUOTE] the labor, the dragon set against the woman, the birth and the child's removal, quoted from Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.12.3 [WARRANT-rival:near] 12.2/12.3 the second formula {G('rp',12,3,0,4)} weighed as a row onset, declined (INFERRED)",
     f"rp:Rev.11.19 [WARRANT-rival:near] 11.18/11.19 the parent rival of book_strategy_Rev.md §5, where the verse carries {G('rp',11,19,9,2)} (EXTRACTED)"],
    [f"Rival seam 12:2/12:3: a row onset at the second formula {Q('rp',12,3,0,4)}, where KAI_IDOU follows, {Q('rp',12,3,7,2)}, as rev_device_inventory.json lists it (EXTRACTED).",
     f"Declined because the labor begun in 12:2 reaches its outcome at {Q('rp',12,5,0,2)}, and the dragon of 12:3 is set against the woman in {Q('rp',12,4,17,7)}, so a seam at 12:3 would cut the labor from the birth (INFERRED).",
     f"The parent rival that §5 of book_strategy_Rev.md records is the seam 11:18/11:19, since 11:19 carries the verb of 12:1, {Q('rp',11,19,9,2)} (EXTRACTED).",
     "Kept at 11:19/12:1 because 11:19 ends on the catalogue and 12:1 brings the woman as a new participant (INFERRED)."],
    ["SIGN_OPHTHE 12:1", "SIGN_OPHTHE 12:3", "KAI_IDOU 12:3", "RP pilcrow 12:7 after the row",
     "SBLGNT signs 12:2 12:3 12:5 12:6"],
    ["Series register (book_strategy_Rev.md §5): signs stand at 12:1 and 12:3 (EXTRACTED).", f"The text names them {Q('rp',12,1,1,2)} and then {Q('rp',12,3,2,2)}, as Rev_rp.txt prints them (EXTRACTED).", "Neither carries an ordinal in Rev_rp.txt (EXTRACTED).",
     "rev_device_inventory.json lists SIGN_OPHTHE at 12:1 and 12:3 and KAI_IDOU at 12:3 (EXTRACTED).",
     sign_sentence((12, 1), (12, 6)),
     "The staging holds SBLGNT's text without its apparatus, so what a sign records is UNAVAILABLE beyond the SBLGNT wording quoted here (UNAVAILABLE).", "build_w6.py checks the quotations of this row against the signs and finds them clear (MEASURED).",
     f"The words {Q('rp',12,6,4,3)} stand again at 12:14, as build_w6.py finds (MEASURED).",
     ATTR])

# ---------------- W6-003 12:7-12:12 ----------------
add("Rev.12.7-Rev.12.12", P21, "sign_narrative", "medium_low",
    "narrated battle in heaven with the heavenly voice that answers it", True,
    [f"Onset at 12:7: a new event with new participants, {Q('rp',12,7,0,6)} and {Q('rp',12,7,6,6)}, as Rev_rp.txt prints it (EXTRACTED).",
     "pmarks_Rev.json records an RP pilcrow at 12:7 (EXTRACTED).", "From that mark I conclude that RP's paragraphing agrees with this onset (INFERRED).",
     f"The scene runs from the battle to its outcome, {Q('rp',12,9,0,6)}, in Rev_rp.txt (EXTRACTED).",
     f"The audition of 12:10, {Q('rp',12,10,0,8)}, answers that outcome in its own ground clause, {Q('rp',12,10,27,2)}, so the voice stays with the scene it answers (INFERRED).",
     f"build_w6.py finds {Q('rp',12,9,1,1)} at {lst(ebl)} (MEASURED).",
     f"The speech runs on through 12:12, where its addressees change from heaven, {Q('rp',12,12,0,3)}, to earth and sea, {Q('rp',12,12,9,1)}, in Rev_rp.txt (EXTRACTED).", "A change of addressee inside one speech ends no row here (INFERRED).",
     f"Close after 12:12: the speech ends {Q('rp',12,12,24,5)} and 12:13 returns to narration with a narrative verb and the dragon as subject, {Q('rp',12,13,0,5)}, in Rev_rp.txt (EXTRACTED).",
     "pmarks_Rev.json records an RP pilcrow at 12:13 (EXTRACTED).", "From that mark I conclude that RP's paragraphing agrees with this close (INFERRED).",
     f"At 12:8 RP prints {Q('rp',12,8,0,7)} with one subject, the dragon of {Q('rp',12,7,16,4)}, where SBLGNT prints {Q('sbl',12,8,0,7)}, as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED).",
     "On either number the failure to prevail stays inside the battle scene (INFERRED).", "The reading moves no seam (INFERRED)."],
    [f"rp:Rev.12.7 [WARRANT-onset:near] a new event with new participants, {G('rp',12,7,0,6)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.12.6 [WARRANT-onset:far] the flight ends on the text's time words, {G('rp',12,6,19,4)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.12.12 [WARRANT-close:near] the speech ends {G('rp',12,12,24,5)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.12.13 [WARRANT-close:far] a narrative verb with the dragon as subject, {G('rp',12,13,0,5)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.12.10 [WARRANT-rival:near] 12.9/12.10 the audition {G('rp',12,10,0,2)} weighed as a row onset, declined (INFERRED)",
     f"rp:Rev.12.12 [WARRANT-rival:near] 12.11/12.12 the turn to new addressees, {G('rp',12,12,0,3)}, weighed as a row onset, declined (INFERRED)",
     "rp:Rev.12.9-Rev.12.11 [QUOTE] the outcome of the battle and the voice that answers it, quoted or cited from Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.12.8 [DISCLOSURE-note] RP's singular verb and pronoun, {G('rp',12,8,0,7)}, in Rev_rp.txt (EXTRACTED)"],
    [f"Rival seam 12:9/12:10: the battle closes on {Q('rp',12,9,20,4)} and the audition {Q('rp',12,10,0,2)} could open a row of its own, as Rev_rp.txt prints it (EXTRACTED).",
     "Declined because the ground clause of 12:10 takes up the verb of 12:9, so the voice answers the scene it follows (INFERRED).",
     f"A second alternative ends the row at 12:11 and lets 12:12 open the next one, since {Q('rp',12,12,0,3)} turns to new addressees (INFERRED).",
     "Declined because 12:12 carries the same speech on, and the narrative verb that ends it stands at 12:13 (INFERRED)."],
    ["AUDITION 12:10", "WOE 12:12 row-internal", "RP pilcrow 12:7", "RP pilcrow 12:13 after the row",
     "SBLGNT signs 12:7 12:8 12:9 12:10 12:12", "WEB departure 12:8"],
    ["rev_device_inventory.json lists AUDITION at 12:10 and WOE at 12:12, and book_strategy_Rev.md calls the woe of 12:12 row-internal (EXTRACTED).",
     "The series register in book_strategy_Rev.md lists woe notices at 8:13, 9:12 and 11:14 (EXTRACTED).", "The woe of 12:12 carries no ordinal in Rev_rp.txt (EXTRACTED).",
     "rev_device_inventory.json lists no hymn family in 12:10-12:12 (EXTRACTED).", "The speech therefore stays with its scene in a narrative row (INFERRED).",
     sign_sentence((12, 7), (12, 12)),
     "The staging holds SBLGNT's text without its apparatus, so what a sign records is UNAVAILABLE beyond the SBLGNT wording quoted here (UNAVAILABLE).",
     dep("Rev.12.8"),
     ATTR])

# ---------------- W6-004 12:13-12:17 ----------------
add("Rev.12.13-Rev.12.17", P21, "sign_narrative", "medium_low",
    "pursuit narrative: the dragon and the woman on earth", True,
    [f"Onset at 12:13: after the speech of 12:10-12:12 the narration resumes with a narrative verb and the dragon as subject, {Q('rp',12,13,0,5)}, and the pursuit, {Q('rp',12,13,10,3)}, as Rev_rp.txt prints it (EXTRACTED).",
     "pmarks_Rev.json records an RP pilcrow at 12:13 (EXTRACTED).", "From that mark I conclude that RP's paragraphing agrees with this onset (INFERRED).",
     f"The row follows the pursuit through the wings and the flight, {Q('rp',12,14,10,9)}, with the text's time words {Q('rp',12,14,22,6)}, as Rev_rp.txt prints them (EXTRACTED).",
     f"The serpent of 12:14-12:15 is the participant named with the dragon at 12:9, {Q('rp',12,9,6,4)}, so one participant runs through the row (INFERRED).",
     f"Close at 12:17: the dragon's anger and departure, {Q('rp',12,17,7,10)}, end the verse on {Q('rp',12,17,23,5)}, in Rev_rp.txt (EXTRACTED).",
     f"On the WEB and RP face the next verse opens with the standing clause {Q('rp',13,1,0,7)} and then the vision formula with a new participant, {Q('rp',13,1,7,7)}, as Rev_rp.txt prints them (EXTRACTED).",
     f"SBLGNT prints one more verse before 13:1, sbl:Rev.12.18, in the third person, {Q('sbl',12,18,0,7)}, as Rev_sbl.txt shows (EXTRACTED).",
     "Because the WEB numbers the clause inside 13:1, a row ending at 12:17 holds none of it (INFERRED).", "Whether the clause closes this narrative or opens the vision of 13:1 is left to Fable (INFERRED)."],
    [f"rp:Rev.12.13 [WARRANT-onset:near] a narrative verb with the dragon as subject after the speech, {G('rp',12,13,0,5)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.12.12 [WARRANT-onset:far] the speech ends {G('rp',12,12,24,5)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.12.17 [WARRANT-close:near] the verse ends {G('rp',12,17,23,5)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.13.1 [WARRANT-close:far] the vision formula and a new participant after the standing clause, {G('rp',13,1,7,7)}, in Rev_rp.txt (EXTRACTED)",
     f"sbl:Rev.12.18 [WARRANT-rival:far] 12.18/13.1 SBLGNT prints the clause as a verse of its own after 12:17, {G('sbl',12,18,0,7)}, so a reader of that face can close the dragon narrative after it, left to Fable, in Rev_sbl.txt (EXTRACTED)",
     "rp:Rev.12.14-Rev.12.15 [QUOTE] the flight, the time words and the serpent, quoted or cited from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.12.7-Rev.12.12 [WARRANT-rival:merge] 12.12/12.13 backward merge with the battle scene weighed, declined (INFERRED)"],
    ["Rival seam on SBLGNT's order: SBLGNT sets sbl:Rev.12.18 directly after 12:17, so a reader of that face can close the dragon narrative after the clause rather than before it, as Rev_sbl.txt prints it (EXTRACTED).",
     "This row keeps the WEB and RP seam at 12:17/13:1 and leaves that question to Fable (INFERRED).", "The onset at 13:1 rests on the vision formula and the new participant (INFERRED).",
     f"A backward merge with 12:7-12:12 was weighed, because 12:13 takes up the verb of 12:9, {Q('rp',12,13,5,5)} (INFERRED).",
     "Declined because the speech of 12:10-12:12 stands between them and 12:13 resumes narration with a narrative verb (INFERRED)."],
    ["RP pilcrow 12:13", "SBLGNT sign 12:14", "RP/SBLGNT difference 12:13 without a sign",
     "standing clause after the row: rp 13:1 head, sbl:Rev.12.18"],
    ["rev_device_inventory.json lists none of its families in 12:13-12:17 (EXTRACTED).",
     sign_sentence((12, 13), (12, 17)),
     "pmarks_Rev.json lists 12:13 among the RP and SBLGNT differences (EXTRACTED).", "pmarks_Rev.json lists no SBLGNT sign at 12:13 (EXTRACTED).", "No quotation in this row rests on that difference (INFERRED).",
     f"The words {Q('rp',12,14,12,3)} of 12:14 stand already at 12:6, as build_w6.py finds (MEASURED).",
     "pmarks_Rev.json records no RP pilcrow at 13:1 (EXTRACTED).",
     "rev_device_inventory.json lists VISION at 13:1, after the row (EXTRACTED).",
     ATTR])

# ---------------- W6-005 13:1-13:4 ----------------
add("Rev.13.1-Rev.13.4", P22, "vision_report", "low",
    "vision report: the beast from the sea and the worship it receives", True,
    [f"Onset at 13:1: the vision formula with a new participant, {Q('rp',13,1,7,7)}, as Rev_rp.txt prints it (EXTRACTED).",
     f"Before it RP prints the standing clause in the first person, {Q('rp',13,1,0,7)}, and SBLGNT prints the same clause as sbl:Rev.12.18 in the third person, {Q('sbl',12,18,0,7)}, as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED).",
     "The onset rests on the vision formula and the new participant (INFERRED).", "It never rests on the clause (INFERRED).", "Whether the clause closes the dragon narrative or opens this vision is left to Fable (INFERRED).",
     "pmarks_Rev.json records no RP pilcrow at 13:1 (EXTRACTED).",
     "A missing mark at a chapter's first verse supports nothing here, since §8 rule 9 of book_strategy_Rev.md records its cause as UNAVAILABLE (UNAVAILABLE).",
     f"The verse before ends {Q('rp',12,17,23,5)}, in Rev_rp.txt (EXTRACTED).",
     f"Close at 13:4: the worshippers' question ends the presentation of the beast, {Q('rp',13,4,19,6)}, where SBLGNT prints {Q('sbl',13,4,19,6)}, as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED).",
     f"13:5 turns to what is given to the beast, {Q('rp',13,5,0,3)}, in Rev_rp.txt (EXTRACTED).",
     "pmarks_Rev.json records no RP pilcrow at 13:5 (EXTRACTED).",
     "The seam 13:4/13:5 is weak, since the dragon and the beast of 13:2-13:4 stay the participants after it, and the confidence is low for that reason and for the clause (INFERRED)."],
    [f"rp:Rev.13.1 [WARRANT-onset:near] VISION {G('rp',13,1,7,7)} with a new participant, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.12.17 [WARRANT-onset:far] the verse before ends {G('rp',12,17,23,5)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.13.1 [DISCLOSURE-note] the standing clause {G('rp',13,1,0,7)} stands at the head of the verse in the first person, in Rev_rp.txt (EXTRACTED)",
     f"sbl:Rev.12.18 [DISCLOSURE-note] SBLGNT prints the clause in the third person, {G('sbl',12,18,0,7)}, in Rev_sbl.txt (EXTRACTED)",
     "sbl:Rev.12.18 [WARRANT-rival:far] 12.18/13.1 on SBLGNT's order the row would open after the clause, left to Fable (INFERRED)",
     "rp:Rev.13.2-Rev.13.3 [QUOTE] the dragon's gift quoted in the rival and the sign verse 13:3 listed in the notes, from Rev_rp.txt and pmarks_Rev.json (EXTRACTED)",
     f"rp:Rev.13.4 [WARRANT-close:near] the worshippers' question ends the verse, {G('rp',13,4,19,6)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.13.5 [WARRANT-close:far] the narration turns to grants, {G('rp',13,5,0,6)}, in Rev_rp.txt (EXTRACTED)",
     "rp:Rev.13.5-Rev.13.10 [WARRANT-rival:merge] 13.4/13.5 forward merge to the end of the parent weighed, declined at low confidence (INFERRED)"],
    [f"Forward merge to the end of the parent: one row 13:1-13:10, since the dragon's gift in {Q('rp',13,2,21,8)} runs on into the grants of 13:5-13:7 and the war of {Q('rp',13,7,0,8)} answers the worshippers' question of 13:4 (INFERRED).",
     "Declined at low confidence, because 13:4 ends in the worshippers' speech and 13:5 opens a run of grants in a new grammatical frame (INFERRED).",
     f"Rival on SBLGNT's order: the row would open after sbl:Rev.12.18, with {Q('sbl',13,1,0,7)} as its first words, and that question is left to Fable (INFERRED)."],
    ["VISION 13:1", "standing clause at the head of rp 13:1", "sbl:Rev.12.18 third person",
     "SBLGNT signs 13:1 13:3 13:4", "WEB footnote 13:1"],
    ["rev_device_inventory.json lists VISION at 13:1 (EXTRACTED).",
     sign_sentence((13, 1), (13, 4), ", and the clause printed as sbl:Rev.12.18 carries a sign on its verb"),
     "The staging holds SBLGNT's text without its apparatus, so what a sign records is UNAVAILABLE beyond the SBLGNT wording quoted here (UNAVAILABLE).",
     "Rev_web_clean.txt prints a footnote at 13:1 (EXTRACTED).", "Under §8 rule 9 of book_strategy_Rev.md a footnote site is never evidence (EXTRACTED).",
     ATTR])

# ---------------- W6-006 13:5-13:10 ----------------
add("Rev.13.5-Rev.13.10", P22, "vision_report", "medium_low",
    "vision report: grants to the beast, the hearing call and the saying on endurance", False,
    [f"Onset at 13:5: after the worshippers' question closes 13:4, the narration resumes with a passive and the beast as recipient, {Q('rp',13,5,0,6)}, as Rev_rp.txt prints it (EXTRACTED).",
     "rev_device_inventory.json lists KAI_EDOTHE as an evidence family (EXTRACTED).", "Here it is texture, and the onset rests on the end of the speech and the turn back to narration (INFERRED).",
     f"build_w6.py counts {Q('rp',13,5,1,1)} {n_ed} times in 13:5-13:7 (MEASURED).",
     "13:5-13:8 thus runs as one string of grants, and 13:8 adds the worship that answers them (INFERRED).",
     f"At 13:8 RP prints {Q('rp',13,8,9,5)} with a plural relative after the dwellers, where SBLGNT prints {Q('sbl',13,8,9,6)}, as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED).",
     "On RP's plural the relative takes up the worshippers as a group, and on SBLGNT's singular it picks them out one by one (INFERRED).", "On either reading 13:8 stays inside the worship of the beast (INFERRED).", "The reading moves no seam (INFERRED).",
     f"The HEARING formula stands at 13:9, {Q('rp',13,9,0,5)}, which book_strategy_Rev.md calls closing-side texture inside this parent (EXTRACTED).",
     f"Close at 13:10: the verse ends with the hode saying {Q('rp',13,10,15,9)}, as Rev_rp.txt prints it (EXTRACTED).",
     f"13:11 opens with the vision formula and a new participant, {Q('rp',13,11,0,8)}, in Rev_rp.txt (EXTRACTED).",
     "pmarks_Rev.json records an RP pilcrow at 13:11 (EXTRACTED).", "From that mark I conclude that RP's paragraphing agrees with this close (INFERRED)."],
    [f"rp:Rev.13.5 [WARRANT-onset:near] a narrative passive with the beast as recipient after the speech, {G('rp',13,5,0,6)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.13.4 [WARRANT-onset:far] the worshippers' question ends the verse, {G('rp',13,4,19,6)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.13.9 [WARRANT-close:interior] HEARING {G('rp',13,9,0,5)} stands inside the row as closing-side texture, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.13.10 [WARRANT-close:near] the hode saying {G('rp',13,10,15,9)} ends the verse, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.13.11 [WARRANT-close:far] VISION {G('rp',13,11,0,8)} with a new participant, in Rev_rp.txt (EXTRACTED)",
     "rp:Rev.13.1-Rev.13.4 [WARRANT-rival:merge] 13.4/13.5 backward merge into one row for the whole parent weighed, declined (INFERRED)",
     f"rp:Rev.13.7 [WARRANT-rival:near] 13.6/13.7 a second grant, {G('rp',13,7,0,8)}, weighed as a row onset, declined (INFERRED)",
     "rp:Rev.13.6 [DISCLOSURE-note] the verse before the second grant, cited for the rival seam at 13:6/13:7 (INFERRED)",
     f"rp:Rev.13.8 [DISCLOSURE-note] RP's plural relative, {G('rp',13,8,9,5)}, in Rev_rp.txt (EXTRACTED)"],
    [f"Backward merge into one row for the whole parent, 13:1-13:10, since the beast of 13:1 stays the recipient and {Q('rp',13,7,0,8)} answers the worshippers' question {Q('rp',13,4,19,6)}, which SBLGNT prints as {Q('sbl',13,4,19,6)} (INFERRED).",
     "Declined because 13:4 ends in direct speech and 13:5 opens a run of grants (INFERRED).",
     f"A seam at 13:6/13:7 was weighed, since 13:7 opens a second grant, {Q('rp',13,7,0,4)} (INFERRED).",
     "Declined because the grant of 13:7 repeats the form of 13:5 for the same recipient, so the run of grants holds together (INFERRED).",
     "A row 13:9-13:10 is barred, since 13:9 carries a closing_candidate family at its head, as rev_device_inventory.json lists it (EXTRACTED)."],
    ["KAI_EDOTHE 13:5", "KAI_EDOTHE 13:7", "NATIONS_LIST 13:7", "HEARING 13:9", "RP pilcrow 13:11 after the row",
     "SBLGNT signs 13:5 13:6 13:8 13:10", "WEB departure 13:8"],
    ["rev_device_inventory.json lists KAI_EDOTHE at 13:5 and 13:7 and NATIONS_LIST at 13:7 (EXTRACTED).",
     "rev_device_inventory.json lists HEARING at 13:9 (EXTRACTED).",
     sign_sentence((13, 5), (13, 10)),
     f"The time words of 13:5 are {Q('rp',13,5,14,3)} in RP and {Q('sbl',13,5,13,3)} in SBLGNT, as Rev_rp.txt and Rev_sbl.txt print them (EXTRACTED).",
     "The staging holds SBLGNT's text without its apparatus, so what a sign records is UNAVAILABLE beyond the SBLGNT wording quoted here (UNAVAILABLE).",
     dep("Rev.13.8"),
     ATTR])

# ---------------- W6-007 13:11-13:18 ----------------
add("Rev.13.11-Rev.13.18", P23, "vision_report", "medium",
    "vision report: the beast from the earth, the image, the marking and the wisdom saying", False,
    [f"Onset at 13:11: the vision formula with a new participant, {Q('rp',13,11,0,8)}, as Rev_rp.txt prints it (EXTRACTED).",
     "pmarks_Rev.json records an RP pilcrow at 13:11 (EXTRACTED).", "From that mark I conclude that RP's paragraphing agrees with this onset (INFERRED).",
     f"The verse before ends with the hode saying {Q('rp',13,10,15,9)}, in Rev_rp.txt (EXTRACTED).",
     f"The second beast works on behalf of {Q('rp',13,12,3,3)} through the rest of the row (INFERRED).",
     f"build_w6.py finds {Q('rp',13,16,1,1)} at {lst(poi)} (MEASURED).",
     f"Close at 13:18: the hode saying {Q('rp',13,18,0,4)} opens the verse and the count ends it, {Q('rp',13,18,21,3)}, where SBLGNT prints {Q('sbl',13,18,20,3)}, as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED).",
     f"14:1 opens with the vision formula, KAI_IDOU and a new participant, {Q('rp',14,1,0,6)}, in Rev_rp.txt (EXTRACTED).",
     "pmarks_Rev.json records no RP pilcrow at 14:1 (EXTRACTED).",
     "That missing mark at a chapter's first verse is given no weight, as §8 rule 9 of book_strategy_Rev.md asks (UNAVAILABLE)."],
    [f"rp:Rev.13.11 [WARRANT-onset:near] VISION {G('rp',13,11,0,8)} with a new participant, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.13.10 [WARRANT-onset:far] the hode saying {G('rp',13,10,15,9)} ends the verse before, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.13.18 [WARRANT-close:near] the hode saying {G('rp',13,18,0,4)} opens the verse and the count ends it, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.14.1 [WARRANT-close:far] VISION with KAI_IDOU and a new participant, {G('rp',14,1,0,6)}, in Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.13.16 [WARRANT-rival:near] 13.15/13.16 {G('rp',13,16,0,3)} weighed as a row onset for the marking, declined (INFERRED)",
     "rp:Rev.13.12-Rev.13.17 [QUOTE] the deeds of the second beast and the marking, quoted or cited from Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.13.14 [DISCLOSURE-note] RP's possessive, {G('rp',13,14,1,5)}, in Rev_rp.txt (EXTRACTED)"],
    [f"Rival seam 13:15/13:16: a row onset at {Q('rp',13,16,0,3)}, where the marking of the ranks begins (INFERRED).",
     "Declined because the subject of 13:16 is the subject of 13:12-13:15, and the marking runs straight into the count of 13:17-13:18 (INFERRED).",
     "The §5 against cell for the parent 13:11-13:18 in book_strategy_Rev.md notes that the first beast continues as a participant (EXTRACTED).", f"This row records that the second beast acts in its presence, {Q('rp',13,12,7,3)} (INFERRED)."],
    ["VISION 13:11", "RP pilcrow 13:11", "hode saying 13:18", "VISION and KAI_IDOU 14:1 after the row",
     "SBLGNT signs 13:12 13:13 13:14 13:15 13:16 13:17 13:18", "WEB footnote 13:14"],
    ["rev_device_inventory.json lists VISION at 13:11 and, after the row, VISION and KAI_IDOU at 14:1 (EXTRACTED).",
     sign_sentence((13, 11), (13, 18)),
     f"At 13:14 RP prints {Q('rp',13,14,1,5)} where SBLGNT prints {Q('sbl',13,14,1,3)}, as Rev_rp.txt and Rev_sbl.txt print them (EXTRACTED).", "build_w6.py finds the possessive absent from SBLGNT 13:14 (MEASURED).",
     "Rev_web_clean.txt follows RP's possessive there and prints a footnote at 13:14 (EXTRACTED).", "The row rests no seam on that reading (INFERRED).",
     "The staging holds SBLGNT's text without its apparatus, so what a sign records is UNAVAILABLE beyond the SBLGNT wording quoted here (UNAVAILABLE).",
     ATTR])

# ---------------- own checks ----------------
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
CLAUSE = re.compile(r"(?<=[.;])\s+|\n")
GREEK = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff]")
SIG = "⸀⸁⸂⸃⸄⸅"
def fold(w):
    w = "".join(ch for ch in unicodedata.normalize("NFD", w) if unicodedata.category(ch) != "Mn").lower()
    return "".join(ch for ch in w if GREEK.match(ch)).replace("ς", "σ")
def fwords(t): return [fold(w) for w in t.split(" ") if fold(w)]
def contiguous_clean(quote, sbl_text):
    q = fwords(quote)
    sw = [w for w in sbl_text.split(" ") if fold(w)]
    sf = [fold(w) for w in sw]
    for i in range(len(sf) - len(q) + 1):
        if sf[i:i + len(q)] == q:
            return not any(any(s in w for s in SIG) for w in sw[i:i + len(q)])
    return False
PQ = re.compile(r"“([^”]*)” \((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
EQ = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
problems, nq = [], 0
for r in rows:
    did = r["decision_id"]
    quotes = ROWQ[did]
    for face, c, v, q in quotes:
        nq += 1
        src = W[face][(c, v)]
        if q not in src:
            problems.append("%s: quote not in %s %d:%d: %s" % (did, face, c, v, q))
        if face == "web":
            continue
        if not GREEK.search(q):
            problems.append("%s: non-Greek quote with greek ref %s" % (did, q))
    for face, c, v, q in quotes:
        if face == "rp" and ((c, v) in DIFF or (c, v) == (13, 1)):
            partners = [(c, v)] + ([(12, 18)] if (c, v) == (13, 1) else [])
            if (c, v) == (13, 1) and q in RP[(13, 1)][:len(G('rp', 13, 1, 0, 7))]:
                ok = False
            else:
                ok = contiguous_clean(q, SB[(c, v)])
            if not ok:
                have = [qq for ff, cc, vv, qq in quotes if ff == "sbl" and (cc, vv) in partners and qq not in RP[(c, v)]]
                if not have:
                    problems.append("%s: C6 needs SBLGNT wording at %d:%d for %s" % (did, c, v, q))
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        s = r[f]
        for L in [ATG, ATE] + list(DEP.values()):
            s = s.replace(L, " ")
        for sen in CLAUSE.split(s):
            if len(sen.strip(" .")) > 3 and not TIER.search(sen):
                problems.append("%s %s: untiered sentence: %s" % (did, f, sen[:80]))
            if re.search(r"\d\.\d", re.sub(r"(?:(?:web|rp|sbl):)?Rev\.\d+\.\d+(?:-Rev\.\d+\.\d+)?", " ", sen)):
                problems.append("%s %s: decimal: %s" % (did, f, sen[:80]))
    for e in r["boundary_evidence_refs"]:
        if not TIER.search(e):
            problems.append("%s refs: untiered: %s" % (did, e[:60]))
    for x in rng(*[tuple(int(n) for n in p.split(".")[1:]) for p in r["span"].split("-")]):
        if x in SIGNS and cv(x) not in r["device_notes"]:
            problems.append("%s: sign verse %s not listed" % (did, cv(x)))
    if any(("{" in x or "}" in x) for x in [str(v) for v in r.values()] + r["boundary_evidence_refs"]):
        problems.append("%s: brace" % did)
for ref in ("Rev.12.8", "Rev.13.8"):
    holders = [r["decision_id"] for r in rows if DEP[ref] in r["device_notes"]]
    assert len(holders) == 1, (ref, holders)
print("quotes checked:", nq)
print("problems:", len(problems))
for p in problems:
    print("  ", p)
out = sys.argv[1]
with open(out, "w", encoding="utf-8", newline="\n") as fh:
    for r in rows:
        fh.write(json.dumps(r, ensure_ascii=False) + "\n")
print("wrote", len(rows), "rows to", out)
