"""Generate W10 rows (rev_writer_W10_a1#e1). Every Greek string is sliced by word index from Rev_rp.txt / Rev_sbl.txt
through rev_lib and asserted to be a byte substring of its verse. Writes only work/W10_rows.work.jsonl."""
import json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
BK = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev")
sys.path.insert(0, str(BK / "tools"))
import rev_lib as R
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W10\work")
W = R.load_witnesses()
WIT = {"rp": W["rp"], "sbl": W["sbl"]}
pm = R.load_pmarks()
dinv = json.loads((BK / "rev_device_inventory.json").read_text(encoding="utf-8"))
ATTR_G, ATTR_E = dinv["attribution"]["greek"], dinv["attribution"]["english"]
strat = (BK / "book_strategy_Rev.md").read_text(encoding="utf-8")
m = re.search(r"every row names its speaker as one of: (.+?)\. It quotes", strat)
SPK = [re.sub(r"^or ", "", re.sub(r"\s*\([^)]*\)", "", s)).strip() for s in m.group(1).split(", ")]
HEARERS = [s for s in SPK if s.startswith("the hearers")][0]
SPIRIT = [s for s in SPK if s.startswith("the Spirit")][0]
STRIP = " ,.·;·-"

def sl(face, c, v, i, j):
    words = WIT[face][(c, v)].split(" ")
    t = " ".join(words[i:j]).strip(STRIP)
    assert t and t in WIT[face][(c, v)], (face, c, v, i, j, t)
    return t

def T(face, c, v, i, j):          # quotation only (refs entries: the entry's own ref binds it)
    return "\u201c%s\u201d" % sl(face, c, v, i, j)

def Q(face, c, v, i, j):          # quotation with its binding ref
    return "\u201c%s\u201d (%s:Rev.%d.%d)" % (sl(face, c, v, i, j), face, c, v)

k = lambda r: tuple(int(n) for n in r.split(".")[1:])
SIGNS = {k(r) for r in pm["sbl_variant_sites"]}
DIFF = {k(r) for r in pm["rp_sbl_differences"]}
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
def vs(a, b):
    return [x for x in order if a <= x <= b]
def lst(xs, conj=None):
    s = ["%d:%d" % x for x in xs]
    if conj and len(s) > 1:
        return ", ".join(s[:-1]) + " " + conj + " " + s[-1]
    return ", ".join(s)
def signs_sentence(a, b):
    xs = [x for x in vs(a, b) if x in SIGNS]
    return "SBLGNT sign verses in this span (pmarks_Rev.json): %s (EXTRACTED)." % lst(xs) if xs else None
def diff_sentence(a, b, lead="RP and SBLGNT wording differs at %s in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED)."):
    xs = [x for x in vs(a, b) if x in DIFF]
    return lead % lst(xs, "and") if xs else None
ATTR = "%s. %s." % (ATTR_G, ATTR_E)
NOWJ = "No words-of-Jesus layer is staged (WJ_SPACE_VERSES is empty in rev_lib.py), so the speakers are named from the Greek signals alone (EXTRACTED)."

def J(*parts):
    return " ".join(p for p in parts if p)

P36 = "P36 (The bride city shown)"
P37 = "P37 (The words confirmed and the angel's refusal (transition))"
P38 = "P38 (The closing sayings and the grace)"
rows = []

def row(span, parent, unit, conf, rat, refs, sra, notes, signals, lit, wj, frontier):
    a, b = span
    rows.append({"span": "Rev.%d.%d-Rev.%d.%d" % (a + b), "parent_collection": parent, "unit_type": unit,
                 "confidence": conf, "boundary_rationale": rat, "boundary_evidence_refs": refs,
                 "strongest_rejected_alternative": sra, "device_notes": notes, "observed_substrate_signals": signals,
                 "literature_type_guess": lit, "wj_or_red_letter_considered": wj, "frontier_flag_considered": frontier})

# ---------------- ROW 1: 21:9-21:14 ----------------
row(((21, 9), (21, 14)), P36, "vision_report", "medium",
    J("Onset, far side: the saying of the seated one that P35 holds ends in 21:8 with %s, and no speech formula follows inside that verse (INFERRED)." % Q("rp", 21, 8, 32, 38),
      "Onset, near side: 21:9 opens with a new participant, %s, whose first words hold the DEURO_DEIXO formula %s listed for 21:9 in rev_device_inventory.json (EXTRACTED)." % (Q("rp", 21, 9, 0, 7), Q("rp", 21, 9, 23, 26)),
      "The guide, who %s, is brought in by a run of 12 skeleton words that 17:1 also opens with, measured over RP by w10_measure.py (MEASURED)." % Q("rp", 21, 9, 19, 22),
      "In 21:10 the seer is carried %s, the EN_PNEUMATI formula, which corroborates the onset one verse in and opens nothing by itself under the cal_no_onset rule of strategy_plan_Rev.json (EXTRACTED)." % Q("rp", 21, 10, 3, 5),
      "pmarks_Rev.json records an RP pilcrow at 21:9 (EXTRACTED).",
      "That mark agrees with the onset and decides nothing alone (INFERRED).",
      "Close, near side: 21:14 ends the account of wall, gates and foundations with %s, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 21, 14, 12, 18),
      "Close, far side: 21:15 turns to a new act of the guide and a new object, %s, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 21, 15, 0, 9),
      "rev_device_inventory.json lists no family at 21:15 (EXTRACTED).",
      "pmarks_Rev.json shows no RP pilcrow at 21:15 (EXTRACTED).",
      "The close rests on the change of act and object alone, a weaker signal than the onset, so the row is held at medium (INFERRED)."),
    ["rp:Rev.21.8 [WARRANT-onset:far] the saying of the seated one ends with %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 21, 8, 32, 38),
     "rp:Rev.21.9 [WARRANT-onset:near] a new participant, %s, whose speech holds the DEURO_DEIXO formula %s, per rev_device_inventory.json (EXTRACTED)" % (T("rp", 21, 9, 0, 7), T("rp", 21, 9, 23, 26)),
     "rp:Rev.21.10 [WARRANT-onset:interior] EN_PNEUMATI formula %s corroborates the onset and opens nothing, per rev_device_inventory.json (EXTRACTED)" % T("rp", 21, 10, 3, 5),
     "rp:Rev.21.9 [DISCLOSURE-mark] RP pilcrow at the head of the verse, per pmarks_Rev.json (EXTRACTED)",
     "sbl:Rev.21.9 [DISCLOSURE-note] SBLGNT prints %s with its signs, the two nouns in the other order (Rev_sbl.txt) (EXTRACTED)" % T("sbl", 21, 9, 28, 31),
     "rp:Rev.21.14 [WARRANT-close:near] the account of wall, gates and foundations ends with %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 21, 14, 12, 18),
     "rp:Rev.21.15 [WARRANT-close:far] a new act of the guide with a new object, %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 21, 15, 0, 9)],
    J("A seam at 21:10/21:11, with 21:9-21:10 as the invitation and the carrying away, was weighed and rejected: 21:11 opens with %s, a participle I read as agreeing with the city of 21:10, so that seam would cut one sentence (INFERRED)." % Q("rp", 21, 11, 0, 5),
      "One row 21:9-21:21 that keeps the measuring with the showing was also weighed and rejected because 21:15 gives the guide a new act and a new object (INFERRED)."),
    J(signs_sentence((21, 9), (21, 14)),
      diff_sentence((21, 9), (21, 14)),
      "At 21:9 SBLGNT prints %s where RP prints %s, and the onset rests on words both witnesses print (EXTRACTED)." % (Q("sbl", 21, 9, 28, 31), Q("rp", 21, 9, 26, 30)),
      "No apparatus is staged, so what each of those signs stands for is UNAVAILABLE (UNAVAILABLE).",
      "Paired cities: 21:9 shares a run of 12 skeleton words with 17:1 by w10_measure.py, the figure that book_strategy_Rev.md reports in its first section (MEASURED).",
      ATTR),
    ["DEURO_DEIXO (21:9)", "EN_PNEUMATI (21:10)", "RP pilcrow at 21:9", "SBLGNT signs at %s" % lst([x for x in vs((21, 9), (21, 14)) if x in SIGNS])],
    "guided city vision report: the invitation and the city shown", False, False)

# ---------------- ROW 2: 21:15-21:21 ----------------
row(((21, 15), (21, 21)), P36, "vision_report", "medium_low",
    J("Onset, far side: the description of the city that 21:11 takes up ends in 21:14 with %s (EXTRACTED)." % Q("rp", 21, 14, 13, 18),
      "Onset, near side: 21:15 names the guide by his speech, %s, taking up %s, and gives him a new object with a purpose clause, %s, all sliced from Rev_rp.txt (EXTRACTED)." % (Q("rp", 21, 15, 0, 5), Q("rp", 21, 9, 19, 22), Q("rp", 21, 15, 6, 11)),
      "rev_device_inventory.json lists no family at 21:15 (EXTRACTED).",
      "pmarks_Rev.json shows no RP pilcrow at 21:15 (EXTRACTED).",
      "Inside the row the measuring is narrated with %s and %s, and 21:18-21:21 then name the materials of wall, foundations, gates and street (INFERRED)." % (Q("rp", 21, 16, 12, 18), Q("rp", 21, 17, 0, 5)),
      "Close, near side: 21:21 ends with the street, %s, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 21, 21, 16, 22),
      "Close, far side: 21:22 opens with a first-person verb of seeing that I read as negated, %s, and turns from what the city is made of to what it lacks and who may enter (INFERRED)." % Q("rp", 21, 22, 0, 6),
      "pmarks_Rev.json shows no RP pilcrow at 21:22 (EXTRACTED).",
      "Neither edge of this row carries a device family or an RP pilcrow, so both rest on the acts of the guide and the change of subject, and the row is held at medium_low (INFERRED)."),
    ["rp:Rev.21.14 [WARRANT-onset:far] the description of the city ends with %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 21, 14, 13, 18),
     "rp:Rev.21.15 [WARRANT-onset:near] the guide named by his speech, %s, holds a new object, %s (Rev_rp.txt) (EXTRACTED)" % (T("rp", 21, 15, 0, 5), T("rp", 21, 15, 6, 9)),
     "rp:Rev.21.21 [WARRANT-close:near] the account of materials ends with the street, %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 21, 21, 16, 22),
     "rp:Rev.21.22 [WARRANT-close:far] a first-person verb of seeing under negation, %s (Rev_rp.txt) (INFERRED)" % T("rp", 21, 22, 0, 6)],
    J("Two rows, 21:15-21:17 for the measuring and 21:18-21:21 for the materials, were weighed and rejected because 21:18 brings no new act of the guide, no first-person verb and no device, and its materials answer the city, gates and wall that 21:15 names (INFERRED).",
      "A seam at 21:17/21:18 would also leave the measured wall of 21:17 apart from its material in 21:18 (INFERRED)."),
    J(signs_sentence((21, 15), (21, 21)),
      diff_sentence((21, 15), (21, 21)),
      "No apparatus is staged, so what those signs stand for is UNAVAILABLE (UNAVAILABLE).",
      "The stem of seventh in 21:20 counts a foundation stone and names no member of the series register in book_strategy_Rev.md (INFERRED).",
      ATTR),
    ["reed and purpose clause at 21:15", "no device family at 21:15 or 21:22", "SBLGNT signs at %s" % lst([x for x in vs((21, 15), (21, 21)) if x in SIGNS])],
    "vision report: the measuring and the materials", False, True)

# ---------------- ROW 3: 21:22-21:27 ----------------
row(((21, 22), (21, 27)), P36, "vision_report", "medium_low",
    J("Onset, far side: 21:21 ends the account of materials with the street, %s, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 21, 21, 16, 22),
      "Onset, near side: 21:22 opens with %s, a first-person verb of seeing that I read as negated, and with it the text turns to what the city lacks (INFERRED)." % Q("rp", 21, 22, 0, 6),
      "The same verse carries the PANTOKRATOR_TITLE %s, an evidence family in rev_device_inventory.json that marks no seam by itself (EXTRACTED)." % Q("rp", 21, 22, 11, 13),
      "pmarks_Rev.json shows no RP pilcrow at 21:22 (EXTRACTED).",
      "Inside the row the lacks run on, %s and %s, with the nations and their glory between them (INFERRED)." % (Q("rp", 21, 23, 0, 8), Q("rp", 21, 25, 8, 13)),
      "Close, near side: 21:27 ends on who may enter, %s, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 21, 27, 13, 24),
      "Close, far side: 22:1 opens with the showing verb of the guide, %s, which stands in 2 RP verses, 21:10 and 22:1, swept over all 404 by w10_measure.py (MEASURED)." % Q("rp", 22, 1, 0, 3),
      "pmarks_Rev.json shows no RP pilcrow at 22:1 (EXTRACTED).",
      "In book_strategy_Rev.md §6 the acts of the guide are named as the turns of this parent, and the row follows them (REPORTED).",
      "It is held at medium_low because neither edge carries a device family or a mark (INFERRED)."),
    ["rp:Rev.21.21 [WARRANT-onset:far] the street ends the account of materials, %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 21, 21, 16, 22),
     "rp:Rev.21.22 [WARRANT-onset:near] %s turns the account to what the city lacks (Rev_rp.txt) (INFERRED)" % T("rp", 21, 22, 0, 6),
     "rp:Rev.21.22 [DISCLOSURE-device] PANTOKRATOR_TITLE %s, an evidence family, per rev_device_inventory.json (EXTRACTED)" % T("rp", 21, 22, 11, 13),
     "rp:Rev.21.27 [WARRANT-close:near] ends on who may enter, %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 21, 27, 13, 24),
     "rp:Rev.22.1 [WARRANT-close:far] the showing verb of the guide, %s, in 2 RP verses by w10_measure.py (MEASURED)" % T("rp", 22, 1, 0, 3)],
    J("One row 21:22-22:5 was weighed: 22:5 takes up the lacks of this row, %s beside %s, a shared run of 3 skeleton words by w10_measure.py (MEASURED)." % (Q("rp", 22, 5, 1, 5), Q("rp", 21, 25, 8, 13)),
      "SBLGNT prints %s there, with a sign (EXTRACTED)." % Q("sbl", 22, 5, 1, 5),
      "It is rejected because 22:1 opens a second showing by the guide with the verb that 21:10 also narrates (INFERRED)."),
    J(signs_sentence((21, 22), (21, 27)),
      diff_sentence((21, 22), (21, 27)),
      "No apparatus is staged, so what the two signs stand for is UNAVAILABLE (UNAVAILABLE).",
      ATTR),
    ["first-person seeing verb under negation at 21:22", "PANTOKRATOR_TITLE (21:22)", "showing verb at 22:1", "SBLGNT signs at %s" % lst([x for x in vs((21, 22), (21, 27)) if x in SIGNS])],
    "vision report: what the city lacks and who enters", False, True)

# ---------------- ROW 4: 22:1-22:5 ----------------
row(((22, 1), (22, 5)), P36, "vision_report", "medium_low",
    J("Onset, far side: 21:27 closes on who may enter, %s (EXTRACTED)." % Q("rp", 21, 27, 13, 17),
      "Onset, near side: 22:1 opens a second showing by the guide, %s, a verb that RP prints only at 21:10 and 22:1, swept over all 404 verses by w10_measure.py (MEASURED)." % Q("rp", 22, 1, 0, 3),
      "In book_strategy_Rev.md §6 those two verses are named as the turns of this parent (REPORTED).",
      "pmarks_Rev.json shows no RP pilcrow at 22:1 (EXTRACTED).",
      "Inside the row the river, the tree, the throne and the servants follow, and 22:3 opens %s (EXTRACTED)." % Q("rp", 22, 3, 0, 6),
      "Close, near side: 22:5 ends %s, a member phrase of the DOXOLOGY family that here is a duration phrase in a prediction and closes nothing alone (INFERRED)." % Q("rp", 22, 5, 19, 26),
      "In book_strategy_Rev.md §5 the same phrase is read that way at 20:10 and the seam 22:5/22:6 is graded C (REPORTED).",
      "Close, far side: 22:6 opens with the speech formula %s, where SBLGNT prints %s, and the TRUE_WORDS formula %s follows, sliced from Rev_rp.txt and Rev_sbl.txt (EXTRACTED)." % (Q("rp", 22, 6, 0, 3), Q("sbl", 22, 6, 0, 3), Q("rp", 22, 6, 3, 9)),
      "pmarks_Rev.json records an RP pilcrow at 22:6 (EXTRACTED).",
      "The recorded rival at this seam keeps the city account open through 22:9, as the account opened at 17:1 runs to its refusal at 19:10, and the row holds that rival open (REPORTED).",
      "Held at medium_low: the onset rests on an act of the guide with no device or mark, and the close is a C-graded parent seam (INFERRED)."),
    ["rp:Rev.21.27 [WARRANT-onset:far] closes on who may enter, %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 21, 27, 13, 17),
     "rp:Rev.22.1 [WARRANT-onset:near] a second showing by the guide, %s, the verb of rp:Rev.21.10 (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 1, 0, 3),
     "rp:Rev.22.5 [WARRANT-close:near] DOXOLOGY member phrase %s read as a duration phrase that closes weakly (Rev_rp.txt) (INFERRED)" % T("rp", 22, 5, 21, 26),
     "rp:Rev.22.6 [WARRANT-close:far] the speech formula %s with TRUE_WORDS %s (Rev_rp.txt) (EXTRACTED)" % (T("rp", 22, 6, 0, 3), T("rp", 22, 6, 3, 9)),
     "sbl:Rev.22.6 [DISCLOSURE-note] SBLGNT prints %s with a sign (Rev_sbl.txt) (EXTRACTED)" % T("sbl", 22, 6, 0, 3),
     "rp:Rev.22.6 [DISCLOSURE-mark] RP pilcrow at the head of the verse after the row, per pmarks_Rev.json (EXTRACTED)"],
    J("The rival recorded in book_strategy_Rev.md §5 keeps the city vision open to 22:9, where 22:8 names %s with the showing participle (EXTRACTED)." % Q("rp", 22, 8, 17, 23),
      "On that side, 22:9 shares a run of 13 skeleton words with 19:10, where the account opened at 17:1 ends, by w10_measure.py (MEASURED).",
      "That rival cannot be a row here, because the spine puts 22:6-22:9 in the transition parent P37 and a row never straddles a parent seam, per strategy_plan_Rev.json (EXTRACTED).",
      "Which way 22:6 faces is left to Fable, and 22:6 also shares a run of 9 skeleton words with 1:1, facing the opening of the book, by w10_measure.py (MEASURED)."),
    J(signs_sentence((22, 1), (22, 5)),
      diff_sentence((22, 1), (22, 5)),
      "No apparatus is staged, so what the signs at those verses stand for is UNAVAILABLE (UNAVAILABLE).",
      ATTR),
    ["showing verb at 22:1", "DOXOLOGY member phrase at 22:5 (duration phrase)", "RP pilcrow at 22:6 (verse after the row)", "SBLGNT signs at %s" % lst([x for x in vs((22, 1), (22, 5)) if x in SIGNS])],
    "vision report: the river, the tree and the throne", False, True)

# ---------------- ROW 5: 22:6-22:7 ----------------
row(((22, 6), (22, 7)), P37, "epilogue_exchange", "low",
    J("Onset, far side: 22:5 ends with %s, a duration phrase rather than a doxology, so the city account closes only weakly (INFERRED)." % Q("rp", 22, 5, 21, 26),
      "Onset, near side: 22:6 opens with the speech formula %s, SBLGNT %s, and the TRUE_WORDS formula %s follows it, sliced from Rev_rp.txt and Rev_sbl.txt (EXTRACTED)." % (Q("rp", 22, 6, 0, 3), Q("sbl", 22, 6, 0, 3), Q("rp", 22, 6, 3, 9)),
      "pmarks_Rev.json records an RP pilcrow at 22:6 (EXTRACTED).",
      "TRUE_WORDS is a closing_candidate family in rev_device_inventory.json, and here it stands after the speech formula as the first words of a speech, the case that convention C1 excepts (EXTRACTED).",
      "Inside the row, 22:7 opens %s with no speech introduction, and under §8 rule 6 a change of person inside a speech that goes on ends nothing by itself, so 22:7 stays with the speech of 22:6 (INFERRED)." % Q("rp", 22, 7, 0, 4),
      "Close, near side: 22:7 ends with the BEATITUDE %s, listed for 22:7 in rev_device_inventory.json (EXTRACTED)." % Q("rp", 22, 7, 4, 14),
      "Close, far side: 22:8 opens with the KAGO_IOANNES self-naming %s, a cal_no_onset verse in strategy_plan_Rev.json (EXTRACTED)." % Q("rp", 22, 8, 0, 2),
      "pmarks_Rev.json records an RP pilcrow at 22:8 (EXTRACTED).",
      "The seam 22:5/22:6 is graded C in book_strategy_Rev.md §5 and its §7 expects low for these two verses (REPORTED).",
      "Both speakers of the row are contested, so the row is held low (INFERRED)."),
    ["rp:Rev.22.5 [WARRANT-onset:far] the duration phrase %s ends the city account weakly (Rev_rp.txt) (INFERRED)" % T("rp", 22, 5, 21, 26),
     "rp:Rev.22.6 [WARRANT-onset:near] speech formula %s, then TRUE_WORDS %s (Rev_rp.txt) (EXTRACTED)" % (T("rp", 22, 6, 0, 3), T("rp", 22, 6, 3, 9)),
     "sbl:Rev.22.6 [DISCLOSURE-note] SBLGNT %s (Rev_sbl.txt) (EXTRACTED)" % T("sbl", 22, 6, 0, 3),
     "rp:Rev.22.7 [DISCLOSURE-device] COMING_SOON %s with no speech introduction (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 7, 0, 4),
     "rp:Rev.22.7 [WARRANT-close:near] BEATITUDE %s closes the coming saying (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 7, 4, 7),
     "rp:Rev.22.8 [WARRANT-close:far] KAGO_IOANNES self-naming %s at the head of the verse (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 8, 0, 2)],
    J("The rival recorded at 22:5/22:6 in book_strategy_Rev.md §5 makes 22:6 the close of the city account, the true-words formula answering the showing (REPORTED).",
      "A row cannot take it, since rows never straddle a parent seam per strategy_plan_Rev.json, and which way 22:6 faces is held open here for Fable (EXTRACTED).",
      "A row 22:6-22:9 was also weighed and rejected because 22:8 carries a first-person self-naming that the cal_no_onset list of strategy_plan_Rev.json names as an onset verse (EXTRACTED).",
      "Splitting 22:6 from 22:7 was weighed too and rejected, because 22:7 carries no speech formula of its own, read in Rev_rp.txt (EXTRACTED)."),
    J("Speaker: contested (the angel or Jesus) (INFERRED).",
      "Signal: %s names no subject, its nearest named speaker before it is the guide of 21:9, and the same formula at 22:9 is spoken by the angel that 22:8 names, while 22:6 speaks of %s in the third person (INFERRED)." % (Q("rp", 22, 6, 0, 3), Q("rp", 22, 6, 17, 21)),
      "Speaker: contested (Jesus or the angel) (INFERRED).",
      "Signal: %s stands with no speech introduction, and its last two words stand in 4 RP verses, 3:11, 22:7, 22:12 and 22:20, by w10_measure.py (MEASURED)." % Q("rp", 22, 7, 0, 4),
      "At 22:20 the response to those words names Jesus, while the speech of 22:6 runs on into 22:7 with no new formula, so the voice of 22:7 is contested (INFERRED).",
      signs_sentence((22, 6), (22, 7)),
      diff_sentence((22, 6), (22, 7)),
      NOWJ,
      ATTR),
    ["speech formula at 22:6 (SBLGNT differs)", "TRUE_WORDS (22:6)", "KAI_IDOU and COMING_SOON (22:7)", "BEATITUDE (22:7)", "RP pilcrows at 22:6 and 22:8", "SBLGNT sign at 22:6"],
    "epilogue: confirmation saying and coming saying", True, True)

# ---------------- ROW 6: 22:8-22:9 ----------------
row(((22, 8), (22, 9)), P37, "epilogue_exchange", "medium_low",
    J("Onset, far side: 22:7 ends with the BEATITUDE %s, listed for 22:7 in rev_device_inventory.json (EXTRACTED)." % Q("rp", 22, 7, 4, 7),
      "Onset, near side: 22:8 opens with the KAGO_IOANNES formula %s, a verse in the cal_no_onset list of strategy_plan_Rev.json (EXTRACTED)." % Q("rp", 22, 8, 0, 2),
      "In the same verse the seer narrates in the first person, %s and %s, where SBLGNT prints %s, sliced from Rev_rp.txt and Rev_sbl.txt (EXTRACTED)." % (Q("rp", 22, 8, 7, 12), Q("rp", 22, 8, 12, 14), Q("sbl", 22, 8, 12, 14)),
      "pmarks_Rev.json records an RP pilcrow at 22:8 (EXTRACTED).",
      "Close, near side: 22:9 is the answer of the angel, opened by the speech formula of 22:6 and ended by the imperative %s, which I read as closing the act of worship that 22:8 narrates (INFERRED)." % Q("rp", 22, 9, 22, 25),
      "22:9 shares a run of 13 skeleton words with 19:10, the refusal that closes the account opened at 17:1, by w10_measure.py (MEASURED).",
      "Close, far side: 22:10 opens with the same three-word formula, %s, naming no subject, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 10, 0, 3),
      "pmarks_Rev.json records an RP pilcrow at 22:10 (EXTRACTED).",
      "The seam 22:9/22:10 is graded C in book_strategy_Rev.md §5 with the rival that there is no seam there (REPORTED).",
      "The row is therefore held at medium_low (INFERRED)."),
    ["rp:Rev.22.7 [WARRANT-onset:far] BEATITUDE %s closes the coming saying (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 7, 4, 7),
     "rp:Rev.22.8 [WARRANT-onset:near] KAGO_IOANNES formula %s at the head of the verse, a cal_no_onset verse in strategy_plan_Rev.json (EXTRACTED)" % T("rp", 22, 8, 0, 2),
     "sbl:Rev.22.8 [DISCLOSURE-note] SBLGNT prints %s, the other form of the verb of falling (Rev_sbl.txt) (EXTRACTED)" % T("sbl", 22, 8, 12, 14),
     "rp:Rev.22.9 [WARRANT-close:near] the refusal ends with the imperative %s (Rev_rp.txt) (INFERRED)" % T("rp", 22, 9, 22, 25),
     "rp:Rev.22.10 [WARRANT-close:far] the same speech formula %s with a new command (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 10, 0, 3)],
    J("No seam at 22:9/22:10 is the rival that book_strategy_Rev.md §5 records, since the speaker of 22:10 is brought in with the formula of 22:9 and may be the same angel, which would make 22:8-22:11 one exchange (REPORTED).",
      "It is rejected here because the refusal ends in an imperative that answers the worship of 22:8, and the spine sets a parent seam at 22:9/22:10 that a row never straddles, per strategy_plan_Rev.json (EXTRACTED).",
      "A row 22:6-22:9 was also weighed and rejected because the self-naming of 22:8 is a cal_no_onset verse in strategy_plan_Rev.json (EXTRACTED)."),
    J("Speaker: John (INFERRED).",
      "Signal: %s, a first-person self-naming sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 8, 0, 2),
      "Speaker: the angel (INFERRED).",
      "Signal: %s, spoken to the seer by %s before whom he fell, sliced from Rev_rp.txt (EXTRACTED)." % (Q("rp", 22, 9, 0, 5), Q("rp", 22, 8, 17, 19)),
      "pmarks_Rev.json records no SBL sign at 22:8 or 22:9 (EXTRACTED).",
      diff_sentence((22, 8), (22, 9)),
      NOWJ,
      ATTR),
    ["KAGO_IOANNES (22:8)", "first-person narrative verbs at 22:8", "speech formula at 22:9", "RP pilcrows at 22:8 and 22:10"],
    "epilogue: the seer's worship and the angel's refusal", True, True)

# ---------------- ROW 7: 22:10-22:15 ----------------
row(((22, 10), (22, 15)), P38, "epilogue_exchange", "medium_low",
    J("Onset, far side: 22:9 ends the refusal with the imperative %s (INFERRED)." % Q("rp", 22, 9, 22, 25),
      "Onset, near side: 22:10 opens with the speech formula %s and a new command, %s, sliced from Rev_rp.txt (EXTRACTED)." % (Q("rp", 22, 10, 0, 3), Q("rp", 22, 10, 3, 5)),
      "pmarks_Rev.json records an RP pilcrow at 22:10 (EXTRACTED).",
      "rev_device_inventory.json lists no family at 22:10 (EXTRACTED).",
      "Inside the row, 22:11 carries four third-person imperatives each closed by %s, and 22:12 then opens %s with no speech introduction (INFERRED)." % (Q("rp", 22, 11, 3, 4), Q("rp", 22, 12, 0, 3)),
      "pmarks_Rev.json shows no RP pilcrow at 22:12 (EXTRACTED).",
      "Under §8 rule 6 a change of person inside a speech that goes on ends nothing by itself, so the row runs on through 22:12 (INFERRED).",
      "The ALPHA_OMEGA title %s stands inside the row, listed for 22:13 in rev_device_inventory.json (EXTRACTED)." % Q("rp", 22, 13, 0, 6),
      "The BEATITUDE %s stands inside the row too, listed for 22:14 in rev_device_inventory.json (EXTRACTED)." % Q("rp", 22, 14, 0, 3),
      "Close, near side: 22:15 ends the list of those outside with %s, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 15, 15, 21),
      "Close, far side: 22:16 opens with the first-person self-naming %s and turns to a plural addressee, %s (INFERRED)." % (Q("rp", 22, 16, 0, 2), Q("rp", 22, 16, 6, 8)),
      "pmarks_Rev.json records an RP pilcrow at 22:16 (EXTRACTED).",
      "The seam 22:9/22:10 is graded C in book_strategy_Rev.md §5 (REPORTED).",
      "Three speakers stand in the row and two of them are contested, so it is held at medium_low (INFERRED)."),
    ["rp:Rev.22.9 [WARRANT-onset:far] the refusal ends %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 9, 22, 25),
     "rp:Rev.22.10 [WARRANT-onset:near] speech formula %s with the command %s (Rev_rp.txt) (EXTRACTED)" % (T("rp", 22, 10, 0, 3), T("rp", 22, 10, 3, 5)),
     "rp:Rev.22.12 [DISCLOSURE-device] COMING_SOON %s with no speech introduction (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 12, 0, 3),
     "rp:Rev.22.13 [DISCLOSURE-device] ALPHA_OMEGA title %s inside the speech (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 13, 0, 6),
     "rp:Rev.22.14 [DISCLOSURE-device] BEATITUDE %s in the RP wording (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 14, 0, 3),
     "sbl:Rev.22.14 [DISCLOSURE-note] SBLGNT %s (Rev_sbl.txt) (EXTRACTED)" % T("sbl", 22, 14, 0, 6),
     "rp:Rev.22.15 [WARRANT-close:near] the list of those outside ends %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 15, 15, 21),
     "rp:Rev.22.16 [WARRANT-close:far] first-person self-naming %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 16, 0, 2)],
    J("Two rows, 22:10-22:11 and 22:12-22:15, would follow a change of speaker if the angel speaks 22:10-22:11 and Jesus speaks %s (INFERRED)." % Q("rp", 22, 12, 0, 3),
      "That split is rejected because 22:12 carries no speech formula and pmarks_Rev.json shows no RP pilcrow there (EXTRACTED).",
      "The same shape, a formula followed by the unintroduced coming saying and a beatitude, is held as one row at 22:6-22:7 (INFERRED).",
      "A seam at 22:13/22:14 that sets the beatitude and the list of those outside apart was weighed and rejected because nothing at 22:14 brings in a new speaker (INFERRED)."),
    J("Speaker: contested (the angel or Jesus) (INFERRED).",
      "Signal: %s for 22:10-22:11, a speech formula with no named subject, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 10, 0, 5),
      "Speaker: Jesus (INFERRED).",
      "Signal: %s at 22:12, words that the response at 22:20 answers by naming Jesus, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 12, 0, 3),
      "The title of 22:13 is spoken at 21:6 after the seated one speaks, so a reader may hear God in 22:13, and that rival reading is recorded, not decided (INFERRED).",
      "Speaker: contested (Jesus or John) (INFERRED).",
      "Signal: %s, a third-person beatitude with no speech formula before it, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 14, 0, 3),
      "SBLGNT prints %s where RP prints %s, and the row argues nothing from either wording, sliced from Rev_sbl.txt and Rev_rp.txt (EXTRACTED)." % (Q("sbl", 22, 14, 0, 6), Q("rp", 22, 14, 0, 6)),
      signs_sentence((22, 10), (22, 15)),
      diff_sentence((22, 10), (22, 15)),
      "In its section on cross-tradition scope book_strategy_Rev.md reports that 22:14 is read in more than one way turning on this variant, and that reading moves no seam here (REPORTED).",
      NOWJ,
      ATTR),
    ["speech formula at 22:10", "COMING_SOON (22:12)", "ALPHA_OMEGA (22:13)", "BEATITUDE (22:14)", "RP pilcrows at 22:10 and 22:16", "SBLGNT signs at %s" % lst([x for x in vs((22, 10), (22, 15)) if x in SIGNS])],
    "epilogue: sealing command and first-person sayings", True, True)

# ---------------- ROW 8: 22:16-22:17 ----------------
row(((22, 16), (22, 17)), P38, "epilogue_exchange", "medium_low",
    J("Onset, far side: 22:15 ends the list of those outside, %s, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 15, 15, 21),
      "Onset, near side: 22:16 opens with the first-person self-naming %s, a speaker signal of §8 rule 7, and addresses a plural, %s (INFERRED)." % (Q("rp", 22, 16, 0, 3), Q("rp", 22, 16, 6, 8)),
      "rev_device_inventory.json lists no family at 22:16 (EXTRACTED).",
      "A pronoun with a name matches the KAGO_IOANNES onset of 22:8 in shape, an analogy only (INFERRED).",
      "pmarks_Rev.json records an RP pilcrow at 22:16 (EXTRACTED).",
      "Inside the row, 22:17 brings new speakers with a speech verb, %s, a response by another group, which §8 rule 6 names as the end of the speech before it (INFERRED)." % Q("rp", 22, 17, 0, 8),
      "pmarks_Rev.json records an RP pilcrow at 22:17 as well, an interior mark that informs and does not decide (EXTRACTED).",
      "Close, near side: 22:17 ends with the invitation %s, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 17, 17, 23),
      "Close, far side: 22:18 opens with %s, a first-person verb of testimony with its pronoun and no named speaker (INFERRED)." % Q("rp", 22, 18, 0, 2),
      "pmarks_Rev.json records an RP pilcrow at 22:18 (EXTRACTED).",
      "Held at medium_low: the response of 22:17 may answer the coming saying of 22:12 rather than 22:16, and who bids the hearer and the thirsty in 22:17 is not named (INFERRED)."),
    ["rp:Rev.22.15 [WARRANT-onset:far] the list of those outside ends %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 15, 15, 21),
     "rp:Rev.22.16 [WARRANT-onset:near] first-person self-naming %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 16, 0, 3),
     "rp:Rev.22.17 [WARRANT-close:near] a response by another group, %s, ending with the invitation %s (Rev_rp.txt) (EXTRACTED)" % (T("rp", 22, 17, 0, 8), T("rp", 22, 17, 17, 23)),
     "rp:Rev.22.18 [WARRANT-close:far] first-person testimony %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 18, 0, 2)],
    J("Ending the row before at 22:16, as the self-naming of the one who speaks from 22:12, with 22:17 as a one-verse row on its own speech verb, was weighed (INFERRED).",
      "It is rejected because the self-naming of 22:16 opens a turn as the self-naming of 22:8 does, and a response is kept with the saying it answers, as an amen is (INFERRED)."),
    J("Speaker: Jesus (INFERRED).",
      "Signal: %s, a first-person self-naming sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 16, 0, 2),
      "Speaker: %s (INFERRED)." % SPIRIT,
      "Signal: %s, a speech verb with a named subject, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 17, 0, 7),
      "Speaker: contested (%s or Jesus) (INFERRED)." % SPIRIT,
      "Signal: %s and the bidding of the thirsty after it, third-person imperatives with no named speaker, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 17, 8, 13),
      "pmarks_Rev.json records no SBL sign at 22:16 or 22:17 (EXTRACTED).",
      "pmarks_Rev.json lists neither verse among the RP and SBLGNT difference verses (EXTRACTED).",
      NOWJ,
      ATTR),
    ["first-person self-naming at 22:16", "speech verb with new subject at 22:17", "SEAL_ERCHOU (22:17)", "RP pilcrows at 22:16, 22:17 and 22:18"],
    "epilogue: self-naming saying and response", True, True)

# ---------------- ROW 9: 22:18-22:20 ----------------
row(((22, 18), (22, 20)), P38, "epilogue_exchange", "low",
    J("Onset, far side: 22:17 ends with %s, the invitation that closes the response (INFERRED)." % Q("rp", 22, 17, 17, 23),
      "Onset, near side: 22:18 opens with %s, a first-person verb of testimony addressed to every hearer, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 18, 0, 5),
      "pmarks_Rev.json records an RP pilcrow at 22:18 (EXTRACTED).",
      "Inside the row, 22:19 continues the conditional of 22:18, %s answered by %s (INFERRED)." % (Q("rp", 22, 18, 12, 15), Q("rp", 22, 19, 0, 4)),
      "22:20 opens with a speech formula in the third person, %s, whose participle takes up the verb of 22:18, and among the verses of this part the stem stands only in 22:16, 22:18 and 22:20 by w10_measure.py (MEASURED)." % Q("rp", 22, 20, 0, 4),
      "pmarks_Rev.json records an RP pilcrow at 22:20, an interior mark (EXTRACTED).",
      "Close, near side: 22:20 ends with %s and the response %s, an amen and a response that §8 rule 6 names as the end of a speech (INFERRED)." % (Q("rp", 22, 20, 7, 8), Q("rp", 22, 20, 8, 12)),
      "Close, far side: 22:21 opens with the GRACE_BENEDICTION formula %s, listed for 22:21 in rev_device_inventory.json (EXTRACTED)." % Q("rp", 22, 21, 0, 4),
      "pmarks_Rev.json records an RP pilcrow at 22:21 (EXTRACTED).",
      "Who speaks 22:18-22:19 is contested and book_strategy_Rev.md §7 expects low for those verses (REPORTED).",
      "The row is therefore held low (INFERRED)."),
    ["rp:Rev.22.17 [WARRANT-onset:far] the invitation %s ends the response (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 17, 17, 23),
     "rp:Rev.22.18 [WARRANT-onset:near] first-person testimony %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 18, 0, 5),
     "rp:Rev.22.20 [WARRANT-close:near] amen %s and the response %s (Rev_rp.txt) (EXTRACTED)" % (T("rp", 22, 20, 7, 8), T("rp", 22, 20, 8, 12)),
     "sbl:Rev.22.20 [DISCLOSURE-note] SBLGNT %s (Rev_sbl.txt) (EXTRACTED)" % T("sbl", 22, 20, 8, 11),
     "rp:Rev.22.21 [WARRANT-close:far] GRACE_BENEDICTION %s (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 21, 0, 4)],
    J("A seam at 22:19/22:20 was weighed: the person changes from the first-person testimony to the third-person formula %s (INFERRED)." % Q("rp", 22, 20, 0, 4),
      "It is rejected because the participle of 22:20 names the one who testifies in 22:18, so 22:20 closes that testimony with its amen and response (INFERRED).",
      "Joining 22:20 to 22:21 was weighed and rejected because the grace is the epistolary frame that book_strategy_Rev.md §6 assigns to 22:21 (EXTRACTED)."),
    J("Speaker: contested (Jesus or John) (INFERRED).",
      "Signal: %s for 22:18-22:19, a first-person verb with no name, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 18, 0, 2),
      "Speaker: Jesus (INFERRED).",
      "Signal: %s with the saying %s, answered by a vocative that names Jesus, sliced from Rev_rp.txt (EXTRACTED)." % (Q("rp", 22, 20, 0, 4), Q("rp", 22, 20, 4, 7)),
      "Speaker: contested (%s or John) (INFERRED)." % HEARERS,
      "Signal: %s with %s, where SBLGNT prints %s, sliced from Rev_rp.txt and Rev_sbl.txt (EXTRACTED)." % (Q("rp", 22, 20, 7, 8), Q("rp", 22, 20, 8, 12), Q("sbl", 22, 20, 8, 11)),
      signs_sentence((22, 18), (22, 20)),
      diff_sentence((22, 18), (22, 20)),
      "In its section on cross-tradition scope book_strategy_Rev.md reports that 22:18-22:19 figures in arguments on the closing of the canon, and that reading moves no seam here (REPORTED).",
      NOWJ,
      ATTR),
    ["first-person testimony at 22:18", "speech formula with participle at 22:20", "COMING_SOON, AMEN and SEAL_ERCHOU (22:20)", "RP pilcrows at 22:18, 22:20 and 22:21", "SBLGNT signs at %s" % lst([x for x in vs((22, 18), (22, 20)) if x in SIGNS])],
    "epilogue: testimony warning and the answered coming saying", True, True)

# ---------------- ROW 10: 22:21 ----------------
row(((22, 21), (22, 21)), P38, "epistolary_frame", "medium",
    J("Onset, far side: 22:20 ends with the response %s, SBLGNT %s, after an amen, sliced from Rev_rp.txt and Rev_sbl.txt (EXTRACTED)." % (Q("rp", 22, 20, 8, 12), Q("sbl", 22, 20, 8, 11)),
      "Onset, near side: 22:21 opens with the GRACE_BENEDICTION formula %s, listed for 22:21 in rev_device_inventory.json (EXTRACTED)." % Q("rp", 22, 21, 0, 4),
      "It is a benediction in the third person over %s, where SBLGNT prints %s (EXTRACTED)." % (Q("rp", 22, 21, 6, 9), Q("sbl", 22, 21, 5, 7)),
      "pmarks_Rev.json records an RP pilcrow at 22:21 (EXTRACTED).",
      "Close: 22:21 is the last verse of the book on every face, chapter 22 holding 21 verses in verse_inventory.json (EXTRACTED).",
      "Convention C1 tests a one-verse row at 22:21 as a close, and book_strategy_Rev.md §6 names 22:21 among its one-verse candidates, so both faces carry a stated warrant (REPORTED).",
      "Held at medium because the amen of 22:20 and the RP amen of 22:21 keep a joint close with 22:20 a live reading (INFERRED)."),
    ["rp:Rev.22.20 [WARRANT-onset:far] the response %s after the amen (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 20, 8, 12),
     "sbl:Rev.22.20 [DISCLOSURE-note] SBLGNT %s (Rev_sbl.txt) (EXTRACTED)" % T("sbl", 22, 20, 8, 11),
     "rp:Rev.22.21 [WARRANT-onset:near] GRACE_BENEDICTION %s at the head of the verse (Rev_rp.txt) (EXTRACTED)" % T("rp", 22, 21, 0, 4),
     "rp:Rev.22.21 [WARRANT-close:near] the last verse of the book on every face, per verse_inventory.json (EXTRACTED)",
     "sbl:Rev.22.21 [DISCLOSURE-note] SBLGNT %s, with neither the amen nor the second name that RP prints (Rev_sbl.txt) (EXTRACTED)" % T("sbl", 22, 21, 0, 7)],
    J("A closing row 22:20-22:21 that keeps the answered saying with the grace was weighed, since the AMEN family stands in both verses in rev_device_inventory.json (EXTRACTED).",
      "It is rejected because the grace turns from the exchange of sayings to a benediction over the hearers, the epistolary frame that book_strategy_Rev.md §6 assigns to 22:21 (INFERRED)."),
    J(signs_sentence((22, 21), (22, 21)),
      "At 22:21 SBLGNT prints %s where RP prints %s, sliced from Rev_sbl.txt and Rev_rp.txt (EXTRACTED)." % (Q("sbl", 22, 21, 0, 7), Q("rp", 22, 21, 0, 10)),
      "The AMEN hit at 22:21 is RP's alone, as book_strategy_Rev.md §2 reports (REPORTED).",
      "Speaker: John (INFERRED).",
      "Signal: %s, the grace formula of the letter frame, sliced from Rev_rp.txt (EXTRACTED)." % Q("rp", 22, 21, 0, 4),
      "The frame names John as its sender at 1:4, the EPISTOLARY_FRAME verse in rev_device_inventory.json, and the row reads the grace as the close of that frame (INFERRED).",
      "No words-of-Jesus layer is staged (WJ_SPACE_VERSES is empty in rev_lib.py), so the speaker is named from the Greek signal alone (EXTRACTED).",
      ATTR),
    ["GRACE_BENEDICTION (22:21)", "AMEN (22:21, RP only)", "RP pilcrow at 22:21", "SBLGNT sign at 22:21"],
    "closing benediction of the letter frame", True, False)

# ---------------- assemble ----------------
FIELDS = ["decision_id", "book", "model_id", "chunk_index_in_book", "span", "boundary_rationale",
          "boundary_evidence_refs", "strongest_rejected_alternative", "literature_type_guess", "confidence",
          "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered",
          "non_authorizing", "review_status", "parent_collection", "unit_type", "writer_part",
          "writer_decision_id", "writer_attempt_id", "observed_substrate_signals", "device_notes", "language"]
out = []
for n, r in enumerate(rows, 1):
    d = {"decision_id": "W10-%03d" % n, "book": "Rev", "model_id": "M8_fable", "chunk_index_in_book": n,
         "strong_or_hebrew_tags_used": [], "non_authorizing": True, "review_status": "pending",
         "writer_part": "W10", "writer_decision_id": "W10-%d" % n, "writer_attempt_id": "rev_writer_W10_a1",
         "language": "G"}
    d.update(r)
    out.append({f: d[f] for f in FIELDS})
# self-lint: every non-empty prose sentence carries a tier (validator's CLAUSE split, attribution masked)
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
CLAUSE = re.compile(r"(?<=[.;])\s+|\n")
bad = []
for d in out:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        s = d[f].replace(ATTR_G, " ").replace(ATTR_E, " ")
        for sen in CLAUSE.split(s):
            if sen.strip(" .;") and not TIER.search(sen):
                bad.append((d["decision_id"], f, sen[:70]))
    for e in d["boundary_evidence_refs"]:
        if not TIER.search(e):
            bad.append((d["decision_id"], "refs", e[:70]))
print("rows", len(out), "untiered sentences", len(bad))
for b in bad:
    print("  ", b)
p = OUT / "W10_rows.work.jsonl"
p.write_bytes(("\n".join(json.dumps(d, ensure_ascii=False) for d in out) + "\n").encode("utf-8"))
print("wrote", p)
