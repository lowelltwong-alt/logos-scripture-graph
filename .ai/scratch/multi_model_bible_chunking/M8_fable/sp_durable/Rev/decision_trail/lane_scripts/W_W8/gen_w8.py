"""W8 row generator (rev_writer_W8_a1#e1). Greek is spliced from Rev_rp.txt / Rev_sbl.txt by token index; none typed.
Writes W8_rows.work.jsonl beside this script (LF, UTF-8)."""
import sys, json, re
from pathlib import Path
SPREV = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev")
sys.path.insert(0, str(SPREV / "tools"))
import rev_lib as R  # noqa: E402

W = R.load_witnesses()
RP, SB, WEB = W["rp"], W["sbl"], W["web"]
DINV = json.loads((SPREV / "rev_device_inventory.json").read_text(encoding="utf-8"))
AG, AE = DINV["attribution"]["greek"], DINV["attribution"]["english"]
PM = R.load_pmarks()
SIGNS = {tuple(int(n) for n in r.split(".")[1:]) for r in PM["sbl_variant_sites"]}
STARTS = {tuple(int(n) for n in r.split(".")[1:]) for r in PM["rp_paragraph_starts"]}
STRIP = " ,." + chr(0xB7) + chr(0x387) + ";" + chr(0x37E) + chr(0x2019) + chr(0x2BC)
OUT = Path(__file__).resolve().parent / "W8_rows.work.jsonl"


def g(c, v, i, j, w="rp"):
    src = RP if w == "rp" else SB
    t = " ".join(src[(c, v)].split()[i:j]).strip(STRIP)
    assert t and t in src[(c, v)], (w, c, v, i, j)
    return t


def Q(c, v, i, j, w="rp"):
    return "\u201c%s\u201d (%s:Rev.%d.%d)" % (g(c, v, i, j, w), w, c, v)


def S(c, v, i, j):
    return Q(c, v, i, j, "sbl")


def WQ(c, v, text):
    assert R.web_quote_found(text, [WEB[(c, v)]]), (c, v, text)
    return "\u201c%s\u201d (web:Rev.%d.%d)" % (text, c, v)


def verses(a, b):
    order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
    return [x for x in order if a <= x <= b]


def signlist(a, b):
    return [x for x in verses(a, b) if x in SIGNS]


def cvs(xs):
    s = ["%d:%d" % x for x in xs]
    return s[0] if len(s) == 1 else ", ".join(s[:-1]) + " and " + s[-1]


SIGN_FORMS = [
    "SBLGNT apparatus signs stand at {L} in pmarks_Rev.json (EXTRACTED).",
    "Sign verses on the SBLGNT face in this row are {L} per pmarks_Rev.json (EXTRACTED).",
    "In this row SBLGNT prints a sign at {L}, as pmarks_Rev.json records (EXTRACTED).",
    "pmarks_Rev.json lists {L} as the verses where SBLGNT carries a sign here (EXTRACTED).",
]


def signs_sentence(a, b, form):
    xs = signlist(a, b)
    if not xs:
        return "pmarks_Rev.json records no SBLGNT sign anywhere in this row (EXTRACTED)."
    return SIGN_FORMS[form].format(L=cvs(xs))


P = {29: "P29 (The woman on the beast, shown and explained)",
     30: "P30 (The fall of the great city and the laments)",
     31: "P31 (The hallelujahs, the marriage of the Lamb, the refused worship)"}

ATTR = AG + "\n" + AE

rows = []


def row(a, b, parent, ut, conf, lit, rat, refs, alt, sig, notes, sform, wj=False, frontier=True):
    n = len(rows) + 1
    dn = notes + "\n" + signs_sentence(a, b, sform) + "\n" + ATTR
    rows.append({
        "decision_id": "W8-%03d" % n, "book": "Rev", "model_id": "M8_fable", "chunk_index_in_book": n,
        "span": "Rev.%d.%d-Rev.%d.%d" % (a + b),
        "boundary_rationale": " ".join(rat), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": " ".join(alt), "literature_type_guess": lit, "confidence": conf,
        "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": wj, "frontier_flag_considered": frontier,
        "non_authorizing": True, "review_status": "pending", "parent_collection": P[parent], "unit_type": ut,
        "writer_part": "W8", "writer_decision_id": "W8-%d" % n, "writer_attempt_id": "rev_writer_W8_a1",
        "observed_substrate_signals": sig, "device_notes": dn, "language": "G"})


# ---------------------------------------------------------------- W8-001 17:1-17:6
row((17, 1), (17, 6), 29, "vision_report", "medium", "vision report opened by an angelic invitation to see",
    [f"On the near side of the opening edge, 16:21 ends the hail plague with {Q(16, 21, 23, 30)}, and the bowl narration of P28 says nothing further (INFERRED).",
     f"Across the edge, 17:1 brings a new arrival, {Q(17, 1, 0, 7)}, whose invitation {Q(17, 1, 17, 20)} is the DEURO_DEIXO formula listed at 17:1 in rev_device_inventory.json (EXTRACTED).",
     f"The promised showing follows when the seer is carried off, {Q(17, 3, 0, 7)}, and reports {Q(17, 3, 7, 13)} (INFERRED).",
     f"The seeing verb returns at 17:6 with {Q(17, 6, 0, 4)}, yet its object is the woman already in view, so it continues the scene and opens nothing (INFERRED).",
     f"The row closes on the seer's reaction, {Q(17, 6, 16, 22)}, and on the far side 17:7 starts with a speech formula naming its speaker, {Q(17, 7, 0, 5)}, whose question takes up that wonder, so the showing gives way to the explaining at 17:6/17:7 (INFERRED)."],
    [f"rp:Rev.16.21 [WARRANT-onset:far] the hail plague report ends the bowl series narration with {Q(16, 21, 23, 30).split(' (')[0]} per Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.17.1 [WARRANT-onset:near] DEURO_DEIXO \u201c{g(17, 1, 17, 20)}\u201d with a new angelic arrival at the head of the verse, per rev_device_inventory.json (EXTRACTED)",
     f"rp:Rev.17.3 [WARRANT-onset:interior] EN_PNEUMATI and VISION stand inside the row as the showing that 17:1 promised, per rev_device_inventory.json (EXTRACTED)",
     f"rp:Rev.17.6 [WARRANT-close:near] the seer's wonder \u201c{g(17, 6, 16, 22)}\u201d ends the showing (INFERRED)",
     f"rp:Rev.17.7 [WARRANT-close:far] a speech formula with a named speaker \u201c{g(17, 7, 0, 5)}\u201d begins the explanation (INFERRED)"],
    ["The strongest rival splits the row at 17:2/17:3, letting the invitation of 17:1-17:2 stand apart from the seeing of 17:3-17:6, since 17:3 carries EN_PNEUMATI and VISION in rev_device_inventory.json (EXTRACTED).",
     "It is not taken because the invitation promises exactly the showing that follows, and m_w8.py finds the stem of the harlot word at 17:1, 17:2, 17:4 and 17:5, binding both halves to one figure (MEASURED).",
     "A lesser rival carries the row through 17:7, but 17:7 opens the angel's answer and belongs with what it explains (INFERRED)."],
    ["DEURO_DEIXO 17:1", "EN_PNEUMATI 17:3", "VISION 17:3", "VISION 17:6", "speech formula with named speaker at 17:7 (verse after)"],
    "\n".join([
        "The angel speaks directly at 17:1-17:2 and the seer narrates 17:3-17:6 in the first person (INFERRED).",
        "No RP pilcrow at 17:1 or 17:7 in pmarks_Rev.json (EXTRACTED).",
        "Why a chapter's opening verse shows none is UNAVAILABLE, so the row rests nothing on that silence (UNAVAILABLE).",
    ]), 0, frontier=False)

# ---------------------------------------------------------------- W8-002 17:7-17:14
row((17, 7), (17, 14), 29, "interpretation", "medium_low", "angelic interpretation of the beast and its horns",
    [f"On the near side of the opening edge, 17:6 ends with the seer's wonder {Q(17, 6, 16, 22)}, and across it 17:7 opens with a speech formula that names its speaker, {Q(17, 7, 0, 5)} (INFERRED).",
     f"The speaker states the task, {Q(17, 7, 8, 13)}, so the verses that follow explain what was just seen (INFERRED).",
     f"The explanation takes up the seen items one by one, starting with {Q(17, 8, 0, 4)}, and m_w8.py finds the relative clause with the second-person verb of seeing at 17:8, 17:12, 17:15, 17:16 and 17:18 (MEASURED).",
     f"Inside the row the saying {Q(17, 9, 0, 6)} calls for insight, but it comments on what precedes and follows alike and opens nothing (INFERRED).",
     f"The row closes after the victory line {Q(17, 14, 5, 10)}, and on the far side 17:15 renews the speech formula, {Q(17, 15, 0, 7)}, and turns to the waters (INFERRED).",
     "That close is weak, because the speaker of 17:15 goes unnamed and is most naturally the same angel, so 17:14/17:15 is a pause within one explanation and the row is held at medium_low (INFERRED)."],
    [f"rp:Rev.17.6 [WARRANT-onset:far] the seer's wonder \u201c{g(17, 6, 16, 22)}\u201d invites the answer (INFERRED)",
     f"rp:Rev.17.7 [WARRANT-onset:near] a speech formula naming its speaker \u201c{g(17, 7, 0, 5)}\u201d opens the explanation, per Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.17.14 [WARRANT-close:near] the explanation of the horns ends on \u201c{g(17, 14, 5, 10)}\u201d (INFERRED)",
     f"rp:Rev.17.15 [WARRANT-close:far] the renewed formula \u201c{g(17, 15, 0, 7)}\u201d turns to a new item, per Rev_rp.txt (EXTRACTED)"],
    ["The strongest rival keeps 17:7-17:18 as one row, since one speaker explains throughout and book_strategy_Rev.md names that span as its interpretation example (REPORTED).",
     "It is not taken because that row would run to twelve verses, past the three to nine the strategy gives as guidance, and the renewed formula at 17:15 offers the clearest pause inside the speech (INFERRED).",
     "A second rival cuts at 17:8/17:9 and lets the saying of 17:9 open a row on the heads and kings, but that saying looks both ways (INFERRED)."],
    ["speech formula with named speaker at 17:7", "you-saw relative clause 17:8 17:12", "saying calling for insight 17:9", "renewed speech formula at 17:15 (verse after)"],
    "\n".join([
        f"SBLGNT and RP divide the kings clause differently: SBLGNT ends 17:9 with {S(17, 9, 18, 22)}, while RP opens 17:10 with {Q(17, 10, 0, 4)}, and m_w8.py confirms the same words stand on each side of the verse line (MEASURED).",
        f"SBLGNT's 17:10 then opens {S(17, 10, 0, 3)}, a verb form RP's 17:10 does not print, per Rev_sbl.txt (EXTRACTED).",
        f"SBLGNT's 17:10 then opens {S(17, 10, 0, 3)}, a verb form RP's 17:10 does not print, per Rev_sbl.txt (EXTRACTED).",
        "The voice is the angel's direct speech from 17:7 through 17:14, with no further seeing reported (INFERRED).",
        "pmarks_Rev.json shows no RP pilcrow at 17:7, 17:9 or 17:15 (EXTRACTED).",
    ]), 1)

# ---------------------------------------------------------------- W8-003 17:15-17:18
row((17, 15), (17, 18), 29, "interpretation", "medium_low", "angelic interpretation of the waters, the horns and the woman",
    [f"On the near side of the opening edge, 17:14 ends the account of the horns, and across it 17:15 renews the speech formula, {Q(17, 15, 0, 7)}, with a new item, the waters (INFERRED).",
     "m_w8.py finds that formula at 10:9, 17:15, 19:9, 19:10, 21:5, 22:6, 22:9 and 22:10 in the book (MEASURED).",
     "Within a scene it renews speech already under way, so it marks a pause here and not a new scene (INFERRED).",
     f"The speech returns to the horns and the beast with {Q(17, 16, 0, 9)}, and closes on the identification {Q(17, 18, 0, 10)}, which answers the woman first shown at 17:3 (INFERRED).",
     f"On the far side of the closing edge, 18:1 begins a new seeing with a new participant, {Q(18, 1, 0, 9)}, a narrative verb in the first person after the second-person speech (INFERRED)."],
    [f"rp:Rev.17.15 [WARRANT-onset:near] the renewed formula \u201c{g(17, 15, 0, 7)}\u201d turns to the waters, per Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.17.18 [WARRANT-close:near] the identification \u201c{g(17, 18, 0, 10)}\u201d ends the explanation (INFERRED)",
     f"rp:Rev.18.1 [WARRANT-close:far] a new seeing with a new participant \u201c{g(18, 1, 0, 9)}\u201d per Rev_rp.txt (EXTRACTED)"],
    ["The strongest rival joins these verses to 17:7-17:14 as one explanation by one speaker, as the interpretation example in book_strategy_Rev.md does (REPORTED).",
     "It is kept as a live rival, and this row is medium_low, because the cut at 17:14/17:15 rests on a renewed formula and a change of topic, not on a change of speaker (INFERRED)."],
    ["renewed speech formula 17:15", "you-saw relative clause 17:15 17:16 17:18", "first-person seeing at 18:1 (verse after)"],
    "\n".join([
        f"At 17:17 RP reads {Q(17, 17, 23, 29)} and SBLGNT reads {S(17, 17, 23, 29)}, per Rev_sbl.txt (EXTRACTED).",
        "The two differ in the form of the verb of fulfilment only (INFERRED).",
        "No RP pilcrow at 17:15 appears in pmarks_Rev.json (EXTRACTED).",
    ]), 2)

# ---------------------------------------------------------------- W8-004 18:1-18:3
row((18, 1), (18, 3), 30, "vision_report", "high", "vision report of a descending angel and his announcement of the fall",
    [f"On the near side of the opening edge, 17:18 closes the angel's explanation on {Q(17, 18, 0, 10)}, and the speech ends there (INFERRED).",
     f"Across the edge, 18:1 opens with {Q(18, 1, 0, 9)}, the VISION_META_TAUTA formula listed at 18:1 in rev_device_inventory.json, and a new participant (EXTRACTED).",
     f"The descending figure cries out at once, {Q(18, 2, 0, 9)}, and 18:3 gives the cause with {Q(18, 3, 0, 9)} (INFERRED).",
     f"On the far side of the closing edge, 18:4 brings a narrative verb in the first person and another voice, {Q(18, 4, 0, 8)}, which rev_device_inventory.json lists as AUDITION (EXTRACTED).",
     "RP pilcrow at 18:4 per pmarks_Rev.json, beside that turn (EXTRACTED)."],
    [f"rp:Rev.17.18 [WARRANT-onset:far] the explanation ends on \u201c{g(17, 18, 0, 10)}\u201d (INFERRED)",
     f"rp:Rev.18.1 [WARRANT-onset:near] VISION_META_TAUTA \u201c{g(18, 1, 0, 9)}\u201d with a new participant, per rev_device_inventory.json (EXTRACTED)",
     f"rp:Rev.18.3 [WARRANT-close:near] the cause clause \u201c{g(18, 3, 0, 9)}\u201d ends the cry (INFERRED)",
     f"rp:Rev.18.4 [WARRANT-close:far] AUDITION with another voice \u201c{g(18, 4, 0, 8)}\u201d per rev_device_inventory.json (EXTRACTED)"],
    ["The strongest rival runs the row on through 18:8, reading the second voice as the continuation of one heavenly announcement (INFERRED).",
     "It is not taken because the speaker changes at 18:4 from the descending angel to a voice from heaven, the seer reports a fresh hearing there, and pmarks_Rev.json records a paragraph mark at that verse (EXTRACTED)."],
    ["VISION_META_TAUTA 18:1", "VISION 18:1", "AUDITION 18:4 (verse after)", "RP pilcrow 18:4 (verse after)"],
    "\n".join([
        f"WEB doubles the verb in {WQ(18, 2, 'Fallen, fallen is Babylon the great')}, as SBLGNT does in {S(18, 2, 0, 11)}, while m_w8.py counts the verb once in RP and twice in SBLGNT (MEASURED).",
        "The cause of a missing pilcrow at a chapter's opening verse is UNAVAILABLE, and nothing is drawn from it here (UNAVAILABLE).",
    ]), 3, frontier=False)

# ---------------------------------------------------------------- W8-005 18:4-18:8
row((18, 4), (18, 8), 30, "audition", "medium_low", "heavenly summons and sentence on the city",
    [f"On the near side of the opening edge, 18:3 ends the descending angel's cry with its cause, {Q(18, 3, 0, 9)} (INFERRED).",
     f"Across the edge, 18:4 opens with a first-person hearing, {Q(18, 4, 0, 8)}, listed as AUDITION at 18:4 in rev_device_inventory.json (EXTRACTED).",
     "RP pilcrow at 18:4 (verse-start) in pmarks_Rev.json (EXTRACTED).",
     f"The voice first summons a group, {Q(18, 4, 8, 14)}, then at 18:6 turns to others charged with repayment, {Q(18, 6, 0, 6)}, a change of addressee inside the row (INFERRED).",
     f"It quotes the city's own boast, {Q(18, 7, 11, 20)}, and ends on the ground of the sentence, {Q(18, 8, 18, 26)} (INFERRED).",
     f"On the far side of the closing edge, 18:9 turns to a group in the third person, {Q(18, 9, 0, 10)}, with no speech formula to say who now speaks (INFERRED)."],
    [f"rp:Rev.18.3 [WARRANT-onset:far] the first cry ends on its cause \u201c{g(18, 3, 0, 9)}\u201d (INFERRED)",
     f"rp:Rev.18.4 [WARRANT-onset:near] AUDITION \u201c{g(18, 4, 0, 8)}\u201d a first-person hearing of another voice, per rev_device_inventory.json (EXTRACTED)",
     f"rp:Rev.18.8 [WARRANT-close:near] the sentence ends on its ground \u201c{g(18, 8, 18, 26)}\u201d (INFERRED)",
     f"rp:Rev.18.9 [WARRANT-close:far] a third-person group \u201c{g(18, 9, 0, 10)}\u201d begins the laments (INFERRED)"],
    ["The strongest rival keeps the voice of 18:4 as one row to 18:20, with the laments as speech it quotes, which the quotation marks of Rev_web_clean.txt would allow (EXTRACTED).",
     "It is not taken because such a row would run to seventeen verses and because book_strategy_Rev.md divides the laments into rows by their woe refrains (REPORTED).",
     "A narrower rival ends this row at 18:5 and gives 18:6-18:8 a row of its own for the new addressees, but the voice and its subject stay the same (INFERRED)."],
    ["AUDITION 18:4", "RP pilcrow 18:4", "change of addressee 18:6", "third-person turn at 18:9 (verse after)"],
    "\n".join([
        f"SBLGNT reads {S(18, 4, 8, 14)} where RP reads {Q(18, 4, 8, 14)}, per Rev_sbl.txt (EXTRACTED).",
        "The SBLGNT form is a plural imperative with the words in another order (INFERRED).",
        "m_w8.py finds in Rev_web_clean.txt that the double quotation WEB opens at 18:4 has no closing mark until the end of 18:20 (MEASURED).",
        "How far the voice of 18:4 runs is therefore open, and WEB's punctuation is an editor's reading, not a witness (INFERRED).",
        "pmarks_Rev.json has no RP pilcrow at 18:9 (EXTRACTED).",
    ]), 0)

# ---------------------------------------------------------------- W8-006 18:9-18:10
row((18, 9), (18, 10), 30, "dirge", "medium_low", "lament of the first group over the city",
    [f"On the near side of the opening edge, 18:8 ends the summons on {Q(18, 8, 18, 26)}, addressed in the second person (INFERRED).",
     f"Across the edge, 18:9 turns to a group in the third person, {Q(18, 9, 0, 10)}, a change of person (INFERRED).",
     f"The group keeps its distance, {Q(18, 10, 0, 3)}, and cries the refrain {Q(18, 10, 10, 16)}, listed as WOE at 18:10 in rev_device_inventory.json (EXTRACTED).",
     f"The cry ends on {Q(18, 10, 21, 28)}, and m_w8.py finds the one-hour phrase at 18:10, 18:17 and 18:19 only in the chapter (MEASURED).",
     f"On the far side of the closing edge, 18:11 names a second group with its own verbs of weeping, {Q(18, 11, 0, 8)}, so the refrain closes this group's lament (INFERRED)."],
    [f"rp:Rev.18.8 [WARRANT-onset:far] the summons ends on \u201c{g(18, 8, 18, 26)}\u201d (INFERRED)",
     f"rp:Rev.18.9 [WARRANT-onset:near] a third-person group \u201c{g(18, 9, 0, 10)}\u201d begins to weep (INFERRED)",
     f"rp:Rev.18.10 [WARRANT-close:near] WOE refrain \u201c{g(18, 10, 10, 16)}\u201d per rev_device_inventory.json (EXTRACTED)",
     f"rp:Rev.18.11 [WARRANT-close:far] a second group with narrative verbs \u201c{g(18, 11, 0, 8)}\u201d (INFERRED)"],
    ["The strongest rival is one lament row from 18:9 to 18:19, holding the three groups in one scene (INFERRED).",
     "It is not taken because book_strategy_Rev.md divides the laments into rows by their woe refrains at 18:10, 18:16 and 18:19 (REPORTED).",
     "A second rival joins 18:9-18:10 to the voice of 18:4, since 18:9 has no speech formula of its own to mark a new speaker (INFERRED)."],
    ["WOE 18:10", "one-hour phrase 18:10", "standing far off 18:10", "change of person at 18:9"],
    "\n".join([
        f"At 18:11, the verse after this row, RP reads {Q(18, 11, 0, 8)} and SBLGNT reads {S(18, 11, 0, 8)}, per Rev_sbl.txt (EXTRACTED).",
        "There is no RP pilcrow at 18:9 or 18:11 in pmarks_Rev.json (EXTRACTED).",
    ]), 0)

# ---------------------------------------------------------------- W8-007 18:11-18:16
row((18, 11), (18, 16), 30, "dirge", "medium_low", "lament of the traders over the city with the list of goods",
    [f"On the near side of the opening edge, 18:10 closes the first lament on {Q(18, 10, 21, 28)} (INFERRED).",
     f"Across the edge, 18:11 names the second group with its own verbs of weeping, {Q(18, 11, 0, 8)} (INFERRED).",
     "The inventory of goods in 18:12-18:13 belongs to that lament as the trade now lost (INFERRED).",
     f"At 18:14 the address turns to the city itself, {Q(18, 14, 8, 11)}, and m_w8.py counts three second-person singular pronouns in that verse (MEASURED).",
     f"The group then stands at a distance, {Q(18, 15, 7, 10)}, and cries the refrain {Q(18, 16, 2, 8)}, the WOE listed at 18:16 in rev_device_inventory.json (EXTRACTED).",
     f"On the far side of the closing edge, the cry's last clause {Q(18, 17, 0, 7)} runs into 18:17 before a third group begins, so the row ends on the refrain verse and the straddle is disclosed (INFERRED)."],
    [f"rp:Rev.18.10 [WARRANT-onset:far] the first lament closes on \u201c{g(18, 10, 21, 28)}\u201d (INFERRED)",
     f"rp:Rev.18.11 [WARRANT-onset:near] the second group with its verbs \u201c{g(18, 11, 0, 8)}\u201d per Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.18.16 [WARRANT-close:near] WOE refrain \u201c{g(18, 16, 2, 8)}\u201d per rev_device_inventory.json (EXTRACTED)",
     f"rp:Rev.18.17 [WARRANT-close:far] the cry ends in \u201c{g(18, 17, 0, 7)}\u201d before the third group (INFERRED)"],
    ["The strongest rival ends the row at 18:17, so that the cry's last clause stays with its group, giving 18:11-18:17 and 18:18-18:20 (INFERRED).",
     f"It is not taken because 18:17 cannot be divided, and its larger part, from {Q(18, 17, 7, 10)} onward, belongs to the third group (INFERRED).",
     "A merged rival 18:11-18:19 would join two groups that book_strategy_Rev.md keeps apart by their refrains (REPORTED)."],
    ["WOE 18:16", "second-person turn 18:14", "standing far off 18:15", "verse straddle at 18:17 (verse after)"],
    "\n".join([
        f"SBLGNT reads {S(18, 11, 0, 8)} at 18:11 against RP's {Q(18, 11, 0, 8)}, per Rev_sbl.txt (EXTRACTED).",
        "The pair differs in tense, present against future, and the WEB rendering follows the present (INFERRED).",
        "The verse 18:17 straddles the seam: its first sentence closes this group's cry and the rest begins the next group, so the row edge falls inside a sense unit the verse division cannot split (INFERRED).",
        "No RP pilcrow at 18:11 or 18:17 appears in pmarks_Rev.json (EXTRACTED).",
    ]), 1)

# ---------------------------------------------------------------- W8-008 18:17-18:20
row((18, 17), (18, 20), 30, "dirge", "low", "lament of the seafarers with the call to rejoice",
    [f"On the near side of the opening edge, 18:16 holds the second refrain, {Q(18, 16, 2, 8)} (INFERRED).",
     f"Across the edge, 18:17 begins the third group, {Q(18, 17, 7, 10)}, whose members also keep their distance, {Q(18, 17, 23, 26)}, while that verse's first clause still belongs to the earlier cry (INFERRED).",
     f"The group asks {Q(18, 18, 9, 15)} and cries the refrain {Q(18, 19, 14, 20)}, the WOE listed at 18:19 in rev_device_inventory.json (EXTRACTED).",
     f"The cry ends on {Q(18, 19, 35, 39)}, the third use of the one-hour phrase found by m_w8.py (MEASURED).",
     f"Then 18:20 calls on heaven to rejoice, {Q(18, 20, 0, 4)}, without a speech formula and with a change of addressee, and gives as ground {Q(18, 20, 13, 22)} (INFERRED).",
     f"On the far side of the closing edge, 18:21 brings a new participant with narrative verbs, {Q(18, 21, 0, 6)} (INFERRED).",
     "RP pilcrow at 18:21, the verse after this row, per pmarks_Rev.json (EXTRACTED)."],
    [f"rp:Rev.18.16 [WARRANT-onset:far] the second refrain \u201c{g(18, 16, 2, 8)}\u201d closes the traders' lament (INFERRED)",
     f"rp:Rev.18.17 [WARRANT-onset:near] the third group \u201c{g(18, 17, 7, 10)}\u201d enters inside the verse (INFERRED)",
     f"rp:Rev.18.20 [WARRANT-close:near] the call \u201c{g(18, 20, 0, 4)}\u201d answers the laments (INFERRED)",
     f"rp:Rev.18.21 [WARRANT-close:far] a new participant with narrative verbs \u201c{g(18, 21, 0, 6)}\u201d per Rev_rp.txt (EXTRACTED)"],
    ["The strongest rival ends this row at 18:19, on the third refrain, and gives 18:20 a row of its own as the call to rejoice (INFERRED).",
     "It is not taken because 18:20 has no speech formula to open a row and a one-verse row there would stand outside the strategy's candidates (INFERRED).",
     "Another rival hears 18:20 as the voice of 18:4 resuming, and m_w8.py finds the verb of judging of 18:20 again only at 19:2, which ties 18:20 forward to the acclamation (MEASURED)."],
    ["WOE 18:19", "one-hour phrase 18:17 18:19", "standing far off 18:17", "change of addressee 18:20", "RP pilcrow 18:21 (verse after)"],
    "\n".join([
        "The address of 18:20 goes to heaven and to the faithful, a change of addressee after the cries about the city, and its speaker is not named (INFERRED).",
        "pmarks_Rev.json shows no RP pilcrow at 18:17 (EXTRACTED).",
        "The row is low because both its edges are open: the 18:17 straddle and the attachment of 18:20 (INFERRED).",
    ]), 2)

# ---------------------------------------------------------------- W8-009 18:21-18:24
row((18, 21), (18, 24), 30, "vision_report", "medium_low", "symbolic act of a strong angel with its spoken sense",
    [f"On the near side of the opening edge, 18:20 ends the call to rejoice on {Q(18, 20, 13, 22)} (INFERRED).",
     f"Across the edge, 18:21 brings a new participant and narrative verbs, {Q(18, 21, 0, 6)}, then {Q(18, 21, 9, 15)}, an act and its spoken sense (INFERRED).",
     "RP pilcrow at 18:21 in pmarks_Rev.json (EXTRACTED).",
     f"The saying heaps up negated futures with the phrase {Q(18, 22, 9, 15)}, and m_w8.py counts the address phrase with its time adverb three times in 18:22 and twice in 18:23 (MEASURED).",
     f"At 18:24 the speech moves from second to third person, {Q(18, 24, 0, 3)}, a change of person that leaves two possible endings, at 18:23/18:24 or at 18:24/19:1 (INFERRED).",
     f"The row takes the later ending, because 18:24 still gives the reason for the judgment and on the far side 19:1 opens a new hearing with {Q(19, 1, 0, 11)} (INFERRED)."],
    [f"rp:Rev.18.20 [WARRANT-onset:far] the call to rejoice ends on its ground \u201c{g(18, 20, 13, 22)}\u201d (INFERRED)",
     f"rp:Rev.18.21 [WARRANT-onset:near] a new participant with narrative verbs \u201c{g(18, 21, 0, 6)}\u201d per Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.18.24 [WARRANT-close:near] the third-person verdict \u201c{g(18, 24, 0, 3)}\u201d ends the saying (INFERRED)",
     f"rp:Rev.19.1 [WARRANT-close:far] a new hearing \u201c{g(19, 1, 0, 11)}\u201d per Rev_rp.txt (EXTRACTED)"],
    ["The strongest rival ends the row at 18:23 and lets 18:24 stand apart as a closing verdict, since book_strategy_Rev.md names 18:23/18:24 among the places with two possible endings (REPORTED).",
     "It is not taken because 18:24 has no opening signal of its own and its first words join it to the saying before it (INFERRED)."],
    ["new participant with narrative verbs 18:21", "RP pilcrow 18:21", "negated-future series 18:21-18:23", "change of person at 18:24", "new hearing at 19:1 (verse after)"],
    "\n".join([
        f"SBLGNT reads {S(18, 24, 0, 8)} where RP reads {Q(18, 24, 0, 8)}, per Rev_sbl.txt (EXTRACTED).",
        "The difference is a singular noun against a plural one (INFERRED).",
        "Where the angel's words of 18:21 end is open, which the strategy lists as a low-confidence region (INFERRED).",
        "No RP pilcrow at 19:1 appears in pmarks_Rev.json, and the cause at a chapter's opening verse is UNAVAILABLE (UNAVAILABLE).",
    ]), 3)

# ---------------------------------------------------------------- W8-010 19:1-19:4
row((19, 1), (19, 4), 31, "throne_scene", "medium_low", "heavenly acclamation answered by the elders before the throne",
    [f"On the near side of the opening edge, 18:24 ends the strong angel's saying with {Q(18, 24, 8, 15)} (INFERRED).",
     f"Across the edge, 19:1 opens with {Q(19, 1, 0, 11)}, listed as VISION_META_TAUTA at 19:1 in rev_device_inventory.json (EXTRACTED).",
     f"The acclamation begins {Q(19, 1, 12, 13)}, the ALLELUIA of rev_device_inventory.json (EXTRACTED).",
     f"Its ground is {Q(19, 2, 7, 13)}, and m_w8.py finds that verb form only at 18:20 and 19:2 in the book (MEASURED).",
     f"A second cry follows with {Q(19, 3, 0, 4)} (INFERRED).",
     f"The elders fall in worship, {Q(19, 4, 0, 7)}, and answer {Q(19, 4, 20, 23)}, the AMEN and ALLELUIA listed in rev_device_inventory.json (EXTRACTED).",
     "That amen is a response by another group and closes the exchange (INFERRED).",
     f"On the far side of the closing edge, 19:5 brings a new voice with a narrative verb, {Q(19, 5, 0, 7)}, sent from the throne to call for praise (INFERRED)."],
    [f"rp:Rev.18.24 [WARRANT-onset:far] the saying ends on \u201c{g(18, 24, 8, 15)}\u201d (INFERRED)",
     f"rp:Rev.19.1 [WARRANT-onset:near] VISION_META_TAUTA \u201c{g(19, 1, 0, 11)}\u201d a new hearing, per rev_device_inventory.json (EXTRACTED)",
     f"rp:Rev.19.4 [WARRANT-close:near] AMEN and ALLELUIA in the elders' answer \u201c{g(19, 4, 20, 23)}\u201d per rev_device_inventory.json (EXTRACTED)",
     f"rp:Rev.19.5 [WARRANT-close:far] a new voice from the throne \u201c{g(19, 5, 0, 7)}\u201d (INFERRED)"],
    ["The strongest rival keeps 19:1-19:8 as one throne scene of four turns, ending at the change of addressee at 19:9 (INFERRED).",
     "It is not taken because 19:5 brings a new speaker from the throne whose call 19:6 answers, a call and response that stands as a hymn row of its own (INFERRED).",
     "A narrower rival moves 19:5 into this row as the throne's reply to the elders, but 19:5 calls for the praise that 19:6 gives (INFERRED)."],
    ["VISION_META_TAUTA 19:1", "ALLELUIA 19:1", "ALLELUIA 19:3", "DOXOLOGY 19:3", "ALLELUIA 19:4", "AMEN 19:4", "new voice at 19:5 (verse after)"],
    "\n".join([
        f"SBLGNT reads {S(19, 3, 0, 3)} at 19:3 per Rev_sbl.txt (EXTRACTED).",
        f"WEB renders that line as {WQ(19, 3, 'A second said')}, and whether a second voice or a second saying is meant stays open (INFERRED).",
        f"At 19:4 SBLGNT reads {S(19, 4, 0, 7)} per Rev_sbl.txt (EXTRACTED).",
        "There is no RP pilcrow at 19:5 in pmarks_Rev.json (EXTRACTED).",
        "Nothing is concluded from the lack of a pilcrow at a chapter's opening verse, whose cause is UNAVAILABLE (UNAVAILABLE).",
    ]), 0)

# ---------------------------------------------------------------- W8-011 19:5-19:8
row((19, 5), (19, 8), 31, "hymn", "medium_low", "call to praise from the throne and the multitude's hymn",
    [f"On the near side of the opening edge, 19:4 ends with the elders' response {Q(19, 4, 20, 23)} (INFERRED).",
     f"Across the edge, 19:5 opens with a narrative verb and a new subject, {Q(19, 5, 0, 7)}, and the call is {Q(19, 5, 7, 11)} (INFERRED).",
     f"At 19:6 the seer hears the answer, {Q(19, 6, 0, 6)}, listed as AUDITION at 19:6 in rev_device_inventory.json (EXTRACTED).",
     f"The answer opens {Q(19, 6, 17, 18)} (INFERRED).",
     "m_w8.py finds the first-person plural possessive at 19:1, 19:5 and 19:6 within 19:1-19:8 (MEASURED).",
     f"The hymn gives its ground, {Q(19, 7, 8, 14)}, and 19:8 adds {Q(19, 8, 0, 3)}, the KAI_EDOTHE of rev_device_inventory.json, with the gloss {Q(19, 8, 9, 17)} (EXTRACTED).",
     f"On the far side of the closing edge, 19:9 has a change of addressee, speech now directed to the seer with {Q(19, 9, 0, 4)}, a narrative verb of speaking (INFERRED)."],
    [f"rp:Rev.19.4 [WARRANT-onset:far] the elders' response \u201c{g(19, 4, 20, 23)}\u201d ends the first exchange (INFERRED)",
     f"rp:Rev.19.5 [WARRANT-onset:near] a new voice with a narrative verb \u201c{g(19, 5, 0, 7)}\u201d per Rev_rp.txt (EXTRACTED)",
     f"rp:Rev.19.8 [WARRANT-close:near] KAI_EDOTHE \u201c{g(19, 8, 0, 3)}\u201d with its gloss ends the hymn, per rev_device_inventory.json (EXTRACTED)",
     f"rp:Rev.19.9 [WARRANT-close:far] speech turned to the seer \u201c{g(19, 9, 0, 4)}\u201d (INFERRED)"],
    ["m_w8.py finds that WEB closes its quotation at the end of 19:7 in Rev_web_clean.txt (MEASURED).",
     "The strongest rival ends the hymn there and gives 19:8 to the narrator, but 19:8 cannot stand as a row of its own and belongs with the hymn it glosses (INFERRED).",
     "A second rival joins 19:5-19:8 to 19:1-19:4 as one throne scene (INFERRED)."],
    ["AUDITION 19:6", "ALLELUIA 19:6", "PANTOKRATOR_TITLE 19:6 (SBLGNT only)", "KAI_EDOTHE 19:8", "change of addressee at 19:9 (verse after)"],
    "\n".join([
        f"At 19:5 SBLGNT reads {S(19, 5, 7, 11)} where RP reads {Q(19, 5, 7, 11)}, per Rev_sbl.txt (EXTRACTED).",
        "RP's grammar is quoted as printed and nothing in it is corrected (INFERRED).",
        "The speech has two possible endings, at 19:7/19:8 or at 19:8/19:9, and the row takes the later one (INFERRED).",
        "pmarks_Rev.json has no RP pilcrow at 19:5 or 19:9 (EXTRACTED).",
    ]), 1)

# ---------------------------------------------------------------- W8-012 19:9-19:10
row((19, 9), (19, 10), 31, "audition", "medium_low", "dictated beatitude and refused worship",
    [f"On the near side of the opening edge, 19:8 ends the hymn with its gloss {Q(19, 8, 9, 17)} (INFERRED).",
     f"Across the edge, 19:9 opens with a speech formula that names no speaker, {Q(19, 9, 0, 4)}, so what follows is reported hearing with no vision formula governing it (INFERRED).",
     f"The dictated saying is {Q(19, 9, 4, 13)}, listed as BEATITUDE with GRAPSON at 19:9 in rev_device_inventory.json (EXTRACTED).",
     f"A second formula follows, {Q(19, 9, 14, 24)} (INFERRED).",
     f"The seer's response is narrated, {Q(19, 10, 0, 6)}, and the speaker refuses it, {Q(19, 10, 8, 13)}, calls himself {Q(19, 10, 13, 16)}, and redirects it, {Q(19, 10, 25, 28)} (INFERRED).",
     f"On the far side of the closing edge, 19:11 opens a new seeing with {Q(19, 11, 0, 4)}, the VISION of rev_device_inventory.json (EXTRACTED).",
     "RP pilcrow at 19:11 per pmarks_Rev.json, the verse after this row (EXTRACTED)."],
    [f"rp:Rev.19.8 [WARRANT-onset:far] the hymn ends on its gloss \u201c{g(19, 8, 9, 17)}\u201d (INFERRED)",
     f"rp:Rev.19.9 [WARRANT-onset:near] a speech formula with no named speaker \u201c{g(19, 9, 0, 4)}\u201d turns the address to the seer (INFERRED)",
     f"rp:Rev.19.10 [WARRANT-close:near] the redirected worship \u201c{g(19, 10, 25, 28)}\u201d ends the exchange (INFERRED)",
     f"rp:Rev.19.11 [WARRANT-close:far] VISION \u201c{g(19, 11, 0, 4)}\u201d opens a new seeing, per rev_device_inventory.json (EXTRACTED)"],
    ["The strongest rival joins 19:9-19:10 to the hymn of 19:5-19:8 and reads the unnamed speaker of 19:9 as the voice from the throne (INFERRED).",
     "It is not taken because the address turns to the seer at 19:9 and the exchange that follows concerns the seer's own act, not the praise (INFERRED).",
     "A second rival opens a row at the second formula of 19:9, but that falls inside a verse (INFERRED)."],
    ["BEATITUDE 19:9", "GRAPSON 19:9", "speech formula without named speaker 19:9", "first-person self-naming 19:10", "VISION 19:11 (verse after)", "RP pilcrow 19:11 (verse after)"],
    "\n".join([
        "Speaker: contested (the angel or Jesus) (INFERRED).",
        f"Signal: {Q(19, 9, 0, 4)} and the self-naming {Q(19, 10, 13, 16)}, from Rev_rp.txt (EXTRACTED).",
        "m_w8.py finds no angel named in 19:1-19:10, while chapters 17 and 18 name one at 17:1, 17:7, 18:1 and 18:21 (MEASURED).",
        "m_w8.py finds the command to write at 1:11, 1:19, 2:1, 2:8, 2:12, 2:18, 3:1, 3:7, 3:14, 14:13, 19:9 and 21:5, and the refusal with the fellow-servant clause only at 19:10 and 22:9, beside the angel named at 22:8 (MEASURED).",
        "The command to write points toward the risen speaker of the opening chapters, and the refusal with its self-naming points toward an angel, so the speaker stays contested (INFERRED).",
        "The words of Jesus were weighed for a red-letter layer, and none is marked because the speaker is contested (INFERRED).",
    ]), 2, wj=True)

assert len(rows) == 12
with OUT.open("w", encoding="utf-8", newline="\n") as fh:
    for r_ in rows:
        fh.write(json.dumps(r_, ensure_ascii=False) + "\n")
print("rows", len(rows), "->", OUT.name)
# pilcrow disclosure set and sign coverage report (for self-check only)
for r_ in rows:
    a = tuple(int(n) for n in r_["span"].split("-")[0].split(".")[1:])
    b = tuple(int(n) for n in r_["span"].split("-")[1].split(".")[1:])
    vs = verses(a, b)
    st = [x for x in vs if x in STARTS]
    print(r_["decision_id"], r_["span"], "signs", cvs(signlist(a, b)) if signlist(a, b) else "-", "pilcrow-starts", st)
