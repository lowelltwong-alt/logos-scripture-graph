"""Build lens_L1_W3.json. Greek is sliced from the witness files by word index, never typed; every `old` is copied
from the row by ASCII anchors and asserted unique; every Greek run in the deliverable is re-collated at the end."""
import hashlib, importlib.util, json, re, sys

SP = "C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable\\sp_durable\\"
REV = SP + "Rev\\"
W = "C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\436798171448\\scratchpad\\rev_r\\lane_L1_W3\\work\\"
OUT = "C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\436798171448\\scratchpad\\rev_r\\lane_L1_W3\\lens_L1_W3.json"
PRINT_ONLY = len(sys.argv) > 1 and sys.argv[1] == "--slices"

spec = importlib.util.spec_from_file_location("rev_lib", REV + "tools\\rev_lib.py")
rl = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rl; spec.loader.exec_module(rl)
wit = rl.load_witnesses()
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in open(W + "W3_rows.jsonl", encoding="utf-8") if l.strip()}
strat = open(REV + "book_strategy_Rev.md", encoding="utf-8").read()
t3b = json.load(open(REV + "phase0_landed\\T3B\\t3_ruling_t3b.json", encoding="utf-8"))["writer_brief_bindings"]
rep = json.load(open(W + "check_report.json", encoding="utf-8"))


def rpw(c, v, i, j):
    words = wit["rp"][(c, v)].split(" ")
    s = " ".join(words[i:j + 1]).rstrip(",.\u00B7\u0387;:")
    assert s and s in wit["rp"][(c, v)], (c, v, i, j)
    return s


def S(sub):
    """copy an English sentence of the strategy by script; assert it is there once."""
    assert strat.count(sub) == 1, sub[:60]
    return sub


def cut(rid, field, start, end):
    """the exact substring of a row field from ASCII anchor `start` through the first `end` after it; unique."""
    t = rows[rid][field]
    i = t.index(start)
    k = t.index(end, i) + len(end)
    s = t[i:k]
    assert t.count(s) == 1, (rid, field, s[:50])
    return s


K51 = rpw(5, 1, 0, 1)
G49 = rpw(4, 9, 0, 5)
G410 = rpw(4, 10, 0, 4)
G512 = rpw(5, 12, 3, 8)
G57 = rpw(5, 7, 0, 3)
G42 = rpw(4, 2, 2, 4)
G511 = rpw(5, 11, 0, 3)
G41V = rpw(4, 1, 21, 25)
if PRINT_ONLY:
    for n, s in (("K51", K51), ("G49", G49), ("G410", G410), ("G512", G512), ("G57", G57), ("G42", G42), ("G511", G511), ("G41V", G41V)):
        print(n, s)
    raise SystemExit(0)

R3 = S("A hymn stays in the row of the scene it answers, with its speech-introduction verse.")
S6 = S("A hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it; otherwise it stays in the row of the scene it answers.")
R4a = S("Narrated order, never event order. Describe the order in which the text narrates.")
R4b = S("The text's own time words are quoted and cited, not paraphrased.")
R3g = S("A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED")
R3t = S("Every count, mark claim, device claim, witness reading and denial carries its tier word")
OS = S("the kai eidon verses inside one scene (5:1-5:14, 20:11-20:15)")
H7 = S("A hymn split from the scene it closes.")
LA = S("(a) kai eidon inside a scene whose participants continue is row-internal (for example 5:2, 5:6, 15:2, 20:12)")
DENY = [b for b in t3b if b.startswith("write a denial only as")][0]

legein = rep["byte_facts"]["legein_forms_rp_4_5"]
dev = rep["device_hits_rp"]
sbl41_signs = sum(1 for ch in wit["sbl"][(4, 1)] if "\u2E00" <= ch <= "\u2E05")

F = []


def fnd(rid, field, kind, tier, evidence, old=None, new=None, reason=None):
    if old is not None:
        assert rows[rid][field].count(old) == 1, (rid, field, old[:60])
        corr = {"field": field, "old": old, "new": new}
    else:
        corr = None
    d = {"id": "L1-W3-%03d" % (len(F) + 1), "row_id": rid, "field": field, "kind": kind, "tier": tier,
         "evidence": evidence, "exact_correction": corr}
    if corr is None:
        d["no_correction_reason"] = reason
    F.append(d)


# 1. W3-001 seam 4:8/4:9 against ruling 3
fnd("W3-001", "strongest_rejected_alternative", "CONCERN", "row", [
    "book_strategy_Rev.md §2 ruling 3 (line 87): \"" + R3 + "\"",
    "book_strategy_Rev.md §6 (line 229): \"" + S6 + "\"",
    "Rev_rp.txt Rev.4.9 opens " + G49 + " (rp:Rev.4.9): the falling and the speech of the elders in 4:10-4:11 are set under the creatures' giving of glory, the act of 4:8, which both W3-001 and W3-002 say 4:9 takes up (their strongest_rejected_alternative fields).",
    "W3-001 strongest_rejected_alternative rejects the one-row rival only on §8 rule 6 signals (a narrative verb with a new subject; a response by another group), which mark where the speech of 4:8 ends, not where a row ends; ruling 3 is cited in boundary_rationale for the hymn of 4:8 only, and neither row weighs it for the hymn of 4:11 that answers 4:8.",
    "check_l1.py on Rev_rp.txt and rev_device_inventory.json (MEASURED): legein forms in chapter 4 stand at 4:1, 4:8 and 4:10 only; the only family hit at 4:9 is DOXOLOGY, a closing_candidate whose member stands at the verse end, so C1 does not bar 4:9 as a first verse.",
    "book_strategy_Rev.md §7 (line 255) names 4:9 as the verse after a hymn under the risk \"" + H7 + "\"; the seam choice is the BOSS's, and the confidence (medium_low) already equals the cap a whole-chapter row 4:1-4:11 would carry under cap_sweep.py (TOOLKIT.md contract).",
], reason="If the BOSS takes the rival, W3-001 and W3-002 merge into one row 4:1-4:11, a span change across two rows; if the seam stands, the row owes a sentence weighing §2 ruling 3 for the hymn of 4:11, which is the writer's argument to make. Neither is a substring replacement.")

# 2. W3-001 'heard before'
old2 = "the voice is one heard before,"
fnd("W3-001", "boundary_rationale", "CONCERN", "wording", [
    "book_strategy_Rev.md §8 rule 4: \"" + R4a + "\" and \"" + R4b + "\"",
    "W3-001 boundary_rationale: \"" + cut("W3-001", "boundary_rationale", "the voice is one heard before,", "(rp:Rev.4.1)") + "\": \"heard before\" paraphrases the text's own time word, which the row also quotes (byte-exact in Rev_rp.txt Rev.4.1, MEASURED by check_l1.py).",
], old=old2, new="the text names the voice")

# 3. W3-001 denial form
old3 = "SBLGNT prints no sign in that verse"
fnd("W3-001", "device_notes", "DEFECT", "wording", [
    "phase0_landed/T3B/t3_ruling_t3b.json writer_brief_bindings (binding on every row): \"" + DENY + "\"",
    "W3-001 device_notes writes the denial as \"" + old3 + "\", none of the six permitted forms.",
    "The denial itself holds: pmarks_Rev.json sbl_variant_sites carries no 4:1, and Rev_sbl.txt Rev.4.1 holds %d characters of U+2E00-U+2E05 (MEASURED by check_l1.py and build_l1.py)." % sbl41_signs,
], old=old3, new="no SBL sign stands in that verse")

# 4. W3-002 BR: §6 license with its first condition dropped
old4 = cut("W3-002", "boundary_rationale", "Under §6 of book_strategy_Rev.md a hymn with its introduction", "does (EXTRACTED).")
new4 = ("Under §6 of book_strategy_Rev.md a hymn is a row of its own only when its introduction verse opens it and a narrative verb "
        "closes the scene after it, and otherwise it stays in the row of the scene it answers (EXTRACTED). " + K51 +
        " (rp:Rev.5.1) meets the second condition, but the first is not met, since the legein form stands at 4:10 and not at 4:9 "
        "(MEASURED) by gen_rows_w3.py on Rev_rp.txt; the row stands as a throne_scene only on its reading of 4:9-4:11 as the scene "
        "that the hymn of 4:11 answers (INFERRED).")
fnd("W3-002", "boundary_rationale", "DEFECT", "row", [
    "book_strategy_Rev.md §6 (line 229): \"" + S6 + "\"",
    "W3-002 boundary_rationale, tiered EXTRACTED: \"" + old4 + "\": it turns the necessary condition (\"only when\") into a permission and drops both \"its introduction verse opens it\" and the \"otherwise\" clause, which is the clause that bears against a separate row.",
    "The sentence before it in the same field measures that 4:9, the row's first verse, lacks a legein form while 4:10 has one; check_l1.py on Rev_rp.txt agrees (legein at 4:10, none at 4:9; MEASURED). By the row's own measurement the first condition of the §6 sentence is unmet, so the sentence cited does not support the row.",
], old=old4, new=new4)

# 5. W3-002 SRA: same paraphrase
old5 = cut("W3-002", "strongest_rejected_alternative", "and §6 of book_strategy_Rev.md lets a hymn", "does (EXTRACTED)")
new5 = ("and §6 of book_strategy_Rev.md makes a hymn a row of its own only when its introduction verse opens it and a narrative "
        "verb closes the scene after it (EXTRACTED); this row meets the second condition, " + K51 + " (rp:Rev.5.1), and not the "
        "first, since its legein form stands at 4:10 and not at 4:9 (MEASURED) by gen_rows_w3.py on Rev_rp.txt")
fnd("W3-002", "strongest_rejected_alternative", "DEFECT", "row", [
    "book_strategy_Rev.md §6 (line 229): \"" + S6 + "\"",
    "W3-002 strongest_rejected_alternative uses the same shortened rule against the rival, tiered EXTRACTED: \"" + old5 + "\".",
    "check_l1.py on Rev_rp.txt (MEASURED): legein forms at 4:10 and not at 4:9, as W3-002 boundary_rationale also measures.",
], old=old5, new=new5)

# 6. W3-002 SRA: wrong section for the straddle rule
old6 = "which a row never does under book_strategy_Rev.md §5 (EXTRACTED)"
fnd("W3-002", "strongest_rejected_alternative", "DEFECT", "wording", [
    "book_strategy_Rev.md: the word \"straddle\" stands at line 276 (§8 rule 1: \"A row never straddles a parent seam.\") and line 293 (§9), and nowhere in §5 (lines 151-205; Grep over the pinned file).",
    "W3-002 strongest_rejected_alternative: \"" + old6 + "\".",
], old=old6, new="which a row never does under book_strategy_Rev.md §8 rule 1 (EXTRACTED)")

# 7. W3-003 departures sentence copied with no tier
old7 = cut("W3-003", "device_notes", "RP has a 3pl object pronoun", "argue from the third person.")
new7 = ("The disclosure_line of rev_web_departures.v1.json at Rev.5.10 reads: " + old7 +
        " (EXTRACTED as to the file's words; REPORTED as to their truth; the person labels are INFERRED)")
fnd("W3-003", "device_notes", "DEFECT", "tier", [
    "rev_web_departures.v1.json departure_list entry Rev.5.10, disclosure_line, equals this sentence byte for byte (MEASURED by check_l1.py).",
    "book_strategy_Rev.md §8 rule 3: \"" + R3t + "\" and \"" + R3g + "\".",
    "The copied sentence states two witness readings and person labels (3pl in RP; SBLGNT agreeing in person) and an instruction, with no tier word and no source, in the row's own voice; the register member flagged its words \"signs at the noun and at the verb mark\" (mark_as_agent, triage).",
], old=old7, new=new7)

# 8. W3-004 seam 5:10/5:11
fnd("W3-004", "strongest_rejected_alternative", "CONCERN", "row", [
    "book_strategy_Rev.md §6 names among the over-split risks \"" + OS + "\"; §2 ruling 3: \"" + R3 + "\"",
    "check_l1.py on Rev_rp.txt (MEASURED): legein forms in 5:11-5:14 stand at 5:12, 5:13 and 5:14, none at 5:11; the row opens at " + G511 + " (rp:Rev.5.11).",
    "The acclamation " + G512 + " (rp:Rev.5.12) names the Lamb whose taking of the scroll W3-003 holds, " + G57 + " (rp:Rev.5.7); the row's weighing cites §6 and limit (a) for the rival and cal_no_onset against it, and does not test ruling 3 for the two acclamations it separates from the scene they answer.",
    "W3-003 keeps 5:6 row-internal under book_strategy_Rev.md §2 limit \"" + LA + "\", although 5:6 also carries VISION at its head, a new participant and a completed speech (5:5), the features W3-004 cites at 5:11 besides AUDITION and the completed song; the BOSS weighs whether the two calls are consistent.",
], reason="The remedy, if the BOSS takes the rival, merges W3-003 and W3-004 into 5:1-5:14 (a span change across two rows, with a cap disclosure for a whole-chapter row); if the seam stands, the row owes a sentence weighing ruling 3. Neither is a substring replacement.")

# 9. W3-004 'took the scroll before them'
old9 = "name the Lamb who took the scroll before them"
fnd("W3-004", "strongest_rejected_alternative", "CONCERN", "wording", [
    "book_strategy_Rev.md §8 rule 4: \"" + R4a + "\"",
    "W3-004 strongest_rejected_alternative: \"" + old9 + "\" states the order of events; the text narrates the taking at 5:7, " + G57 + " (rp:Rev.5.7), and the acclamations at 5:12-5:13.",
], old=old9, new="name the Lamb, whose taking of the scroll the text narrates at 5:7,")

# ---------- rows_checked ----------
def L(c, v):
    return ", ".join(legein.get("%d:%d" % (c, v), [])) or "none"

RC = [
 {"row_id": "W3-001", "checks": [
  {"step": "1 seam from both sides (OW-3)", "result": "Onset 3:22/4:1: HEARING at 3:22 and VISION_META_TAUTA, VISION and KAI_IDOU at 4:1 (RP pairs, MEASURED by check_l1.py); 4:1 is in cal_no_onset verses_web; §5 grades P11's seam A; the row reports both sides. Close 4:8/4:9: 4:8 ends the creatures' speech (legein form at 4:8), and 4:9 opens with " + G49 + " (rp:Rev.4.9), whose only family hit is DOXOLOGY at the verse end; the close rests on speech-end signals and no device, as the row says (see L1-W3-001)."},
  {"step": "2 devices", "result": "The row's device list equals the RP family hits for 4:1-4:8 (4:1 KAI_IDOU, VISION, VISION_META_TAUTA; 4:2 EN_PNEUMATI, KAI_IDOU; 4:5 THEOPHANY_CATALOGUE; 4:8 DIVINE_TITLE_HO_ON, PANTOKRATOR_TITLE, TRISAGION; MEASURED). RP, SBLGNT and WEB each print the holy-word three times at 4:8 (MEASURED), so TRISAGION is not misdescribed. EN_PNEUMATI at 4:2 is weighed as opening nothing (limit b); the row does not also state that it corroborates P11, as §2 records; no finding."},
  {"step": "3 hymns, speech extent, speakers", "result": "The hymn of 4:8 sits in the row with its introduction (legein form at 4:8); unit_type throne_scene, so C2 tests no hymn row here; 4:1-4:8 lies outside the §8 rule 7 speaker spans (C3 not applicable); the voice of 4:1 is named only by the text's words, and the row draws nothing from WEB quotation marks."},
  {"step": "4 series, transitions, proclamations", "result": "No SEAL, TRUMPET, BOWL, WOE or SIGN member stands in 4:1-4:8 (no septet family hit in range, MEASURED); the far side of the onset is HEARING at 3:22, the last verse of P10, consistent with C14."},
  {"step": "5 parents, typing, confidence", "result": "4:1-4:8 lies inside P11 (4:1-4:11); no straddle; throne_scene is in the §6 list and names P11; medium_low on an A-graded onset and a device-free close; no C-graded seam, so C12 does not apply; 8 verses."},
  {"step": "6 narrated order, reception, allusions", "result": "The lexicon sweep (check_l1.py) finds \"heard before\" paraphrasing the time word of 4:1 (L1-W3-002); \"returns\" stands only in the attributed §5 sentence (REPORTED); no school or referent names; no other book named (C11 clean)."},
  {"step": "7 quotations and tiers", "result": "41 Greek runs byte-exact in their bound verses and 1 WEB quotation verbatim (MEASURED by check_l1.py), equal to the row's stated 41 and 1; attribution lines present; the denial \"SBLGNT prints no sign\" breaks the T3B form (L1-W3-003); \"12 onset families\" names no list (see unresolved_uncertainty)."}]},
 {"row_id": "W3-002", "checks": [
  {"step": "1 seam from both sides (OW-3)", "result": "Onset 4:8/4:9: no onset family at 4:9 (only DOXOLOGY, at the verse end, MEASURED); the onset rests on the end of the speech of 4:8 and the temporal clause " + G49 + " (rp:Rev.4.9). Close 4:11/5:1: the speech ends at the end of 4:11, and VISION stands at the head of 5:1, " + K51 + " (rp:Rev.5.1); §5 grades the seam B, with the same throne and seated figure against it. Both sides are reported."},
  {"step": "2 devices", "result": "The row's devices equal the RP hits for 4:9-4:11 (DOXOLOGY at 4:9 and 4:10, HYMN_AXIOS at 4:11; MEASURED); the DOXOLOGY member is read, as §2 reads it, as a duration phrase closing nothing alone."},
  {"step": "3 hymns, speech extent, speakers", "result": "The hymn of 4:11 is in the row with its introduction (legein form at 4:10, " + G410 + " (rp:Rev.4.10)); 4:9 has no legein form (MEASURED), so a hymn type would fail C2, and the row is typed throne_scene; its support from §6 drops the sentence's first condition (L1-W3-004, L1-W3-005); outside the §8 rule 7 spans."},
  {"step": "4 series, transitions, proclamations", "result": "No series member in 4:9-4:11 (MEASURED); no proclamation."},
  {"step": "5 parents, typing, confidence", "result": "4:9-4:11 lies inside P11 and ends on the P11/P12 seam; no straddle; throne_scene is in the §6 list; medium_low; the B seam leaves C12 out of play; the straddle rule is cited to §5 instead of §8 rule 1 (L1-W3-006); granularity: 3 verses, the response of the elders split from the scene of 4:8 (L1-W3-001)."},
  {"step": "6 narrated order, reception, allusions", "result": "The lexicon sweep finds no event-order wording in the row's own voice (hits are \"against\" and positional \"after/before\" about verses); no school, referent or book name."},
  {"step": "7 quotations and tiers", "result": "34 Greek runs byte-exact, 0 WEB (MEASURED), equal to the row's stated counts; the two §6 sentences tiered EXTRACTED do not match the file (L1-W3-004, L1-W3-005)."}]},
 {"row_id": "W3-003", "checks": [
  {"step": "1 seam from both sides (OW-3)", "result": "Onset 4:11/5:1: the speech of 4:11 has ended, and VISION stands at the head of 5:1 with a new object; 5:1 is in cal_no_onset; §5 grades the seam B and leaves one scene or two to Fable. Close 5:10/5:11: the song ends at the end of 5:10, and VISION with AUDITION stands at the head of 5:11, " + G511 + " (rp:Rev.5.11); the row reports the continuing place and the §6 over-split risk against it."},
  {"step": "2 devices", "result": "The row's devices equal the RP hits for 5:1-5:10 (VISION 5:1, 5:2, 5:6; HYMN_AXIOS and NATIONS_LIST 5:9; MEASURED); VISION at 5:2 and 5:6 is held row-internal under §2 limit (a), which names both verses."},
  {"step": "3 hymns, speech extent, speakers", "result": "The song of 5:9-5:10 is in the row with its introduction (legein form at 5:9, MEASURED); the change of person inside the song is weighed as ending nothing (§8 rule 6, 12:12 analogue); the speakers are named by the text's words (an angel, an elder, the singers); outside the §8 rule 7 spans; the WEB departure at 5:10 is disclosed and argued from RP, but the departures sentence is copied untiered (L1-W3-007)."},
  {"step": "4 series, transitions, proclamations", "result": "The seven seals of 5:1 are named from the text and the row says the §5 register lists no member in 5:1-5:10 (correct: SEAL pairs begin at 6:1, MEASURED); nothing is said of what lies between members."},
  {"step": "5 parents, typing, confidence", "result": "5:1-5:10 lies inside P12; no straddle; throne_scene is in the §6 list and names P12; 10 verses, above §6's guidance, disclosed in the row and warned by _validate_writer_part_rev.py; medium_low, and §7 expects medium_low for 5:9-5:10 (EXTRACTED, correct)."},
  {"step": "6 narrated order, reception, allusions", "result": "No event-order wording in the row's own voice (lexicon sweep); the Lamb, the lion and the elder are named by the text's words with no identification; no book name."},
  {"step": "7 quotations and tiers", "result": "72 Greek runs byte-exact and 3 WEB quotations verbatim (MEASURED), equal to the row's stated 72 and 3; the sign verses (5:1-5:6, 5:8-5:10) and difference verses (5:1-5:3, 5:5, 5:6, 5:8-5:10) and the 5:4 sign without a difference all match pmarks_Rev.json (MEASURED)."}]},
 {"row_id": "W3-004", "checks": [
  {"step": "1 seam from both sides (OW-3)", "result": "Onset 5:10/5:11: the song has ended, and VISION with AUDITION stands at the head of 5:11 with new participants; 5:11 is in cal_no_onset; the row names the continuing place and the §6 over-split risk against it (see L1-W3-008). Close 5:14/6:1: AMEN in both witnesses at 5:14 with narrative verbs of the elders; VISION, AUDITION, SEAL and SEAL_ERCHOU at 6:1 (MEASURED; the row names VISION with SEAL); §5 grades the seam A."},
  {"step": "2 devices", "result": "The row's devices equal the RP hits for 5:11-5:14 (AUDITION and VISION 5:11; HYMN_AXIOS 5:12; AMEN and DOXOLOGY 5:13; AMEN 5:14; MEASURED); RP alone prints the amen at 5:13 (RP tail ends with it, SBLGNT does not; MEASURED), and the close rests on 5:14's amen, which both print."},
  {"step": "3 hymns, speech extent, speakers", "result": "The acclamations of 5:12 and 5:13 sit in the row with their speech forms (legein at 5:12, 5:13, 5:14; none at 5:11; MEASURED); the amen of 5:14 is a response by another group (§8 rule 6); throne_scene, so C2 tests no hymn row; outside the §8 rule 7 spans."},
  {"step": "4 series, transitions, proclamations", "result": "The row holds no series member and names 6:1 as the first SEAL verse of the §5 register without saying what the series holds (§8 rule 12 kept)."},
  {"step": "5 parents, typing, confidence", "result": "5:11-5:14 lies inside P12 and ends on the A seam P12/P13; no straddle; throne_scene is in the §6 list; medium_low; C12 not applicable; 4 verses split from 5:1-5:10 on a kai eidon verse that §6 lists as an over-split risk (L1-W3-008)."},
  {"step": "6 narrated order, reception, allusions", "result": "The lexicon sweep finds \"the Lamb who took the scroll before them\", an event-order phrase (L1-W3-009); no school, referent or book name."},
  {"step": "7 quotations and tiers", "result": "38 Greek runs byte-exact and 1 WEB quotation verbatim (MEASURED), equal to the row's stated 38 and 1; the sign and difference verses (all four) match pmarks_Rev.json; no pilcrow at 5:11-6:1 (MEASURED)."}]},
]

TA = [
 {"target": "4:1-5:14 throne and scroll as one or two", "rows": ["W3-001", "W3-002", "W3-003", "W3-004"], "follows_disposition": True, "evidence": [
  "Two parents in one part: W3-001 and W3-002 tile P11 (4:1-4:11), and W3-003 and W3-004 tile P12 (5:1-5:14); no row straddles 4:11/5:1 (check_tiling.py and _validate_writer_part_rev.py GREEN, 25 of 25 verses).",
  "The B grade and the open question of one scene or two are carried, not decided: W3-002 boundary_rationale and W3-003 boundary_rationale cite §5's B grade and leave the question to Fable; both rows on the seam are medium_low.",
  "Inside each parent the rows split at a hymn's end (4:8/4:9, 5:10/5:11); whether those splits are right under §2 ruling 3 is raised as L1-W3-001 and L1-W3-008, which concern rows, not the parent disposition."]},
 {"target": "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers", "rows": ["W3-001", "W3-002", "W3-003", "W3-004"], "follows_disposition": True, "evidence": [
  "Each hymn of the part stands in a row with its speech-introducing form (MEASURED by check_l1.py on Rev_rp.txt): 4:8 in W3-001 (legein at 4:8), 4:11 in W3-002 (legein at 4:10), 5:9-5:10 in W3-003 (legein at 5:9), 5:12-5:13 in W3-004 (legein at 5:12 and 5:13).",
  "No hymn opens a parent: P11 opens at 4:1 on VISION_META_TAUTA and P12 at 5:1 on " + K51 + " (rp:Rev.5.1). No row is typed hymn, so C2 has no row to test; each hymn ends its row or is answered inside it (the amen of 5:14).",
  "The marker at 4:2, " + G42 + " (rp:Rev.4.2), stands in W3-001 and not at a parent's first verse; the row treats it as opening nothing, per the device-onset rule.",
  "Caveat: the rows read 'unit closer' as a row seam after each hymn; two of those seams are open to the §2 ruling 3 rival (L1-W3-001, L1-W3-008)."]},
]

TR = [
 {"tool": "work/dump_rows.py", "args": "work/W3_rows.jsonl", "rc": 0, "result": "4 rows, 23 fields each, written to work/rows_pretty.txt"},
 {"tool": "work/check_l1.py", "args": "(pinned files by exact path; work/W3_rows.jsonl)", "rc": 0, "result": "Greek runs 185 checked, 185 byte-exact (41/34/72/38 per row); WEB quotes 5 checked, 5 verbatim (1/0/3/1); device hits 3:22-6:1 tabulated; pmarks in range: no RP pilcrow (start or mid-verse), WEB starts 4:1 4:2 4:9 5:1 5:6 5:11 5:13 5:14 6:1, sign and difference verses as the rows list; legein forms at 4:1 4:8 4:10 5:9 5:12 5:13 5:14; departures disclosure_line at Rev.5.10 verbatim in W3-003; 56 raw lexicon hits, 2 real event-order phrases; 14 onset_candidate families in the inventory"},
 {"tool": "SP/Rev/tools/run_validator_suite.py", "args": "work/W3_rows.jsonl", "rc": 0, "result": "hard_status GREEN, dead_members none; citation_sweep, web_quotes, refs_mirror, mark_symmetry, universals, ngram7, cap_sweep, role_tokens, placeholders GREEN; greek_normalize_dryrun ok=212 fixed=0 defects=0; register FLAGS 379 triage (governance_tooling 208, staged_file_stem 118, strategy_citation 49, launch_assignment_staged_actor 2, schema_vocabulary 1, mark_as_agent 1)"},
 {"tool": "SP/Rev/tools/check_tiling.py", "args": "work/W3_rows.jsonl --range Rev.4.1-Rev.5.14", "rc": 0, "result": "GREEN, 25 of 25 verses, 4 decisions, 0 problems"},
 {"tool": "SP/Rev/tools/citation_sweep.py", "args": "work/W3_rows.jsonl", "rc": 0, "result": "GREEN, 0 problems, 0 nfd_degraded, 0 sbl_sigla_stripped, 0 zone_ref_warns"},
 {"tool": "SP/Rev/tools/check_marks.py", "args": "work/W3_rows.jsonl", "rc": 0, "result": "GREEN, 4 rows citing marks, 0 flags, 0 warns"},
 {"tool": "SP/Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W3_rows.jsonl --part W3", "rc": 0, "result": "GREEN, tiling EXACT 25/25, 4 rows medium_low, unit_types throne_scene; 1 warning: W3-003 10 verses against §6's guidance of three to nine"},
 {"tool": "work/reg_summary.py", "args": "work/W3_rows.jsonl.validator_report.json", "rc": 0, "result": "register flag classes tallied; the 4 rare-class flags read (2 cap_sweep tool names, 1 medium_low, 1 'mark' in the W3-003 departures sentence)"},
 {"tool": "work/build_l1.py", "args": "(builds this file)", "rc": 0, "result": "every old asserted unique in its field; every Greek run in this file re-collated (see greek_collation)"},
]

UU = [
 {"what": "W3-001 and W3-002 deny an onset family at 4:9 'in a sweep of 12 onset families' (MEASURED by gen_rows_w3.py, not pinned to this lane). The inventory's family_role labels 14 families onset_candidate and the cal_no_onset rule names 10 (MEASURED by check_l1.py); 12 is the 14 less EN_PNEUMATI and BEATITUDE, which open nothing (INFERRED). The denial holds on all 39 families (4:9's only hit is DOXOLOGY).", "why_it_matters": "A downstream reader cannot reproduce the count from the row; the BOSS may want the set named."},
 {"what": "The brief's affirmative line said OUT and work\\ already existed; a copy into work\\ failed with DirectoryNotFoundException, and this lane created work\\ with New-Item -Force (a write inside OUT, no listing or existence check).", "why_it_matters": "A launch-preparation gap for the orchestrator to record; it touched no input."},
 {"what": "Whether 4:9-4:11 and 5:11-5:14 are scenes of their own or the responses of the scenes before them is a class question that the bytes cannot settle (L1-W3-001, L1-W3-008).", "why_it_matters": "It decides two of the part's three internal row seams; the strategy's §7 hymn list names 4:9 and 5:11 among its test sites without a direction."},
]

dl = {
 "attempt_id": "rev_review_l1_w3_a1", "execution_id": "rev_review_l1_w3_a1#e1",
 "book": "Rev", "lane": "L1", "part": "W3", "model_ordered": "claude-opus-5-5",
 "rows_file": {"path": "Rev/writer_landed/W3/W3_rows.jsonl", "sha256": "026d5f8865e28e02c89b8eddc38308326c2cc8df827d373447a05a98fd77ad32"},
 "rows_reviewed": ["W3-001", "W3-002", "W3-003", "W3-004"],
 "findings": F, "rows_checked": RC, "target_answers": TA, "tool_runs": TR,
 "greek_collation": None,
 "summary": None,
 "unresolved_uncertainty": UU,
 "e19_selfreport": "This lane ran no listing and no glob: every file was opened by the exact path the brief names; every Grep call named one exact file; no directory was searched, listed or probed. work\\ was created by a write after a failed copy, not by a check.",
 "limit": "one lens; candidate-only, non-authorizing research review",
}
sm = {"defects": sum(f["kind"] == "DEFECT" for f in F), "concerns": sum(f["kind"] == "CONCERN" for f in F),
      "by_tier": {t: sum(f["tier"] == t for f in F) for t in ("byte", "row", "tier", "wording")}}
dl["summary"] = sm

# ---------- re-collate every Greek run in the deliverable ----------
GR = re.compile(r"[\u2E00-\u2E05]?[\u0370-\u03FF\u1F00-\u1FFF](?:[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05\u0387\u00B7 ,.;:\u2019]*[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F])?")
REFT = re.compile(r"(rp|sbl|web):Rev\.(\d+)\.(\d+)")
cnt, bad = 0, []
def walk(o):
    global cnt
    if isinstance(o, str):
        for m in GR.finditer(o):
            run = m.group(0).strip(" ,.;:\u00B7\u0387")
            if not re.search(r"[\u0370-\u03FF\u1F00-\u1FFF]", run):
                continue
            rm = REFT.search(o, m.end())
            cnt += 1
            if not rm:
                bad.append(["no ref", run]); continue
            sp, c, v = rm.group(1), int(rm.group(2)), int(rm.group(3))
            if run not in wit["rp" if sp == "web" else sp].get((c, v), ""):
                bad.append([run, rm.group(0)])
    elif isinstance(o, dict):
        for x in o.values(): walk(x)
    elif isinstance(o, list):
        for x in o: walk(x)
walk(dl)
dl["greek_collation"] = {"strings_checked": cnt, "all_found": not bad,
    "method": "work/build_l1.py: every Greek-script run in every string of this file, bound to the next rp:/sbl: ref token after it, tested as an exact byte substring of that verse line in SP/Rev/Rev_rp.txt or SP/Rev/Rev_sbl.txt (via rev_lib.load_witnesses); Greek was sliced from Rev_rp.txt by word index or copied from the row fields, never typed"}
assert not bad, bad

# ---------- T3B denial and decimal scans over the rows (report only) ----------
for rid, r in rows.items():
    for k, v in r.items():
        if isinstance(v, str):
            for m in re.finditer(r"[^.]*\b(no|without|lacks?|absent)\b[^.]*\b(sign|pilcrow|paragraph)\b[^.]*", v):
                print("DENIAL", rid, k, "::", m.group(0).strip()[:160])
            for m in re.finditer(r"(?<!Rev\.)(?<![\d.])\d+\.\d+", v):
                print("DECIMAL", rid, k, m.group(0), "::", v[max(0, m.start() - 30): m.end() + 10])

# ---------- save units, cursor, deliverable ----------
with open(W + "items.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for rc in RC:
        f.write(json.dumps({"reviewer_id": "L1", "execution_id": "rev_review_l1_w3_a1#e1", "rows_sha256": dl["rows_file"]["sha256"],
                            "row_id": rc["row_id"], "checks": rc["checks"], "findings": [x for x in F if x["row_id"] == rc["row_id"]],
                            "accepted": False}, ensure_ascii=False) + "\n")
with open(W + "cursor.json", "w", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps({"next": "DONE", "saved": len(RC)}) + "\n")
b = (json.dumps(dl, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in b
open(OUT, "wb").write(b)
print("findings", len(F), sm, "greek", cnt, "bad", len(bad))
print("sha256", hashlib.sha256(b).hexdigest())
