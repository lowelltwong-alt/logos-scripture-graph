"""Builds lens_L1_W8.json. Greek in corrections/evidence is SLICED from Rev_rp.txt or copied from the row bytes,
never typed. Asserts every exact_correction.old against the row; collates every Greek run of the deliverable."""
import json, re, hashlib, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W8"
W = OUT + r"\work"
EXE = "rev_review_l1_w8_a1#e1"

def load(name):
    d = {}
    for line in open(SP + "\\" + name, encoding="utf-8"):
        if "\t" in line:
            k, v = line.rstrip("\n").split("\t", 1)
            m = re.match(r"Rev\.(\d+)\.(\d+)$", k.strip())
            if m:
                d[(int(m.group(1)), int(m.group(2)))] = v
    return d
RP, SBL = load("Rev_rp.txt"), load("Rev_sbl.txt")
rows = [json.loads(l) for l in open(W + r"\W8_rows.jsonl", encoding="utf-8") if l.strip()]
R = {r["decision_id"]: r for r in rows}

# ---- Greek slices (copied by script, printed for inspection) ----
dote = RP[(18, 7)].split()[6]
q189 = " ".join(RP[(18, 9)].split()[:10])
edothe = " ".join(RP[(19, 8)].split()[:3])
grapson = " ".join(RP[(19, 9)].split()[:4]).rstrip(",")
kyber = " ".join(RP[(18, 17)].split()[7:10]).rstrip(",")
truew = " ".join(RP[(19, 9)].split(". ")[1].rstrip(".").split()[3:])
for n, v in (("dote", dote), ("q189", q189), ("edothe", edothe), ("grapson", grapson), ("kyber", kyber), ("truew", truew)):
    print("SLICE", n, "=", v)

def sl(field_text, start, end_incl):
    a = field_text.index(start)
    b = field_text.index(end_incl, a) + len(end_incl)
    return field_text[a:b]

F = []
def add(fid, row, field, kind, tier, evidence, old=None, new=None, reason=None, whole=False):
    cur = R[row][field]
    if old is not None:
        if whole:
            assert old == cur, (fid, "whole-value old differs")
        else:
            assert isinstance(cur, str) and cur.count(old) == 1, (fid, "old count", cur.count(old) if isinstance(cur, str) else None)
        ec = {"field": field, "old": old, "new": new}
        F.append({"id": fid, "row_id": row, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": ec})
    else:
        F.append({"id": fid, "row_id": row, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": None, "no_correction_reason": reason})

SRA = "strongest_rejected_alternative"
add("L1-W8-001", "W8-001", SRA, "CONCERN", "tier",
    ["m_l1w8.py on Rev_rp.txt 17:1-19:10, accent-folded stem search: the harlot stem stands at 17:1 17:2 17:4 17:5 17:15 17:16 18:3 18:9 19:2 (MEASURED); the row lists only the four inside its span and puts its own reading, 'binding both halves to one figure', under the MEASURED tag",
     "book_strategy_Rev.md §8 rule 3: a count carries MEASURED; the reading drawn from it is INFERRED"],
    old=", binding both halves to one figure (MEASURED)",
    new=" (MEASURED). The stem also stands at 17:15, 17:16, 18:3, 18:9 and 19:2 (MEASURED, m_l1w8.py on Rev_rp.txt). It ties both halves to one figure but marks no edge of the row (INFERRED)")
add("L1-W8-002", "W8-002", SRA, "DEFECT", "row",
    ["W8-002 strongest_rejected_alternative rejects the 17:7-17:18 rival because 'That span would run to twelve verses, past the three to nine' of the strategy's guidance",
     "book_strategy_Rev.md §8 rule 14 (copied in the brief): 'Length and balance are never reasons.'; §6 Granularity (line 229): 'length and balance license nothing'"],
    old="That span would run to twelve verses, past the three to nine that book_strategy_Rev.md gives as guidance (REPORTED). ",
    new="")
add("L1-W8-003", "W8-003", "span", "CONCERN", "row",
    ["Rev_rp.txt 17:14 and 17:15 both address the seer; 17:15 renews the speech formula with no new speaker and repeats the relative 'you saw' (its verb form hits 17:8 17:12 17:15 17:16 17:18, m_l1w8.py, MEASURED); no §8 rule 6 end signal (narrative verb with a new subject, change of person or addressee, amen or response) stands at 17:14/17:15 (INFERRED)",
     "book_strategy_Rev.md §6 table names 17:7-17:18 as its interpretation example; W8-002 calls 17:14/17:15 'a pause within one explanation' and, once its verse-count reason is struck (L1-W8-002), rests the split on the renewed formula and a change of topic alone"],
    reason="The remedy, if the BOSS rules for one explanation row, merges W8-002 and W8-003 into 17:7-17:18 and rewrites both rows' prose; that is a span move, not a field edit.")
add("L1-W8-004", "W8-004", SRA, "CONCERN", "wording",
    ["pmarks_Rev.json lists 18:4 under both rp_paragraph_starts and web_paragraph_starts (m_l1w8.py, EXTRACTED), so 'a paragraph mark' does not say which mark the row means",
     "book_strategy_Rev.md §8 rule 9: never conflate an RP pilcrow, a WEB paragraph start and an SBLGNT sign; §2 ruling 5 (line 89): an RP pilcrow informs and never decides"],
    old="pmarks_Rev.json records a paragraph mark at that verse (EXTRACTED)",
    new="pmarks_Rev.json records an RP pilcrow at that verse (EXTRACTED). That pilcrow informs and never decides, per book_strategy_Rev.md §2 ruling 5 (EXTRACTED)")
add("L1-W8-005", "W8-005", SRA, "DEFECT", "row",
    ["W8-005 strongest_rejected_alternative rejects the 18:4-18:20 rival partly 'because such a row would run to seventeen verses'",
     "book_strategy_Rev.md §8 rule 14: 'Length and balance are never reasons.'; §6 Granularity: 'length and balance license nothing'. The second reason (the laments divided by their woe refrains) stands"],
    old="such a row would run to seventeen verses and because ",
    new="")
r6 = R["W8-006"]["boundary_rationale"]
old6 = sl(r6, "addressed in the second person (INFERRED)", "a change of person (INFERRED)")
add("L1-W8-006", "W8-006", "boundary_rationale", "DEFECT", "row",
    ["Rev_rp.txt 18:8: m2_l1w8.py token scan finds no second-person-shaped token (MEASURED); its verbs and pronouns speak of the city in the third person (INFERRED). The last second-person form before the seam is " + dote + " (rp:Rev.18.7) (INFERRED)",
     "Rev_rp.txt 18:9 opens " + q189 + " (rp:Rev.18.9): a new subject with its own verbs, so no change of person stands at 18:8/18:9 (INFERRED)"],
    old=old6,
    new="a verse that speaks of the city in the third person after the second-person imperative " + dote + " (rp:Rev.18.7) (INFERRED). Across the edge, 18:9 brings a new subject with its own verbs of weeping, " + q189 + " (rp:Rev.18.9), so the person does not change at 18:8/18:9 (INFERRED)")
oss = R["W8-006"]["observed_substrate_signals"]
add("L1-W8-007", "W8-006", "observed_substrate_signals", "DEFECT", "row",
    ["Same bytes as L1-W8-006: Rev_rp.txt 18:8 carries no second-person-shaped token (m2_l1w8.py, MEASURED), so the signal 'change of person at 18:9' is not at the seam"],
    old=oss, new=[("new subject with verbs of weeping at 18:9" if x == "change of person at 18:9" else x) for x in oss], whole=True)
add("L1-W8-008", "W8-006", "device_notes", "DEFECT", "wording",
    ["t3_ruling_t3b.json writer_brief_bindings[1]: write a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'; W8-006 writes 'no SBLGNT sign'",
     "pmarks_Rev.json sbl_variant_sites: no site at 18:9 or 18:10 (m_l1w8.py, EXTRACTED), so the denial itself is true"],
    old="records no SBLGNT sign anywhere in this row", new="records no SBL sign anywhere in this row")
add("L1-W8-009", "W8-007", SRA, "CONCERN", "row",
    ["W8-007 places all of 18:17 in the next row because 'its larger part' belongs to the third group, a proportion reason; book_strategy_Rev.md §8 rule 14: length and balance are never reasons",
     "book_strategy_Rev.md §6 over-split risks (line 231): the three laments of 18:9-18:19 'which their woe refrains (18:10 18:16 18:19) divide into rows'; WOE_PAIRS 18:10 18:16 18:19 (rev_device_inventory.json citation_sweep_constants, m2_l1w8.py, EXTRACTED)"],
    old="its larger part, from " + kyber + " (rp:Rev.18.17) onward, belongs to the third group (INFERRED)",
    new="the part from " + kyber + " (rp:Rev.18.17) onward belongs to the third group (INFERRED), and book_strategy_Rev.md divides the laments into rows by their woe refrains at 18:10, 18:16 and 18:19 (REPORTED)")
add("L1-W8-010", "W8-008", SRA, "CONCERN", "tier",
    ["m_l1w8.py: the judging verb of 18:20 stands at 18:20 and 19:2 only in Rev_rp.txt (MEASURED), which reproduces the count; 'ties 18:20 forward to the acclamation' is a reading under the MEASURED tag",
     "18:20 and 19:2 lie on two sides of the parent seam 18:24/19:1, which no row straddles (brief PART_FACTS; check_tiling GREEN), and the row does not say why this rival is not taken"],
    old=", which ties 18:20 forward to the acclamation (MEASURED)",
    new=" (MEASURED). That shared verb ties 18:20 forward to the acclamation across the parent seam 18:24/19:1, which no row straddles, so this rival moves no edge of the row (INFERRED)")
add("L1-W8-011", "W8-009", "unit_type", "CONCERN", "row",
    ["m_l1w8.py on Rev_rp.txt 18:4-18:24: no form of the seeing verb (accent-folded search) and the hearing verb only at 18:4 (MEASURED); the last seeing verb before 18:21 is at 18:1",
     "book_strategy_Rev.md §6: vision_report is 'a first-person report of what was seen'; audition is 'a report of what was heard where no vision formula governs (for example ... 18:4-18:8)'. W8-009 types 18:21-18:24 vision_report without saying which formula governs it"],
    reason="Choosing between vision_report and audition for an act narrated without a seeing verb is a typing ruling for the BOSS; the row's own prose would need a sentence naming what governs, which the lane cannot ground without that ruling.")
add("L1-W8-012", "W8-010", SRA, "CONCERN", "row",
    ["book_strategy_Rev.md line 255 (boundary risk 'A hymn split from the scene it closes'): the ten listed hymns have verse-after 19:9 for one of them, and 'Hardest: ... 19:1-19:8, whose four speech introductions (19:1 19:4 19:5 19:6) make four turns in one scene' (EXTRACTED)",
     "book_strategy_Rev.md §2 ruling 3 (line 87) and §6 Granularity (line 229): a hymn stays in the row of the scene it answers unless its introduction verse opens it and a narrative verb closes the scene after it",
     "W8-010 rejects the 19:1-19:8 rival on INFERRED grounds only and does not weigh the strategy's own 'four turns in one scene'; the amen-response at 19:4 (AMEN_PAIRS 19:4, EXTRACTED) is the split's one rule-6 signal"],
    reason="Whether 19:1-19:8 is one row or two is the strategy's named hardest hymn case and a class question for the BOSS; a merge would move both rows' spans.")
refs11 = R["W8-011"]["boundary_evidence_refs"]
new11 = []
for x in refs11:
    if x.startswith("rp:Rev.19.8 [WARRANT-close:near]"):
        new11.append("rp:Rev.19.8 [WARRANT-close:near] KAI_EDOTHE " + edothe + " with its gloss, which the row reads as closing the hymn (INFERRED)")
    else:
        new11.append(x)
assert new11 != refs11
add("L1-W8-013", "W8-011", "boundary_evidence_refs", "DEFECT", "tier",
    ["rev_device_inventory.json formulae.kai_edothe: family vision, verses_rp 19:8 (m_l1w8.py, EXTRACTED); book_strategy_Rev.md device table (line 51): KAI_EDOTHE 'evidence: row-internal'. Neither file says the formula ends a hymn",
     "The entry tags 'with its gloss ends the hymn, per rev_device_inventory.json' as EXTRACTED, a reading stated at a file's tier (book_strategy_Rev.md §8 rule 3)"],
    old=refs11, new=new11, whole=True)
add("L1-W8-014", "W8-011", "device_notes", "CONCERN", "row",
    ["book_strategy_Rev.md §8 rule 6: where two endings remain possible, say so and name the signal for each; WEB quotation marks decide nothing. W8-011 names the two endings without a signal for either, and its strongest_rejected_alternative grounds the 19:7/19:8 ending on the WEB closing mark (m4_l1w8.py: WEB 19:7 ends with a closing double mark, MEASURED)",
     "Rev_rp.txt 19:8 opens " + edothe + " (rp:Rev.19.8), a narrated verb at the head of the verse; Rev_rp.txt 19:9 opens " + grapson + " (rp:Rev.19.9)"],
    old="The speech has two possible endings, at 19:7/19:8 or at 19:8/19:9, and the row takes the later one (INFERRED).",
    new="The speech has two possible endings, at 19:7/19:8, where the narrated " + edothe + " (rp:Rev.19.8) stands at the head of 19:8, or at 19:8/19:9, where the address turns to the seer with " + grapson + " (rp:Rev.19.9), and the row takes the later one (INFERRED). WEB quotation marks decide neither ending, per book_strategy_Rev.md §8 rule 6 (EXTRACTED).")
add("L1-W8-015", "W8-012", "device_notes", "CONCERN", "row",
    ["m_l1w8.py: the command to write stands at 1:11 1:19 2:1 2:8 2:12 2:18 3:1 3:7 3:14 14:13 19:9 21:5 (MEASURED, reproducing the row); book_strategy_Rev.md §8 rule 7 names 'the one seated on the throne (the text's words at 21:5)', so the command is given by more than one speaker and does not single out Jesus (INFERRED)",
     "m_l1w8.py: the refusal with the fellow-servant clause stands at 19:10 and 22:9 only, and the angel stem stands at 22:8 (MEASURED). The row's contested label meets rule 7 in form; its second candidate rests on a signal its own sweep shows is shared"],
    reason="Which two candidates the contested label carries is a speaker ruling (§8 rule 7) for the BOSS; the lane does not choose a candidate.")
add("L1-W8-016", "W8-012", "boundary_rationale", "CONCERN", "row",
    ["rev_device_inventory.json formulae.houtoi_hoi_logoi: family closure_control, verses_rp 19:9 (m_l1w8.py, EXTRACTED); the phrase is " + truew + " (rp:Rev.19.9)",
     "TOOLKIT.md device spine (verbatim from the inventory): a closing_candidate family, the true-words formula among them, is tested as the last verse of a unit; book_strategy_Rev.md device table (line 70) lists TRUE_WORDS at 21:5 and 22:6 only, and TRUE_WORDS_PAIRS has no hit in 17:1-19:11 (m2_l1w8.py, EXTRACTED). W8-012 quotes the phrase but does not test 19:9 as a possible last verse of the row before"],
    reason="Weighing 19:9 as a close is the writer's argument; the lane can state the device fact but cannot ground the row's answer to it.")

# ---- rows_checked ----
S = ["1 seam from both sides", "2 devices", "3 hymns, speech extent, speakers", "4 series, transitions, proclamations", "5 parents, typing, confidence", "6 narrated order, reception, allusions", "7 quotations and tiers"]
LEX = "m2_l1w8.py lexicon over the six prose fields: no rule-4 event-order term, no rule-5 school or referent name, no other-book name (its only C11 hits were the word 'mark'); figures are named by the text's words"
NOSER = "No seal, trumpet, bowl, numbered woe or sign of the §5 register stands in the span and the row claims no ordinal; no proclamation"
C = {
"W8-001": ["Near side 16:21 ends the seventh bowl's report (the row quotes RP 16:21); 17:1 opens with DEURO_DEIXO (DEURO_DEIXO_PAIRS 17:1) and a new arrival; far side 17:6/17:7: the seer's wonder at 17:6, then at 17:7 a speech verb with a named new subject, the angel; 17:1 is in the §2 cal_no_onset list and its head holds no closing family",
  "DEURO_DEIXO 17:1, EN_PNEUMATI 17:3, VISION 17:3 and 17:6 all confirmed in rev_device_inventory.json pairs (m2_l1w8.py); no unweighed device bears on either seam; the harlot stem also runs past the row's end (L1-W8-001)",
  "No hymn; the angel's speech at 17:1 opens on a legein form (m_l1w8.py: legein participle at 17:1) and ends where the seer's first-person narrative resumes at 17:3, as the row states; 17:1-17:6 lies outside the §8 rule 7 spans", NOSER,
  "Inside P29 and opens it on DEURO_DEIXO as §5 records (seam grade B); vision_report fits the kai eidon at 17:3 and 17:6; confidence medium on a B seam, so C12 is not engaged", LEX],
"W8-002": ["Opening 17:6/17:7: the angel named with a speech verb, a new subject (rule 6); closing 17:14/17:15: only a renewed speech formula with the same unnamed speaker, which the row itself calls a pause; no rule-6 end signal there (L1-W8-003)",
  "No inventory device in 17:7-17:14 bears on a seam (only rom_gegraptai, a Romans control key, at 17:8); the hode saying at 17:9 is closing-side texture that opens nothing (§2 measured list), as the row treats it",
  "The angel speaks from 17:7 through 17:18 to the seer; 'you saw' recurs at 17:8 17:12 17:15 17:16 17:18 (reproduced); outside the rule 7 spans", NOSER + "; the seven kings and ten horns are no §5 series",
  "Inside P29; interpretation per §6, whose example is 17:7-17:18; medium_low; the rival is rejected partly on verse count (L1-W8-002)", LEX],
"W8-003": ["Opening as W8-002's close (same speaker, renewed formula); closing 17:18/18:1: the identification of the woman ends the speech and 18:1 opens VISION_META_TAUTA (pairs 18:1) with a new participant; both sides argued",
  "nations_list_three_of_four (catalogue_control) at 17:15 is a control key with no NATIONS_LIST pair in 17:1-19:11 (m2_l1w8.py), texture per the strategy and not seam evidence; the 'and he says to me' sweep 10:9 17:15 19:9 19:10 21:5 22:6 22:9 22:10 reproduced",
  "The speech goes on from 17:7 with no rule-6 end signal at 17:14/17:15; its end at 17:18/18:1 is signalled by the first-person seeing verb of 18:1; outside rule 7 spans", NOSER,
  "Inside P29 and ends it at 17:18 (B seam); interpretation; medium_low; over-split question (L1-W8-003)", LEX],
"W8-004": ["Opening: 17:18 ends the explanation; 18:1 VISION_META_TAUTA with a new participant opens P30 (§5, grade B); closing 18:3/18:4: the cry ends at 18:3, and 18:4 has a first-person hearing verb with another voice (AUDITION pairs 18:4) and the RP pilcrow at 18:4, disclosed",
  "VISION_META_TAUTA and VISION at 18:1 and AUDITION at 18:4 confirmed (m2_l1w8.py); AUDITION opens a row only with a new speaker (strategy device table), met by 'another voice'",
  "The cry opens on a legein participle at 18:2 (m_l1w8.py); its end signal at 18:4 (first-person narrative verb) is named; no hymn; outside rule 7 spans", NOSER,
  "Opens P30; vision_report fits the seeing verb at 18:1; confidence high on a B seam with formula evidence on both sides and the 18:1-18:8 rival answered, so C12 is not engaged; the answer names 'a paragraph mark' (L1-W8-004)", LEX],
"W8-005": ["Opening: 18:3 ends the cry; 18:4 AUDITION with another voice, RP pilcrow at 18:4 disclosed as the first-verse mark; closing 18:8/18:9: 18:9 brings a new subject with no speech formula, and the row says the reach of the 18:4 voice is open",
  "AUDITION 18:4 confirmed; rom_dia_touto at 18:8 is a Romans control key with no bearing",
  "The voice opens on a legein participle at 18:4; the addressee changes at 18:6 inside the speech, which the row reports and which ends nothing under rule 6; WEB's double quotation from 18:4 first closes at the end of 18:20 (m4_l1w8.py, reproduced), and the row treats WEB marks as no witness; outside rule 7 spans", NOSER,
  "Inside P30; audition matches §6's own example 18:4-18:8; medium_low; the rival is rejected partly on verse count (L1-W8-005)", LEX],
"W8-006": ["Opening 18:8/18:9: the row's 'change of person' is not in the bytes, since 18:8 already speaks of the city in the third person (L1-W8-006); a new subject with verbs of weeping remains; closing 18:10/18:11: the WOE refrain at 18:10 and a second group at 18:11",
  "WOE 18:10 confirmed (WOE_PAIRS 18:10 18:16 18:19); one-hour phrase at 18:10 18:17 18:19 reproduced",
  "The lament speech opens on a legein participle at 18:10 and ends on its refrain; outside rule 7 spans",
  NOSER + "; the double woe here is the lament's refrain (strategy device table: 'the laments' refrains'), not a numbered woe, and the row names no ordinal",
  "Inside P30; dirge per §6; two verses; medium_low; the signal list repeats the person claim (L1-W8-007)", LEX],
"W8-007": ["Opening: the 18:10 refrain closes the kings, and 18:11 names the traders with their own verbs; closing at the 18:16 refrain, while RP 18:17 opens with the traders' one-hour clause before the seafarers begin; the straddle is disclosed",
  "WOE 18:16 confirmed; three second-person singular pronouns in 18:14 reproduced",
  "The cry opens on a legein participle at 18:16; 18:14 addresses the city inside the lament; outside rule 7 spans", NOSER,
  "Inside P30; dirge; six verses; medium_low; 18:17's placement argued partly from proportion (L1-W8-009)", LEX],
"W8-008": ["Opening inside 18:17 (straddle disclosed on both rows); closing 18:20/18:21: 18:20 turns to heaven with no speech formula, then 18:21 has a new participant with narrative verbs and the RP pilcrow at 18:21, disclosed as the verse-after mark",
  "WOE 18:19 confirmed; legein participles at 18:18 and 18:19 (m_l1w8.py); no device at 18:20",
  "The speaker of 18:20 is unnamed and the row says so; the change of addressee at 18:20 is named; outside rule 7 spans", NOSER,
  "Inside P30; dirge holding the call of 18:20; low, matching two open edges; the one-verse 18:20 rival is checked against §6, whose one-verse candidates are 8:1 11:14 11:19 15:1 22:21", LEX],
"W8-009": ["Opening: 18:20 ends; 18:21 has a new participant, narrative verbs and the RP pilcrow at 18:21, disclosed as the first-verse mark; closing: both endings named (18:23/18:24 change of person; 18:24/19:1 first-person hearing), as §8 rule 6 asks for 18:23/18:24",
  "No inventory device in 18:21-18:24 (m_l1w8.py listing); the address phrase with its time adverb stands three times in 18:22 and twice in 18:23 (reproduced)",
  "The saying opens on a legein participle at 18:21; its end discussion meets rule 6; outside rule 7 spans", NOSER,
  "Inside P30 and ends it at 18:24 (B seam); typed vision_report with no seeing verb in 18:4-18:24 (L1-W8-011); medium_low", LEX],
"W8-010": ["Opening: 18:24 ends; 19:1 has meta tauta with the hearing verb (VISION_META_TAUTA_PAIRS 18:1 19:1; inventory key meta_tauta_ekousa, family audition) and opens P31 (B); closing 19:4/19:5: the elders' amen and alleluia at 19:4, a response by another group, then a voice from the throne with a narrative verb at 19:5",
  "ALLELUIA 19:1 19:3 19:4, AMEN 19:4 and DOXOLOGY 19:3 confirmed in the pairs; DOXOLOGY at 19:3 is a duration phrase that closes nothing alone (strategy device table), consistent with the row",
  "Speech opens on legein participles at 19:1 and 19:4; the amen response is named as the end signal; 19:1-19:8 is a listed hymn of four turns in one scene and the row splits it (L1-W8-012); outside rule 7 spans", NOSER,
  "Opens P31; throne_scene per §6, which names P31; medium_low; 19:1 opens P31 on its hearing formula and not on the hymn, as §2 ruling 3 requires", LEX],
"W8-011": ["Opening 19:4/19:5: the amen response closes, and 19:5 has a voice from the throne with a narrative verb; closing 19:8/19:9: the address turns to the seer at 19:9",
  "AUDITION 19:6, ALLELUIA 19:6 and KAI_EDOTHE 19:8 confirmed; PANTOKRATOR_TITLE has no RP pair here and the strategy gives SBLGNT alone the nominative form at 19:6, as the row's signal says; KAI_EDOTHE is 'row-internal' evidence yet tagged EXTRACTED as ending the hymn (L1-W8-013)",
  "C2: the hymn row opens at 19:5 on a legein participle, and its close names a change of addressee at 19:9; two endings are named but neither signal is, and the rival rests on a WEB mark (L1-W8-014); outside rule 7 spans", NOSER,
  "Inside P31; hymn per §6; the granularity condition for a hymn row is met if 19:8's narrated verb is the scene's close; medium_low", LEX],
"W8-012": ["Opening 19:8/19:9: a speech formula heads 19:9 and turns the address to the seer (§2 rule (d) names 19:9 as a beatitude verse that may open a row); closing 19:10/19:11: VISION at 19:11 and the RP pilcrow at 19:11, disclosed",
  "BEATITUDE and GRAPSON 19:9 confirmed in the pairs; the closing-side phrase at 19:9 (houtoi_hoi_logoi, closure_control) goes unweighed (L1-W8-016)",
  "§8 rule 7 span: the speaker is written 'contested (the angel or Jesus)' with two quoted signals, so C3 is met in form; the second candidate's warrant is in question (L1-W8-015); angel stem absent from 19:1-19:10 (reproduced)", NOSER,
  "Inside P31 and ends P31 and W8; audition per §6, whose nearest example is 14:13; medium_low", LEX],
}
G = "\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F"; SIG = "\u2E00-\u2E0F"
RUN = re.compile("[" + G + SIG + "](?:[" + G + SIG + "\u2019]|[ ,\u00B7\u0387;.](?=[ ,\u00B7\u0387;.]*[" + G + SIG + "]))*")
CITE = re.compile(r"\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
LEAD = re.compile(r"^(rp|sbl):Rev\.(\d+)\.(\d+)")
def strs(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, list):
        for x in v:
            yield from strs(x)
    elif isinstance(v, dict):
        for x in v.values():
            yield from strs(x)
def collate(obj):
    n, bad = 0, []
    for s in strs(obj):
        lead = LEAD.match(s)
        for m in RUN.finditer(s):
            run = m.group(0)
            if len(run.strip()) < 2:
                continue
            n += 1
            tail = s[m.end():m.end() + 30]
            c = CITE.search(tail)
            if c and tail.index("(") < 4:
                ok = run in (RP if c.group(1) == "rp" else SBL).get((int(c.group(2)), int(c.group(3))), "")
            elif lead:
                ok = run in (RP if lead.group(1) == "rp" else SBL).get((int(lead.group(2)), int(lead.group(3))), "")
            else:
                ok = any(run in v for v in RP.values()) or any(run in v for v in SBL.values())
            if not ok:
                bad.append(run)
    return n, bad

rows_checked, items = [], []
open(W + r"\items.jsonl", "w", encoding="utf-8", newline="\n").close()
for i, r in enumerate(rows):
    rid = r["decision_id"]
    n, bad = collate(r)
    dn = sum(1 for f in F if f["row_id"] == rid)
    step7 = ("%d Greek runs in the row collate at their cited RP or SBLGNT verse (build_l1w8.py, %d failing); every SBLGNT sign verse in the span is listed and every RP pilcrow at the first verse, interior or verse after is disclosed (m_l1w8.py against pmarks_Rev.json; check_marks GREEN); WEB quotations: %s; tier findings on this row: %s"
             % (n, len(bad), {"W8-004": "1, found at web 18:2", "W8-010": "1, found at web 19:3"}.get(rid, "none"),
                ", ".join(f["id"] for f in F if f["row_id"] == rid and f["tier"] == "tier") or "none"))
    checks = [{"step": S[j], "result": C[rid][j]} for j in range(6)] + [{"step": S[6], "result": step7}]
    rc = {"row_id": rid, "checks": checks}
    rows_checked.append(rc)
    unit = {"reviewer_id": "L1", "execution_id": EXE, "unit": rid, "row_sha_file": "451afa3a3307c50ddd4b36d911d7de9b1012a7a00a8b38c134453c2c8b152481",
            "checks": checks, "findings": [f for f in F if f["row_id"] == rid], "status": "complete", "accepted": False}
    with open(W + r"\items.jsonl", "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(unit, ensure_ascii=False) + "\n")
    nxt = rows[i + 1]["decision_id"] if i + 1 < len(rows) else "DONE"
    with open(W + r"\cursor.json", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps({"next": nxt, "saved": i + 1}) + "\n")

T1 = "17:1-19:10 Babylon and the 18:9-19 dirge; 19:11-20:15 the seven 'and I saw' visions and the recapitulation question"
T2 = "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers"
targets = [
 {"target": T1, "rows": [r["decision_id"] for r in rows], "follows_disposition": True,
  "evidence": ["parent_collection fields: W8-001..W8-003 in P29, W8-004..W8-009 in P30, W8-010..W8-012 in P31; no row straddles 17:18/18:1 or 18:24/19:1 (check_tiling.py GREEN 52/52; _validate_writer_part_rev.py tiling EXACT)",
   "The laments are W8-006 (18:9-18:10), W8-007 (18:11-18:16) and W8-008 (18:17-18:20); WOE_PAIRS 18:10 18:16 18:19 (rev_device_inventory.json, EXTRACTED): the divisions after 18:10 and 18:16 stand on refrain verses; the third row runs past its refrain to hold 18:20 and is graded low; the traders' cry runs into 18:17 and the straddle is disclosed on both rows",
   "§8 rule 4 and C7: m2_l1w8.py found no event-order term, school or referent name in any prose field. The kai eidon run of 19:11-20:15 lies in W9 and is not reviewed here"]},
 {"target": T2, "rows": ["W8-001", "W8-010", "W8-011"], "follows_disposition": False,
  "evidence": ["EN_PNEUMATI at 17:3 only in this part (pairs, EXTRACTED), inside W8-001 and not on P29's first verse 17:1; the row uses it as interior corroboration (WARRANT-onset:interior), as the disposition says",
   "The listed hymn 19:1-19:8 opens on a legein participle at 19:1 (m_l1w8.py); P31 opens at 19:1 on its hearing formula (VISION_META_TAUTA_PAIRS 19:1), not on the hymn, so no hymn opens a parent",
   "C2 holds for W8-011 (opens at 19:5 on a speech form; close names a change of addressee at 19:9), but §8 rule 6's duty to name the signal for each of two possible endings is not met, and the earlier ending is argued from a WEB mark (L1-W8-014); the 19:4/19:5 split of the four-turn hymn is an open question (L1-W8-012)"]}]

def b(t): return sum(1 for f in F if f["tier"] == t)
summary = {"defects": sum(1 for f in F if f["kind"] == "DEFECT"), "concerns": sum(1 for f in F if f["kind"] == "CONCERN"),
           "by_tier": {"byte": b("byte"), "row": b("row"), "tier": b("tier"), "wording": b("wording")}}
tool_runs = [
 {"tool": "check_tiling.py", "args": "work\\W8_rows.jsonl --range Rev.17.1-Rev.19.10", "rc": 0, "result": "GREEN; verses_expected 52, verses_covered 52, decisions 12, problems 0"},
 {"tool": "citation_sweep.py", "args": "work\\W8_rows.jsonl", "rc": 0, "result": "GREEN; rows 12, problems 0, nfd_degraded 0, sbl_sigla_stripped 0, zone_ref_warns 0, prose_pair_problems 0"},
 {"tool": "check_marks.py", "args": "work\\W8_rows.jsonl", "rc": 0, "result": "GREEN; rows_checked 12, rows_citing_marks 12, flags 0, warns 0"},
 {"tool": "_validate_writer_part_rev.py", "args": "work\\W8_rows.jsonl --part W8", "rc": 0, "result": "GREEN; 12 rows, 52 of 52 verses, tiling EXACT; confidence high 1, medium 1, medium_low 9, low 1; problems 0, warnings 0"},
 {"tool": "run_validator_suite.py", "args": "work\\W8_rows.jsonl", "rc": 0, "result": "hard_status GREEN, dead_members none; per_check: citation_sweep GREEN, greek_normalize_dryrun ok=183 fixed=0 defects=0, web_quotes GREEN (2 checked), refs_mirror GREEN, mark_symmetry GREEN, universals FLAGS (5), ngram7 GREEN, cap_sweep GREEN, register FLAGS (170: governance_tooling 114, staged_file_stem 56), role_tokens GREEN, placeholders GREEN; triage_flags 175. The 5 universals claims were each checked true on the bytes by this lane (m_l1w8.py/m4_l1w8.py); the register flags are file and script names that §8 rule 3 asks for and were not adjudicated"},
 {"tool": "m_l1w8.py (lane script)", "args": "pinned Rev_rp.txt, Rev_sbl.txt, pmarks_Rev.json, rev_device_inventory.json, work\\W8_rows.jsonl", "rc": 0, "result": "171 Greek runs in the rows collate at their cited verse, 0 failing; SBLGNT sign verses listed complete on all 12 rows; RP pilcrows in 17:1-19:11 at 18:4 18:21 19:11, each disclosed where required; device hits in range listed; the writer's lexical recounts reproduced (porn- stem, 'you saw', 'and he says to me', one-hour phrase, 18:14 pronouns, the judging verb of 18:20, 'in you any more', 'our', 'fell' 1/2, angel stem, command to write, refusal); its WEB loader parsed 0 verses (format) and its two WEB checks are superseded by m4_l1w8.py"},
 {"tool": "m2_l1w8.py (lane script)", "args": "same pins plus citation_sweep_constants", "rc": 0, "result": "device pair names confirmed in range (VISION, VISION_META_TAUTA, AUDITION, EN_PNEUMATI, DEURO_DEIXO, KAI_EDOTHE, WOE, ALLELUIA, AMEN, DOXOLOGY, BEATITUDE, GRAPSON; TRUE_WORDS, NATIONS_LIST and PANTOKRATOR_TITLE RP pairs empty); lexicon: rule-4 0, rule-5 0, C11 2 false hits on 'mark', length phrases in W8-002 and W8-005; RP 18:8 has no second-person-shaped token; WEB loader parsed 0 verses (format)"},
 {"tool": "m3_l1w8.py, m4_l1w8.py (lane scripts)", "args": "Rev_web_clean.txt, validator report", "rc": 0, "result": "WEB parsed 404 verses; both WEB quotations found at 18:2 and 19:3; first closing double mark after 18:4 at the end of 18:20; WEB closes at the end of 19:7; universals flags listed (5)"},
 {"tool": "m5_rulings.py (lane script)", "args": "t1_ruling_t1b.json writer_brief_rules, t3_ruling_t3b.json and fx_ruling_fxb.json writer_brief_bindings", "rc": 0, "result": "22 lines read; T3B binding 1 (denial wording) applied in L1-W8-008"},
 {"tool": "build_l1w8.py (lane script)", "args": "writes work\\items.jsonl, work\\cursor.json, lens_L1_W8.json", "rc": 0, "result": "every exact_correction.old asserted against the row bytes; Greek of the deliverable collated (see greek_collation)"}]
unres = [
 {"what": "The brief's affirmative line said OUT and OUT\\work existed; a Copy-Item into work\\ failed with DirectoryNotFoundException, and this lane created OUT\\work itself (New-Item -Force on that exact path) before copying the rows.", "why_it_matters": "A launch-precondition statement in the brief was false on disk; no listing was run to find this, and nothing was written outside OUT."},
 {"what": "The writer's script m_w8.py is not pinned to this lane; every MEASURED claim it backs that bears on form was re-measured by m_l1w8.py, and all reproduced.", "why_it_matters": "A reproduced count is not proof of the writer's script; the counts, not the script, are confirmed."},
 {"what": "strategy_plan_Rev.json was not opened by this lane; its part facts and targets were taken from the brief's verbatim copies. rev_lib.py was not imported and greek_lib.py was not read: the lane parsed the witness files with its own scripts.", "why_it_matters": "Any difference between the plan file and the brief's copies would go unseen here."},
 {"what": "The 19:1-19:8 split (L1-W8-012), the 17:7-17:18 split (L1-W8-003), the 18:21-18:24 typing (L1-W8-011) and the 19:9-19:10 speaker pair (L1-W8-015) are left as concerns without corrections.", "why_it_matters": "Each is a class or ruling question for the Fable BOSS; this lane's view is one lens."},
 {"what": "Units were judged row by row but saved to work\\items.jsonl and work\\cursor.json in one script pass at the end of judging, not one tool call per row, to stay inside the call budget.", "why_it_matters": "An interruption before that pass would have left no saved unit."}]
deliv = {"attempt_id": "rev_review_l1_w8_a1", "execution_id": EXE, "book": "Rev", "lane": "L1", "part": "W8", "model_ordered": "claude-opus-5-5",
         "rows_file": {"path": "Rev/writer_landed/W8/W8_rows.jsonl", "sha256": "451afa3a3307c50ddd4b36d911d7de9b1012a7a00a8b38c134453c2c8b152481"},
         "rows_reviewed": [r["decision_id"] for r in rows], "findings": F, "rows_checked": rows_checked, "target_answers": targets,
         "tool_runs": tool_runs, "greek_collation": None, "summary": summary, "unresolved_uncertainty": unres,
         "e19_selfreport": "This lane ran no listing and no glob: every Read, Grep and shell call named one exact file path, no Glob tool or wildcard was used, and no directory was given to Read or Grep. Outside the brief's pins it read only the user's workspace lifecycle policy (one exact-file Grep on each of two policy files and one ranged Read) before creating OUT\\work; it opened no transcript, .output or compaction file, and did not open the harness file that persisted one oversized command output.",
         "limit": "one lens; candidate-only, non-authorizing research review"}
n, bad = collate(deliv)
deliv["greek_collation"] = {"strings_checked": n, "all_found": not bad,
                            "method": "build_l1w8.py: every Greek-script run in every string of this deliverable is matched as an exact substring of the Rev_rp.txt or Rev_sbl.txt verse it cites (a parenthetical rp:/sbl: ref or the entry's leading ref), else of any verse of either file; Greek in corrections and evidence was sliced from Rev_rp.txt or the row bytes by script"}
assert not bad, bad
txt = json.dumps(deliv, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt
with open(OUT + r"\lens_L1_W8.json", "w", encoding="utf-8", newline="\n") as fh:
    fh.write(txt)
print("greek strings checked", n, "bad", len(bad))
print("summary", summary)
print("findings", len(F), "rows_checked", len(rows_checked), "items saved", sum(1 for _ in open(W + r"\items.jsonl", encoding="utf-8")))
print("cursor", open(W + r"\cursor.json", encoding="utf-8").read().strip())
print("sha256", hashlib.sha256(open(OUT + r"\lens_L1_W8.json", "rb").read()).hexdigest(), "CR bytes", open(OUT + r"\lens_L1_W8.json", "rb").read().count(b"\r"))
