"""Generator for W1_rows.jsonl (rom_writer_W1_a1#e1). Every Greek string is spliced from Rom_rp.txt / Rom_sbl.txt by
verse and word index (never typed). Writes only to the path given as argv[1]."""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
BK = Path(r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom")
sys.path.insert(0, str(BK / "tools"))
import rom_lib as R  # noqa: E402

W = R.load_witnesses()
STRIP = " ,.;\u00b7\u0387"


def sl(wit, c, v, i, j):
    ws = W[wit][(c, v)].split(" ")
    assert " ".join(ws) == W[wit][(c, v)]
    s = " ".join(ws[i:j]).rstrip(STRIP)
    assert s and s in W[wit][(c, v)]
    return s


def rp(c, v, i, j):
    return "rp:Rom.%d.%d %s" % (c, v, sl("rp", c, v, i, j))


def sb(c, v, i, j):
    return "sbl:Rom.%d.%d %s" % (c, v, sl("sbl", c, v, i, j))


def R_(c, v, i, j):
    return sl("rp", c, v, i, j)


def S_(c, v, i, j):
    return sl("sbl", c, v, i, j)


ATTR = "@@ATTR@@"
LEADS = ["Licence terms for the prescript's quotations", 'Sources of the Greek cited in the thanksgiving row', 'Every thesis quotation above is credited thus', "Credit for the indictment's Greek slices", 'Witness licences for this doxology row', 'The second refrain row credits its Greek so', 'Catalogue row quotations come from', 'Apostrophe row slices are attributed as', 'Recompense row Greek is credited to', 'Quotations in the law row are attributed']
ATTR_LINE = "Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary"

COMMON = {"book": "Rom", "model_id": "M8_fable", "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": True,
          "non_authorizing": True, "review_status": "pending", "writer_part": "W1",
          "writer_attempt_id": "rom_writer_W1_a1", "language": "G"}
PARENT = {"P01": "P01 (Prescript and salutation)", "P02": "P02 (Thanksgiving, travel wish and thesis)",
          "P03": "P03 (Wrath revealed: the indictment in the third person)",
          "P04": "P04 (Apostrophe to the one who judges)"}

rows = []

# ---------------------------------------------------------------- W1-001 1:1-1:7
rows.append(dict(
    span="Rom.1.1-Rom.1.7", parent="P01", unit_type="prescript", confidence="high", frontier=False,
    literature_type_guess="epistolary prescript: sender, addressees and salutation",
    boundary_rationale=" ".join([
        "Onset, the book start: 1:1 is the first verse each staged witness prints, and the PRESCRIPT family's sender "
        "formula heads it, %s (EXTRACTED)." % rp(1, 1, 0, 2),
        "No verse precedes this edge, so it is weighed from its far side alone: 1:2-1:6 extend the sender with "
        "relative and prepositional clauses on the gospel, the Son and the apostleship, and the addressee dative that "
        "opens 1:7 completes the same period (INFERRED).",
        "Close: the salutation formula salutation_charis_hymin, an epistolary_frame formula that no family carries, "
        "stands in 1:7 as %s (EXTRACTED)." % rp(1, 7, 9, 13),
        "The wish runs to the end of the verse and no clause of 1:7 reaches into 1:8 (INFERRED).",
        "Far side of the close: the THANKSGIVING family formula proton_men_eucharisto heads the next verse as "
        "%s (EXTRACTED)." % rp(1, 8, 0, 5),
        "There the first-person singular pronoun enters, after 0 of 7 verses in 1:1-1:7 carried one (MEASURED).",
        "An RP pilcrow stands at 1:8 and informs the 1:7/1:8 seam without deciding it (EXTRACTED).",
        "1:1 is an RP/SBLGNT difference verse and an SBLGNT sign site (EXTRACTED).",
        "SBLGNT reads %s inside a sign span (EXTRACTED)." % sb(1, 1, 2, 4),
        "The RP order is %s, and no seam rests on the order of the two names (INFERRED)." % rp(1, 1, 2, 4),
    ]),
    boundary_evidence_refs=[
        "rp:Rom.1.1 [WARRANT-onset:near] PRESCRIPT formula prescript_paulos_doulos at the first verse: %s (EXTRACTED)"
        % R_(1, 1, 0, 2),
        "sbl:Rom.1.1 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)" % S_(1, 1, 2, 4),
        "rp:Rom.1.3-Rom.1.4 [DISCLOSURE-device] confessional formula held inside the prescript; neither verse is a "
        "difference verse or a sign site (EXTRACTED)",
        "rp:Rom.1.7 [WARRANT-close:near] salutation formula salutation_charis_hymin: %s (EXTRACTED)" % R_(1, 7, 9, 13),
        "rp:Rom.1.6 [WARRANT-rival:far] 1.6/1.7 the sender period before the addressee dative (INFERRED)",
        "rp:Rom.1.7 [WARRANT-rival:near] 1.6/1.7 the addressee dative as a rival one-verse onset (INFERRED)",
        "rp:Rom.1.8 [WARRANT-close:far] THANKSGIVING formula proton_men_eucharisto: %s (EXTRACTED)" % R_(1, 8, 0, 3),
        "rp:Rom.1.8 [DISCLOSURE-mark] RP pilcrow at 1:8 informs the close seam (EXTRACTED)",
    ],
    strongest_rejected_alternative=" ".join([
        "A row seam at 1:6/1:7 that would set the addressee dative and the salutation apart as a one-verse row "
        "(INFERRED).",
        "Rejected: 1:7 completes the sender's period, and §6 allows a one-verse row only for a doxology, a benediction "
        "or the thesis, whereas 1:7 holds the addressees as well as the wish (INFERRED).",
        "A row running on into the thanksgiving would cross the 1:7/1:8 parent seam, which §5 bars (EXTRACTED).",
    ]),
    observed_substrate_signals=[
        "PRESCRIPT prescript_paulos_doulos at 1:1 (EXTRACTED)",
        "epistolary_frame salutation_charis_hymin at 1:7, outside every family (EXTRACTED)",
        "THANKSGIVING proton_men_eucharisto at 1:8, across the close (EXTRACTED)",
        "RP pilcrow at 1:8 (EXTRACTED)",
        "SBLGNT sign site at 1:1 (EXTRACTED)",
        "verse-final our-Lord phrase at 1:4, row-internal by the strategy's measurement (REPORTED)",
    ],
    device_notes=" ".join([
        "Sign verse of this span, as a bare location: 1:1 (EXTRACTED).",
        "Its only difference verse is 1:1, whose reading is disclosed in the rationale (EXTRACTED).",
        "The 1:3-1:4 confessional formula stays inside the prescript (INFERRED); where it begins and ends is a row-internal "
        "question, and the label takes no position on the formula's origin (INFERRED).",
        "The place name at 1:7, %s, is printed by both staged witnesses (EXTRACTED)." % rp(1, 7, 3, 5),
        "Its absence from some witnesses outside the staged set is cross-tradition metadata that no staged file can "
        "verify (UNAVAILABLE).",
        "No RP pilcrow stands inside 1:2-1:7 (EXTRACTED).",
        "A words-of-Jesus layer was considered (INFERRED); none is staged for this letter (INFERRED).",
        ATTR,
    ]),
))

# ---------------------------------------------------------------- W1-002 1:8-1:15
rows.append(dict(
    span="Rom.1.8-Rom.1.15", parent="P02", unit_type="thanksgiving", confidence="medium_low", frontier=True,
    literature_type_guess="epistolary thanksgiving with prayer report, travel wish and statement of obligation",
    boundary_rationale=" ".join([
        "Onset: the THANKSGIVING family formula heads 1:8 as %s, after the prescript has closed on its salutation at "
        "1:7 (EXTRACTED)." % rp(1, 8, 0, 5),
        "The RP pilcrow at 1:8 informs that seam (EXTRACTED).",
        "1:8 is a difference verse and a sign site (EXTRACTED).",
        "SBLGNT reads %s where RP has another preposition, and the seam rests on the formula both witnesses print "
        "(EXTRACTED)." % sb(1, 8, 9, 12),
        "Interior: the thanksgiving runs into the prayer report of 1:9-1:10, the longing of 1:11-1:12, the disclosure "
        "of 1:13 and the obligation of 1:14-1:15, and a first-person singular pronoun stands in 1:8, 1:9, 1:10, 1:12 "
        "and 1:15 (MEASURED).",
        "The TRAVEL formula travel_elthein_pros_hymas stands at 1:10 and again at 1:13, first as %s, so the travel "
        "wish straddles the 1:12/1:13 seam that the DISCLOSURE formula offers (EXTRACTED)." % rp(1, 10, 16, 19),
        "Close: 1:15 ends the statement of eagerness on the gospel-stem infinitive %s (EXTRACTED)." % rp(1, 15, 10, 11),
        "Far side: 1:16 turns from the visit and the debt to a general claim about the gospel as divine power to save "
        "(INFERRED).",
        "It opens %s (EXTRACTED)." % rp(1, 16, 0, 7),
        "SBLGNT reads %s there, with no genitive after the noun (EXTRACTED)." % sb(1, 16, 3, 5),
        "Against this close: 1:16 opens with gar and resumes the gospel stem of 1:15, a link across the seam "
        "(INFERRED).",
        "For it: no first-person singular pronoun stands in 1:16-1:17 (MEASURED), though the verb that opens 1:16 is "
        "itself first person, a reading no staged morphology layer checks (INFERRED).",
        "No RP pilcrow stands at 1:13 or at 1:16 (EXTRACTED).",
        "The rival parent seam 1:15/1:16 is among the questions queued for Fable (EXTRACTED).",
    ]),
    boundary_evidence_refs=[
        "rp:Rom.1.7 [WARRANT-onset:far] the salutation formula closes the prescript: %s (EXTRACTED)" % R_(1, 7, 9, 13),
        "rp:Rom.1.8 [WARRANT-onset:near] THANKSGIVING formula proton_men_eucharisto: %s (EXTRACTED)" % R_(1, 8, 0, 3),
        "sbl:Rom.1.8 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)" % S_(1, 8, 9, 12),
        "rp:Rom.1.8 [DISCLOSURE-mark] RP pilcrow at 1:8 (EXTRACTED)",
        "rp:Rom.1.8-Rom.1.17 [ANCHOR] first-person singular pronoun at 1:8, 1:9, 1:10, 1:12 and 1:15, none in "
        "1:16-1:17 (MEASURED)",
        "rp:Rom.1.10 [DISCLOSURE-device] TRAVEL formula travel_elthein_pros_hymas: %s (EXTRACTED)" % R_(1, 10, 16, 19),
        "rp:Rom.1.12 [WARRANT-rival:far] 1.12/1.13 the clarifying clause that ends the longing (INFERRED)",
        "rp:Rom.1.13 [WARRANT-rival:near] 1.12/1.13 DISCLOSURE formula with VOCATIVE: %s (EXTRACTED)"
        % R_(1, 13, 0, 6),
        "rp:Rom.1.15 [WARRANT-close:near] the gospel-stem infinitive ends the eagerness statement: %s (EXTRACTED)"
        % R_(1, 15, 10, 11),
        "rp:Rom.1.16 [WARRANT-close:far] gar with the gospel stem opens a general claim: %s (EXTRACTED)"
        % R_(1, 16, 0, 3),
        "sbl:Rom.1.16 [DISCLOSURE-mark] difference verse and sign site across the close; SBLGNT reads %s (EXTRACTED)"
        % S_(1, 16, 3, 5),
    ],
    strongest_rejected_alternative=" ".join([
        "A row seam at 1:12/1:13, where the DISCLOSURE formula with VOCATIVE heads 1:13 as %s (EXTRACTED)."
        % rp(1, 13, 0, 6),
        "1:13 is on the cal_no_onset list, and the strategy's device-onset rule lets a row open there only when the "
        "row before has closed (EXTRACTED); 1:12 ends on a clarifying clause of mutual encouragement, which is none of the kinds of "
        "closure that rule names (INFERRED).",
        "With the travel formula on both sides of 1:12/1:13 (EXTRACTED), the split was not taken (INFERRED).",
        "Second rival: one row 1:8-1:17 keeping the thesis inside the thanksgiving (INFERRED); rejected because 1:16-1:17 changes "
        "subject and closes on a citation, and §6 names a thesis row for 1:16-1:17 (INFERRED).",
    ]),
    observed_substrate_signals=[
        "THANKSGIVING proton_men_eucharisto at 1:8 (EXTRACTED)",
        "TRAVEL travel_elthein_pros_hymas at 1:10 and 1:13 (EXTRACTED)",
        "DISCLOSURE disclosure_ou_thelo_agnoein at 1:13 (EXTRACTED)",
        "VOCATIVE adelphoi_any at 1:13 (EXTRACTED)",
        "RP pilcrow at 1:8 (EXTRACTED)",
        "SBLGNT sign site at 1:8 (EXTRACTED)",
        "first-person singular pronoun census over 1:8-1:17 (MEASURED)",
    ],
    device_notes=" ".join([
        "Bare location of the span's one sign verse: 1:8 (EXTRACTED).",
        "1:8 is also the span's one difference verse (EXTRACTED); the preposition after the name differs between the witnesses "
        "(EXTRACTED).",
        "The 1:13 parenthesis on the hindered visit is set off by hyphens in RP and by commas in SBLGNT, edition "
        "punctuation that decides nothing (EXTRACTED).",
        "The place name in 1:15, %s, stands in both staged witnesses (EXTRACTED)." % rp(1, 15, 6, 10),
        "Any witness that lacks it lies outside the staged set and is prose metadata only (UNAVAILABLE).",
        "Mark set: the RP pilcrow at the front seam, 1:8, and none inside the span or at 1:16 (EXTRACTED).",
        ATTR,
    ]),
))

# ---------------------------------------------------------------- W1-003 1:16-1:17
rows.append(dict(
    span="Rom.1.16-Rom.1.17", parent="P02", unit_type="thesis", confidence="medium_low", frontier=True,
    literature_type_guess="thesis statement closed by a scriptural citation",
    boundary_rationale=" ".join([
        "Onset: 1:16 shifts from Paul's visit and obligation to a claim about the gospel as divine power to save every "
        "believer, Jew and Greek (INFERRED).",
        "The verse opens %s (EXTRACTED)." % rp(1, 16, 0, 7),
        "1:16 is a difference verse and a sign site (EXTRACTED).",
        "SBLGNT reads %s, with no genitive after the noun, and both witnesses print the gospel stem on which the seam "
        "is weighed (EXTRACTED)." % sb(1, 16, 3, 5),
        "Near side: 1:15 ends the eagerness statement on the infinitive %s (EXTRACTED)." % rp(1, 15, 10, 11),
        "Against the onset: gar links 1:16 to 1:15 and the gospel stem recurs across the seam, so the row can be read "
        "as the ground of 1:15 rather than a new unit (INFERRED).",
        "For it: 1:16-1:17 carries no first-person singular pronoun, against five verses with one in 1:8-1:15 "
        "(MEASURED).",
        "The predication %s states a general claim, not a travel plan (INFERRED)." % rp(1, 16, 7, 10),
        "Close: 1:17 ends on the CITATION family formula with its quotation, %s, and the citation ends with the verse "
        "(EXTRACTED)." % rp(1, 17, 10, 18),
        "Far side: 1:18 opens %s (EXTRACTED), the revealing verb of 1:17 with a new subject (INFERRED)." % rp(1, 18, 0, 4),
        "The revealing verb stands in 1:17 and 1:18 and nowhere else in this part, a parallel that links the two "
        "parents as much as it divides them (MEASURED).",
        "The RP pilcrow at 1:18 informs the 1:17/1:18 seam (EXTRACTED).",
        "No pilcrow stands at 1:16 (EXTRACTED).",
        "1:17 is neither a difference verse nor a sign site, so RP and SBLGNT print one wording of the citation "
        "(EXTRACTED).",
    ]),
    boundary_evidence_refs=[
        "rp:Rom.1.15 [WARRANT-onset:far] the eagerness statement ends: %s (EXTRACTED)" % R_(1, 15, 10, 11),
        "rp:Rom.1.16 [WARRANT-onset:near] change of subject to the gospel's power: %s (INFERRED)" % R_(1, 16, 0, 7),
        "sbl:Rom.1.16 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)" % S_(1, 16, 3, 5),
        "rp:Rom.1.8-Rom.1.15 [WARRANT-rival:merge] 1.15/1.16 one row 1:8-1:17 would absorb the thanksgiving (INFERRED)",
        "rp:Rom.1.17 [WARRANT-close:near] CITATION formula kathos_gegraptai with its quotation: %s (EXTRACTED)"
        % R_(1, 17, 10, 12),
        "rp:Rom.1.18 [WARRANT-close:far] the revealing verb with a new subject: %s (EXTRACTED)" % R_(1, 18, 0, 4),
        "rp:Rom.1.18 [DISCLOSURE-mark] RP pilcrow at 1:18 informs the close seam (EXTRACTED)",
    ],
    strongest_rejected_alternative=" ".join([
        "The rival parent seam 1:15/1:16, a rhetorical propositio opening at 1:16, is recorded by the strategy and "
        "queued for Fable (EXTRACTED).",
        "At row level the rival is one row 1:8-1:17 that keeps the gar link intact (INFERRED).",
        "Rejected: §6 names a thesis row for 1:16-1:17, and the change of subject and the closing citation give a text "
        "signal at each edge (INFERRED).",
        "A one-verse thesis row at 1:16 alone was also weighed (INFERRED); 1:17 grounds 1:16 with gar and the citation completes "
        "it, so it was not taken (INFERRED).",
    ]),
    observed_substrate_signals=[
        "CITATION kathos_gegraptai at 1:17 (EXTRACTED)",
        "CITATION control gegraptai_any at 1:17 (EXTRACTED)",
        "RP pilcrow at 1:18, across the close (EXTRACTED)",
        "SBLGNT sign site at 1:16 (EXTRACTED)",
        "revealing verb at 1:17 and 1:18 (MEASURED)",
    ],
    device_notes=" ".join([
        "This row's sign verse, given bare: 1:16 (EXTRACTED).",
        "At the difference verse 1:16, RP prints a genitive after the noun that SBLGNT lacks (EXTRACTED).",
        "1:17 cites a prophetic text that the strategy's scrutiny target names as the Habakkuk form (EXTRACTED); no Hebrew or "
        "Septuagint wording is staged, so its relation to the source is metadata (UNAVAILABLE).",
        "The divided readings here (justification and the righteousness of God as attribute, gift or saving action, "
        "and the sense of the doubled faith phrase) belong to their traditions and are reported, not decided (INFERRED); none "
        "moves a seam (INFERRED).",
        "The unit_type names the row's function in the strategy's vocabulary and adjudicates no reading (INFERRED).",
        ATTR,
    ]),
))

# ---------------------------------------------------------------- W1-004 1:18-1:23
rows.append(dict(
    span="Rom.1.18-Rom.1.23", parent="P03", unit_type="argument", confidence="medium_low", frontier=True,
    literature_type_guess="indictment: heading statement of wrath and its grounds",
    boundary_rationale=" ".join([
        "Onset at the parent seam 1:17/1:18: on the near side 1:17 closes on the CITATION formula and its quotation "
        "(EXTRACTED).",
        "On the far side 1:18 opens %s (EXTRACTED), a third-person indictment of human ungodliness under the revealing "
        "verb of 1:17 (INFERRED)." % rp(1, 18, 0, 4),
        "Against the onset: the verse opens with gar and the repeated verb ties it to 1:17 (INFERRED); the strategy "
        "grades this seam B and records the gar as evidence against it (EXTRACTED).",
        "The RP pilcrow at 1:18 informs and does not decide (EXTRACTED).",
        "Interior: 1:19-1:23 grounds the charge, with dioti at 1:19 and 1:21 and gar at 1:20: knowledge of God made "
        "plain, the refusal to glorify or thank, futile reasoning, and the exchange of glory (INFERRED).",
        "Close: 1:23 ends the exchange clause on its list of creatures, a clause opened by %s (EXTRACTED)."
        % rp(1, 23, 0, 4),
        "Far side: %s opens the first of the three handing-over verses (EXTRACTED)." % rp(1, 24, 0, 6),
        "The verb of handing over stands at 1:24, 1:26 and 1:28 (MEASURED).",
        "SBLGNT reads %s at that far-side verse, without the kai (EXTRACTED)." % sb(1, 24, 0, 2),
        "Tested first as a conclusion, the dio of 1:24 draws the handing-over from 1:21-1:23 as its consequence, a link "
        "across the seam (INFERRED); the refrain then opens a sequence the text repeats, so the seam is taken on the "
        "refrain and not on the connective (INFERRED).",
        "The RP pilcrow at 1:24 informs the 1:23/1:24 seam (EXTRACTED).",
        "1:19 and 1:21 are difference verses (EXTRACTED).",
        "SBLGNT reads %s in the first (EXTRACTED)." % sb(1, 19, 9, 12),
        "In the second SBLGNT reads %s (EXTRACTED)." % sb(1, 21, 9, 11),
        "Neither wording touches a seam (INFERRED).",
    ]),
    boundary_evidence_refs=[
        "rp:Rom.1.17 [WARRANT-onset:far] CITATION formula with its quotation closes the thesis: %s (EXTRACTED)"
        % R_(1, 17, 10, 12),
        "rp:Rom.1.18 [WARRANT-onset:near] the revealing verb with a new subject: %s (EXTRACTED)" % R_(1, 18, 0, 4),
        "rp:Rom.1.18 [DISCLOSURE-mark] RP pilcrow at 1:18 (EXTRACTED)",
        "sbl:Rom.1.19 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)" % S_(1, 19, 9, 12),
        "sbl:Rom.1.21 [DISCLOSURE-note] difference verse; SBLGNT reads %s (EXTRACTED)" % S_(1, 21, 9, 11),
        "rp:Rom.1.23 [WARRANT-close:near] the exchange clause: %s (EXTRACTED)" % R_(1, 23, 0, 4),
        "rp:Rom.1.24 [WARRANT-close:far] first handing-over refrain: %s (EXTRACTED)" % R_(1, 24, 0, 6),
        "sbl:Rom.1.24 [DISCLOSURE-mark] difference verse and sign site across the close; SBLGNT reads %s (EXTRACTED)"
        % S_(1, 24, 0, 2),
        "rp:Rom.1.24 [DISCLOSURE-mark] RP pilcrow at 1:24 informs the close seam (EXTRACTED)",
        "rp:Rom.1.24-Rom.1.28 [ANCHOR] the handing-over verb at 1:24, 1:26 and 1:28 (MEASURED)",
        "rp:Rom.1.20 [ANCHOR] gar grounds the charge inside the span (INFERRED)",
    ],
    strongest_rejected_alternative=" ".join([
        "A split 1:18 | 1:19-1:23, the heading verse alone and then its grounds (INFERRED).",
        "Rejected: 1:19 opens with dioti and grounds 1:18 directly, so 1:18 cannot stand as a one-verse row (INFERRED).",
        "A row 1:18-1:25 carrying the first handing-over and the doxology was also weighed (INFERRED); it was rejected because the "
        "refrain at 1:24 opens a three-step sequence (MEASURED).",
        "This row sits in the strategy's expected low-confidence region 1:15-1:18, and the gar link at its onset keeps "
        "it at medium_low (EXTRACTED).",
    ]),
    observed_substrate_signals=[
        "RP pilcrow at 1:18 and at 1:24 (EXTRACTED)",
        "SBLGNT sign site at 1:19 (EXTRACTED)",
        "handing-over verb census over the parent (MEASURED)",
        "non-family dio at 1:24, listed in the strategy's a2 note (EXTRACTED)",
    ],
    device_notes=" ".join([
        "Sign verse inside the span, bare: 1:19 (EXTRACTED).",
        "Difference verses inside the span: 1:19 and 1:21, both disclosed in the rationale (EXTRACTED).",
        "No inventory family hits 1:18-1:23 (EXTRACTED).",
        "The interior pivots on dioti and gar, connectives no family carries (INFERRED).",
        ATTR,
    ]),
))

# ---------------------------------------------------------------- W1-005 1:24-1:25
rows.append(dict(
    span="Rom.1.24-Rom.1.25", parent="P03", unit_type="argument", confidence="medium", frontier=True,
    literature_type_guess="indictment: first handing-over, closed by a doxology",
    boundary_rationale=" ".join([
        "Onset: %s, the first handing-over verse, after 1:23 has closed the exchange clause (EXTRACTED)."
        % rp(1, 24, 0, 6),
        "The verb of handing over recurs at 1:26 and 1:28 (MEASURED).",
        "1:24 is a difference verse and a sign site (EXTRACTED).",
        "SBLGNT reads %s without the kai RP prints, and both witnesses print the connective and the verb on which the "
        "seam rests (EXTRACTED)." % sb(1, 24, 0, 2),
        "This dio is not on the cal_no_onset list, and the strategy's a2 note lists it among non-family inferentials "
        "(EXTRACTED).",
        "Tested first as a conclusion, it presents the handing-over as the consequence of 1:21-1:23, a link across the "
        "seam (INFERRED).",
        "The RP pilcrow at 1:24 informs (EXTRACTED).",
        "Close: 1:25 ends on a doxology, %s, and the verse closes on amen (EXTRACTED); the DOXOLOGY and DOXOLOGY_AMEN families hit "
        "1:25 (EXTRACTED)." % rp(1, 25, 18, 24),
        "Far side: %s opens 1:26 with INFERENTIAL dia touto and the second handing-over (EXTRACTED)." % rp(1, 26, 0, 6),
        "The RP pilcrow at 1:26 informs the 1:25/1:26 seam (EXTRACTED).",
    ]),
    boundary_evidence_refs=[
        "rp:Rom.1.23 [WARRANT-onset:far] the exchange clause closes: %s (EXTRACTED)" % R_(1, 23, 0, 4),
        "rp:Rom.1.24 [WARRANT-onset:near] first handing-over refrain: %s (EXTRACTED)" % R_(1, 24, 0, 6),
        "sbl:Rom.1.24 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)" % S_(1, 24, 0, 2),
        "rp:Rom.1.24 [DISCLOSURE-mark] RP pilcrow at 1:24 (EXTRACTED)",
        "rp:Rom.1.25 [WARRANT-close:near] DOXOLOGY and DOXOLOGY_AMEN formula: %s (EXTRACTED)" % R_(1, 25, 20, 24),
        "rp:Rom.1.26 [WARRANT-close:far] INFERENTIAL dia touto with the second refrain: %s (EXTRACTED)"
        % R_(1, 26, 0, 3),
        "rp:Rom.1.26 [DISCLOSURE-mark] RP pilcrow at 1:26 informs the close seam (EXTRACTED)",
        "rp:Rom.1.26-Rom.1.27 [WARRANT-rival:merge] 1.25/1.26 one row 1:24-1:27 would keep the doxology inside it "
        "(INFERRED)",
    ],
    strongest_rejected_alternative=" ".join([
        "One row 1:24-1:27 that keeps the 1:25 doxology inside it, since the strategy's §2 device table calls the 1:25 "
        "doxology row-internal (EXTRACTED).",
        "Rejected on the text's own signals: the doxology with amen ends the relative clause on the exchange of truth, "
        "and dia touto with the repeated refrain heads 1:26 (EXTRACTED).",
        "§7 also keys this parent's rows on the refrains and on the dia touto at 1:26 (EXTRACTED).",
        "This row reads §2's phrase as 'not a parent closure', an INFERRED reading flagged for review (INFERRED).",
        "A merge with 1:18-1:23 was weighed and rejected because the refrain opens a repeated sequence (MEASURED).",
    ]),
    observed_substrate_signals=[
        "DOXOLOGY eulogetos_eis_tous_aionas at 1:25 (EXTRACTED)",
        "DOXOLOGY_AMEN amen at 1:25 (EXTRACTED)",
        "INFERENTIAL dia_touto at 1:26, across the close (EXTRACTED)",
        "RP pilcrow at 1:24 and 1:26 (EXTRACTED)",
        "SBLGNT sign site at 1:24 (EXTRACTED)",
    ],
    device_notes=" ".join([
        "Bare location of the sign verse here: 1:24, which carries two signs (EXTRACTED).",
        "At 1:24 SBLGNT also differs at the verse end, %s (EXTRACTED)." % sb(1, 24, 19, 20),
        "The 1:25 doxology is the only doxology in this part and closes a relative clause, not a parent (INFERRED).",
        "The tension between §2's 'row-internal' and §7's refrain rows is reported upward, not patched (INFERRED).",
        ATTR,
    ]),
))

# ---------------------------------------------------------------- W1-006 1:26-1:27
rows.append(dict(
    span="Rom.1.26-Rom.1.27", parent="P03", unit_type="argument", confidence="medium", frontier=False,
    literature_type_guess="indictment: second handing-over with its instance",
    boundary_rationale=" ".join([
        "Onset: INFERENTIAL dia touto heads 1:26 with the second handing-over, %s (EXTRACTED)." % rp(1, 26, 0, 6),
        "1:26 is on the cal_no_onset list, and the row before has closed: the 1:25 doxology ends on amen, the hit of "
        "DOXOLOGY and DOXOLOGY_AMEN at 1:25 (EXTRACTED).",
        "Tested first as a conclusion, dia touto draws the second handing-over from the exchange of 1:25 and then opens "
        "the next step of the refrain (INFERRED).",
        "The RP pilcrow at 1:26 informs (EXTRACTED).",
        "Interior: gar within 1:26 introduces the instance of the women, and 1:27 extends it to the men with a likewise "
        "clause (INFERRED).",
        "1:27 is a difference verse and a sign site (EXTRACTED).",
        "SBLGNT reads %s near the verse end (EXTRACTED)." % sb(1, 27, 33, 35),
        "Close: 1:27 ends on the recompense clause (INFERRED).",
        "Far side: %s opens the third handing-over sequence (EXTRACTED)." % rp(1, 28, 0, 4),
        "Its kai is a link to what precedes, evidence against the seam (INFERRED), and the refrain verb at 1:28 "
        "completes the triad (MEASURED).",
        "The RP pilcrow at 1:28 informs the 1:27/1:28 seam (EXTRACTED).",
    ]),
    boundary_evidence_refs=[
        "rp:Rom.1.25 [WARRANT-onset:far] doxology with amen closes the row before: %s (EXTRACTED)" % R_(1, 25, 20, 24),
        "rp:Rom.1.26 [WARRANT-onset:near] INFERENTIAL dia touto with the second refrain: %s (EXTRACTED)"
        % R_(1, 26, 0, 6),
        "rp:Rom.1.26 [DISCLOSURE-mark] RP pilcrow at 1:26 (EXTRACTED)",
        "sbl:Rom.1.27 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)"
        % S_(1, 27, 33, 35),
        "rp:Rom.1.27 [WARRANT-close:near] the recompense clause ends the instance (INFERRED)",
        "rp:Rom.1.28 [WARRANT-close:far] third handing-over: %s (EXTRACTED)" % R_(1, 28, 0, 4),
        "rp:Rom.1.28 [DISCLOSURE-mark] RP pilcrow at 1:28 informs the close seam (EXTRACTED)",
    ],
    strongest_rejected_alternative=" ".join([
        "One row 1:26-1:32, from the second handing-over through the vice catalogue (INFERRED).",
        "Rejected because 1:28 repeats the refrain verb (MEASURED) with a new object, an unfit mind, and opens the "
        "catalogue as the third step of the sequence (INFERRED).",
        "The merge 1:24-1:27 is recorded in the row before (INFERRED).",
    ]),
    observed_substrate_signals=[
        "INFERENTIAL dia_touto at 1:26 (EXTRACTED)",
        "DOXOLOGY_AMEN at 1:25, the near-side closure (EXTRACTED)",
        "RP pilcrow at 1:26 and 1:28 (EXTRACTED)",
        "SBLGNT sign site at 1:27 (EXTRACTED)",
    ],
    device_notes=" ".join([
        "The one sign verse of the span, bare: 1:27 (EXTRACTED).",
        "At 1:27 the witnesses also spell the word for the men differently (EXTRACTED).",
        "1:26-1:27 carry divided reception: readings that take the verses as a general moral judgment on same-sex "
        "relations, and readings that restrict their referent to particular practices, to the idolatry frame of "
        "1:23-1:25 or to the cultural setting, are attributed to their traditions and not adjudicated (INFERRED); none moves a seam "
        "(INFERRED).",
        ATTR,
    ]),
))

# ---------------------------------------------------------------- W1-007 1:28-1:32
rows.append(dict(
    span="Rom.1.28-Rom.1.32", parent="P03", unit_type="argument", confidence="medium", frontier=False,
    literature_type_guess="indictment: third handing-over and vice catalogue with summary",
    boundary_rationale=" ".join([
        "Onset: the third handing-over, %s (EXTRACTED)." % rp(1, 28, 0, 6),
        "1:28 is not on the cal_no_onset list (EXTRACTED); its kai is a link to 1:27 (INFERRED), and the refrain verb "
        "completes the sequence begun at 1:24 (MEASURED).",
        "The RP pilcrow at 1:28 informs (EXTRACTED).",
        "Interior: the catalogue 1:29-1:31 depends on the handing-over clause, and 1:32 sums up with a relative clause "
        "on knowing God's decree (INFERRED).",
        "1:29 and 1:31 are difference verses and sign sites (EXTRACTED).",
        "SBLGNT reads %s in the first, without a vice RP lists (EXTRACTED)." % sb(1, 29, 2, 4),
        "In the second SBLGNT reads %s, again one item shorter (EXTRACTED)." % sb(1, 31, 1, 4),
        "Close at the parent seam 1:32/2:1: 1:32 ends the third-person catalogue on %s (EXTRACTED)."
        % rp(1, 32, 18, 23),
        "Far side: the APOSTROPHE family formula (EXTRACTED) and a turn to the second person singular (INFERRED) open "
        "the next verse, %s (EXTRACTED)." % rp(2, 1, 0, 5),
        "Against the seam: the dio of 2:1 links the address to 1:32 (INFERRED), and the without-excuse stem stands at "
        "1:20 and again at 2:1 (MEASURED).",
        "No RP pilcrow stands at 2:1 (EXTRACTED).",
    ]),
    boundary_evidence_refs=[
        "rp:Rom.1.27 [WARRANT-onset:far] the recompense clause ends the instance (INFERRED)",
        "rp:Rom.1.28 [WARRANT-onset:near] third handing-over: %s (EXTRACTED)" % R_(1, 28, 0, 4),
        "rp:Rom.1.28 [DISCLOSURE-mark] RP pilcrow at 1:28 (EXTRACTED)",
        "sbl:Rom.1.29 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)" % S_(1, 29, 2, 4),
        "sbl:Rom.1.31 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)" % S_(1, 31, 1, 4),
        "rp:Rom.1.32 [WARRANT-close:near] the catalogue's summary ends: %s (EXTRACTED)" % R_(1, 32, 18, 23),
        "rp:Rom.2.1 [WARRANT-close:far] APOSTROPHE formula o_anthrope with second person singular: %s (EXTRACTED)"
        % R_(2, 1, 0, 5),
        "rp:Rom.1.20 [ANCHOR] the without-excuse stem, recurring at the far-side verse (MEASURED)",
        "rp:Rom.1.32 [WARRANT-rival:near] 1.31/1.32 the summary clause as a rival onset (INFERRED)",
        "rp:Rom.1.31 [WARRANT-rival:far] 1.31/1.32 the last list verse (INFERRED)",
    ],
    strongest_rejected_alternative=" ".join([
        "A row seam at 1:31/1:32 that would isolate the summary relative clause of 1:32 (INFERRED).",
        "Rejected: 1:32 opens with a relative pronoun whose antecedent is the subject of the catalogue, and a "
        "one-verse argument row is not justified there (INFERRED).",
        "A seam at 1:28/1:29 separating the catalogue from its handing-over clause was rejected because the catalogue "
        "depends on 1:28 (INFERRED).",
    ]),
    observed_substrate_signals=[
        "RP pilcrow at 1:28 (EXTRACTED)",
        "APOSTROPHE o_anthrope at 2:1, across the close (EXTRACTED)",
        "SBLGNT sign sites at 1:29 and 1:31 (EXTRACTED)",
        "without-excuse stem at 1:20 and 2:1 (MEASURED)",
    ],
    device_notes=" ".join([
        "Sign verses within the span, bare: 1:29 and 1:31 (EXTRACTED).",
        "Both are also difference verses, each with one vice fewer in SBLGNT (EXTRACTED).",
        "The catalogue's punctuation differs between the editions and decides nothing (EXTRACTED).",
        ATTR,
    ]),
))

# ---------------------------------------------------------------- W1-008 2:1-2:5
rows.append(dict(
    span="Rom.2.1-Rom.2.5", parent="P04", unit_type="diatribe_exchange", confidence="medium_low", frontier=True,
    literature_type_guess="diatribal apostrophe to a judging interlocutor, with questions and their answer",
    boundary_rationale=" ".join([
        "Onset at the parent seam 1:32/2:1: on the near side 1:32 closes the third-person catalogue (INFERRED).",
        "On the far side the APOSTROPHE family formula opens 2:1 (EXTRACTED) with a second-person singular address "
        "(INFERRED), %s (EXTRACTED)."
        % rp(2, 1, 0, 5),
        "The dio links the address back to 1:32, which the strategy records as evidence against this A seam "
        "(EXTRACTED).",
        "No RP pilcrow stands at 2:1 (EXTRACTED).",
        "Interior: 2:2 interposes a first-person plural principle (INFERRED), and the apostrophe recurs as %s (EXTRACTED)."
        % rp(2, 3, 0, 5),
        "RP prints a question mark at 2:3 and at 2:4 and at no other verse of this part (MEASURED).",
        "§2's ruling that a question never closes a row keeps both questions inside this row (EXTRACTED).",
        "Close: 2:5 answers them with the addressee's own case (INFERRED), opening %s (EXTRACTED)." % rp(2, 5, 0, 5),
        "A second-person singular pronoun stands in 2:1, 2:3, 2:4 and 2:5 and in no verse from 2:6 to 2:16 "
        "(MEASURED).",
        "2:5 is a difference verse and a sign site (EXTRACTED).",
        "SBLGNT reads %s where RP joins the two nouns with kai (EXTRACTED)." % sb(2, 5, 15, 17),
        "Far side: 2:6 states the rule of recompense to each person in the third person (INFERRED), as %s (EXTRACTED)."
        % rp(2, 6, 0, 7),
        "Against this close: 2:6 is a relative clause on the closing noun of 2:5, so the seam falls inside one sentence "
        "(INFERRED), and the day noun of 2:5 returns at 2:16 (MEASURED).",
        "The row is held at medium_low for that reason (INFERRED).",
    ]),
    boundary_evidence_refs=[
        "rp:Rom.1.32 [WARRANT-onset:far] the third-person catalogue ends: %s (EXTRACTED)" % R_(1, 32, 18, 23),
        "rp:Rom.2.1 [WARRANT-onset:near] APOSTROPHE formula o_anthrope with second person singular: %s (EXTRACTED)"
        % R_(2, 1, 0, 5),
        "rp:Rom.2.3 [DISCLOSURE-device] APOSTROPHE formula recurs: %s (EXTRACTED)" % R_(2, 3, 3, 5),
        "rp:Rom.2.3-Rom.2.4 [ANCHOR] RP question marks at both verses (MEASURED)",
        "rp:Rom.2.5 [WARRANT-close:near] the addressee's own case: %s (EXTRACTED)" % R_(2, 5, 8, 14),
        "sbl:Rom.2.5 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)" % S_(2, 5, 15, 17),
        "rp:Rom.2.6 [WARRANT-close:far] general rule in the third person: %s (EXTRACTED)" % R_(2, 6, 0, 3),
        "rp:Rom.2.1-Rom.2.16 [ANCHOR] second-person singular pronoun at 2:1, 2:3, 2:4 and 2:5 only (MEASURED)",
        "rp:Rom.2.6-Rom.2.11 [WARRANT-rival:merge] 2.5/2.6 one row 2:1-2:11 would keep the sentence of 2:5-2:8 whole "
        "(INFERRED)",
    ],
    strongest_rejected_alternative=" ".join([
        "One row 2:1-2:11, which keeps the sentence of 2:5-2:8 whole and ends on God's impartiality at 2:11 "
        "(INFERRED).",
        "Rejected because an 11-verse row would hide the change of addressee: the singular address ends at 2:5 "
        "(MEASURED), and 2:6-2:11 is framed by recompense to each at 2:6 and by impartiality at 2:11 (INFERRED).",
        "A row ending at 2:4 is barred by §2 ruling 1, since 2:4 is a question (EXTRACTED).",
    ]),
    observed_substrate_signals=[
        "APOSTROPHE o_anthrope at 2:1 and 2:3 (EXTRACTED)",
        "RP question marks at 2:3 and 2:4 (MEASURED)",
        "second-person singular pronoun census over 2:1-2:16 (MEASURED)",
        "SBLGNT sign site at 2:5 (EXTRACTED)",
        "no RP pilcrow in 2:1-2:6 (EXTRACTED)",
    ],
    device_notes=" ".join([
        "Sign verse of the span, bare: 2:5 (EXTRACTED).",
        "2:5 is the span's only difference verse (EXTRACTED); the kai between the two nouns is RP's (EXTRACTED).",
        "Voice extent: the address is Paul's to a singular interlocutor, who is given no words of his own in 2:1-2:5 (INFERRED); "
        "who that addressee is (a gentile moralist, a Jewish interlocutor, or any judge) is divided among readers, and "
        "this row decides nothing it cannot measure (INFERRED).",
        ATTR,
    ]),
))

# ---------------------------------------------------------------- W1-009 2:6-2:11
rows.append(dict(
    span="Rom.2.6-Rom.2.11", parent="P04", unit_type="argument", confidence="medium_low", frontier=True,
    literature_type_guess="principle of judgment by works framed by an impartiality clause",
    boundary_rationale=" ".join([
        "Onset: %s (EXTRACTED) states the rule of recompense in the third person (INFERRED)." % rp(2, 6, 0, 7),
        "No second-person singular pronoun stands in 2:6-2:16 (MEASURED).",
        "Near side: 2:5 closes the address to the judge on his own stored-up wrath (INFERRED).",
        "Against the onset: 2:6 opens with a relative pronoun on the last noun of 2:5, so the row begins inside a "
        "sentence (INFERRED).",
        "2:6 carries no citation formula, being in neither the CITATION family nor the §2 sweep list (EXTRACTED).",
        "Whether it echoes a scriptural wording cannot be settled by a formula census (UNAVAILABLE).",
        "Interior: 2:7-2:10 distribute recompense to doers of good and of evil in a crossed order (INFERRED), and the "
        "Jew-and-Greek pairing of 1:16 returns at 2:9 and 2:10 (MEASURED).",
        "2:8 is a difference verse and a sign site (EXTRACTED).",
        "SBLGNT reads %s where RP prints the two nouns in the other order (EXTRACTED)." % sb(2, 8, 12, 15),
        "Close: 2:11 grounds the distribution with gar on God's impartiality (INFERRED), %s (EXTRACTED)." % rp(2, 11, 0, 7),
        "SBLGNT spells the noun %s, and 2:11 is a difference verse on that spelling (EXTRACTED)." % sb(2, 11, 3, 4),
        "The recompense rule of 2:6 and the impartiality ground of 2:11 frame 2:7-2:10 as one unit (INFERRED).",
        "Far side: 2:12 opens with gar and brings in the law, %s (EXTRACTED)." % rp(2, 12, 0, 4),
        "No word of the law stem stands in 1:1-2:11, while it stands in 2:12, 2:13, 2:14 and 2:15 (MEASURED).",
        "Against the close: the gar of 2:12 grounds 2:11, a link across the seam (INFERRED).",
    ]),
    boundary_evidence_refs=[
        "rp:Rom.2.5 [WARRANT-onset:far] the address ends on the addressee's own case (INFERRED)",
        "rp:Rom.2.6 [WARRANT-onset:near] the rule of recompense in the third person: %s (EXTRACTED)" % R_(2, 6, 0, 7),
        "sbl:Rom.2.8 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)" % S_(2, 8, 12, 15),
        "rp:Rom.2.9-Rom.2.10 [ANCHOR] the Jew-and-Greek pairing recurs (MEASURED)",
        "rp:Rom.2.11 [WARRANT-close:near] impartiality ground: %s (EXTRACTED)" % R_(2, 11, 0, 7),
        "sbl:Rom.2.11 [DISCLOSURE-note] difference verse on a spelling; SBLGNT reads %s (EXTRACTED)" % S_(2, 11, 3, 4),
        "rp:Rom.2.12 [WARRANT-close:far] the law vocabulary enters: %s (EXTRACTED)" % R_(2, 12, 0, 4),
        "rp:Rom.1.1-Rom.2.15 [ANCHOR] law-stem census, first at 2:12 (MEASURED)",
        "rp:Rom.2.12-Rom.2.16 [WARRANT-rival:merge] 2.11/2.12 one row 2:6-2:16 would run to the day of judgment "
        "(INFERRED)",
    ],
    strongest_rejected_alternative=" ".join([
        "Rival: one row 2:6-2:16 holding the whole judgment-by-works argument to the day named in 2:16 (INFERRED).",
        "Rejected because the law vocabulary enters at 2:12 (MEASURED) and 2:11 closes the frame opened at 2:6 "
        "(INFERRED).",
        "Second rival: the merge 2:1-2:11 recorded in the row before (INFERRED).",
    ]),
    observed_substrate_signals=[
        "SBLGNT sign site at 2:8 (EXTRACTED)",
        "law-stem census over 1:1-2:16 (MEASURED)",
        "Jew-and-Greek pairing at 1:16, 2:9 and 2:10 (MEASURED)",
        "no RP pilcrow in 2:6-2:12 (EXTRACTED)",
    ],
    device_notes=" ".join([
        "Bare location of the sign verse: 2:8 (EXTRACTED).",
        "Difference verses of the span: 2:8 and 2:11, both disclosed above (EXTRACTED).",
        "At 2:8 SBLGNT also prints a shorter form of the participle for disobeying (EXTRACTED).",
        "The crossed order of 2:7-2:10 is this row's reading of the structure, not a measured fact (INFERRED).",
        ATTR,
    ]),
))

# ---------------------------------------------------------------- W1-010 2:12-2:16
rows.append(dict(
    span="Rom.2.12-Rom.2.16", parent="P04", unit_type="argument", confidence="medium_low", frontier=True,
    literature_type_guess="argument on law and judgment with a parenthesis on the nations",
    boundary_rationale=" ".join([
        "Onset: %s opens the law vocabulary, which stands in 2:12-2:15 and in no earlier verse of the letter "
        "(MEASURED)." % rp(2, 12, 0, 4),
        "Near side: 2:11 closes the recompense frame on the impartiality ground (INFERRED).",
        "Against the onset: gar ties 2:12 to 2:11 as its ground (INFERRED).",
        "Interior: 2:13 grounds 2:12 with the contrast of those who hear and those who do (INFERRED).",
        "2:14-2:15 is a parenthesis on nations who do by nature what the law requires (INFERRED), the hazard the "
        "strategy names for this region (EXTRACTED).",
        "Its extent, 2:14-2:15 or 2:13-2:15, is decided by no text signal measured here (INFERRED).",
        "2:13 and 2:14 are difference verses and sign sites (EXTRACTED).",
        "SBLGNT reads %s in the first, without the article (EXTRACTED)." % sb(2, 13, 3, 5),
        "In the second SBLGNT reads %s for the verb (EXTRACTED)." % sb(2, 14, 11, 12),
        "Close at the parent seam 2:16/2:17: 2:16 ends on the day of judgment and the gospel formula, opening "
        "%s (EXTRACTED)." % rp(2, 16, 0, 6),
        "2:16 attaches across the parenthesis to 2:13 or 2:15, so it cannot open or close a row by itself (INFERRED).",
        "2:16 is a difference verse and a sign site (EXTRACTED).",
        "SBLGNT reads %s at its end, the names in the other order (EXTRACTED)." % sb(2, 16, 15, 17),
        "Far side: 2:17 names its addressee in the second person singular (INFERRED), %s (EXTRACTED)." % rp(2, 17, 0, 4),
        "SBLGNT reads %s for the opening particle, and the seam rests on the named addressee both print (EXTRACTED)."
        % sb(2, 17, 0, 4),
        "The RP pilcrow at 2:17 informs the 2:16/2:17 seam (EXTRACTED).",
        "The second-person singular pronoun returns at 2:17 after none in 2:6-2:16 (MEASURED).",
    ]),
    boundary_evidence_refs=[
        "rp:Rom.2.11 [WARRANT-onset:far] impartiality ground closes the frame (INFERRED)",
        "rp:Rom.2.12 [WARRANT-onset:near] the law vocabulary enters: %s (EXTRACTED)" % R_(2, 12, 0, 4),
        "sbl:Rom.2.13 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)" % S_(2, 13, 3, 5),
        "sbl:Rom.2.14 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)"
        % S_(2, 14, 11, 12),
        "rp:Rom.2.16 [WARRANT-close:near] the day of judgment clause: %s (EXTRACTED)" % R_(2, 16, 0, 6),
        "sbl:Rom.2.16 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads %s (EXTRACTED)"
        % S_(2, 16, 15, 17),
        "rp:Rom.2.17 [WARRANT-close:far] named addressee in the second person singular: %s (EXTRACTED)"
        % R_(2, 17, 0, 4),
        "sbl:Rom.2.17 [DISCLOSURE-mark] difference verse and sign site across the close; SBLGNT reads %s (EXTRACTED)"
        % S_(2, 17, 0, 4),
        "rp:Rom.2.17 [DISCLOSURE-mark] RP pilcrow at 2:17 informs the close seam (EXTRACTED)",
        "rp:Rom.2.14 [WARRANT-rival:near] 2.13/2.14 the parenthesis as a rival onset (INFERRED)",
        "rp:Rom.2.13 [WARRANT-rival:far] 2.13/2.14 the hearers-and-doers ground (INFERRED)",
        "rp:Rom.2.15 [ANCHOR] last verse of the parenthesis, law stem present (MEASURED)",
    ],
    strongest_rejected_alternative=" ".join([
        "A row seam at 2:13/2:14 that would set the parenthesis apart (INFERRED).",
        "Rejected: 2:16 completes the sentence the parenthesis interrupts, so a seam before 2:14 or after 2:15 would "
        "split that sentence or strand 2:16 (INFERRED).",
        "The merge with 2:6-2:11 is recorded in the row before (INFERRED).",
    ]),
    observed_substrate_signals=[
        "SBLGNT sign sites at 2:13, 2:14 and 2:16 (EXTRACTED)",
        "RP pilcrow at 2:17, across the close (EXTRACTED)",
        "law-stem census over 1:1-2:17 (MEASURED)",
        "second-person singular pronoun returns at 2:17 (MEASURED)",
    ],
    device_notes=" ".join([
        "Sign verses of this span, as bare locations: 2:13, 2:14 and 2:16 (EXTRACTED).",
        "At 2:13 SBLGNT carries three signs and reads no article before either law noun (EXTRACTED).",
        "At 2:16 SBLGNT also prints the verb of judging with a different accent inside a sign span (EXTRACTED).",
        "The 2:14-2:15 parenthesis carries divided readings (gentiles who keep the law by nature, or gentile believers) "
        "that are attributed to their traditions and not adjudicated (INFERRED); none moves a seam (INFERRED).",
        "This row sits in the strategy's expected low-confidence region 2:12-2:24 (EXTRACTED).",
        ATTR,
    ]),
))

out = []
for n, r in enumerate(rows, 1):
    o = {
        "decision_id": "W1-%03d" % n, "book": COMMON["book"], "model_id": COMMON["model_id"], "chunk_index_in_book": n,
        "span": r["span"], "boundary_rationale": r["boundary_rationale"],
        "boundary_evidence_refs": r["boundary_evidence_refs"],
        "strongest_rejected_alternative": r["strongest_rejected_alternative"],
        "literature_type_guess": r["literature_type_guess"], "confidence": r["confidence"],
        "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": True,
        "frontier_flag_considered": r["frontier"], "non_authorizing": True, "review_status": "pending",
        "parent_collection": PARENT[r["parent"]], "unit_type": r["unit_type"], "writer_part": "W1",
        "writer_decision_id": "W1-%d" % n, "writer_attempt_id": "rom_writer_W1_a1",
        "observed_substrate_signals": r["observed_substrate_signals"],
        "device_notes": r["device_notes"].replace("@@ATTR@@", "%s (EXTRACTED): %s (EXTRACTED)." % (LEADS[n - 1], ATTR_LINE)),
        "language": "G",
    }
    out.append(o)
Path(sys.argv[1]).write_bytes(("\n".join(json.dumps(o, ensure_ascii=False) for o in out) + "\n").encode("utf-8"))
print("wrote", len(out), "rows to", sys.argv[1])
