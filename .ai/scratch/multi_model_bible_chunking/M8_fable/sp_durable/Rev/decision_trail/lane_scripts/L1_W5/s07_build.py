import importlib.util, json, os, re, sys, hashlib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W5"
WORK = os.path.join(OUT, "work")
spec = importlib.util.spec_from_file_location("rev_lib", os.path.join(SP, r"Rev\tools\rev_lib.py"))
rl = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rl; spec.loader.exec_module(rl)
W = rl.load_witnesses()
rows = [json.loads(l) for l in open(os.path.join(WORK, "W5_rows.jsonl"), encoding="utf-8") if l.strip()]
R = {r["decision_id"]: r for r in rows}

def cp(face, c, v, key):
    t = W[face][(c, v)]; i = t.find(key)
    assert i >= 0, (face, c, v, key)
    return t[i:i + len(key)]

def seg(rid, field, start, end):
    t = R[rid][field]; i = t.find(start); assert i >= 0, (rid, field, start)
    j = t.find(end, i); assert j >= 0, (rid, field, end)
    s = t[i:j + len(end)]; assert t.count(s) == 1, (rid, field, s)
    return s

F = []
def add(rid, field, kind, tier, evidence, old, new, reason=None):
    F.append({"id": "L1-W5-%03d" % (len(F) + 1), "row_id": rid, "field": field, "kind": kind, "tier": tier,
              "evidence": evidence,
              "exact_correction": ({"field": field, "old": old, "new": new} if old is not None else None),
              **({"no_correction_reason": reason} if old is None else {})})

dep = json.load(open(os.path.join(SP, r"Rev\rev_web_departures.v1.json"), encoding="utf-8"))
dl = [e for e in dep["departure_list"] if e.get("ref") == "Rev.8.7"][0]["disclosure_line"]
assert dl in R["W5-001"]["device_notes"]
o1 = seg("W5-001", "device_notes", "The referent is unchanged.", "The referent is unchanged.")
add("W5-001", "device_notes", "DEFECT", "tier",
    ["W5-001 device_notes carries two sentences with no tier word: the disclosure line of rev_web_departures.v1.json departure_list ref Rev.8.7, copied whole (s07_build.py asserts the identical string in both), which states a grammatical reading of RP and SBLGNT at 8:7 ('3sg passive').",
     "book_strategy_Rev.md section 8 rule 3: every witness reading carries its tier word; a value taken from another file is EXTRACTED as to what the file says and REPORTED as to its truth; a grammatical label is a reading. s05_verify.py's tier scan lists this as the only untiered sentence in the 13 rows (NOTIER W5-001 device_notes)."],
    o1, o1 + " Those two sentences are the disclosure line that rev_web_departures.v1.json gives for 8:7 (EXTRACTED), and the grammar they state is REPORTED as to its truth (REPORTED).")

o2 = seg("W5-012", "boundary_rationale", "a narrative verb with a new subject (EXTRACTED)", "a narrative verb with a new subject (EXTRACTED)")
add("W5-012", "boundary_rationale", "DEFECT", "tier",
    ["W5-012 boundary_rationale: the sentence that begins 'At 11:11 the narration turns to aorists with a new subject' labels tense ('aorists') and person ('the first-person' verb at rp:Rev.11.12) and closes on one tier word, EXTRACTED (s05_verify.py GRAMTIER hit).",
     "book_strategy_Rev.md section 8 rule 3: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.'"],
    o2, "a narrative verb with a new subject; the tense and person labels in this sentence are this lane's reading of the bytes (INFERRED), while the AUDITION listing and the SBLGNT wording are as rev_device_inventory.json and Rev_sbl.txt give them (EXTRACTED)")

o3 = seg("W5-012", "device_notes", "a third-person plural where RP", "as Rev_sbl.txt prints it (EXTRACTED)")
wq = o3[o3.find("\u201c"):o3.find("\u201d") + 1]
add("W5-012", "device_notes", "DEFECT", "tier",
    ["W5-012 device_notes: 'a third-person plural where RP's ... is first person' (person and number labels at sbl:Rev.11.12 and rp:Rev.11.12) closes on EXTRACTED (s05_verify.py GRAMTIER hit).",
     "book_strategy_Rev.md section 8 rule 3: a grammatical label is INFERRED. The bytes themselves hold: Rev_rp.txt 11:12 carries " + cp("rp", 11, 12, "Καὶ ἤκουσα") + " (rp:Rev.11.12) and Rev_sbl.txt 11:12 carries " + cp("sbl", 11, 12, "καὶ ⸀ἤκουσαν") + " (sbl:Rev.11.12), both byte-found by s06_toolsum.py."],
    o3, "where RP prints " + cp("rp", 11, 12, "Καὶ ἤκουσα") + " (rp:Rev.11.12) and the WEB has " + wq + " (web:Rev.11.12), as Rev_sbl.txt, Rev_rp.txt and Rev_web_clean.txt print them (EXTRACTED). This lane reads SBLGNT's verb as third-person plural and RP's as first person (INFERRED)")

o4 = seg("W5-005", "boundary_rationale", "belongs to neither sounding (INFERRED).", "belongs to neither sounding (INFERRED).")
add("W5-005", "boundary_rationale", "CONCERN", "row",
    ["book_strategy_Rev.md (granularity paragraph): 'A one-verse member row (8:7, 8:12, 16:2 and 16:3 are the candidates)' and 'A one-verse row is allowed only where both faces carry a stated warrant; the candidates this record expects are 8:1, 11:14, 11:19, 15:1 and 22:21, each to be argued and none prescribed.' 8:13 is in neither list (s05_verify.py STRAT scan of every 'one-verse' occurrence).",
     "_validate_writer_part_rev.py W5_rows.jsonl --part W5 (rc 0, GREEN) warns: 'W5-005: one-verse row at 8:13, outside §6's candidates; both faces need a stated warrant'.",
     "W5-005 states both warrants (8:12/8:13 C-graded onset; TRUMPET with ordinal at 9:1 for the close) but, unlike W5-001, W5-004, W5-006 and W5-013, which cite the candidate lists, does not disclose that 8:13 is outside them; the rival 8:13-9:12 (RP's paragraph: no RP pilcrow at 9:1, next at 9:13, pmarks_Rev.json) remains live."],
    o4, o4 + " book_strategy_Rev.md names 8:13 in neither of its one-verse candidate lists, 8:7, 8:12, 16:2 and 16:3 for septet members and 8:1, 11:14, 11:19, 15:1 and 22:21 otherwise, and allows a one-verse row only where both faces carry a stated warrant (EXTRACTED).")

o5 = seg("W5-008", "boundary_rationale", "10:6 holds the oath", "files under DOXOLOGY (EXTRACTED).")
dox = cp("rp", 10, 6, "εἰς τοὺς αἰῶνας τῶν αἰώνων")
add("W5-008", "boundary_rationale", "CONCERN", "row",
    ["rev_device_inventory.json citation_sweep_constants.family_role gives DOXOLOGY the role closing_candidate; family_members maps it to eis_tous_aionas_ton_aionon, whose verses_rp include Rev.10.6 with positions_rp ['internal'] and quotes_rp " + dox + " (rp:Rev.10.6), byte-found in Rev_rp.txt and Rev_sbl.txt (s06_toolsum.py).",
     "rev_device_inventory.json how_these_are_used: a closing_candidate family 'is tested as the last verse of a unit, never as an opening'. W5-008 names the hit at 10:6 but never tests 10:6 as a last verse; its rival cut is 10:4/10:5 only."],
    o5, o5 + " rev_device_inventory.json gives DOXOLOGY the role closing_candidate, and records its phrase " + dox + " (rp:Rev.10.6) as standing inside the verse (EXTRACTED). Tested as a unit's last verse, 10:6 closes nothing here, because 10:7 carries the oath's content on (INFERRED).")

o6 = seg("W5-009", "boundary_rationale", "the peoples over whom the seer must prophesy (INFERRED).", "the peoples over whom the seer must prophesy (INFERRED).")
add("W5-009", "boundary_rationale", "CONCERN", "row",
    ["rev_device_inventory.json formulae.nations_list_three_of_four (family catalogue_control) lists Rev.10.11 in verses_rp and verses_sbl, position internal; formulae.fourfold_list_any_order (the NATIONS_LIST family) lists only Rev.11.9 in this part (s03_facts.py, s05_verify.py).",
     "rev_device_inventory.json how_these_are_used: 'The storm catalogue and the nations list recur; they are evidence for an echo or a closing, never by themselves a boundary.' W5-009 rests its near-side close on the list at 10:11 (quoted from rp:Rev.10.11) without naming the inventory hit; its observed_substrate_signals omit it."],
    o6, o6 + " rev_device_inventory.json lists 10:11 under nations_list_three_of_four, a catalogue_control formula, and not under the NATIONS_LIST family, and its usage notes count the nations list as evidence for an echo or a closing, never by itself a boundary (EXTRACTED).")

o7 = seg("W5-010", "boundary_rationale", "KAI_EDOTHE in rev_device_inventory.json, and the speech form", "KAI_EDOTHE in rev_device_inventory.json, and the speech form")
add("W5-010", "boundary_rationale", "CONCERN", "row",
    ["rev_device_inventory.json citation_sweep_constants.family_role: KAI_EDOTHE 'evidence' (not onset_candidate). strategy_plan_Rev.json cal_no_onset names the onset families (KAI_EDOTHE is not among them) and its verse list does not hold 11:1 (s05_verify.py CAL W5-010 first=11:1 in_cal_no_onset=False).",
     "book_strategy_Rev.md section 7: 'At 10:11/11:1: no parent seam; the seer acts on both sides ..., so the chapter number alone would make a seam there ... Expected medium_low at 10:11/11:1'. W5-010 cites the KAI_EDOTHE hit at 11:1 as its WARRANT-onset:near, and W5-009 cites it as WARRANT-close:far, without saying the family carries no onset role; the confidence (medium_low) stays within the strategy's expectation."],
    o7, "KAI_EDOTHE in rev_device_inventory.json, a family whose role there is evidence and not onset_candidate, with 11:1 absent from the cal_no_onset verses of strategy_plan_Rev.json, and the speech form")

o8 = seg("W5-009", "strongest_rejected_alternative", "gives the seer a new object, and the measuring command", "from the charge of 10:11 (EXTRACTED).")
add("W5-009", "strongest_rejected_alternative", "CONCERN", "tier",
    ["W5-009 strongest_rejected_alternative: the rival 10:8-11:2 is set aside on 'gives the seer a new object, and the measuring command differs in kind from the charge of 10:11', a judgment, under the one tier word EXTRACTED; only the KAI_EDOTHE listing at 11:1 (rev_device_inventory.json, position sentence_start) is extracted.",
     "book_strategy_Rev.md section 8 rule 3 (tier per claim). The same mix stands in W5-009 boundary_rationale ('a new object given to the seer (EXTRACTED)')."],
    o8, "opens the verse (EXTRACTED). That clause gives the seer a new object, and the measuring command differs in kind from the charge of 10:11 (INFERRED).")

o9 = seg("W5-011", "boundary_rationale", "a temporal clause that moves the narration to the end of their testimony", "a temporal clause that moves the narration to the end of their testimony")
poi = cp("rp", 11, 7, "ποιήσει")
add("W5-011", "boundary_rationale", "CONCERN", "row",
    ["Rev_rp.txt 11:7 carries " + poi + " (rp:Rev.11.7), " + cp("rp", 11, 7, "νικήσει") + " (rp:Rev.11.7) and " + cp("rp", 11, 7, "ἀποκτενεῖ") + " (rp:Rev.11.7), read by this lane as futures (INFERRED), as is " + cp("rp", 11, 3, "δώσω") + " (rp:Rev.11.3), which W5-010 and W5-011 call a first-person future inside the speech begun at 11:1; the first narrative verb with a new subject after 11:1 is " + cp("rp", 11, 11, "εἰσῆλθεν") + " (rp:Rev.11.11), inside W5-012 (s06_toolsum.py byte checks).",
     "book_strategy_Rev.md section 8 rule 6 names the end signals of a speech; none stands at 11:6/11:7 on the row's own reading, and the row's device_notes and W5-012's device_notes leave the speech's end open at 11:3, 11:6 or 11:10. The close-far warrant 'moves the narration' presumes the speech has ended at 11:6; the seam may still stand on the topic turn and the new participant τὸ θηρίον (rp:Rev.11.7), which the row also gives."],
    o9, "a temporal clause that moves the account to the end of their testimony, with its main verb " + poi + " (rp:Rev.11.7) in the future as at 11:3, so no end signal of §8 rule 6 stands at 11:6/11:7")

o10 = seg("W5-007", "boundary_rationale", "and their refusal ", "(rp:Rev.9.20)")
neg = cp("rp", 9, 20, "οὐ μετενόησαν"); sneg = cp("sbl", 9, 20, "⸀οὐδὲ μετενόησαν")
add("W5-007", "boundary_rationale", "CONCERN", "wording",
    ["W5-007 calls the slice " + cp("rp", 9, 20, "μετενόησαν") + " (rp:Rev.9.20) 'their refusal', but the negation stands outside the slice: Rev_rp.txt 9:20 reads " + neg + " (rp:Rev.9.20), and Rev_sbl.txt 9:20 reads " + sneg + " (sbl:Rev.9.20) at a sign (pmarks_Rev.json sbl_variant_sites Rev.9.20; 9:20 is in rp_sbl_differences).",
     "s05_verify.py: the negated slice is byte in RP and collates 'none' in SBLGNT, so a quotation that carries the negation discloses the SBLGNT wording under book_strategy_Rev.md section 8 rule 10."],
    o10, "and their refusal " + neg + " (rp:Rev.9.20), where SBLGNT reads " + sneg + " (sbl:Rev.9.20)")

o11 = seg("W5-006", "boundary_rationale", "governs 9:1-9:11 with no new formula", "governs 9:1-9:11 with no new formula")
add("W5-006", "boundary_rationale", "CONCERN", "wording",
    ["rev_device_inventory.json formulae.kai_edothe (family vision) lists Rev.9.3 and Rev.9.5 inside 9:2-9:11, and formulae.enoixen_any (septet_seal_control) lists Rev.9.2 (s03_facts.py). The row's own earlier sentence names KAI_EDOTHE at 9:3 and 9:5 and 'no onset family from 9:2 to 9:11', so 'no new formula' overstates; 'no new onset formula' is what the inventory supports."],
    o11, "governs 9:1-9:11 with no new onset formula")

o12 = seg("W5-013", "boundary_rationale", "book_strategy_Rev.md lists 11:14 among its one-verse candidates, and", "second woe reaches (EXTRACTED).")
add("W5-013", "boundary_rationale", "CONCERN", "tier",
    ["W5-013 boundary_rationale joins an extracted fact (11:14 is among the strategy's expected one-verse candidates: book_strategy_Rev.md granularity paragraph, confirmed by s05_verify.py) to the writer's purpose ('so that the row claims nothing about how far the second woe reaches') under one tier word, EXTRACTED; the purpose is the writer's reasoning, not a reading of a file.",
     "book_strategy_Rev.md section 8 rule 3 (tier per claim)."],
    o12, "book_strategy_Rev.md lists 11:14 among its one-verse candidates (EXTRACTED). The notice stands alone here so that the row claims nothing about how far the second woe reaches (INFERRED).")

# ---------- rows_checked
S = ["1 seam from both sides", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations",
     "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]
C = {
"W5-001": ["Onset 8:5/8:6: far side 8:5 ends on the THEOPHANY_CATALOGUE pair (8:5) and W4-011's close names the same catalogue; near side 8:6 carries no device family (no formula of rev_device_inventory.json hits 8:6) and resumes the angels of 8:2, which the row itself calls the rival's best evidence; RP pilcrow at 8:6. Close 8:7/8:8: near 8:7 ends on the third of three clauses closing on κατεκάη (count 3, s06_toolsum.py); far 8:8 TRUMPET with ordinal and RP pilcrow at 8:8. Both sides argued; the two rows agree on 8:5/8:6 from both sides.",
           "TRUMPET at 8:7 and 8:8 and THEOPHANY_CATALOGUE at 8:5 are in the inventory pairs; the MEASURED claim that the noun ἄγγελος follows the ordinal in 6 of 7 TRUMPET verses and not at 8:7, in RP and SBLGNT alike, is re-measured true by s05_verify.py.",
           "No hymn and no speech-introducing form in 8:6-8:7; the span lies outside the speaker spans of section 8 rule 7.",
           "8:7 is a TRUMPET register verse; the row gives the ordinal as the text prints it and cites the section 5 register; nothing is said of what lies between members.",
           "P16, no parent straddled; vision_report (septet_member would fail C4, 8:6 not being a TRUMPET pair); medium_low on the C-graded 8:5/8:6 seam with the recorded rival 8:2-8:6 named: C12 met.",
           "s05_verify.py lexicon scan: no rule-4 term, school or referent name, or book name; 'then' in the alternative narrates row order only.",
           "All bound Greek runs byte-found (see greek_collation); WEB 'they were thrown' found at 8:7; SBLGNT sign verse 8:6 listed (the only one in span); the departure disclosure at 8:7 carries no tier word: finding L1-W5-001."],
"W5-002": ["Onset 8:7/8:8: far 8:7 closes the first sounding; near 8:8 TRUMPET with ordinal and RP pilcrow at 8:8. Close 8:9/8:10: near 8:9 ends on the ships; far 8:10 TRUMPET with ordinal and RP pilcrow at 8:10. Both sides argued.",
           "TRUMPET pairs hold 8:8 and 8:10; no formula of the inventory hits 8:9, so 'with no new formula' at 8:9 holds.",
           "No speech in 8:8-8:9; outside the rule-7 spans.",
           "Ordinal δεύτερος given as the text prints it at 8:8 and the register cited; nothing said between members.",
           "P16; septet_member with first verse 8:8 in the TRUMPET pairs (C4 met); medium on non-parent seams with numbered formulas on both edges; grouped rival 8:6-8:12 named.",
           "No rule-4, rule-5 or book-name hit (s05_verify.py).",
           "Greek runs byte-found; SBLGNT signs at 8:8 and 8:9 listed, matching pmarks_Rev.json; no RP pilcrow at 8:9 stated; tiers fit their claims."],
"W5-003": ["Onset 8:9/8:10: far 8:9 ends on the ships; near 8:10 TRUMPET with ordinal and RP pilcrow at 8:10. Close 8:11/8:12: near 8:11 ends on the bitter waters; far 8:12 TRUMPET with ordinal and RP pilcrow at 8:12. Both sides argued.",
           "TRUMPET at 8:10 and 8:12 in the pairs; no family at 8:11 (inventory), as the row says.",
           "No speech in 8:10-8:11; outside the rule-7 spans.",
           "Ordinal τρίτος named and the register cited.",
           "P16; septet_member, 8:10 a TRUMPET pair (C4); medium; the 8:10-alone split and the grouped rival weighed.",
           "No rule-4, rule-5 or book-name hit.",
           "Greek runs byte-found; the sign at 8:11 correctly reported as a site with no recorded difference (8:11 absent from rp_sbl_differences), its content UNAVAILABLE."],
"W5-004": ["Onset 8:11/8:12: far 8:11 ends on the bitter waters; near 8:12 TRUMPET with ordinal and RP pilcrow at 8:12. Close 8:12/8:13 (C-graded parent seam): near 8:12 ends on the night; far 8:13 VISION and AUDITION with RP pilcrow at 8:13; the recorded rival (8:13 closing the four, 9:1 opening) answered by the WOE_DEPARTED notice at 9:12. Both sides argued.",
           "TRUMPET 8:12, VISION and AUDITION 8:13, WOE_DEPARTED 9:12 all in the inventory pairs.",
           "No speech inside 8:12; outside the rule-7 spans.",
           "Ordinal τέταρτος named and the register cited.",
           "P16; a one-verse member row at a strategy candidate (8:12 is listed); septet_member (C4 met); medium_low on the C-graded seam with the rival named (C12 met).",
           "'before the TRUMPET formula at 9:1' states textual order only; no rule-4, rule-5 or book-name hit.",
           "Greek runs byte-found; SBLGNT sign at 8:12 listed; tiers fit."],
"W5-005": ["Onset 8:12/8:13 (C): far 8:12 ends the fourth sounding; near 8:13 VISION and AUDITION with RP pilcrow at 8:13 and the WOE triple. Close 8:13/9:1: near, the cry ends with the verse; far 9:1 TRUMPET with ordinal; no RP pilcrow at 9:1 (RP's paragraph runs 8:13-9:12), disclosed. Both sides argued.",
           "VISION, AUDITION and WOE at 8:13 and TRUMPET and VISION at 9:1 are in the pairs.",
           "The cry opens at the speech form at 8:13 and its end is argued at 9:1 as a narrative verb with a new subject (section 8 rule 6 signal named); outside the rule-7 spans.",
           "The woes are announced at 8:13 with no ordinal; the row says so and cites the register's 'announced at 8:13'.",
           "P17 head; vision_report fits (a first-person seeing formula opens the verse); medium_low on the C seam with both rivals named; a one-verse row at a verse outside the strategy's candidate lists, not disclosed: finding L1-W5-004.",
           "'the next' and 'after 8:13' state textual order only; no rule-5 or book-name hit.",
           "Greek runs byte-found; SBLGNT sign at 8:13 listed; the RP quotation of the cry matches SBLGNT only at the skeleton (s05_verify.py NC list), a rule-10 question left to the original-language lens."],
"W5-006": ["Onset 8:13/9:1: far 8:13 ends the cry; near 9:1 TRUMPET with ordinal plus VISION and KAI_EDOTHE. Close 9:12/9:13 (A): near 9:12 WOE and WOE_DEPARTED; far 9:13 TRUMPET with ordinal and RP pilcrow at 9:13. Both sides argued.",
           "Named devices are present (TRUMPET, VISION, KAI_EDOTHE at 9:1; KAI_EDOTHE at 9:3 and 9:5; WOE and WOE_DEPARTED at 9:12); unnamed but present: enoixen_any (control) at 9:2 and, at 9:12, meta_tauta_any and idou_any, whose phrases the row quotes without naming the keys; 'no new formula' overstates: finding L1-W5-011.",
           "No speech-introducing form governs 9:1-9:11 as a heard speech; outside the rule-7 spans.",
           "Ordinal πέμπτος at 9:1 and the woe ordinal μία at 9:12 named, register cited; nothing said between members.",
           "P17 close at 9:12 as the disposition sets; 12 verses (the part validator warns: guidance three to nine), argued as one unit with the 9:6/9:7 cut weighed; medium. The notice at 9:12 kept inside the row while 11:14 stands alone (see unresolved_uncertainty).",
           "'again' and 'after it' state textual recurrence and position; no rule-5 or book-name hit; μῆνας πέντε stands in RP only at 9:5 and 9:10 (s05_verify.py), as the row's MEASURED claim says.",
           "Greek runs byte-found; SBLGNT signs 9:2, 9:4, 9:5, 9:6, 9:7, 9:10, 9:11 listed, matching pmarks_Rev.json; the absence of RP pilcrows 9:1-9:12 is stated."],
"W5-007": ["Onset 9:12/9:13 (A): far 9:12 WOE_DEPARTED; near 9:13 TRUMPET with ordinal, AUDITION and RP pilcrow at 9:13. Close 9:21/10:1 (B): near 9:21 ends a list with no closing device; far 10:1 VISION with a new participant, the SBLGNT wording at 10:1 disclosed; no RP pilcrow at 10:1 (chapter first verse, nothing concluded). Both sides argued.",
           "TRUMPET and AUDITION at 9:13 and VISION at 10:1 are in the pairs; the statement 'no VISION hit at 9:17' is true of the VISION family (the control key eidon_any does hit 9:17).",
           "The voice's command opens at 9:13-9:14 and its end is argued at 9:15 as a narrative verb with a new subject (rule-6 signal named); outside the rule-7 spans.",
           "Ordinal ἕκτος named and the register cited; nothing said of the material after 9:21.",
           "P18 whole; septet_member (C4 met); medium on A and B seams; rivals 9:20-9:21 apart and no seam at 9:21/10:1 named.",
           "'after which 9:15 narrates' is narrated order; no rule-5 or book-name hit.",
           "Greek runs byte-found; SBLGNT signs 9:13-9:16 and 9:18-9:21 listed (none at 9:17), matching pmarks_Rev.json; 'their refusal' quotes a slice without its negation: finding L1-W5-010."],
"W5-008": ["Onset 9:21/10:1 (B): far 9:21 ends a list with no device; near 10:1 VISION with a new participant, SBLGNT wording disclosed. Close 10:7/10:8: near 10:7 the oath's content; far 10:8 the voice of 10:4 returns and turns to a command on the seer. Both sides argued; no RP pilcrow at 10:1 or 10:8, disclosed.",
           "VISION 10:1 and AUDITION 10:4 in the pairs; eidon_any (control) at 10:5 is the relative clause the row quotes; DOXOLOGY (a closing_candidate) at 10:6 is named but not tested as a last verse: finding L1-W5-005.",
           "The voice of 10:4 and the angel's oath are heavenly speech; the oath's end is argued at 10:8 by a new speaker and addressee; outside the rule-7 spans.",
           "No register member in 10:1-10:7; the row says nothing of what lies between members.",
           "P19 head; vision_report fits 10:1; medium_low; rivals 10:4/10:5 and 10:1-10:11 named.",
           "'again' renders the text's own πάλιν at 10:8; no rule-5 or book-name hit.",
           "Greek runs byte-found including the signed SBLGNT slices at 10:1 and 10:2; signs at 10:1, 10:2, 10:6, 10:7 listed; 10:6 correctly a sign with no recorded difference."],
"W5-009": ["Onset 10:7/10:8: far 10:7 the oath's content; near 10:8 the returning voice and its command. Close 10:11/11:1: near 10:11 the charge to prophesy; far 11:1 KAI_EDOTHE and a new object; no RP pilcrow at 10:8 or 11:1, disclosed. Both sides argued.",
           "AUDITION 10:4 and KAI_EDOTHE 11:1 named and present; the nations-list control hit at 10:11 (nations_list_three_of_four) is unnamed though the close rests on that list: finding L1-W5-006.",
           "Speakers named in the row: the voice (10:8), the angel (10:9), unnamed plural speakers (10:11); the speech's end at 10:11 is argued and the run-on reading into 11:1-11:3 disclosed; outside the rule-7 spans.",
           "No register member; nothing said between members.",
           "P19; prophetic_act, the type the section 6 table illustrates with 10:8-10:11; medium_low as section 7 expects at 10:11/11:1; the rival 10:8-11:2 is rejected on a judgment tiered EXTRACTED: finding L1-W5-008.",
           "'again' renders πάλιν; no rule-5 or book-name hit.",
           "Greek runs byte-found; signs 10:8-10:11 listed; the SBLGNT wording at 10:8 disclosed."],
"W5-010": ["Onset 10:11/11:1: far 10:11 the charge ends; near 11:1 KAI_EDOTHE, an evidence-role family, with 11:1 outside cal_no_onset: finding L1-W5-007. Close 11:2/11:3: near 11:2 the measuring command; far 11:3 first person inside the same speech; the row says the seam falls inside one speech. Both sides argued.",
           "KAI_EDOTHE at 11:1 present; no other family in 11:1-11:2 (inventory).",
           "Speech opens at λέγων in 11:1 (speaker unnamed, outside the rule-7 spans); a words-of-Jesus reading weighed and not adopted because no speaker is named, consistent with rule 7's contested rule.",
           "No register member; the count of months at 11:2 is left unquoted as a number, consistent with the T3B binding.",
           "P19; prophetic_act as section 6 illustrates with 11:1-11:2; medium_low with the rivals 11:1-11:3 and 11:1-11:6 named.",
           "'then stay the subject' is narrated order; no rule-5 or book-name hit.",
           "Greek runs byte-found; signs at 11:1 and 11:2 listed; tiers fit except the onset device's role, which goes unstated."],
"W5-011": ["Onset 11:2/11:3: inside one speech, at a turn of subject matter, stated as weak. Close 11:6/11:7: near 11:6 the powers; far 11:7 a temporal clause and the beast as a new participant, called a move of 'the narration' although 11:7 continues the future of 11:3 and no rule-6 end signal stands there: finding L1-W5-009. No RP pilcrow at 11:3 or 11:7, disclosed.",
           "No family of the inventory hits 11:3-11:6, and the row names none.",
           "The speech of 11:1 is said to run at least into 11:3 and its end is left open at 11:3, 11:6 or 11:10, with a person-change signal named for 11:3; a words-of-Jesus reading set aside; outside the rule-7 spans.",
           "No register member.",
           "P19; sign_narrative as section 6 sets for the two-witness narrative; medium_low; rivals 11:3-11:13 and 11:1-11:6 named.",
           "'does so again' is textual recurrence; the beast is named by the text's own words; no rule-5 or book-name hit.",
           "Greek runs byte-found; signs 11:3-11:6 listed; 11:3 correctly a sign with no recorded difference."],
"W5-012": ["Onset 11:6/11:7: far the powers; near the temporal clause and the beast. Close 11:13/11:14: near a response by another group at 11:13; far WOE_DEPARTED at 11:14 with RP pilcrow at 11:14. Both sides argued; no RP pilcrow at 11:7, disclosed.",
           "NATIONS_LIST at 11:9 and AUDITION at 11:12 present; the inventory records the AUDITION hit at 11:12 as RP-only (witness_disagreements), and the row discloses SBLGNT's wording there.",
           "The voice of 11:12 opens at the audition formula and its call is answered by a narrative verb with a new subject (rule-6 signal named); the speech of 11:1 is said to end at the latest where 11:11 resumes narration; outside the rule-7 spans.",
           "No register member; the notice at 11:14 is left to its own row, so the row says nothing of what the second woe holds.",
           "P19; sign_narrative per section 6; medium_low as section 7 expects at 11:13/11:14; the 11:10/11:11 cut and 11:7-11:14 named as rivals.",
           "'earlier candidate ends' refers to textual positions; 'taken up again' is textual recurrence; no rule-5 or book-name hit.",
           "Greek runs byte-found including the signed SBLGNT slices at 11:12; WEB 'I heard' found at 11:12; tense and person labels tiered EXTRACTED twice: findings L1-W5-002 and L1-W5-003."],
"W5-013": ["Onset 11:13/11:14: far the response at 11:13; near WOE and WOE_DEPARTED with RP pilcrow at 11:14. Close 11:14/11:15 (A per section 5): near the notice complete in the verse; far TRUMPET with ordinal and RP pilcrow at 11:15. Both sides argued.",
           "WOE and WOE_DEPARTED at 11:14 and TRUMPET at 11:15 in the pairs; idou_any (control) at 11:14 not named, bearing on nothing beyond the notice.",
           "No speech; outside the rule-7 spans.",
           "Woe ordinals δευτέρα and τρίτη named as the text prints them and the register cited; the row avoids saying which events the second woe holds.",
           "P19 close at 11:14 as the disposition sets; one-verse row at a strategy candidate (11:14), tested as a close as C1 provides; vision_report admitted ASSUMED because no section 6 type fits a notice; medium_low.",
           "'then announces' is narrated order; no rule-5 or book-name hit.",
           "Greek runs byte-found including the signed SBLGNT slice at 11:14; sign at 11:14 listed; one sentence joins an extracted fact and the writer's purpose under EXTRACTED: finding L1-W5-012."],
}
for k in C: assert len(C[k]) == 7
# ---------- tool runs, target, uncertainty
pins = json.load(open(os.path.join(WORK, "pins_measured.json"), encoding="utf-8"))
tool_runs = [
 {"tool": "s01_pins.py (own)", "args": "26 pinned inputs by exact path", "rc": 0, "result": "pins matched 26 of 26; rows copied to work/W5_rows.jsonl, copy sha256 f560e029...e115; W4 line 11 sha256 dd3c15b5...a3ab as the brief states"},
 {"tool": "s02_overview.py, s03_facts.py, s04_dump.py (own)", "args": "work/W5_rows.jsonl; pmarks_Rev.json; rev_device_inventory.json; strategy_plan_Rev.json; the three ruling keys", "rc": 0, "result": "13 rows x 23 fields; RP starts in 8:5-11:15 at 8:6 8:7 8:8 8:10 8:12 8:13 9:13 11:14 11:15, no mid-verse pilcrow; 42 SBLGNT sign verses and 40 difference verses in 8:6-11:15; formula hits per verse listed"},
 {"tool": "s05_verify.py (own)", "args": "work/W5_rows.jsonl against Rev_rp.txt, Rev_sbl.txt, Rev_web_clean.txt via rev_lib", "rc": 0, "result": "220 bound Greek runs, 214 byte-found and 6 parser-unbound signed SBLGNT slices (all 6 byte-found whole by s06); 2 WEB quotes found; TRUMPET noun check 6 of 7 in RP and SBLGNT; lexicon scan 0 school, referent or book-name hits; 1 untiered sentence; 2 grammar-label sentences tiered EXTRACTED; 21 RP quotes at difference verses not byte in SBLGNT (13 without an sbl: disclosure, all skeleton-tier)"},
 {"tool": "run_validator_suite.py", "args": "work/W5_rows.jsonl", "rc": 0, "result": "hard_status GREEN; dead_members none; triage_flags 326 (register 306: governance_tooling 200, staged_file_stem 106; universals 20 of 22 claims); citation_sweep, web_quotes, refs_mirror, mark_symmetry, ngram7, cap_sweep, placeholders GREEN; normalizer ok=226 fixed=0 defects=0"},
 {"tool": "check_tiling.py", "args": "work/W5_rows.jsonl --range Rev.8.6-Rev.11.14", "rc": 0, "result": "GREEN; 54 of 54 verses, 13 decisions, no problems"},
 {"tool": "citation_sweep.py", "args": "work/W5_rows.jsonl", "rc": 0, "result": "GREEN; problems 0, nfd_degraded 0, sbl_sigla_stripped 0, zone_ref_warns 0"},
 {"tool": "check_marks.py", "args": "work/W5_rows.jsonl", "rc": 0, "result": "GREEN; 13 rows checked, 13 citing marks, 0 flags, 0 warns"},
 {"tool": "_validate_writer_part_rev.py", "args": "work/W5_rows.jsonl --part W5", "rc": 0, "result": "GREEN; tiling EXACT 54/54; medium 4, medium_low 9; warnings: W5-005 one-verse row at 8:13 outside the candidates; W5-006 12 verses"},
 {"tool": "s06_toolsum.py (own)", "args": "suite report, citation_sweep output, extra byte checks", "rc": 0, "result": "12 extra slices byte-found (6 signed SBLGNT slices, RP 9:20, 11:7, 11:11, 10:6 in both witnesses); κατεκάη three times at 8:7"},
]
target_answers = [{"target": "8:2-11:19 trumpets with the 10:1-11:14 interlude and 11:15-19 seventh trumpet",
  "rows": [r["decision_id"] for r in rows], "follows_disposition": True,
  "evidence": ["P16 8:6-8:12 = W5-001..W5-004, P17 8:13-9:12 = W5-005..W5-006, P18 9:13-9:21 = W5-007, P19 10:1-11:14 = W5-008..W5-013 by each row's span and parent_collection; check_tiling.py --range Rev.8.6-Rev.11.14 GREEN and _validate_writer_part_rev.py tiling EXACT: no row straddles 8:12/8:13, 9:12/9:13 or 9:21/10:1.",
   "The woe notice at 9:12 is the last verse of W5-006 (P17) and the notice at 11:14 is W5-013, the last row of P19, both WOE_DEPARTED pairs in rev_device_inventory.json; the two are handled differently (inside a member row at 9:12, alone at 11:14), which the strategy's candidate list (11:14 in it, 9:12 not) licenses.",
   "10:11/11:1 is a row seam between W5-009 and W5-010, both in P19, and no parent seam: as the disposition sets, at medium_low as section 7 expects.",
   "Rows on the C-graded 8:12/8:13 (W5-004, W5-005) are medium_low with the recorded rival named (C12 met); 8:5/8:6, also C, is argued from both sides by W5-001 and the W4-011 context row.",
   "11:19 lies outside part W5 (P20, part W6), so no row here answers that clause."]}]
unres = [
 {"what": "The two woe notices are handled differently: 9:12 inside the fifth-trumpet row (W5-006), 11:14 as its own row (W5-013). W5-013's reason (joining would make the row say which events the woe holds) applies to 9:12 as well, and W5-006's reason (no scene of its own) applies to 11:14 as well; the strategy's one-verse candidate list licenses the difference.", "why_it_matters": "A class-level choice for Fable; one principle applied to both notices would move one row boundary in P17 or P19."},
 {"what": "Where the speech begun at 11:1 ends (11:2, 11:3, 11:6 or 11:10); the rows cut at 11:2/11:3 and 11:6/11:7 inside the possible speech, while the first narrative verb with a new subject stands at 11:11, inside W5-012.", "why_it_matters": "Decides whether W5-011 and W5-012 follow section 8 rule 6 signals or a topic turn; the rival 11:10/11:11 is live."},
 {"what": "13 RP quotations at difference verses (8:13, 9:14, 9:15, 10:10, 11:2, 11:6, 11:13) match SBLGNT only at the skeleton tier and carry no sbl: disclosure (s05_verify.py NC list); this lens did not judge whether section 8 rule 10 requires disclosure for accent or punctuation differences.", "why_it_matters": "A C6 question owned by the original-language lens."},
 {"what": "No section 6 unit_type fits a narrator's notice (11:14) or a readiness verse joined to a member (8:6-8:7); both rows use vision_report, W5-013 marking it ASSUMED.", "why_it_matters": "A strategy-level typing gap the BOSS may route to the strategy's next version."},
 {"what": "This lane did not read the writer brief, the role-token grammar's own definition of near and far, or the ledger ranges; near/far was judged by each row's internal consistency (all 13 use near = inside the row, far = outside).", "why_it_matters": "If the campaign defines near/far otherwise, the token reading in step 1 would need a re-check."},
]
greek_attr = "Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation"
deliv = {"attempt_id": "rev_review_l1_w5_a1", "execution_id": "rev_review_l1_w5_a1#e1", "book": "Rev", "lane": "L1", "part": "W5",
 "model_ordered": "claude-opus-5-5",
 "rows_file": {"path": "Rev/writer_landed/W5/W5_rows.jsonl", "sha256": pins[r"Rev\writer_landed\W5\W5_rows.jsonl"]},
 "rows_reviewed": [r["decision_id"] for r in rows], "findings": F,
 "rows_checked": [{"row_id": k, "checks": [{"step": S[i], "result": C[k][i]} for i in range(7)]} for k in [r["decision_id"] for r in rows]],
 "target_answers": target_answers, "tool_runs": tool_runs, "greek_collation": None,
 "summary": None, "unresolved_uncertainty": unres,
 "e19_selfreport": "I ran no listing and no glob: every Read, Grep and script opened one exact file path named in the brief or written by me under OUT; no directory was searched or listed, no existence check was run, and no transcript, .output file or compaction summary was opened.",
 "limit": "one lens; candidate-only, non-authorizing research review. " + greek_attr + ". World English Bible (WEB); its attribution terms travel with any quotation."}
# summary
by = {"byte": 0, "row": 0, "tier": 0, "wording": 0}
for f in F: by[f["tier"]] += 1
deliv["summary"] = {"defects": sum(f["kind"] == "DEFECT" for f in F), "concerns": sum(f["kind"] == "CONCERN" for f in F), "by_tier": by}
# ---------- apply corrections to a private copy and check uniqueness
cor = {k: dict(v) for k, v in R.items()}
for f in F:
    ec = f["exact_correction"]; t = cor[f["row_id"]][ec["field"]]
    assert t.count(ec["old"]) == 1, f["id"]
    cor[f["row_id"]][ec["field"]] = t.replace(ec["old"], ec["new"])
with open(os.path.join(WORK, "W5_rows_corrected.jsonl"), "w", encoding="utf-8", newline="\n") as fh:
    for r in rows: fh.write(json.dumps(cor[r["decision_id"]], ensure_ascii=False) + "\n")
# ---------- greek collation over the deliverable
GCH = "\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F"
RUN = re.compile(r"[%s⸀-⸅’][%s⸀-⸅’ ,·;]*" % (GCH, GCH))
REFX = re.compile(r"^ \((rp|sbl):Rev\.(\d+)\.(\d+)\)")
MAP = {"κατεκάη": ("rp", 8, 7), "ἄγγελος": ("rp", 8, 8), "δεύτερος": ("rp", 8, 8), "τρίτος": ("rp", 8, 10), "τέταρτος": ("rp", 8, 12),
       "πέμπτος": ("rp", 9, 1), "ἕκτος": ("rp", 9, 13), "μία": ("rp", 9, 12), "δευτέρα": ("rp", 11, 14), "τρίτη": ("rp", 11, 14),
       "μῆνας πέντε": ("rp", 9, 5), "πάλιν": ("rp", 10, 8), "λέγων": ("rp", 11, 1)}
def fix(s):
    # re-slice every Greek run of this lane's own text from the witness; bind an unbound run to its verse
    ms = list(RUN.finditer(s))
    for m in reversed(ms):
        q = m.group(0).rstrip(" ,;·")
        if not re.search("[%s]" % GCH, q): continue
        a, b = m.start(), m.start() + len(q)
        mm = REFX.match(s[b:])
        if mm:
            sl = cp(mm.group(1), int(mm.group(2)), int(mm.group(3)), q); s = s[:a] + sl + s[b:]
        elif q in MAP:
            f_, c_, v_ = MAP[q]; sl = cp(f_, c_, v_, q); s = s[:a] + sl + " (%s:Rev.%d.%d)" % (f_, c_, v_) + s[b:]
    return s
for f in F:
    f["evidence"] = [fix(e) for e in f["evidence"]]
    f["exact_correction"]["new"] = fix(f["exact_correction"]["new"])
for rc in deliv["rows_checked"]:
    for ch in rc["checks"]: ch["result"] = fix(ch["result"])
for tr in deliv["tool_runs"]: tr["result"] = fix(tr["result"])
for k in C: C[k] = [fix(x) for x in C[k]]
# re-apply corrections after fix (new texts unchanged by fix when bound; assert)
for f in F:
    ec = f["exact_correction"]; assert R[f["row_id"]][ec["field"]].count(ec["old"]) == 1
MAP = {"κατεκάη": ("rp", 8, 7), "ἄγγελος": ("rp", 8, 8), "δεύτερος": ("rp", 8, 8), "τρίτος": ("rp", 8, 10), "τέταρτος": ("rp", 8, 12),
       "πέμπτος": ("rp", 9, 1), "ἕκτος": ("rp", 9, 13), "μία": ("rp", 9, 12), "δευτέρα": ("rp", 11, 14), "τρίτη": ("rp", 11, 14),
       "μῆνας πέντε": ("rp", 9, 5), "πάλιν": ("rp", 10, 8), "λέγων": ("rp", 11, 1)}
def fix(s):
    # re-slice every Greek run of this lane's own text from the witness; bind an unbound run to its verse
    ms = list(RUN.finditer(s))
    for m in reversed(ms):
        q = m.group(0).rstrip(" ,;·")
        if not re.search("[%s]" % GCH, q): continue
        a, b = m.start(), m.start() + len(q)
        mm = REFX.match(s[b:])
        if mm:
            sl = cp(mm.group(1), int(mm.group(2)), int(mm.group(3)), q); s = s[:a] + sl + s[b:]
        elif q in MAP:
            f_, c_, v_ = MAP[q]; sl = cp(f_, c_, v_, q); s = s[:a] + sl + " (%s:Rev.%d.%d)" % (f_, c_, v_) + s[b:]
    return s
for f in F:
    f["evidence"] = [fix(e) for e in f["evidence"]]
    f["exact_correction"]["new"] = fix(f["exact_correction"]["new"])
for rc in deliv["rows_checked"]:
    for ch in rc["checks"]: ch["result"] = fix(ch["result"])
for tr in deliv["tool_runs"]: tr["result"] = fix(tr["result"])
for k in C: C[k] = [fix(x) for x in C[k]]
for f in F:
    ec = f["exact_correction"]; assert R[f["row_id"]][ec["field"]].count(ec["old"]) == 1
    assert cor[f["row_id"]][ec["field"]].count(ec["new"]) >= 1, f["id"]
MAP = {"κατεκάη": ("rp", 8, 7), "ἄγγελος": ("rp", 8, 8), "δεύτερος": ("rp", 8, 8), "τρίτος": ("rp", 8, 10), "τέταρτος": ("rp", 8, 12),
       "πέμπτος": ("rp", 9, 1), "ἕκτος": ("rp", 9, 13), "μία": ("rp", 9, 12), "δευτέρα": ("rp", 11, 14), "τρίτη": ("rp", 11, 14),
       "μῆνας πέντε": ("rp", 9, 5), "πάλιν": ("rp", 10, 8), "λέγων": ("rp", 11, 1)}
def fix(s):
    # re-slice every Greek run of this lane's own text from the witness; bind an unbound run to its verse
    ms = list(RUN.finditer(s))
    for m in reversed(ms):
        q = m.group(0).rstrip(" ,;·")
        if not re.search("[%s]" % GCH, q): continue
        a, b = m.start(), m.start() + len(q)
        mm = REFX.match(s[b:])
        if mm:
            sl = cp(mm.group(1), int(mm.group(2)), int(mm.group(3)), q); s = s[:a] + sl + s[b:]
        elif q in MAP:
            f_, c_, v_ = MAP[q]; sl = cp(f_, c_, v_, q); s = s[:a] + sl + " (%s:Rev.%d.%d)" % (f_, c_, v_) + s[b:]
    return s
for f in F:
    f["evidence"] = [fix(e) for e in f["evidence"]]
    f["exact_correction"]["new"] = fix(f["exact_correction"]["new"])
for rc in deliv["rows_checked"]:
    for ch in rc["checks"]: ch["result"] = fix(ch["result"])
for tr in deliv["tool_runs"]: tr["result"] = fix(tr["result"])
for k in C: C[k] = [fix(x) for x in C[k]]
for f in F:
    ec = f["exact_correction"]; assert R[f["row_id"]][ec["field"]].count(ec["old"]) == 1
    assert cor[f["row_id"]][ec["field"]].count(ec["new"]) >= 1, f["id"]
strings = []
def walk(o):
    if isinstance(o, dict): [walk(v) for v in o.values()]
    elif isinstance(o, list): [walk(v) for v in o]
    elif isinstance(o, str): strings.append(o)
walk(deliv)
tot = 0; found = 0; unbound = []; bad = []
for s in strings:
    for m in RUN.finditer(s):
        q = m.group(0).rstrip(" ,;·")
        if not re.search("[%s]" % GCH, q): continue
        tot += 1
        rest = s[m.start() + len(q):]
        mm = REFX.match(rest)
        if not mm:
            # unbound runs must still be substrings of a witness verse in this part's range
            ok = any(q in t for (c, v), t in list(W["rp"].items()) + list(W["sbl"].items()) if 8 <= c <= 11)
            (found := found + 1) if ok else bad.append(q)
            if ok: unbound.append(q)
            continue
        face, c, v = mm.groups()
        if q in W[face][(int(c), int(v))]: found += 1
        else: bad.append((q, face, c, v))
deliv["greek_collation"] = {"strings_checked": tot, "all_found": not bad,
  "method": "s07_build.py: every Greek-script run in the finished deliverable (SBLGNT signs and the elision mark included) is tested as an exact substring of the verse its following (rp|sbl):Rev.C.V token names, in Rev_rp.txt or Rev_sbl.txt loaded by rev_lib.load_witnesses; %d runs carry no following token (formula glosses and words cited inside a longer sentence) and each is an exact substring of an RP or SBLGNT verse of chapters 8-11; every Greek string written by this lane was sliced from the witness by cp() before use" % len(unbound)}
assert not bad, bad
data = json.dumps(deliv, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in data
p = os.path.join(OUT, "lens_L1_W5.json")
with open(p, "w", encoding="utf-8", newline="\n") as fh: fh.write(data)
# ---------- items.jsonl and cursor (one unit per row)
ip = os.path.join(WORK, "items.jsonl"); open(ip, "w", encoding="utf-8", newline="\n").close()
ids = [r["decision_id"] for r in rows]
for n, k in enumerate(ids):
    unit = {"schema": "lane_item.v1", "reviewer_id": "L1", "execution_id": "rev_review_l1_w5_a1#e1", "row_id": k,
            "input_identities": {"W5_rows.jsonl": pins[r"Rev\writer_landed\W5\W5_rows.jsonl"]},
            "checks": [{"step": S[i], "result": C[k][i]} for i in range(7)],
            "findings": [f for f in F if f["row_id"] == k], "accepted": False}
    with open(ip, "a", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(unit, ensure_ascii=False) + "\n")
    with open(os.path.join(WORK, "cursor.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"next": ids[n + 1] if n + 1 < len(ids) else "DONE", "saved": n + 1}, fh)
print("findings", len(F), deliv["summary"], "greek", tot, "unbound", unbound)
print("deliverable sha256", hashlib.sha256(open(p, "rb").read()).hexdigest())
