#!/usr/bin/env python3
"""Generator for part W3 (rev_writer_W3_a1#e1). Every Greek and WEB quotation is SLICED from the witness files by
token index (no Greek is typed here); every list of sign verses, difference verses and pilcrow facts is computed from
pmarks_Rev.json and asserted; every MEASURED fact the rows state is asserted here. Writes one JSONL file (argv[1])."""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
REV = SP / "Rev"
sys.path.insert(0, str(REV / "tools"))
import rev_lib as RL  # noqa: E402

W = RL.load_witnesses()
PM = RL.load_pmarks()
INV = json.loads((REV / "rev_device_inventory.json").read_text(encoding="utf-8"))
DEPS = json.loads((REV / "rev_web_departures.v1.json").read_text(encoding="utf-8"))
ATTR_G, ATTR_E = INV["attribution"]["greek"], INV["attribution"]["english"]
DEP = {e["ref"]: e["disclosure_line"] for e in DEPS["departure_list"]}
K = lambda r: tuple(int(n) for n in r.split(".")[1:])  # noqa: E731
STARTS = {K(r) for r in PM["rp_paragraph_starts"]}
MIDS = {K(r) for r in PM["rp_paragraph_midverse_offsets"]}
SIGNS = {K(r) for r in PM["sbl_variant_sites"]}
DIFFS = {K(r) for r in PM["rp_sbl_differences"]}
WEBP = {K(r) for r in PM["web_paragraph_starts"]}
ORDER = [(c, v) for c in sorted(RL.LAST_VERSE) for v in range(1, RL.LAST_VERSE[c] + 1)]
POS = {x: i for i, x in enumerate(ORDER)}
PUNCT = ",.;·\u0387\u00b7"


def toks(text):
    return [(m.start(), m.end()) for m in re.finditer(r"\S+", text)]


def gslice(wit, c, v, i, j):
    t = W[wit][(c, v)]
    tk = toks(t)
    s = t[tk[i][0]:tk[j - 1][1]].rstrip(PUNCT)
    assert s and s in t, (wit, c, v, i, j)
    return s


def wslice(c, v, i, j):
    t = W["web"][(c, v)]
    tk = toks(t)
    s = t[tk[i][0]:tk[j - 1][1]].lstrip("“").rstrip(",.;:!?”")
    assert s and "[fn]" not in s and s in t, (c, v, i, j)
    return s


SPEC = {
    # RP slices (witness, chapter, verse, first token, end token)
    "HEAR": ("rp", 3, 22, 0, 4), "MTE": ("rp", 4, 1, 0, 3), "THYRA": ("rp", 4, 1, 5, 6),
    "VOICE": ("rp", 4, 1, 11, 17), "LEG41": ("rp", 4, 1, 22, 23), "ANABA": ("rp", 4, 1, 23, 25),
    "DEIXO": ("rp", 4, 1, 25, 31), "KAI_EUTH": ("rp", 4, 2, 0, 2), "KEE": ("rp", 4, 2, 0, 3),
    "ENPN": ("rp", 4, 2, 2, 5), "THRONOS": ("rp", 4, 2, 7, 9), "ELDERS": ("rp", 4, 4, 12, 15),
    "THEO": ("rp", 4, 5, 5, 10), "ZOA": ("rp", 4, 6, 18, 20), "NOREST": ("rp", 4, 8, 17, 23),
    "LEG48": ("rp", 4, 8, 23, 24), "TRIS": ("rp", 4, 8, 24, 27), "ERCH": ("rp", 4, 8, 32, 40),
    "HOTAN": ("rp", 4, 9, 0, 3), "DOXAN": ("rp", 4, 9, 3, 6), "DUR49": ("rp", 4, 9, 17, 22),
    "PESOUNTAI": ("rp", 4, 10, 0, 5), "PROSK": ("rp", 4, 10, 11, 13), "LEG410": ("rp", 4, 10, 28, 29),
    "AXIOS": ("rp", 4, 11, 0, 2), "EKTISAS": ("rp", 4, 11, 19, 22), "END411": ("rp", 4, 11, 23, 31),
    "KE51": ("rp", 5, 1, 0, 2), "DEXIAN": ("rp", 5, 1, 2, 10), "BIBL": ("rp", 5, 1, 10, 12),
    "SEALED": ("rp", 5, 1, 15, 18), "ANGEL": ("rp", 5, 2, 0, 5), "TIS": ("rp", 5, 2, 8, 11),
    "EKLAION": ("rp", 5, 4, 0, 4), "ELDER": ("rp", 5, 5, 0, 7), "ENIKESEN": ("rp", 5, 5, 10, 13),
    "KE56": ("rp", 5, 6, 0, 6), "ARNION": ("rp", 5, 6, 15, 19), "TOOK": ("rp", 5, 7, 0, 4),
    "HOTE": ("rp", 5, 8, 0, 5), "EPESON": ("rp", 5, 8, 13, 14), "ADOUSIN": ("rp", 5, 9, 0, 5),
    "AXIOS59": ("rp", 5, 9, 5, 10), "HEMAS": ("rp", 5, 9, 17, 22), "EPOIESAS": ("rp", 5, 10, 0, 3),
    "BASIL": ("rp", 5, 10, 9, 14), "KEKE": ("rp", 5, 11, 0, 4), "ANGELS": ("rp", 5, 11, 5, 8),
    "KUKLO": ("rp", 5, 11, 8, 11), "MYRIADS": ("rp", 5, 11, 22, 24), "LEG512": ("rp", 5, 12, 0, 3),
    "AXION": ("rp", 5, 12, 3, 9), "HEARD513": ("rp", 5, 13, 25, 27), "DOXA": ("rp", 5, 13, 41, 46),
    "AMEN513": ("rp", 5, 13, 51, 52), "LEGONTA": ("rp", 5, 14, 0, 7), "FELL514": ("rp", 5, 14, 7, 13),
    "KE61": ("rp", 6, 1, 0, 4), "SEALONE": ("rp", 6, 1, 4, 11),
    # SBLGNT slices, signs kept
    "S_EUTH": ("sbl", 4, 2, 0, 2), "S_HOTAN": ("sbl", 4, 9, 0, 3), "S_HEMON": ("sbl", 4, 11, 5, 9),
    "S_TIS": ("sbl", 5, 2, 8, 11), "S_EGO": ("sbl", 5, 4, 0, 3), "S_ARNION": ("sbl", 5, 6, 15, 19),
    "S_EPESAN": ("sbl", 5, 8, 13, 14), "S_HEMAS": ("sbl", 5, 9, 18, 25), "S_BASILEIAN": ("sbl", 5, 10, 6, 9),
    "S_BASIL": ("sbl", 5, 10, 9, 14), "S_KEKE": ("sbl", 5, 11, 0, 5), "S_AIONON": ("sbl", 5, 13, 48, 50),
    "S_ELEGON": ("sbl", 5, 14, 0, 6), "S_FELL514": ("sbl", 5, 14, 6, 12), "S_KE61": ("sbl", 6, 1, 0, 4),
}
WSPEC = {"W41": (4, 1, 0, 12), "W411": (4, 11, 0, 7), "W59": (5, 9, 23, 27), "W510a": (5, 10, 1, 9),
         "W510b": (5, 10, 10, 16), "W511": (5, 11, 0, 12), "W514": (5, 14, 0, 5), "W51": (5, 1, 0, 13)}
G = {k: (gslice(*v), v[0], v[1], v[2]) for k, v in SPEC.items()}
E = {k: (wslice(*v), v[0], v[1]) for k, v in WSPEC.items()}
USED = []


def R(k):
    s, wit, c, v = G[k]
    assert wit == "rp"
    USED.append(("g", k))
    return "%s (rp:Rev.%d.%d)" % (s, c, v)


def S(k):
    s, wit, c, v = G[k]
    assert wit == "sbl"
    USED.append(("g", k))
    return "%s (sbl:Rev.%d.%d)" % (s, c, v)


def Q(k):
    USED.append(("g", k))
    return G[k][0]


def WQ(k):
    s, c, v = E[k]
    USED.append(("w", k))
    return "“%s” (web:Rev.%d.%d)" % (s, c, v)


def cvs(xs):
    return ", ".join("%d:%d" % x for x in xs)


def span_vs(a, b):
    return ORDER[POS[a]:POS[b] + 1]


# ---- MEASURED facts asserted (the rows state them, naming this script) ----
LEG = {x for x, t in W["rp"].items() if any(w.startswith(("λεγοντ", "λεγουσ")) or w == "λεγων"
                                           for w in RL.skeleton(t).split())}
assert (4, 9) not in LEG and (4, 10) in LEG and (5, 11) not in LEG and (5, 12) in LEG and (4, 8) in LEG
assert "αμην" in RL.skeleton(W["rp"][(5, 13)]).split() and "αμην" not in RL.skeleton(W["sbl"][(5, 13)]).split()
assert "αμην" in RL.skeleton(W["rp"][(5, 14)]).split() and "αμην" in RL.skeleton(W["sbl"][(5, 14)]).split()
for x in span_vs((4, 1), (6, 1)):
    assert x not in STARTS and x not in MIDS, x          # no RP pilcrow anywhere 4:1-6:1
pairs = {f: {tuple(p) for p in INV["citation_sweep_constants"][f + "_PAIRS"]}
         for f in INV["citation_sweep_constants"]["family_role"]}
ONSET_FAMS = ["LETTER_OPENING", "VISION", "VISION_META_TAUTA", "DEURO_DEIXO", "SIGN_OPHTHE", "SEAL", "TRUMPET", "BOWL",
              "EPISTOLARY_FRAME", "KAGO_IOANNES", "LETTER_COMMISSION", "TADE_LEGEI"]
ONSET_FAMS = [f for f in ONSET_FAMS if f + "_PAIRS" in INV["citation_sweep_constants"] and f in pairs]
N_ONS = len(ONSET_FAMS)
for x in [(4, 9)] + span_vs((4, 2), (4, 11)):
    assert not any(x in pairs[f] for f in ONSET_FAMS), x  # no onset family inside 4:2-4:11
assert (5, 11) in pairs["VISION"] and (5, 11) in pairs["AUDITION"] and (4, 1) in pairs["VISION_META_TAUTA"]
assert (3, 22) in pairs["HEARING"] and (4, 2) in pairs["EN_PNEUMATI"] and (4, 8) in pairs["TRISAGION"]
assert (5, 14) in pairs["AMEN"] and (5, 13) in pairs["AMEN"] and (6, 1) in pairs["SEAL"]
assert (5, 9) in pairs["NATIONS_LIST"] and {(4, 11), (5, 9), (5, 12)} <= pairs["HYMN_AXIOS"]
assert (4, 9) in pairs["DOXOLOGY"] and (4, 10) in pairs["DOXOLOGY"] and (5, 13) in pairs["DOXOLOGY"]
assert (4, 5) in pairs["THEOPHANY_CATALOGUE"]
assert len(toks(W["sbl"][(5, 13)])) == SPEC["S_AIONON"][4]   # SBLGNT 5:13 ends with the quoted words
assert len(toks(W["rp"][(5, 10)])) == SPEC["BASIL"][4] and len(toks(W["sbl"][(5, 10)])) == SPEC["S_BASIL"][4]
assert len(toks(W["rp"][(4, 8)])) == SPEC["ERCH"][4]          # the creatures' words run to the end of 4:8
assert len(toks(W["rp"][(4, 11)])) == SPEC["END411"][4]       # the elders' words run to the end of 4:11
VI = json.loads((REV / "verse_inventory.json").read_text(encoding="utf-8"))["chapters"]
assert VI["4"] == 11 and VI["5"] == 14 and RL.LAST_VERSE[4] == 11 and RL.LAST_VERSE[5] == 14
assert "Rev.5.10" in DEP and len([r for r in DEP if K(r) in span_vs((4, 1), (5, 14))]) == 1


def sign_line(a, b):
    xs = [x for x in span_vs(a, b) if x in SIGNS]
    return "SBLGNT sign verses in this span: %s (EXTRACTED) from pmarks_Rev.json sbl_variant_sites." % cvs(xs)


def diff_line(a, b):
    xs = [x for x in span_vs(a, b) if x in DIFFS]
    return "RP/SBLGNT difference verses in this span: %s (EXTRACTED) from pmarks_Rev.json rp_sbl_differences." % cvs(xs)


def webp_line(xs):
    for x in xs:
        assert x in WEBP, x
    return ("WEB paragraph starts at %s are recorded in pmarks_Rev.json web_paragraph_starts and are not evidence "
            "(EXTRACTED)." % (" and ".join([", ".join("%d:%d" % x for x in xs[:-1]), "%d:%d" % xs[-1]]) if len(xs) > 1
                              else "%d:%d" % xs[0]))


def count_line():
    g = sum(1 for t, _ in USED if t == "g")
    w = sum(1 for t, _ in USED if t == "w")
    return ("Quotation check: %d Greek and %d WEB quotations in this row were re-checked against Rev_rp.txt, "
            "Rev_sbl.txt and Rev_web_clean.txt (MEASURED) by gen_rows_w3.py and check_w3.py." % (g, w))


COMMON = dict(book="Rev", model_id="M8_fable", strong_or_hebrew_tags_used=[], wj_or_red_letter_considered=True,
              frontier_flag_considered=True, non_authorizing=True, review_status="pending", writer_part="W3",
              writer_attempt_id="rev_writer_W3_a1", language="G", confidence="medium_low", unit_type="throne_scene")
P11 = "P11 (The door in heaven and the throne)"
P12 = "P12 (The scroll and the Lamb)"
rows = []


def row(n, a, b, parent, rationale, refs, sra, ltg, signals, notes):
    r = {"decision_id": "W3-%03d" % n, "chunk_index_in_book": n, "span": "Rev.%d.%d-Rev.%d.%d" % (*a, *b),
         "boundary_rationale": " ".join(rationale), "boundary_evidence_refs": refs,
         "strongest_rejected_alternative": " ".join(sra), "literature_type_guess": ltg,
         "parent_collection": parent, "writer_decision_id": "W3-%d" % n, "observed_substrate_signals": signals,
         "device_notes": " ".join(notes + [count_line()])}
    r.update(COMMON)
    order = ["decision_id", "book", "model_id", "chunk_index_in_book", "span", "boundary_rationale",
             "boundary_evidence_refs", "strongest_rejected_alternative", "literature_type_guess", "confidence",
             "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered",
             "non_authorizing", "review_status", "parent_collection", "unit_type", "writer_part",
             "writer_decision_id", "writer_attempt_id", "observed_substrate_signals", "device_notes", "language"]
    rows.append({k: r[k] for k in order})


# =============================== W3-001  4:1-4:8 ===============================
USED.clear()
rat = [
    f"Onset, near side (4:1): the VISION_META_TAUTA formula {R('MTE')} stands at the head of the verse (EXTRACTED) "
    f"per rev_device_inventory.json, and 4:1 is in the cal_no_onset list of strategy_plan_Rev.json (EXTRACTED).",
    f"A new place is named, {R('THYRA')} in heaven, and a voice summons the seer, {R('ANABA')} (EXTRACTED) from "
    f"Rev_rp.txt.",
    f"Onset, far side (3:22): the HEARING formula {R('HEAR')} stands in the verse per rev_device_inventory.json, and "
    f"book_strategy_Rev.md §5 reads it as the end of the seventh proclamation (EXTRACTED).",
    f"In book_strategy_Rev.md §5 the parent seam 3:22/4:1 is graded A (EXTRACTED).",
    f"Against the onset: the voice is one heard before, {R('VOICE')} (EXTRACTED) from Rev_rp.txt, and "
    f"book_strategy_Rev.md §5 records that the voice of 1:10 returns in 4:1 (REPORTED).",
    f"Close, near side (4:8): the creatures speak, {R('LEG48')}, and the speech runs from {R('TRIS')} to "
    f"{R('ERCH')} at the end of the verse (EXTRACTED) from Rev_rp.txt.",
    f"Close, far side (4:9): {R('HOTAN')} opens a temporal clause whose main verbs stand in 4:10 with a new "
    f"subject, {R('PESOUNTAI')} (EXTRACTED) from Rev_rp.txt, and SBLGNT reads {S('S_HOTAN')} (EXTRACTED) from "
    f"Rev_sbl.txt.",
    f"Under §8 rule 6 these are a narrative verb with a new subject and a response by another group, so the speech "
    f"of 4:8 ends with 4:8 (INFERRED).",
    f"Against the close: 4:9 carries no onset family in a sweep of {N_ONS} onset families over 4:2-4:11 (MEASURED) by gen_rows_w3.py on rev_device_inventory.json.",
    f"Its words {R('DOXAN')} take up the act of 4:8, and the throne with its company stays in view (INFERRED).",
    f"The row keeps the hymn of 4:8 with the scene it closes, as book_strategy_Rev.md §2 ruling 3 asks (EXTRACTED).",
    f"Inside the row, EN_PNEUMATI stands at 4:2, {R('ENPN')}, and opens nothing by itself, as the cal_no_onset "
    f"entry of strategy_plan_Rev.json states (EXTRACTED).",
    f"The adverb in {R('KAI_EUTH')} binds 4:2 to the summons of 4:1, so 4:1 is not taken as a row alone (INFERRED).",
    f"Confidence is one step below medium: the onset seam is strong, but the close at 4:8/4:9 rests on speech signals and on "
    f"no device (INFERRED).",
]
refs = [
    f"rp:Rev.4.1 [WARRANT-onset:near] VISION_META_TAUTA formula {Q('MTE')} at the head of the verse, with a new "
    f"place, {Q('THYRA')}, per rev_device_inventory.json (EXTRACTED).",
    f"rp:Rev.3.22 [WARRANT-onset:far] HEARING formula {Q('HEAR')}, per rev_device_inventory.json, read in "
    f"book_strategy_Rev.md §5 as the end of the seventh proclamation (EXTRACTED).",
    f"web:Rev.1.10 [DISCLOSURE-note] named in book_strategy_Rev.md §5 against the parent onset at 4:1, as the voice "
    f"that returns there (REPORTED).",
    f"rp:Rev.4.2 [DISCLOSURE-device] EN_PNEUMATI {Q('ENPN')} opens nothing by itself, as the cal_no_onset entry of "
    f"strategy_plan_Rev.json states (EXTRACTED).",
    f"rp:Rev.4.2 [QUOTE] {Q('KAI_EUTH')} binds the verse to the summons before it, per Rev_rp.txt (EXTRACTED).",
    f"sbl:Rev.4.2 [DISCLOSURE-note] SBLGNT reads {Q('S_EUTH')}, without the conjunction and with a sign at the "
    f"adverb, per Rev_sbl.txt (EXTRACTED).",
    f"rp:Rev.4.8 [WARRANT-close:near] TRISAGION {Q('TRIS')} inside the speech that {Q('LEG48')} opens, which runs to "
    f"the end of the verse, per rev_device_inventory.json (EXTRACTED).",
    f"rp:Rev.4.9 [WARRANT-close:far] {Q('HOTAN')} opens a temporal clause at the head of the verse, per Rev_rp.txt "
    f"(EXTRACTED).",
    f"sbl:Rev.4.9 [DISCLOSURE-note] SBLGNT reads {Q('S_HOTAN')} with a sign at the verb, per Rev_sbl.txt "
    f"(EXTRACTED).",
    f"rp:Rev.4.10 [QUOTE] {Q('PESOUNTAI')} gives the main verb of the clause begun at 4:9 a new subject, per "
    f"Rev_rp.txt (EXTRACTED).",
    f"web:Rev.4.1-Rev.4.8 [ANCHOR] the span of the row on the WEB face, per verse_inventory.json (EXTRACTED).",
]
sra = [
    f"One row for the whole parent unit, 4:1-4:11, with no seam at 4:8/4:9 (INFERRED).",
    f"For it: 4:9 carries no onset family in a sweep of {N_ONS} onset families over 4:2-4:11 (MEASURED) by gen_rows_w3.py on rev_device_inventory.json.",
    f"Also for it: {R('DOXAN')} takes up the act of 4:8, and the elders of 4:10 were named in 4:4, {R('ELDERS')} "
    f"(EXTRACTED) from Rev_rp.txt.",
    f"Against it: the speech of 4:8 ends there on two of the signals of §8 rule 6, a narrative verb with a new "
    f"subject and a response by another group, {R('PESOUNTAI')} (EXTRACTED) from Rev_rp.txt.",
    f"The verbs also turn from the present of 4:8, {R('NOREST')}, to the future of 4:10, {R('PROSK')}, a reading of "
    f"tense, since no morphology layer is staged (INFERRED).",
    f"Such a row would hold the whole of chapter 4, which cap_sweep.py treats as a whole-chapter fallback unit capped "
    f"below medium (EXTRACTED), so it would claim no more than this row (INFERRED).",
    f"A second rival, 4:1 as a row alone, is rejected because {R('KEE')} binds 4:2 to 4:1 (INFERRED), and "
    f"EN_PNEUMATI opens nothing by itself under strategy_plan_Rev.json (EXTRACTED).",
]
notes = [
    ATTR_G, ATTR_E,
    sign_line((4, 1), (4, 8)), diff_line((4, 1), (4, 8)),
    f"At 4:1 the witnesses differ at the participle of the door, SBLGNT prints no sign in that verse, and this row quotes "
    f"neither form of that word (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt.",
    f"At 4:2 RP reads {R('KEE')} and SBLGNT reads {S('S_EUTH')}, without the conjunction and with a sign at the "
    f"adverb, whose variant content is UNAVAILABLE (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt.",
    f"RP pilcrows, per pmarks_Rev.json: no RP pilcrow at 4:1, the initial verse of the row (EXTRACTED).",
    f"No RP pilcrow stands at any interior verse 4:2-4:8, and no RP pilcrow stands mid-verse in the span "
    f"(EXTRACTED) per pmarks_Rev.json.",
    f"No RP pilcrow at 4:9, the verse after the row's end (EXTRACTED) per pmarks_Rev.json.",
    f"Since 4:1 opens a chapter, nothing is concluded from the absence there under §8 rule 9 of "
    f"book_strategy_Rev.md (EXTRACTED).",
    webp_line([(4, 1), (4, 2), (4, 9)]),
    f"Voices and extents under §8 rule 6: the voice of 4:1 speaks after {R('LEG41')}, and its words, {R('ANABA')} "
    f"and {R('DEIXO')}, end with the verse, where a narrative verb in the first person follows, {R('KEE')} "
    f"(INFERRED).",
    f"The creatures speak after {R('LEG48')}, their words run to {R('ERCH')} at the end of 4:8, and the elders "
    f"respond in 4:10 (INFERRED).",
    f"The WEB face opens the row with {WQ('W41')}, and WEB wording is a face and not evidence (EXTRACTED) from "
    f"Rev_web_clean.txt.",
    f"Words-of-Jesus layer: considered, and the text gives the speaker of 4:1 no name beyond {R('VOICE')}, so no words in "
    f"this row are assigned to Jesus (INFERRED).",
    f"Devices weighed, per rev_device_inventory.json: VISION_META_TAUTA, VISION and KAI_IDOU at 4:1, EN_PNEUMATI and "
    f"KAI_IDOU at 4:2, THEOPHANY_CATALOGUE at 4:5 with {R('THEO')}, and TRISAGION, PANTOKRATOR_TITLE and "
    f"DIVINE_TITLE_HO_ON at 4:8 (EXTRACTED).",
]
sig = ["VISION_META_TAUTA at 4:1", "VISION at 4:1", "KAI_IDOU at 4:1 and 4:2", "EN_PNEUMATI at 4:2 (opens nothing)",
       "THEOPHANY_CATALOGUE at 4:5", "TRISAGION at 4:8", "PANTOKRATOR_TITLE at 4:8", "DIVINE_TITLE_HO_ON at 4:8",
       "HEARING at 3:22 (far side of the onset)", "legein form at 4:1 and 4:8",
       "no RP pilcrow at 4:1-4:9", "SBLGNT signs at six verses of the span", "WEB paragraph starts (not evidence)"]
row(1, (4, 1), (4, 8), P11, rat, refs, sra, "apocalyptic throne vision with the acclamation of the creatures", sig,
    notes)

# =============================== W3-002  4:9-4:11 ===============================
USED.clear()
rat = [
    f"Onset, near side (4:9): {R('HOTAN')} opens a temporal clause at the head of the verse, and its main verbs in "
    f"4:10 take a new subject, {R('PESOUNTAI')} (EXTRACTED) from Rev_rp.txt.",
    f"SBLGNT reads {S('S_HOTAN')} (EXTRACTED) from Rev_sbl.txt.",
    f"Onset, far side (4:8): the speech of the creatures, opened by {R('LEG48')}, ends with {R('ERCH')} at the end "
    f"of the verse (EXTRACTED) from Rev_rp.txt.",
    f"Under §8 rule 6 the elders of 4:10 are a response by another group, and their verb is a narrative verb with a "
    f"new subject, so a new speech begins with its introduction at 4:9 (INFERRED).",
    f"Against the onset: 4:9 carries no onset family in a sweep of {N_ONS} onset families over 4:2-4:11 (MEASURED) by gen_rows_w3.py on rev_device_inventory.json.",
    f"Also against it: {R('DOXAN')} takes up the act of 4:8 (INFERRED), and book_strategy_Rev.md §7 lists 4:9 among "
    f"the verses after a hymn where a split is a risk (REPORTED).",
    f"Close, near side (4:11): the elders speak after {R('LEG410')}, and the HYMN_AXIOS formula {R('AXIOS')} opens "
    f"words to the seated one, {R('EKTISAS')}, which run to {R('END411')} (EXTRACTED) from Rev_rp.txt.",
    f"Close, far side (5:1): the VISION formula {R('KE51')} stands at the head of the verse, a narrative verb in the "
    f"first person, with a new object, {R('BIBL')} (EXTRACTED) per rev_device_inventory.json and Rev_rp.txt.",
    f"In book_strategy_Rev.md §5 the parent seam 4:11/5:1 is graded B, with the same throne and seated figure "
    f"recorded against it, and §7 leaves one scene or two to Fable (EXTRACTED).",
    f"The seated figure does continue into 5:1, {R('DEXIAN')} (EXTRACTED) from Rev_rp.txt.",
    f"The row is typed throne_scene and not hymn because 4:9, its opening verse, lacks a speech-introducing legein "
    f"form while 4:10 has one (MEASURED) by gen_rows_w3.py on Rev_rp.txt.",
    f"Under §6 of book_strategy_Rev.md a hymn with its introduction may stand as a row when a narrative verb closes "
    f"the scene after it, as {R('KE51')} does (EXTRACTED).",
    f"Confidence is one step below medium: the onset rests on speech signals and on no device, and the close is a parent seam "
    f"whose question of one scene or two is for Fable (INFERRED).",
]
refs = [
    f"rp:Rev.4.9 [WARRANT-onset:near] {Q('HOTAN')} opens a temporal clause at the head of the verse after the speech "
    f"before it has ended, per Rev_rp.txt (INFERRED).",
    f"sbl:Rev.4.9 [DISCLOSURE-note] SBLGNT reads {Q('S_HOTAN')} with a sign at the verb, per Rev_sbl.txt "
    f"(EXTRACTED).",
    f"rp:Rev.4.8 [WARRANT-onset:far] TRISAGION {Q('TRIS')} and DIVINE_TITLE_HO_ON {Q('ERCH')} end the speech of the "
    f"creatures, per rev_device_inventory.json (EXTRACTED).",
    f"rp:Rev.4.10 [QUOTE] {Q('PESOUNTAI')} and {Q('LEG410')} introduce the speech of the elders, per Rev_rp.txt "
    f"(EXTRACTED).",
    f"rp:Rev.4.9 [DISCLOSURE-device] DOXOLOGY member {Q('DUR49')}, read in book_strategy_Rev.md §2 as a duration "
    f"phrase that closes nothing alone (EXTRACTED).",
    f"rp:Rev.4.11 [WARRANT-close:near] HYMN_AXIOS {Q('AXIOS')} opens the speech of the elders, which runs to "
    f"{Q('END411')}, per rev_device_inventory.json (EXTRACTED).",
    f"rp:Rev.5.1 [WARRANT-close:far] VISION {Q('KE51')} at the head of the verse with a new object, {Q('BIBL')}, per "
    f"rev_device_inventory.json (EXTRACTED).",
    f"web:Rev.4.9-Rev.4.11 [ANCHOR] the span of the row on the WEB face, per verse_inventory.json (EXTRACTED).",
]
sra = [
    f"No seam at 4:8/4:9, with the parent unit 4:1-4:11 as one row of eleven verses (INFERRED).",
    f"For it: 4:9 carries no onset family in a sweep of {N_ONS} onset families over 4:2-4:11 (MEASURED) by gen_rows_w3.py on rev_device_inventory.json.",
    f"Also for it: {R('DOXAN')} names the act of the creatures in 4:8, so the elders answer the same scene "
    f"(INFERRED).",
    f"Against it: the speech of 4:8 is closed by a response by another group, {R('PESOUNTAI')}, and §6 of "
    f"book_strategy_Rev.md lets a hymn with its introduction stand as a row when a narrative verb closes the scene "
    f"after it, as {R('KE51')} does (EXTRACTED).",
    f"A rival opening at 4:10 is rejected because the temporal clause {R('HOTAN')} has its main verbs in 4:10, so "
    f"4:9 and 4:10 are one sentence (INFERRED).",
    f"A rival joining 4:9-4:11 to 5:1 would straddle the parent seam 4:11/5:1, which a row never does under "
    f"book_strategy_Rev.md §5 (EXTRACTED).",
]
notes = [
    ATTR_G, ATTR_E,
    sign_line((4, 9), (4, 11)), diff_line((4, 9), (4, 11)),
    f"At 4:11 SBLGNT reads {S('S_HEMON')}, with a sign at the pronoun and two words fewer than RP before the "
    f"infinitive, whose variant content is UNAVAILABLE (EXTRACTED) from Rev_sbl.txt and Rev_rp.txt.",
    f"This row quotes no RP words at that site of 4:11 (EXTRACTED) from Rev_rp.txt.",
    f"RP pilcrows, per pmarks_Rev.json: no RP pilcrow at 4:9, the initial verse of the row (EXTRACTED).",
    f"No RP pilcrow at 4:10 or 4:11, and no RP pilcrow stands mid-verse in the span (EXTRACTED) per "
    f"pmarks_Rev.json.",
    f"No RP pilcrow at 5:1, the verse after the row's end (EXTRACTED) per pmarks_Rev.json.",
    f"Since 5:1 opens a chapter, nothing is concluded from the absence there under §8 rule 9 of "
    f"book_strategy_Rev.md (EXTRACTED).",
    webp_line([(4, 9), (5, 1)]),
    f"Voices and extents under §8 rule 6: the elders speak from {R('AXIOS')} to the end of 4:11, and their speech "
    f"ends where {R('KE51')} opens 5:1 with a narrative verb in the first person (INFERRED).",
    f"The creatures spoke of God in the third person at 4:8, and the elders address the seated one in the second "
    f"person at 4:11, {R('EKTISAS')}, a change of person and of addressee between two speeches (INFERRED).",
   f"Words-of-Jesus layer: considered, and no words in this row are assigned to Jesus, since the speakers named are "
    f"the creatures and the elders (INFERRED).",
    f"Devices weighed, per rev_device_inventory.json: the DOXOLOGY member {R('DUR49')} stands at 4:9 and again at "
    f"4:10, and HYMN_AXIOS stands at 4:11 (EXTRACTED).",
]
sig = ["temporal clause at the head of 4:9 (no device)", "DOXOLOGY member at 4:9 and 4:10 (duration phrase)",
       "legein form at 4:10", "HYMN_AXIOS at 4:11", "VISION at 5:1 (far side of the close)",
       "no RP pilcrow at 4:9-5:1", "SBLGNT signs at 4:9 and 4:11", "WEB paragraph starts (not evidence)"]
row(2, (4, 9), (4, 11), P11, rat, refs, sra, "throne scene: the response of the elders with their hymn", sig, notes)

# =============================== W3-003  5:1-5:10 ===============================
USED.clear()
rat = [
    f"Onset, near side (5:1): the VISION formula {R('KE51')} stands at the head of the verse with a new object, "
    f"{R('BIBL')}, {R('SEALED')} (EXTRACTED) per rev_device_inventory.json and Rev_rp.txt.",
    f"5:1 is in the cal_no_onset list of strategy_plan_Rev.json (EXTRACTED).",
    f"Onset, far side (4:11): the speech of the elders that HYMN_AXIOS {R('AXIOS')} opens ends with {R('END411')} "
    f"(EXTRACTED) from Rev_rp.txt, and the narrative verb in the first person at 5:1 is an end signal under §8 rule "
    f"6 (INFERRED).",
    f"Against the onset: the seated figure continues, {R('DEXIAN')} (EXTRACTED) from Rev_rp.txt.",
    f"In book_strategy_Rev.md §5 the parent seam 4:11/5:1 is graded B, and §7 leaves one scene or two to Fable "
    f"(EXTRACTED).",
    f"Interior: VISION stands again at the head of 5:2, {R('ANGEL')}, and of 5:6, {R('KE56')}, with a new "
    f"participant, {R('ARNION')} (EXTRACTED) from Rev_rp.txt.",
    f"Book strategy §2 limit (a), in book_strategy_Rev.md, names 5:2 and 5:6 as row-internal kai eidon verses "
    f"inside a scene whose participants continue (EXTRACTED).",
    f"The question of 5:2, {R('TIS')}, is answered in the same row by the elder, {R('ENIKESEN')}, and by the song, "
    f"{R('AXIOS59')}, so the row holds the question with its answers (INFERRED).",
    f"Close, near side (5:10): the song that {R('ADOUSIN')} introduces runs to {R('BASIL')} at the end of 5:10 "
    f"(EXTRACTED) from Rev_rp.txt, and SBLGNT reads {S('S_BASIL')} (EXTRACTED) from Rev_sbl.txt.",
    f"Inside the song the object turns from the first person, {R('HEMAS')}, to the third, {R('EPOIESAS')}, while "
    f"the second-person address goes on, which under §8 rule 6 ends nothing by itself (INFERRED).",
    f"Close, far side (5:11): VISION and AUDITION stand at the head of the verse, {R('KEKE')} (EXTRACTED) per "
    f"rev_device_inventory.json.",
    f"These are narrative verbs in the first person, and new participants are heard, {R('ANGELS')}, a response by "
    f"another group (INFERRED).",
    f"SBLGNT reads {S('S_KEKE')} (EXTRACTED) from Rev_sbl.txt.",
    f"Against the close: the place continues, {R('KUKLO')}, and book_strategy_Rev.md §6 names the kai eidon verses "
    f"inside 5:1-5:14 as an over-split risk (EXTRACTED).",
    f"Unit statement: the row runs ten verses, above the guidance of three to nine in §6, and it is one unit from "
    f"the sealed scroll and the question of 5:2 to the song that names the taking of the scroll (INFERRED).",
    f"The narrative verb at 5:6 ends the speech of 5:5 under §8 rule 6, but under §2 limit (a) it opens no row, "
    f"since the scroll and its company continue (INFERRED).",
    f"Confidence is one step below medium: the onset is a parent seam left to Fable, the close is a kai eidon seam inside a "
    f"scene that §6 warns against over-splitting, and book_strategy_Rev.md §7 expects medium_low for 5:9-5:10 "
    f"(EXTRACTED).",
]
refs = [
    f"rp:Rev.5.1 [WARRANT-onset:near] VISION {Q('KE51')} at the head of the verse with a new object, {Q('BIBL')}, "
    f"per rev_device_inventory.json (EXTRACTED).",
    f"rp:Rev.4.11 [WARRANT-onset:far] HYMN_AXIOS {Q('AXIOS')} opens the speech of the elders, which ends with "
    f"{Q('END411')}, per rev_device_inventory.json (EXTRACTED).",
    f"rp:Rev.5.2 [DISCLOSURE-device] VISION {Q('ANGEL')} with the question {Q('TIS')}, row-internal under "
    f"book_strategy_Rev.md §2 limit (a) (EXTRACTED).",
    f"sbl:Rev.5.2 [DISCLOSURE-note] SBLGNT reads {Q('S_TIS')}, where RP prints one word more, per Rev_sbl.txt "
    f"(EXTRACTED).",
    f"rp:Rev.5.5 [QUOTE] {Q('ELDER')} introduces the speech of an elder, {Q('ENIKESEN')}, per Rev_rp.txt "
    f"(EXTRACTED).",
    f"rp:Rev.5.6 [DISCLOSURE-device] VISION {Q('KE56')} with a new participant, {Q('ARNION')}, row-internal under "
    f"book_strategy_Rev.md §2 limit (a) (EXTRACTED).",
    f"sbl:Rev.5.6 [DISCLOSURE-note] SBLGNT reads {Q('S_ARNION')} with a sign at the participle, per Rev_sbl.txt "
    f"(EXTRACTED).",
    f"rp:Rev.5.7 [QUOTE] {Q('TOOK')} narrates the taking of the scroll, per Rev_rp.txt (EXTRACTED).",
    f"rp:Rev.5.8 [QUOTE] {Q('HOTE')} takes up the act of 5:7, and the creatures and elders {Q('EPESON')}, per "
    f"Rev_rp.txt (EXTRACTED).",
    f"sbl:Rev.5.8 [DISCLOSURE-note] SBLGNT reads {Q('S_EPESAN')}, per Rev_sbl.txt (EXTRACTED).",
    f"rp:Rev.5.9 [DISCLOSURE-device] HYMN_AXIOS {Q('AXIOS59')} in the song that {Q('ADOUSIN')} introduces, with "
    f"NATIONS_LIST in the same verse, per rev_device_inventory.json (EXTRACTED).",
    f"rp:Rev.5.9 [QUOTE] {Q('HEMAS')} carries a first person plural object, a person label that is INFERRED "
    f"(EXTRACTED) per Rev_rp.txt.",
    f"sbl:Rev.5.9 [DISCLOSURE-note] SBLGNT reads {Q('S_HEMAS')}, with a sign at the noun and without the pronoun, "
    f"per Rev_sbl.txt (EXTRACTED).",
    f"rp:Rev.5.10 [WARRANT-close:near] the song ends with {Q('BASIL')}, the closing words of the verse, after "
    f"{Q('EPOIESAS')}, per Rev_rp.txt (EXTRACTED).",
    f"sbl:Rev.5.10 [DISCLOSURE-note] SBLGNT reads {Q('S_BASILEIAN')} and {Q('S_BASIL')}, per Rev_sbl.txt "
    f"(EXTRACTED).",
    f"web:Rev.5.10 [DISCLOSURE-note] a departure verse of rev_web_departures.v1.json, disclosed in device_notes "
    f"(EXTRACTED).",
    f"rp:Rev.5.11 [WARRANT-close:far] VISION and AUDITION {Q('KEKE')} at the head of the verse, with new "
    f"participants, {Q('ANGELS')}, in the place {Q('KUKLO')}, per rev_device_inventory.json (EXTRACTED).",
    f"sbl:Rev.5.11 [DISCLOSURE-note] SBLGNT reads {Q('S_KEKE')}, with a sign at the verb and one RP word fewer "
    f"before the noun, per Rev_sbl.txt (EXTRACTED).",
    f"web:Rev.5.1-Rev.5.10 [ANCHOR] the span of the row on the WEB face, per verse_inventory.json (EXTRACTED).",
]
sra = [
    f"Two rows at 5:5/5:6, 5:1-5:5 and 5:6-5:10 (INFERRED).",
    f"For them: VISION stands at the head of 5:6, {R('KE56')}, 5:6 is in the cal_no_onset list of "
    f"strategy_plan_Rev.json, the speech of the elder at 5:5 has ended, and a new participant enters, "
    f"{R('ARNION')} (EXTRACTED) from Rev_rp.txt.",
    f"Against them: book_strategy_Rev.md §2 limit (a) names 5:6 as a row-internal kai eidon verse inside a scene "
    f"whose participants continue, and §6 lists the kai eidon verses inside 5:1-5:14 as an over-split risk (EXTRACTED).",
    f"The question of 5:2 is answered by the song of 5:9, {R('AXIOS59')}, so a seam at 5:5/5:6 would part the "
    f"question from that answer (INFERRED).",
    f"A second rival, no seam at 5:10/5:11 with the parent unit 5:1-5:14 as one row, is weighed in W3-004 (INFERRED).",
    f"A third rival, a seam at 5:7/5:8 with the falling and the song as a row of their own, is rejected because "
    f"{R('HOTE')} takes up the act of {R('TOOK')}, and that seam would part the song from the question it answers "
    f"(INFERRED).",
]
notes = [
    ATTR_G, ATTR_E, DEP["Rev.5.10"],
    f"Departure, argued from the Greek: RP speaks of the redeemed in the third person at 5:10, {R('EPOIESAS')} and "
    f"{R('BASIL')}, where the WEB has {WQ('W510a')}, then {WQ('W510b')} (EXTRACTED) from Rev_rp.txt and "
    f"Rev_web_clean.txt.",
    f"The person labels are INFERRED, and this row argues from the third person of RP, not from the WEB wording "
    f"(INFERRED).",
    f"At 5:9 RP has the first person plural object, {R('HEMAS')}, which the WEB follows with {WQ('W59')}, and "
    f"SBLGNT reads {S('S_HEMAS')}, with a sign at the noun and without the pronoun (EXTRACTED) from Rev_rp.txt, "
    f"Rev_sbl.txt and Rev_web_clean.txt.",
    f"At 5:10 SBLGNT reads {S('S_BASILEIAN')} and {S('S_BASIL')}, its signs at the noun and at the verb (EXTRACTED) "
    f"from Rev_sbl.txt.",
    sign_line((5, 1), (5, 10)), diff_line((5, 1), (5, 10)),
    f"At 5:4 an SBL sign stands where the rp_sbl_differences list of pmarks_Rev.json records no RP/SBLGNT difference, {S('S_EGO')}, a variant site whose content is "
    f"UNAVAILABLE since no apparatus is staged (EXTRACTED) from pmarks_Rev.json.",
    f"At 5:2 SBLGNT reads {S('S_TIS')} for RP {R('TIS')} (EXTRACTED) from Rev_sbl.txt and Rev_rp.txt.",
    f"At 5:6 SBLGNT reads {S('S_ARNION')} (EXTRACTED) from Rev_sbl.txt.",
    f"At 5:8 RP reads {R('EPESON')} and SBLGNT reads {S('S_EPESAN')} (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt.",
    f"RP pilcrows, per pmarks_Rev.json: no RP pilcrow at 5:1, the initial verse of the row (EXTRACTED).",
    f"Since 5:1 opens a chapter, nothing is concluded from the absence there under §8 rule 9 of "
    f"book_strategy_Rev.md (EXTRACTED).",
    f"No RP pilcrow stands at any interior verse 5:2-5:10, and no RP pilcrow stands mid-verse in the span "
    f"(EXTRACTED) per pmarks_Rev.json.",
    f"No RP pilcrow at 5:11, the verse after the row's end (EXTRACTED) per pmarks_Rev.json.",
    webp_line([(5, 1), (5, 6), (5, 11)]),
    f"Speakers the text names: the angel of 5:2, {R('ANGEL')}, an elder at 5:5, {R('ELDER')}, and at 5:9 the "
    f"singers of 5:8, whose song {R('ADOUSIN')} introduces (EXTRACTED) from Rev_rp.txt.",
    f"That the singers are the creatures and elders of 5:8 is INFERRED from the verse before (INFERRED).",
    f"Voices and extents under §8 rule 6: the speech of 5:5 ends where {R('KE56')} opens 5:6 with a narrative verb "
    f"in the first person, and the song ends where {R('KEKE')} opens 5:11 (INFERRED).",
    f"Words-of-Jesus layer: considered, and no words in this row are assigned to Jesus, since the Lamb speaks no "
    f"words in 5:6-5:10 (INFERRED).",
    f"Devices weighed, per rev_device_inventory.json: VISION at 5:1, 5:2 and 5:6, HYMN_AXIOS and NATIONS_LIST at "
    f"5:9, and VISION with AUDITION at 5:11 across the close (EXTRACTED).",
    f"The scroll is sealed, {R('SEALED')}, and the series register of §5 lists no member inside this span "
    f"(EXTRACTED) from book_strategy_Rev.md.",
]
sig = ["VISION at 5:1", "VISION at 5:2 (row-internal)", "VISION at 5:6 (row-internal)", "legein form at 5:9",
       "HYMN_AXIOS at 5:9", "NATIONS_LIST at 5:9", "VISION and AUDITION at 5:11 (far side of the close)",
       "WEB departure at 5:10 (third person in RP)", "no RP pilcrow at 5:1-5:11",
       "SBLGNT signs at nine verses of the span", "WEB paragraph starts (not evidence)"]
row(3, (5, 1), (5, 10), P12, rat, refs, sra, "throne scene: the sealed scroll, the Lamb and the new song", sig, notes)

# =============================== W3-004  5:11-5:14 ===============================
USED.clear()
rat = [
    f"Onset, near side (5:11): VISION and AUDITION stand at the head of the verse, {R('KEKE')} (EXTRACTED) per "
    f"rev_device_inventory.json, and 5:11 is in the cal_no_onset list of strategy_plan_Rev.json (EXTRACTED).",
    f"New participants are heard, {R('ANGELS')}, and their number is given, {R('MYRIADS')} (EXTRACTED) from "
    f"Rev_rp.txt.",
    f"SBLGNT reads {S('S_KEKE')}, with a sign at the verb (EXTRACTED) from Rev_sbl.txt.",
    f"Onset, far side (5:10): the song of 5:9-5:10 ends with {R('BASIL')} (EXTRACTED) from Rev_rp.txt, where SBLGNT "
    f"reads {S('S_BASIL')} (EXTRACTED) from Rev_sbl.txt.",
    f"Under §8 rule 6 the narrative verbs in the first person at 5:11 and the response by another group end that "
    f"song (INFERRED).",
    f"Against the onset: the place continues, {R('KUKLO')}, the acclamation of 5:12 names the Lamb, {R('AXION')}, "
    f"and book_strategy_Rev.md §6 lists the kai eidon verses inside 5:1-5:14 as an over-split risk (EXTRACTED).",
    f"Close, near side (5:14): AMEN stands in both witnesses, RP {R('LEGONTA')} and SBLGNT {S('S_ELEGON')} "
    f"(EXTRACTED) per rev_device_inventory.json and Rev_sbl.txt.",
    f"That is an amen and a response by another group under §8 rule 6 (INFERRED).",
    f"The elders then act with narrative verbs, RP {R('FELL514')} and SBLGNT {S('S_FELL514')} (EXTRACTED) from "
    f"Rev_rp.txt and Rev_sbl.txt.",
    f"Close, far side (6:1): VISION with SEAL stands at the head of the verse, {R('KE61')}, where SBLGNT reads "
    f"{S('S_KE61')} (EXTRACTED) per rev_device_inventory.json and Rev_sbl.txt.",
    f"6:1 is the opening SEAL verse of the series register in book_strategy_Rev.md §5 (EXTRACTED).",
    f"In book_strategy_Rev.md §5 the parent seam 5:14/6:1 is graded A, with the Lamb and the scroll recorded as "
    f"continuing, as {R('SEALONE')} shows (EXTRACTED) from Rev_rp.txt.",
    f"Confidence is one step below medium: the close is strong, but the onset is a kai eidon seam inside the scene of 5:1-5:14 that "
    f"§6 warns against over-splitting (INFERRED).",
]
refs = [
    f"rp:Rev.5.11 [WARRANT-onset:near] VISION and AUDITION {Q('KEKE')} at the head of the verse, with new "
    f"participants, {Q('ANGELS')}, per rev_device_inventory.json (EXTRACTED).",
    f"sbl:Rev.5.11 [DISCLOSURE-note] SBLGNT reads {Q('S_KEKE')}, with a sign at the verb and one RP word fewer "
    f"before the noun, per Rev_sbl.txt (EXTRACTED).",
    f"rp:Rev.5.10 [WARRANT-onset:far] the song ends with {Q('BASIL')}, the closing words of the verse, per Rev_rp.txt "
    f"(EXTRACTED).",
    f"sbl:Rev.5.10 [DISCLOSURE-note] SBLGNT reads {Q('S_BASIL')}, per Rev_sbl.txt (EXTRACTED).",
    f"rp:Rev.5.12 [DISCLOSURE-device] HYMN_AXIOS {Q('AXION')} after {Q('LEG512')}, per rev_device_inventory.json "
    f"(EXTRACTED).",
    f"rp:Rev.5.13 [DISCLOSURE-device] DOXOLOGY {Q('DOXA')} and AMEN {Q('AMEN513')} in the speech that "
    f"{Q('HEARD513')} introduces, per rev_device_inventory.json (EXTRACTED).",
    f"sbl:Rev.5.13 [DISCLOSURE-note] SBLGNT ends the verse at {Q('S_AIONON')} and prints no amen there, per "
    f"Rev_sbl.txt (EXTRACTED).",
    f"rp:Rev.5.14 [WARRANT-close:near] AMEN {Q('LEGONTA')}, then narrative verbs with a new subject, "
    f"{Q('FELL514')}, per rev_device_inventory.json (EXTRACTED).",
    f"sbl:Rev.5.14 [DISCLOSURE-note] SBLGNT reads {Q('S_ELEGON')} and {Q('S_FELL514')}, per Rev_sbl.txt "
    f"(EXTRACTED).",
    f"rp:Rev.6.1 [WARRANT-close:far] VISION with SEAL {Q('KE61')} at the head of the verse, per "
    f"rev_device_inventory.json (EXTRACTED).",
    f"sbl:Rev.6.1 [DISCLOSURE-note] SBLGNT reads {Q('S_KE61')}, per Rev_sbl.txt (EXTRACTED).",
    f"web:Rev.5.11-Rev.5.14 [ANCHOR] the span of the row on the WEB face, per verse_inventory.json (EXTRACTED).",
]
sra = [
    f"No seam at 5:10/5:11, with the parent unit 5:1-5:14 as one row of fourteen verses (INFERRED).",
    f"For it: book_strategy_Rev.md §6 lists the kai eidon verses inside 5:1-5:14 as an over-split risk, and its §2 limit (a) "
    f"keeps kai eidon inside one scene row-internal (EXTRACTED).",
    f"Also for it: the acclamations of 5:12 and 5:13 name the Lamb who took the scroll before them, {R('AXION')} "
    f"(INFERRED).",
    f"Against it: 5:11 carries two families at its head after a completed song, with new participants, so the "
    f"device-onset rule of strategy_plan_Rev.json lets it open a row (EXTRACTED).",
    f"Such a row would hold the whole of chapter 5, which cap_sweep.py treats as a whole-chapter fallback unit "
    f"capped below medium (EXTRACTED), so it would claim no more than this row (INFERRED).",
    f"A second rival, a seam at 5:13/5:14, is rejected because the amen and the falling of 5:14 answer the "
    f"acclamation of 5:13, and 5:14 is outside the verses_web list of the "
    f"cal_no_onset entry (EXTRACTED) in strategy_plan_Rev.json.",
]
notes = [
    ATTR_G, ATTR_E,
    sign_line((5, 11), (5, 14)), diff_line((5, 11), (5, 14)),
    f"At 5:13 RP prints the amen, {R('AMEN513')}, and SBLGNT ends the verse at {S('S_AIONON')} (MEASURED) by "
    f"gen_rows_w3.py on Rev_rp.txt and Rev_sbl.txt.",
    f"Book strategy §2 notes that RP prints AMEN at 5:13 where SBLGNT does not (EXTRACTED) from "
    f"book_strategy_Rev.md.",
    f"The close of this row therefore rests on the amen of 5:14, which both witnesses print (INFERRED).",
    f"RP pilcrows, per pmarks_Rev.json: no RP pilcrow at 5:11, the initial verse of the row (EXTRACTED).",
    f"No RP pilcrow at 5:12, 5:13 or 5:14, and no RP pilcrow stands mid-verse in the span (EXTRACTED) per "
    f"pmarks_Rev.json.",
    f"No RP pilcrow at 6:1, the verse after the row's end (EXTRACTED) per pmarks_Rev.json.",
    f"Since 6:1 opens a chapter, nothing is concluded from the absence there under §8 rule 9 of "
    f"book_strategy_Rev.md (EXTRACTED).",
    webp_line([(5, 11), (5, 13), (5, 14), (6, 1)]),
    f"Voices and extents under §8 rule 6: the angels speak after {R('LEG512')}, the created things speak after "
    f"{R('HEARD513')}, and the creatures answer at 5:14 with the amen, a response by another group in turn (INFERRED).",
    f"The speech of 5:13 ends where the creatures answer at 5:14, and the row ends where {R('KE61')} opens 6:1 with "
    f"a narrative verb in the first person (INFERRED).",
    f"The WEB face opens the row with {WQ('W511')} (EXTRACTED) from "
    f"Rev_web_clean.txt.",
    f"Words-of-Jesus layer: considered, and no words in this row are assigned to Jesus (INFERRED).",
    f"Devices weighed, per rev_device_inventory.json: VISION and AUDITION at 5:11, HYMN_AXIOS at 5:12, DOXOLOGY and "
    f"AMEN at 5:13, AMEN at 5:14, and VISION with SEAL at 6:1 across the close (EXTRACTED).",
    f"This row holds no numbered member of the series register, and it names 6:1 as the opening SEAL verse without "
    f"saying what the series holds (EXTRACTED) from book_strategy_Rev.md.",
]
sig = ["VISION at 5:11", "AUDITION at 5:11", "legein form at 5:12, 5:13 and 5:14", "HYMN_AXIOS at 5:12",
       "DOXOLOGY at 5:13", "AMEN at 5:13 (RP alone) and 5:14 (both witnesses)",
       "VISION with SEAL at 6:1 (far side of the close)", "no RP pilcrow at 5:11-6:1",
       "SBLGNT signs at all four verses of the span", "WEB paragraph starts (not evidence)"]
row(4, (5, 11), (5, 14), P12, rat, refs, sra, "throne scene: the acclamation of the angels and of the created things",
    sig, notes)

out = Path(sys.argv[1])
out.write_bytes(("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n").encode("utf-8"))
print("wrote %d rows to %s" % (len(rows), out))
