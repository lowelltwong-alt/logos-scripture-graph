"""Generate W2 rows (Rev 2:1-3:22). Greek is sliced by token index from rev_lib's witnesses, never typed.
usage: python -B gen_w2_rows.py [--show]   writes work/W2_rows.copy.jsonl"""
import json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
REV = SP / "Rev"
sys.path.insert(0, str(REV / "tools"))
import rev_lib as R  # noqa: E402

W = Path(__file__).resolve().parent
WIT = R.load_witnesses()
RP, SBL, WEB = WIT["rp"], WIT["sbl"], WIT["web"]
PM = json.loads((REV / "pmarks_Rev.json").read_text(encoding="utf-8"))
DINV = json.loads((REV / "rev_device_inventory.json").read_text(encoding="utf-8"))
DEPS = json.loads((REV / "rev_web_departures.v1.json").read_text(encoding="utf-8"))
ATTR_G, ATTR_E = DINV["attribution"]["greek"], DINV["attribution"]["english"]
DEP227 = [d["disclosure_line"] for d in DEPS["departure_list"] if d["ref"] == "Rev.2.27"][0]

TRAIL = " ,.\u00b7\u0387;\u037e:"


def cvk(s):
    c, v = s.split(".")[1:]
    return int(c), int(v)


STARTS = {cvk(x) for x in PM["rp_paragraph_starts"]}
MIDS = {cvk(k): v for k, v in PM["rp_paragraph_midverse_offsets"].items()}
SIGNS = {cvk(x) for x in PM["sbl_variant_sites"]}
FN = PM["web_footnote_verses"]
FNV = {cvk(x) for x in (FN.keys() if isinstance(FN, dict) else FN)}


def tslice(text, i, j):
    sp = [(m.start(), m.end()) for m in re.finditer(r"\S+", text)]
    s = text[sp[i][0]:sp[j][1]].rstrip(TRAIL)
    assert s and s in text
    return s


SL = {  # name: (witness, c, v, first token, last token)
    "c117": ("rp", 1, 17, 18, 20), "c119": ("rp", 1, 19, 0, 3), "c120": ("rp", 1, 20, 0, 1),
    "com21": ("rp", 2, 1, 0, 6), "tl21": ("rp", 2, 1, 7, 8), "oida22": ("rp", 2, 2, 0, 0),
    "alla24": ("rp", 2, 4, 0, 3), "rep25": ("rp", 2, 5, 5, 5), "come25": ("rp", 2, 5, 14, 16),
    "hear27": ("rp", 2, 7, 0, 3), "vic27": ("rp", 2, 7, 10, 11),
    "com28": ("rp", 2, 8, 0, 7), "tl28": ("rp", 2, 8, 8, 9), "oida29": ("rp", 2, 9, 0, 0),
    "hear211": ("rp", 2, 11, 0, 3), "vic211": ("rp", 2, 11, 10, 11),
    "com212": ("rp", 2, 12, 0, 7), "tl212": ("rp", 2, 12, 8, 9), "oida213": ("rp", 2, 13, 0, 0),
    "alla214": ("rp", 2, 14, 0, 3), "alla214s": ("sbl", 2, 14, 0, 3), "rep216": ("rp", 2, 16, 0, 0),
    "hear217": ("rp", 2, 17, 0, 3), "vic217": ("rp", 2, 17, 10, 11),
    "com218": ("rp", 2, 18, 0, 7), "tl218": ("rp", 2, 18, 8, 9), "oida219": ("rp", 2, 19, 0, 0),
    "alla220": ("rp", 2, 20, 0, 3), "alla220s": ("sbl", 2, 20, 0, 3),
    "kn223": ("rp", 2, 23, 7, 11), "dos223": ("rp", 2, 23, 20, 27),
    "leg224": ("rp", 2, 24, 0, 2), "rest224": ("rp", 2, 24, 3, 7),
    "until225": ("rp", 2, 25, 4, 7), "vic226": ("rp", 2, 26, 0, 2), "end226": ("rp", 2, 26, 6, 7),
    "ves227": ("rp", 2, 27, 6, 11), "as227": ("rp", 2, 27, 12, 18),
    "ves227s": ("sbl", 2, 27, 9, 11), "as228s": ("sbl", 2, 28, 0, 6),
    "hear229": ("rp", 2, 29, 0, 3),
    "com31": ("rp", 3, 1, 0, 7), "tl31": ("rp", 3, 1, 8, 9), "oida31": ("rp", 3, 1, 21, 24),
    "rep33": ("rp", 3, 3, 9, 9), "vic35": ("rp", 3, 5, 0, 1), "hear36": ("rp", 3, 6, 0, 3),
    "com37": ("rp", 3, 7, 0, 7), "tl37": ("rp", 3, 7, 8, 9), "oida38": ("rp", 3, 8, 0, 0),
    "come311": ("rp", 3, 11, 0, 1), "vic312": ("rp", 3, 12, 0, 1), "hear313": ("rp", 3, 13, 0, 3),
    "com314": ("rp", 3, 14, 0, 7), "tl314": ("rp", 3, 14, 8, 9), "amen314": ("rp", 3, 14, 10, 11),
    "oida315": ("rp", 3, 15, 0, 0), "ego319": ("rp", 3, 19, 0, 3), "rep319": ("rp", 3, 19, 10, 10),
    "idou320": ("rp", 3, 20, 0, 0), "ean320": ("rp", 3, 20, 7, 8),
    "vic321": ("rp", 3, 21, 0, 1), "hear322": ("rp", 3, 22, 0, 3), "meta41": ("rp", 4, 1, 0, 2),
}
GK = {}
for k, (w, c, v, i, j) in SL.items():
    GK[k] = tslice((RP if w == "rp" else SBL)[(c, v)], i, j)


def g(k):  # bare Greek (refs entries bind to their own ref)
    return GK[k]


def Q(k):  # Greek with its witness ref right after it
    w, c, v = SL[k][:3]
    return "%s (%s:Rev.%d.%d)" % (GK[k], w, c, v)


def EQ(c, v, phrase):
    assert R.web_quote_found(phrase, [WEB[(c, v)]]), (c, v, phrase)
    return "\u201c%s\u201d (web:Rev.%d.%d)" % (phrase, c, v)


def X(f):
    return "per %s (EXTRACTED)" % f


INV, STRAT, PMF = X("rev_device_inventory.json"), X("book_strategy_Rev.md"), X("pmarks_Rev.json")
LAST = R.LAST_VERSE
ORDER = [(c, v) for c in sorted(LAST) for v in range(1, LAST[c] + 1)]


def b(x):
    return "%d:%d" % x


def verses(s, e):
    return ORDER[ORDER.index(s):ORDER.index(e) + 1]


def mark_notes(s, e):
    vs = verses(s, e)
    nxt = ORDER[ORDER.index(e) + 1]
    prv = ORDER[ORDER.index(s) - 1]
    out = []
    for x in vs:
        if x in STARTS:
            out.append("RP pilcrow at %s, verse-start, %s." % (b(x), PMF))
            out.append("That mark agrees with the seam the formulas set before %s and decides nothing alone (INFERRED)." % b(x)
                       if x == s else "That interior mark is disclosed and opens no row here (INFERRED).")
        elif x == s:
            out.append(("No verse-start pilcrow at %s, %s." if x in MIDS else "No RP pilcrow at %s, %s.") % (b(x), PMF))
            if x[1] == 1:
                out.append("Nothing is concluded from that absence at a chapter's first verse, its cause being (UNAVAILABLE).")
            else:
                out.append("That absence neither supports nor weakens the seam (INFERRED).")
        if x in MIDS:
            out.append("RP pilcrow at %s, mid-verse at recorded offset %d, before the TADE_LEGEI words, %s."
                       % (b(x), MIDS[x][0], PMF))
            out.append("That interior mark sets the commission apart from the speech it introduces and opens no row (INFERRED).")
    if nxt in STARTS:
        out.append("RP pilcrow at %s, verse-start, on the verse after this row, %s." % (b(nxt), PMF))
        out.append("It agrees with the closing seam and decides nothing alone (INFERRED).")
    elif nxt in MIDS:
        out.append("No verse-start pilcrow at %s, the verse after this row, %s." % (b(nxt), PMF))
        out.append("Nothing is concluded from that absence at a chapter's first verse, its cause being (UNAVAILABLE).")
    else:
        out.append("No RP pilcrow at %s, the verse after this row, %s." % (b(nxt), PMF))
        if nxt[1] == 1:
            out.append("Nothing is concluded from that absence at a chapter's first verse, its cause being (UNAVAILABLE).")
        else:
            out.append("That absence neither supports nor weakens the seam (INFERRED).")
    if s == (2, 1):
        assert prv not in STARTS and prv not in MIDS
        out.append("No RP pilcrow at %s, the verse before this row, %s." % (b(prv), PMF))
    sg = [x for x in vs if x in SIGNS]
    assert sg, (s, e)
    out.append("SBLGNT sign verses in this span: %s, %s." % (", ".join(b(x) for x in sg), PMF))
    fn = [x for x in vs if x in FNV]
    if fn:
        out.append("WEB footnote markers stand at %s and are not words of the text, %s." % (", ".join(b(x) for x in fn), PMF))
    out.append("WEB paragraphing, footnote sites and quotation marks are never evidence for these seams, %s." % STRAT)
    return out


COMMON_TAIL = ["WEB carries no words-of-Jesus markup, 0 wj markers counted in Rev_web_clean.txt (MEASURED) by dump3.py.",
               ATTR_G, ATTR_E]


def register(first, opened_at=None):
    if opened_at:
        return ["Series register, Proclamations line: this row continues the proclamation opened at %s, a listed "
                "LETTER_OPENING verse, %s." % (opened_at, STRAT),
                "The text gives the proclamation no ordinal (INFERRED)."]
    return ["Series register, Proclamations line: the opening verse %s stands in the LETTER_OPENING list, %s." % (first, STRAT),
            "The text gives the proclamation no ordinal (INFERRED)."]


def web_note(s, e):
    return "web:Rev.%d.%d-Rev.%d.%d [DISCLOSURE-note] the marks, signs and footnotes of the span are disclosed in device_notes, %s" % (s + e + (PMF,))


ROWS = []

# ---------- W2-001  2:1-2:7 ----------
ROWS.append(dict(
    span=((2, 1), (2, 7)), parent="P04 (To the assembly in Ephesus)", conf="medium", frontier=True,
    lit="prophetic proclamation to one assembly, in letter form",
    rationale=[
        "Onset near side: 2:1 opens with the commission %s, then %s, the LETTER_OPENING and TADE_LEGEI pair, %s." % (Q("com21"), Q("tl21"), INV),
        "Onset far side: 1:20 ends the explanation that begins with %s (INFERRED)." % Q("c120"),
        "That explanation belongs to the speech opened by %s (INFERRED)." % Q("c117"),
        "No narrative verb stands between that speech's opening and 4:1, %s." % STRAT,
        "So this seam rests on the commission formula of 2:1 alone, inside continuous speech, and the strategy lists 1:20/2:1 as a low-confidence region with medium expected, %s." % STRAT,
        "Close near side: 2:7 carries the hearing formula %s and the victor promise %s, the HEARING and VICTOR families, %s." % (Q("hear27"), Q("vic27"), INV),
        "Close far side: 2:8 opens the next proclamation with %s and %s, %s." % (Q("com28"), Q("tl28"), INV),
        "Seven verses make one unit, inside the four-to-seven range the granularity guidance gives one proclamation, %s." % STRAT,
    ],
    alt=[
        "The strongest rival denies the 1:20/2:1 seam and joins this proclamation to the speech already running in 1:17-1:20, which has no narrative verb before it (INFERRED).",
        "Its best warrant is the writing command %s (INFERRED)." % Q("c119"),
        "Rejected because 2:1 names one assembly and opens with its own commission and TADE_LEGEI words, while 1:17-1:20 interpret the vision of stars and lampstands, and the parent plan fixes this seam, %s." % STRAT,
        "A second rival splits inside the proclamation at 2:3/2:4, where ALLA_ECHO turns from praise to charge, %s." % INV,
        "The turn reads %s (INFERRED)." % Q("alla24"),
        "Rejected because the charge and the call to repent in 2:5 answer the praise of 2:2-2:3 as one argument (INFERRED).",
    ],
    refs=[
        "rp:Rev.2.1 [WARRANT-onset:near] LETTER_OPENING commission %s, then TADE_LEGEI %s, %s" % (g("com21"), g("tl21"), INV),
        "rp:Rev.1.20 [WARRANT-onset:far] the explanation opened by %s ends inside the speech begun at 1:17 (INFERRED)" % g("c120"),
        "rp:Rev.2.7 [WARRANT-close:near] HEARING %s with VICTOR %s, %s" % (g("hear27"), g("vic27"), INV),
        "rp:Rev.2.8 [WARRANT-close:far] LETTER_OPENING commission %s opens the next proclamation, %s" % (g("com28"), INV),
        "rp:Rev.2.2 [DISCLOSURE-device] OIDA %s opens the praise, %s" % (g("oida22"), INV),
        "rp:Rev.2.4 [DISCLOSURE-device] ALLA_ECHO %s turns to the charge, %s" % (g("alla24"), INV),
        "rp:Rev.2.5 [DISCLOSURE-device] REPENT %s and COMING_SOON %s inside the charge, %s" % (g("rep25"), g("come25"), INV),
        "rp:Rev.1.17-Rev.1.20 [WARRANT-rival:merge] 1.20/2.1 joining the speech that runs from 1:17 with no narrative verb (INFERRED)",
        "rp:Rev.1.19 [DISCLOSURE-note] the writing command of the rival is GRAPSON, %s" % INV,
        "rp:Rev.2.4 [WARRANT-rival:near] 2.3/2.4 ALLA_ECHO turn, rejected as splitting one argument (INFERRED)",
        web_note((2, 1), (2, 7)),
    ],
    extra=[], register=register("2:1"),
    signals=["LETTER_OPENING 2:1", "LETTER_COMMISSION 2:1", "TADE_LEGEI 2:1", "GRAPSON 2:1", "OIDA 2:2",
             "ALLA_ECHO 2:4", "REPENT 2:5", "COMING_SOON 2:5", "VICTOR 2:7", "HEARING 2:7",
             "GRAPSON 1:19 (rival side)", "RP pilcrow mid-verse 2:1", "RP pilcrow verse-start 2:8 (next verse)",
             "SBLGNT signs 2:1 2:2 2:3 2:5 2:7", "WEB footnote 2:3"],
))

# ---------- W2-002  2:8-2:11 ----------
ROWS.append(dict(
    span=((2, 8), (2, 11)), parent="P05 (To the assembly in Smyrna)", conf="high", frontier=False,
    lit="prophetic proclamation to one assembly, in letter form",
    rationale=[
        "Onset near side: 2:8 opens with the commission %s, then %s, the LETTER_OPENING and TADE_LEGEI pair, %s." % (Q("com28"), Q("tl28"), INV),
        "Onset far side: 2:7 ends the prior proclamation with the hearing formula %s, %s." % (Q("hear27"), INV),
        "Close near side: 2:11 carries %s and %s, HEARING with VICTOR, %s." % (Q("hear211"), Q("vic211"), INV),
        "Close far side: 2:12 opens with the commission %s, %s." % (Q("com212"), INV),
        "Both edges carry the full formula on both sides, and four verses make one unit within the four-to-seven range for a proclamation, %s." % STRAT,
    ],
    alt=[
        "The strongest rival splits at 2:9/2:10, where the speech turns from what the speaker knows of the assembly to commands about coming suffering (INFERRED).",
        "Rejected because each half would hold two verses, under the three-to-nine range the granularity guidance gives most rows, %s." % STRAT,
        "No inventory family stands at the head of 2:10, %s." % INV,
    ],
    refs=[
        "rp:Rev.2.8 [WARRANT-onset:near] LETTER_OPENING commission %s, then TADE_LEGEI %s, %s" % (g("com28"), g("tl28"), INV),
        "rp:Rev.2.7 [WARRANT-onset:far] HEARING %s closes the prior proclamation, %s" % (g("hear27"), INV),
        "rp:Rev.2.11 [WARRANT-close:near] HEARING %s with VICTOR %s, %s" % (g("hear211"), g("vic211"), INV),
        "rp:Rev.2.12 [WARRANT-close:far] LETTER_OPENING commission %s, %s" % (g("com212"), INV),
        "rp:Rev.2.9 [DISCLOSURE-device] OIDA %s, %s" % (g("oida29"), INV),
        "rp:Rev.2.10 [WARRANT-rival:near] 2.9/2.10 split before the commands, rejected for two-verse halves (INFERRED)",
        web_note((2, 8), (2, 11)),
    ],
    extra=[], register=register("2:8"),
    signals=["LETTER_OPENING 2:8", "LETTER_COMMISSION 2:8", "TADE_LEGEI 2:8", "GRAPSON 2:8", "OIDA 2:9",
             "VICTOR 2:11", "HEARING 2:11", "HEARING 2:7 (far side)", "RP pilcrow verse-start 2:8",
             "RP pilcrow mid-verse 2:8", "RP pilcrow verse-start 2:12 (next verse)", "SBLGNT signs 2:8 2:9 2:10"],
))

# ---------- W2-003  2:12-2:17 ----------
ROWS.append(dict(
    span=((2, 12), (2, 17)), parent="P06 (To the assembly in Pergamum)", conf="high", frontier=False,
    lit="prophetic proclamation to one assembly, in letter form",
    rationale=[
        "Onset near side: 2:12 opens with the commission %s, then %s, the LETTER_OPENING and TADE_LEGEI pair, %s." % (Q("com212"), Q("tl212"), INV),
        "Onset far side: 2:11 ends the prior proclamation with %s, %s." % (Q("hear211"), INV),
        "Close near side: 2:17 carries %s and %s, HEARING with VICTOR, %s." % (Q("hear217"), Q("vic217"), INV),
        "Close far side: 2:18 opens with the commission %s, %s." % (Q("com218"), INV),
        "Six verses make one unit within the four-to-seven range for a proclamation, %s." % STRAT,
    ],
    alt=[
        "The strongest rival splits at 2:13/2:14, where ALLA_ECHO turns from praise to charge, %s." % INV,
        "The turn reads %s, which SBLGNT prints as %s, per Rev_rp.txt and Rev_sbl.txt (EXTRACTED)." % (Q("alla214"), Q("alla214s")),
        "Rejected because the charge leads straight into %s, the call that answers it, so the halves would split one argument (INFERRED)." % Q("rep216"),
    ],
    refs=[
        "rp:Rev.2.12 [WARRANT-onset:near] LETTER_OPENING commission %s, then TADE_LEGEI %s, %s" % (g("com212"), g("tl212"), INV),
        "rp:Rev.2.11 [WARRANT-onset:far] HEARING %s closes the prior proclamation, %s" % (g("hear211"), INV),
        "rp:Rev.2.17 [WARRANT-close:near] HEARING %s with VICTOR %s, %s" % (g("hear217"), g("vic217"), INV),
        "rp:Rev.2.18 [WARRANT-close:far] LETTER_OPENING commission %s, %s" % (g("com218"), INV),
        "rp:Rev.2.13 [DISCLOSURE-device] OIDA %s, %s" % (g("oida213"), INV),
        "rp:Rev.2.14 [DISCLOSURE-device] ALLA_ECHO %s, %s" % (g("alla214"), INV),
        "sbl:Rev.2.14 [DISCLOSURE-note] SBLGNT reads %s at the ALLA_ECHO turn, %s" % (g("alla214s"), X("Rev_sbl.txt")),
        "rp:Rev.2.16 [DISCLOSURE-device] REPENT %s, %s" % (g("rep216"), INV),
        "rp:Rev.2.14 [WARRANT-rival:near] 2.13/2.14 ALLA_ECHO turn, rejected as splitting one argument (INFERRED)",
        web_note((2, 12), (2, 17)),
    ],
    extra=[], register=register("2:12"),
    signals=["LETTER_OPENING 2:12", "LETTER_COMMISSION 2:12", "TADE_LEGEI 2:12", "GRAPSON 2:12", "OIDA 2:13",
             "ALLA_ECHO 2:14", "REPENT 2:16", "VICTOR 2:17", "HEARING 2:17", "RP pilcrow verse-start 2:12",
             "RP pilcrow mid-verse 2:12", "RP pilcrow verse-start 2:18 (next verse)",
             "SBLGNT signs 2:13 2:14 2:15 2:17", "WEB footnotes 2:15 2:17"],
))

# ---------- W2-004  2:18-2:23 ----------
ROWS.append(dict(
    span=((2, 18), (2, 23)), parent="P07 (To the assembly in Thyatira)", conf="medium", frontier=True,
    lit="prophetic proclamation to one assembly, in letter form (first part)",
    rationale=[
        "Onset near side: 2:18 opens with the commission %s, then %s, the LETTER_OPENING and TADE_LEGEI pair, %s." % (Q("com218"), Q("tl218"), INV),
        "Onset far side: 2:17 ends the prior proclamation with %s, %s." % (Q("hear217"), INV),
        "Close near side: 2:23 rounds off the judgment section with %s and %s (INFERRED)." % (Q("kn223"), Q("dos223")),
        "Close far side: 2:24 turns with %s to new addressees, %s (INFERRED)." % (Q("leg224"), Q("rest224")),
        "That change of addressee stands inside a speech that goes on to 2:29, so it ends no speech and marks a part of the proclamation (INFERRED).",
        "The proclamation runs twelve verses, above the nine-verse ceiling, and the granularity guidance lets the two longest proclamations take up to three rows, %s." % STRAT,
        "Two rows are taken here, and this internal seam is a question for the end review (INFERRED).",
    ],
    alt=[
        "The strongest rival keeps all twelve verses as one row, closed by the hearing formula at 2:29, %s." % INV,
        "Rejected because twelve verses exceed the nine-verse guidance and 2:24 carries a clear change of addressee (INFERRED).",
        "A second rival ends this row at 2:25 and opens the next at the VICTOR formula of 2:26, %s." % INV,
        "Rejected because %s and %s bind the charge to its promise across that verse line (INFERRED)." % (Q("until225"), Q("end226")),
        "A third rival splits at 2:19/2:20 at the ALLA_ECHO turn, rejected because the charge runs on to the judgment of 2:23 (INFERRED).",
    ],
    refs=[
        "rp:Rev.2.18 [WARRANT-onset:near] LETTER_OPENING commission %s, then TADE_LEGEI %s, %s" % (g("com218"), g("tl218"), INV),
        "rp:Rev.2.17 [WARRANT-onset:far] HEARING %s closes the prior proclamation, %s" % (g("hear217"), INV),
        "rp:Rev.2.23 [WARRANT-close:near] the judgment section ends with %s (INFERRED)" % g("dos223"),
        "rp:Rev.2.24 [WARRANT-close:far] speech formula %s turns to new addressees %s (INFERRED)" % (g("leg224"), g("rest224")),
        "rp:Rev.2.19 [DISCLOSURE-device] OIDA %s, %s" % (g("oida219"), INV),
        "rp:Rev.2.20 [DISCLOSURE-device] ALLA_ECHO %s, %s" % (g("alla220"), INV),
        "sbl:Rev.2.20 [DISCLOSURE-note] SBLGNT reads %s at the ALLA_ECHO turn, %s" % (g("alla220s"), X("Rev_sbl.txt")),
        "rp:Rev.2.24-Rev.2.29 [WARRANT-rival:merge] 2.23/2.24 one row for all twelve verses, above the nine-verse guidance, %s" % STRAT,
        "rp:Rev.2.26 [WARRANT-rival:near] 2.25/2.26 VICTOR seam, rejected because the until-phrases bind the two verses (INFERRED)",
        "rp:Rev.2.20 [WARRANT-rival:near] 2.19/2.20 ALLA_ECHO turn, rejected as splitting the charge from its judgment (INFERRED)",
        web_note((2, 18), (2, 23)),
    ],
    extra=["RP and SBLGNT differ at 2:20 and 2:23, and the quoted runs are checked against both witnesses, per pmarks_Rev.json (EXTRACTED)."],
    register=register("2:18"),
    signals=["LETTER_OPENING 2:18", "LETTER_COMMISSION 2:18", "TADE_LEGEI 2:18", "GRAPSON 2:18", "OIDA 2:19",
             "ALLA_ECHO 2:20", "speech formula 2:24 (far side)", "RP pilcrow verse-start 2:18",
             "RP pilcrow mid-verse 2:18", "SBLGNT signs 2:18 2:19 2:20 2:22", "WEB footnote 2:20"],
))

# ---------- W2-005  2:24-2:29 ----------
ROWS.append(dict(
    span=((2, 24), (2, 29)), parent="P07 (To the assembly in Thyatira)", conf="medium", frontier=True,
    lit="prophetic proclamation to one assembly, in letter form (second part)",
    rationale=[
        "Onset near side: 2:24 opens with the speech formula %s and names new addressees, %s (INFERRED)." % (Q("leg224"), Q("rest224")),
        "This first verse belongs to no onset family of the inventory, so the onset rests on that change of addressee inside the continuing speech, %s." % INV,
        "Onset far side: 2:23 closes the judgment section with %s (INFERRED)." % Q("dos223"),
        "Close near side: 2:29 carries %s, the HEARING formula, %s." % (Q("hear229"), INV),
        "Close far side: 3:1 opens the next proclamation with %s and %s, %s." % (Q("com31"), Q("tl31"), INV),
        "Inside the row, %s and %s tie the charge to the promise that follows it (INFERRED)." % (Q("until225"), Q("end226")),
        "The VICTOR formula %s opens that promise, %s." % (Q("vic226"), INV),
        "The verse line between 2:27 and 2:28 differs between the witnesses, and both verses lie inside this row, so the difference moves no seam (INFERRED).",
        "Six verses make the second of two rows for this twelve-verse proclamation (INFERRED).",
    ],
    alt=[
        "The strongest rival opens this row at 2:26 with the VICTOR formula and leaves 2:24-2:25 with the judgment section, %s." % INV,
        "Rejected because 2:24 addresses a new group and 2:25 gives that group its charge, which 2:26 completes with its until-phrase (INFERRED).",
        "A merge with 2:18-2:23 into one twelve-verse row is the other rival, rejected as above the nine-verse guidance, %s." % STRAT,
    ],
    refs=[
        "rp:Rev.2.24 [WARRANT-onset:near] speech formula %s with new addressees %s (INFERRED)" % (g("leg224"), g("rest224")),
        "rp:Rev.2.23 [WARRANT-onset:far] the judgment section ends with %s (INFERRED)" % g("dos223"),
        "rp:Rev.2.29 [WARRANT-close:near] HEARING %s, %s" % (g("hear229"), INV),
        "rp:Rev.3.1 [WARRANT-close:far] LETTER_OPENING commission %s, %s" % (g("com31"), INV),
        "rp:Rev.2.26 [DISCLOSURE-device] VICTOR %s inside the row, %s" % (g("vic226"), INV),
        "rp:Rev.2.27 [DISCLOSURE-note] RP reads %s, %s" % (g("ves227"), X("Rev_rp.txt")),
        "sbl:Rev.2.27 [DISCLOSURE-note] SBLGNT reads %s at a sign, %s" % (g("ves227s"), X("Rev_sbl.txt")),
        "sbl:Rev.2.28 [DISCLOSURE-note] SBLGNT prints the clause %s at the head of its 2:28, %s" % (g("as228s"), X("Rev_sbl.txt")),
        "rp:Rev.2.18-Rev.2.23 [WARRANT-rival:merge] 2.23/2.24 one twelve-verse row, above the nine-verse guidance, %s" % STRAT,
        "rp:Rev.2.26 [WARRANT-rival:near] 2.25/2.26 VICTOR seam, rejected because the until-phrases bind the two verses (INFERRED)",
        web_note((2, 24), (2, 29)),
    ],
    extra=[
        DEP227, "The departure line above stands %s." % X("rev_web_departures.v1.json"),
        "RP reads %s, and SBLGNT prints %s with its sign, per Rev_rp.txt and Rev_sbl.txt (EXTRACTED)." % (Q("ves227"), Q("ves227s")),
        "RP ends 2:27 with %s, which SBLGNT prints at the head of its 2:28 as %s, per Rev_rp.txt and Rev_sbl.txt (EXTRACTED)." % (Q("as227"), Q("as228s")),
        "The WEB renders the simile with %s, %s." % (EQ(2, 27, "shattering them like clay pots"), X("Rev_web_clean.txt")),
    ],
    register=register("2:24", opened_at="2:18"),
    signals=["speech formula 2:24 (onset)", "VICTOR 2:26", "HEARING 2:29", "LETTER_OPENING 3:1 (far side)",
             "departure 2:27", "SBLGNT sign 2:27", "verse division 2:27/2:28 differs"],
))

# ---------- W2-006  3:1-3:6 ----------
ROWS.append(dict(
    span=((3, 1), (3, 6)), parent="P08 (To the assembly in Sardis)", conf="high", frontier=False,
    lit="prophetic proclamation to one assembly, in letter form",
    rationale=[
        "Onset near side: 3:1 opens with the commission %s, then %s, the LETTER_OPENING and TADE_LEGEI pair, %s." % (Q("com31"), Q("tl31"), INV),
        "Onset far side: 2:29 ends the prior proclamation with %s, %s." % (Q("hear229"), INV),
        "Close near side: 3:6 carries %s, the HEARING formula, %s." % (Q("hear36"), INV),
        "Close far side: 3:7 opens with the commission %s, %s." % (Q("com37"), INV),
        "Inside the row, %s opens the assessment, %s." % (Q("oida31"), INV),
        "The VICTOR promise %s stands before the closing hearing formula, %s." % (Q("vic35"), INV),
        "Six verses make one unit within the four-to-seven range for a proclamation, %s." % STRAT,
    ],
    alt=[
        "The strongest rival splits at 3:3/3:4, where the speech turns from the call to repent to the few in the assembly who are commended (INFERRED).",
        "Rejected because 3:4 still speaks to the same assembly before its VICTOR promise, and three-verse halves would cut the charge from its exception (INFERRED).",
    ],
    refs=[
        "rp:Rev.3.1 [WARRANT-onset:near] LETTER_OPENING commission %s, then TADE_LEGEI %s, %s" % (g("com31"), g("tl31"), INV),
        "rp:Rev.2.29 [WARRANT-onset:far] HEARING %s closes the prior proclamation, %s" % (g("hear229"), INV),
        "rp:Rev.3.6 [WARRANT-close:near] HEARING %s, %s" % (g("hear36"), INV),
        "rp:Rev.3.7 [WARRANT-close:far] LETTER_OPENING commission %s, %s" % (g("com37"), INV),
        "rp:Rev.3.1 [DISCLOSURE-device] OIDA %s, %s" % (g("oida31"), INV),
        "rp:Rev.3.3 [DISCLOSURE-device] REPENT %s, %s" % (g("rep33"), INV),
        "rp:Rev.3.5 [DISCLOSURE-device] VICTOR %s, %s" % (g("vic35"), INV),
        "rp:Rev.3.4 [WARRANT-rival:near] 3.3/3.4 turn to the commended few, rejected as cutting the charge from its exception (INFERRED)",
        web_note((3, 1), (3, 6)),
    ],
    extra=[], register=register("3:1"),
    signals=["LETTER_OPENING 3:1", "LETTER_COMMISSION 3:1", "TADE_LEGEI 3:1", "GRAPSON 3:1", "OIDA 3:1",
             "REPENT 3:3", "VICTOR 3:5", "HEARING 3:6", "RP pilcrow mid-verse 3:1",
             "RP pilcrow verse-start 3:7 (next verse)", "SBLGNT signs 3:2 3:3 3:4 3:5", "WEB footnote 3:2"],
))

# ---------- W2-007  3:7-3:13 ----------
ROWS.append(dict(
    span=((3, 7), (3, 13)), parent="P09 (To the assembly in Philadelphia)", conf="high", frontier=False,
    lit="prophetic proclamation to one assembly, in letter form",
    rationale=[
        "Onset near side: 3:7 opens with the commission %s, then %s, the LETTER_OPENING and TADE_LEGEI pair, %s." % (Q("com37"), Q("tl37"), INV),
        "Onset far side: 3:6 ends the prior proclamation with %s, %s." % (Q("hear36"), INV),
        "Close near side: 3:13 carries %s, the HEARING formula, %s." % (Q("hear313"), INV),
        "Close far side: 3:14 opens with the commission %s, %s." % (Q("com314"), INV),
        "Inside the row, %s opens the assessment, %s." % (Q("oida38"), INV),
        "The VICTOR promise %s stands before the closing hearing formula, %s." % (Q("vic312"), INV),
        "Seven verses make one unit within the four-to-seven range for a proclamation, %s." % STRAT,
    ],
    alt=[
        "The strongest rival splits at 3:10/3:11 at the COMING_SOON formula, %s." % INV,
        "The formula reads %s (INFERRED)." % Q("come311"),
        "Rejected because it leads into the VICTOR promise and the hearing formula of the same proclamation, leaving a three-verse tail with no opening formula (INFERRED).",
    ],
    refs=[
        "rp:Rev.3.7 [WARRANT-onset:near] LETTER_OPENING commission %s, then TADE_LEGEI %s, %s" % (g("com37"), g("tl37"), INV),
        "rp:Rev.3.6 [WARRANT-onset:far] HEARING %s closes the prior proclamation, %s" % (g("hear36"), INV),
        "rp:Rev.3.13 [WARRANT-close:near] HEARING %s, %s" % (g("hear313"), INV),
        "rp:Rev.3.14 [WARRANT-close:far] LETTER_OPENING commission %s, %s" % (g("com314"), INV),
        "rp:Rev.3.8 [DISCLOSURE-device] OIDA %s, %s" % (g("oida38"), INV),
        "rp:Rev.3.11 [DISCLOSURE-device] COMING_SOON %s, %s" % (g("come311"), INV),
        "rp:Rev.3.12 [DISCLOSURE-device] VICTOR %s, %s" % (g("vic312"), INV),
        "rp:Rev.3.11 [WARRANT-rival:near] 3.10/3.11 COMING_SOON seam, rejected for a tail with no opening formula (INFERRED)",
        web_note((3, 7), (3, 13)),
    ],
    extra=[], register=register("3:7"),
    signals=["LETTER_OPENING 3:7", "LETTER_COMMISSION 3:7", "TADE_LEGEI 3:7", "GRAPSON 3:7", "OIDA 3:8",
             "COMING_SOON 3:11", "VICTOR 3:12", "HEARING 3:13", "RP pilcrow verse-start 3:7",
             "RP pilcrow mid-verse 3:7", "RP pilcrow verse-start 3:14 (next verse)", "SBLGNT signs 3:7 3:9 3:12"],
))

# ---------- W2-008  3:14-3:22 ----------
ROWS.append(dict(
    span=((3, 14), (3, 22)), parent="P10 (To the assembly in Laodicea)", conf="medium", frontier=True,
    lit="prophetic proclamation to one assembly, in letter form",
    rationale=[
        "Onset near side: 3:14 opens with the commission %s, then %s, the LETTER_OPENING and TADE_LEGEI pair, %s." % (Q("com314"), Q("tl314"), INV),
        "Later in 3:14 the speaker's self-designation %s carries an AMEN away from the verse head, where it closes nothing (INFERRED)." % Q("amen314"),
        "Onset far side: 3:13 ends the prior proclamation with %s, %s." % (Q("hear313"), INV),
        "Close near side: 3:22 carries %s, the HEARING formula, %s." % (Q("hear322"), INV),
        "The VICTOR promise %s stands before it, %s." % (Q("vic321"), INV),
        "Close far side: 4:1 opens with %s, the VISION_META_TAUTA formula, %s." % (Q("meta41"), INV),
        "The WEB opens 4:1 with %s, %s." % (EQ(4, 1, "After these things I looked"), X("Rev_web_clean.txt")),
        "The strategy records no narrative verb between the start of the speech at 1:17 and 4:1, %s." % STRAT,
        "So the first-person narrative verb of 4:1 is the end signal for that speech (INFERRED).",
        "Nine verses make one unit at the top of the three-to-nine range, and the guidance lets this long proclamation take up to three rows, %s." % STRAT,
        "One row is taken because each interior turn stays inside one argument to one assembly, and that choice is a question for the end review (INFERRED).",
    ],
    alt=[
        "The strongest rival splits at 3:19/3:20, where %s and %s widen the address from the assembly to any hearer (INFERRED)." % (Q("idou320"), Q("ean320")),
        "The WEB has %s there, %s." % (EQ(3, 20, "If anyone hears my voice"), X("Rev_web_clean.txt")),
        "Rejected because 3:20 leads into the VICTOR promise of 3:21 and the hearing formula of 3:22, so a split would leave a three-verse tail with no opening formula (INFERRED).",
        "A second rival splits at 3:18/3:19 before %s (INFERRED)." % Q("ego319"),
        "Rejected because the call to repent that ends 3:19 completes the counsel that 3:18 gives (INFERRED).",
    ],
    refs=[
        "rp:Rev.3.14 [WARRANT-onset:near] LETTER_OPENING commission %s, then TADE_LEGEI %s, %s" % (g("com314"), g("tl314"), INV),
        "rp:Rev.3.13 [WARRANT-onset:far] HEARING %s closes the prior proclamation, %s" % (g("hear313"), INV),
        "rp:Rev.3.22 [WARRANT-close:near] HEARING %s, %s" % (g("hear322"), INV),
        "rp:Rev.4.1 [WARRANT-close:far] VISION_META_TAUTA %s, a first-person narrative verb, %s" % (g("meta41"), INV),
        "rp:Rev.3.14 [DISCLOSURE-device] AMEN %s away from the verse head, %s" % (g("amen314"), INV),
        "rp:Rev.3.15 [DISCLOSURE-device] OIDA %s, %s" % (g("oida315"), INV),
        "rp:Rev.3.19 [DISCLOSURE-device] REPENT %s, %s" % (g("rep319"), INV),
        "rp:Rev.3.21 [DISCLOSURE-device] VICTOR %s, %s" % (g("vic321"), INV),
        "rp:Rev.3.20 [WARRANT-rival:near] 3.19/3.20 widened address, rejected for a tail with no opening formula (INFERRED)",
        "rp:Rev.3.19 [WARRANT-rival:near] 3.18/3.19 rejected because the call to repent completes the counsel (INFERRED)",
        web_note((3, 14), (3, 22)),
    ],
    extra=[], register=register("3:14"),
    signals=["LETTER_OPENING 3:14", "LETTER_COMMISSION 3:14", "TADE_LEGEI 3:14", "GRAPSON 3:14", "AMEN 3:14 (not at head)",
             "OIDA 3:15", "REPENT 3:19", "VICTOR 3:21", "HEARING 3:22", "VISION_META_TAUTA 4:1 (far side)",
             "RP pilcrow verse-start 3:14", "RP pilcrow mid-verse 3:14",
             "SBLGNT signs 3:14 3:16 3:17 3:18 3:19 3:20", "WEB footnote 3:14"],
))

CLAUSE = re.compile(r"(?<=[.;])\s+|\n")
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
MASK = [ATTR_G, ATTR_E, DEP227]


def build():
    out = []
    for n, d in enumerate(ROWS, 1):
        s, e = d["span"]
        notes = mark_notes(s, e) + d["register"] + d["extra"] + COMMON_TAIL
        r = {
            "decision_id": "W2-%03d" % n, "book": "Rev", "model_id": "M8_fable", "chunk_index_in_book": n,
            "span": "Rev.%d.%d-Rev.%d.%d" % (s + e),
            "boundary_rationale": " ".join(d["rationale"]),
            "boundary_evidence_refs": d["refs"],
            "strongest_rejected_alternative": " ".join(d["alt"]),
            "literature_type_guess": d["lit"], "confidence": d["conf"],
            "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": True,
            "frontier_flag_considered": d["frontier"], "non_authorizing": True, "review_status": "pending",
            "parent_collection": d["parent"], "unit_type": "proclamation", "writer_part": "W2",
            "writer_decision_id": "W2-%03d" % n, "writer_attempt_id": "rev_writer_W2_a1",
            "observed_substrate_signals": d["signals"],
            "device_notes": "\n".join(notes), "language": "G",
        }
        # own checks: tier per sentence; Greek byte-exact in one verse
        for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
            t = r[f]
            for m in MASK:
                t = t.replace(m, " ")
            for sen in CLAUSE.split(t):
                if sen.strip(" .;") and not TIER.search(sen):
                    raise SystemExit("untiered %s %s: %r" % (r["decision_id"], f, sen[:80]))
        for ent in r["boundary_evidence_refs"]:
            if not TIER.search(ent):
                raise SystemExit("untiered ref %s: %r" % (r["decision_id"], ent[:80]))
        out.append(r)
    return out


if __name__ == "__main__":
    rows = build()
    if "--show" in sys.argv:
        for k in SL:
            print(k, "|", GK[k])
    p = W / "W2_rows.copy.jsonl"
    with open(p, "w", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("wrote", p, len(rows))
