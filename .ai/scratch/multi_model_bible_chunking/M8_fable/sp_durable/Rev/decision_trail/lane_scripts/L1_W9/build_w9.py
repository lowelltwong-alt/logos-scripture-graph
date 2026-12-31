"""Build lens_L1_W9.json, items.jsonl and cursor.json for lane L1 W9.
Every Greek string is sliced from a witness verse or a row field and verified; every correction 'old' is asserted unique."""
import json, re, hashlib, importlib.util

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUTD = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W9"
W = OUTD + r"\work"
ROWS = W + r"\W9_rows.jsonl"
ROWS_SHA = "f4613567689e657cc1a5ee9c3217d92477e739366dc2c5fb57d14672ab6534c3"
assert hashlib.sha256(open(ROWS, "rb").read()).hexdigest() == ROWS_SHA

spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rl)


def tsv(p):
    d = {}
    for ln in open(SP + p, encoding="utf-8").read().split("\n"):
        if ln:
            k, t = ln.split("\t", 1)
            d[tuple(int(x) for x in k.split(".")[1:])] = t
    return d


RP, SBL = tsv(r"\Rev\Rev_rp.txt"), tsv(r"\Rev\Rev_sbl.txt")
STRAT = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read()
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in open(ROWS, encoding="utf-8") if l.strip()}
ORDER = ["W9-00%d" % i for i in range(1, 9)]


def g(cv, s, wit=None):
    """Return the witness's own slice equal to s (copy + verify)."""
    w = (wit or RP)[cv]
    i = w.index(s)
    return w[i:i + len(s)]


def st(s):
    assert s in STRAT, s
    return s


def seg(rid, field, start, end):
    """Slice a unique segment of a row field from anchor start to anchor end (inclusive)."""
    v = rows[rid][field]
    i = v.index(start)
    j = v.index(end, i) + len(end)
    old = v[i:j]
    assert v.count(old) == 1, (rid, field, old[:60])
    return old


GRUN = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05](?:[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05\u0300-\u036F’ʼ,·;.]|\s(?=[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05]))*")

# ---------------- findings ----------------
F = []

# F1: W9-002, speech end of 19:17 not named
old1 = seg("W9-002", "boundary_rationale", "a VISION pair in rev_device_inventory.json (EXTRACTED). It is read as row-internal", "It is read as row-internal")
legon = g((19, 17), "λέγων")
new1 = old1.replace("(EXTRACTED). It is read as row-internal",
                    "(EXTRACTED). The seer's own verb of seeing there is a narrative verb in the first person, and it is the end signal of the speech begun in 19:17 with " + legon + " (rp:Rev.19.17) (INFERRED). It is read as row-internal")
F.append({"row_id": "W9-002", "field": "boundary_rationale", "kind": "DEFECT", "tier": "row",
          "evidence": ["W9-002 boundary_rationale says a speech begins at 19:17 (its own quote " + g((19, 17), "καὶ ἔκραξεν φωνῇ μεγάλῃ, λέγων") + ", rp:Rev.19.17, byte-found by check_w9.py) and names no signal where that speech ends.",
                       "Rev_rp.txt rp:Rev.19.19 opens " + g((19, 19), "Καὶ εἶδον τὸ θηρίον") + ", a first-person narrative verb inside this row (check_w9.py F: kai eidon at 19:19 in RP and SBLGNT).",
                       "book_strategy_Rev.md §8 rule 6 (binding): '" + st("A speech's end is argued from these signals, each named in the row where it stands") + "'; the signal at 19:19 stands in this row. W9-001 does name the narrative verb at 19:11 as the end of the 19:10 speech, and W9-008 names the end of the 21:3-21:4 speech."],
          "exact_correction": {"field": "boundary_rationale", "old": old1, "new": new1}})

# F2: W9-003, 'new participant' when an angel already stands at 19:17
old2 = seg("W9-003", "boundary_rationale", "Against the rival, the participant of 20:1 is new to 19:11-19:21", "the abyss's key he holds (INFERRED).")
new2 = "Against the rival, the participant of 20:1 is new to 19:11-19:21 by his description and by the abyss's key he holds, not by being an angel, for an angel also stands at 19:17 after the same formula (INFERRED)."
F.append({"row_id": "W9-003", "field": "boundary_rationale", "kind": "CONCERN", "tier": "row",
          "evidence": ["Rev_rp.txt: rp:Rev.19.17 opens " + g((19, 17), "Καὶ εἶδον ἄγγελον ἑστῶτα ἐν τῷ ἡλίῳ") + " and rp:Rev.20.1 opens " + g((20, 1), "Καὶ εἶδον ἄγγελον καταβαίνοντα ἐκ τοῦ οὐρανοῦ") + " (c6_w9.py printed both verse heads).",
                       "c6_w9.py on the RP skeleton: the angel stem stands in 19:17, 20:1 and 21:9 within 19:11-21:9, and the abyss stem in no verse of 19:11-19:21.",
                       "book_strategy_Rev.md grades 19:21/20:1 C with the recorded rival of 19:19-20:10 as one run; W9-003 (this sentence) and W9-002 (strongest_rejected_alternative, 'a participant new to 19:11-19:21') rest the seam against that rival on the participant's novelty without weighing the angel of 19:17."],
          "exact_correction": {"field": "boundary_rationale", "old": old2, "new": new2}})

# F3: W9-006 departure line without tier words
dn6 = rows["W9-006"]["device_notes"]
old3 = seg("W9-006", "device_notes", "A [fn] marker stands in the WEB verse; its text is not staged.", "its text is not staged.")
new3 = old3 + " The four sentences above are the 20:13 disclosure line of rev_web_departures.v1.json, copied whole (EXTRACTED); its WEB words are web:Rev.20.13 (EXTRACTED), the [fn] site is in pmarks_Rev.json web_footnote_verses (EXTRACTED), the note's text is UNAVAILABLE, and its person and number labels are a reading of the bytes (INFERRED)."
F.append({"row_id": "W9-006", "field": "device_notes", "kind": "DEFECT", "tier": "tier",
          "evidence": ["check_w9.py H2 (sentence split of device_notes against the seven tier words): four sentences of W9-006 device_notes carry no tier word: 'RP and SBLGNT have a 3pl possessive ...', 'The referent is unchanged.', 'Found by reading (WRA1), not by rule.' and 'A [fn] marker stands in the WEB verse; its text is not staged.'; they state witness readings, grammatical labels and a mark, which §8 rule 3 requires to carry a tier word (a grammatical label is INFERRED).",
                       "rev_web_departures.v1.json departure_list entry Rev.20.13: its disclosure_line equals those four sentences byte for byte as check_w9.py printed it; the file's provenance_tier reads EXTRACTED.",
                       "run_validator_suite.py web_quotes flag on [5].device_notes, a6_web_wording_without_the_convention, quote 'each one according to his'; the words stand verbatim in Rev_web_clean.txt at 20:13 (check_w9.py B), and pmarks_Rev.json web_footnote_verses holds 20:13 (check_w9.py D)."],
          "exact_correction": {"field": "device_notes", "old": old3, "new": new3}})

# F4: W9-008 departure line without tier words
old4 = seg("W9-008", "device_notes", "Quote RP and argue from the third person.", "third person.")
new4 = old4 + " The two sentences above are the 21:7 disclosure line of rev_web_departures.v1.json, copied whole (EXTRACTED); its WEB words are web:Rev.21.7 (EXTRACTED), and its person and number labels are a reading of the bytes (INFERRED)."
F.append({"row_id": "W9-008", "field": "device_notes", "kind": "DEFECT", "tier": "tier",
          "evidence": ["check_w9.py H2: two sentences of W9-008 device_notes carry no tier word: 'RP and SBLGNT have a 3sg future verb of inheriting whose subject is the victor; the WEB has 'I will give him these things' (a 1sg subject and a 3sg object).' and 'Quote RP and argue from the third person.'; the first states witness readings and grammatical labels (§8 rule 3), and the second is an instruction carried into row prose.",
                       "rev_web_departures.v1.json departure_list entry Rev.21.7: its disclosure_line equals those two sentences as check_w9.py printed it.",
                       "run_validator_suite.py web_quotes flag on [7].device_notes, a6_web_wording_without_the_convention, quote 'I will give him these'; Rev_web_clean.txt 21:7 reads 'He who overcomes, I will give him these things.' (check_w9.py B)."],
          "exact_correction": {"field": "device_notes", "old": old4, "new": new4}})

# F5: W9-007 AUDITION rule misstated
old5 = seg("W9-007", "strongest_rejected_alternative", "Rejected because book_strategy_Rev.md lists AUDITION", "closes on the verb of 21:1 (INFERRED).")
skene = g((21, 3), "ἡ σκηνὴ τοῦ θεοῦ μετὰ τῶν ἀνθρώπων")
assert skene in SBL[(21, 3)]
new5 = ("book_strategy_Rev.md lists AUDITION as an evidence family that opens a row only with a new speaker or scene (EXTRACTED), and the voice of 21:3 is a new speaker, so that rule permits this cut and does not reject it (INFERRED). "
        "It is rejected because the row reads the voice's words, " + skene + " (rp:Rev.21.3), as bound to the city seen in 21:2, and 21:4 closes on the verb of 21:1 (INFERRED).")
F.append({"row_id": "W9-007", "field": "strongest_rejected_alternative", "kind": "DEFECT", "tier": "row",
          "evidence": ["book_strategy_Rev.md family table, AUDITION row: '" + st("evidence: opens a row only with a new speaker or scene") + "'; the row restates it as opening a row 'when a new speaker or scene comes with it' (EXTRACTED) and rejects the 21:2/21:3 cut on it.",
                       "Rev_rp.txt rp:Rev.21.3 opens " + g((21, 3), "Καὶ ἤκουσα φωνῆς μεγάλης") + " and introduces speech with " + g((21, 3), "λεγούσης") + "; rev_device_inventory.json lists kai_ekousa (AUDITION) at 21:3 and no audition or speech key at 21:1 or 21:2 (check_w9.py C), and the row's own rationale has the voice's words begin at 21:3: the voice is a new speaker, so the cited rule supports the rival rather than rejecting it.",
                       "'the people of the city seen in 21:2' is not the text's words: Rev_rp.txt rp:Rev.21.3 reads " + skene + " (byte-found in RP and, sign-free, in SBLGNT 21:3 by build_w9.py); §8 rule 5 asks for figures named by the text's words."],
          "exact_correction": {"field": "strongest_rejected_alternative", "old": old5, "new": new5}})

# F6: W9-008 speaker continuity vs contested 21:5b
old6 = seg("W9-008", "device_notes", "The speaker of 21:6-21:8 is read as the one seated on the throne because", "before 21:9 (INFERRED).")
new6 = ("The speaker of 21:6-21:8 is read as the one seated on the throne on the self-naming of 21:6 in the speaker's own person (INFERRED). "
        "No other named subject stands before 21:9, but the speaker of the unnamed formula in 21:5 is contested above, so that continuity is no signal by itself (INFERRED).")
F.append({"row_id": "W9-008", "field": "device_notes", "kind": "CONCERN", "tier": "row",
          "evidence": ["W9-008 device_notes labels the speaker of " + g((21, 5), "Καὶ λέγει μοι, Γράψον") + " (rp:Rev.21.5) contested (the one seated on the throne or the angel), then reads 21:6-21:8 as the seated one because the subject named in 21:5 is not replaced before 21:9; if the angel spoke the second formula of 21:5, the named subject was replaced, so the continuity argument assumes what the contested label leaves open.",
                       "Rev_rp.txt rp:Rev.21.6: " + g((21, 6), "Καὶ εἶπέν μοι, Γέγονα τὸ Ἄλφα καὶ τὸ Ὦ") + ": the formula names no subject, and the self-naming in the first person is the signal of the Greek that §8 rule 7 accepts.",
                       "book_strategy_Rev.md §8 rule 7: '" + st("A speaker inferred from content alone is INFERRED and is written contested unless a signal of the Greek supports it") + "'."],
          "exact_correction": {"field": "device_notes", "old": old6, "new": new6}})

# F7: W9-008 Greek in curly double quotes
dn8 = rows["W9-008"]["device_notes"]
a = dn8.index("“")
b = dn8.index("”", dn8.index("“", dn8.index("“", a + 1) + 1)) + 1
old7 = dn8[a:b]
assert old7.count("“") == 3 and old7.count("”") == 3 and dn8.count(old7) == 1
new7 = old7.replace("“", "").replace("”", "")
F.append({"row_id": "W9-008", "field": "device_notes", "kind": "CONCERN", "tier": "wording",
          "evidence": ["run_validator_suite.py web_quotes: three e15b flags on [7].device_notes, for the signals " + g((21, 5), "Καὶ εἶπεν ὁ καθήμενος ἐπὶ τῷ θρόνῳ") + " (rp:Rev.21.5), " + g((21, 5), "Καὶ λέγει μοι, Γράψον") + " (rp:Rev.21.5) and " + g((21, 6), "Γέγονα τὸ Ἄλφα καὶ τὸ Ὦ") + " (rp:Rev.21.6), each set inside curly double quotes, which that member reserves for WEB English.",
                       "TOOLKIT.md, ngram7.py row: the tool does not see prose inside curly double quotes; the three signals are byte-found in RP 21:5 and 21:6 (check_w9.py A), so dropping the marks loses no quotation."],
          "exact_correction": {"field": "device_notes", "old": old7, "new": new7}})

for i, f in enumerate(F, 1):
    f["id"] = "L1-W9-%03d" % i
    f["no_correction_reason"] = None
    ec = f["exact_correction"]
    assert rows[f["row_id"]][ec["field"]].count(ec["old"]) == 1
    del f["no_correction_reason"]
F = [{k: f[k] for k in ("id", "row_id", "field", "kind", "tier", "evidence", "exact_correction")} for f in F]

# ---------------- per-row facts ----------------
def nruns(rid):
    n = 0
    for v in rows[rid].values():
        for s in (v if isinstance(v, list) else [v]):
            if isinstance(s, str):
                n += len(GRUN.findall(s))
    return n


S = ["1. seam from both sides (OW-3)", "2. devices", "3. hymns, speech extent and speakers", "4. series, transitions and proclamations",
     "5. parents, typing and confidence", "6. narrated order, reception and allusions", "7. quotations and tiers"]
C = {
 "W9-001": [
  "19:10/19:11: far side, the 19:10 speech ends on τὸ πνεῦμα τῆς προφητείας and the row names the first-person εἶδον of 19:11 as its end; near side, Καὶ εἶδον with the new participant ὁ καθήμενος at 19:11 and an RP pilcrow at 19:11. 19:16/19:17: near side, the written name of 19:16; far side, Καὶ εἶδον with an angel at 19:17 and an RP pilcrow at 19:17. Both seams are argued from both sides.",
  "rev_device_inventory.json hits in 19:11-19:16 (check_w9.py C): kai_eidon, kai_eidon_sentence_start and kai_idou at 19:11, and pantokrator_any (a hymn_control key) at 19:15; VISION and KAI_IDOU are named correctly at 19:11, and the control hit at 19:15 bears on neither seam.",
  "No speech-introducing form or audition key in 19:11-19:16 (check_w9.py C); not a hymn row; outside the §8 rule 7 speaker spans; the 19:10 speech's end signal is named at 19:11 as rule 6 asks.",
  "No seal, trumpet, bowl, woe or sign member; 19:11 is a kai eidon run verse, and device_notes cites the §5 register as a list of formula verses, not a numbered series; no proclamation.",
  "Span 19:11-19:16 lies inside P32 (19:11-19:21); 19:10/19:11 is graded B in the strategy's P32 row; unit_type vision_report is in §6; medium is held with the merge rival named, and the seated stem in 19:11, 19:18, 19:19 and 19:21 is reproduced by check_w9.py F.",
  "Lexicon scan (check_w9.py H): no order word of rule 4 and no school or referent name of rule 5 in the row's own voice; the figure is named from ὁ καθήμενος; no book name; the present and future labels of 19:11 and 19:15 are tiered INFERRED.",
  None],
 "W9-002": [
  "19:16/19:17: far side, the written name closes 19:16; near side, Καὶ εἶδον ἄγγελον with λέγων at 19:17 and an RP pilcrow at 19:17. 19:21/20:1: near side, the birds filled at 19:21 (the bird stem in 19:17 and 19:21 and the flesh stem in 19:18 and 19:21, reproduced by check_w9.py F); far side, Καὶ εἶδον ἄγγελον καταβαίνοντα at 20:1, with no RP pilcrow at 20:1, from which nothing is concluded.",
  "Inventory hits (check_w9.py C): kai_eidon at 19:17 and 19:19, and nothing else in 19:17-19:21. The interior VISION at 19:19, with its RP pilcrow at 19:19, is disclosed and weighed as row-internal on the gather stems of 19:17, 19:19 and 20:8 (reproduced).",
  "The angel's cry opens at 19:17 with λέγων; its end signal, the first-person εἶδον at 19:19, stands in this row and is not named as the end of the speech (L1-W9-001). Not a hymn; outside the rule 7 spans.",
  "No septet member; 19:17 and 19:19 are kai eidon run verses, and the register is cited as a list.",
  "Inside P32; ends on the C-graded seam 19:21/20:1 at medium_low, which C12 allows, with the rival of 19:19-20:10 named; §7 of the strategy expects medium_low for the rows on both sides of 19:21/20:1 (EXTRACTED); unit_type vision_report; the two-row cut at 19:19 is the named rival.",
  "'and then' at 19:20 describes the verse's own narration; the beast and the false prophet are named by the text's words; no school or book name (check_w9.py H).",
  None],
 "W9-003": [
  "19:21/20:1: far side, 19:21 closes on the birds filled; near side, Καὶ εἶδον ἄγγελον καταβαίνοντα with the key at 20:1, and no RP pilcrow at 20:1. 20:3/20:4: near side, the text's time words at 20:3; far side, Καὶ εἶδον θρόνους at 20:4 and an RP pilcrow at 20:4. The novelty argument against the rival is refined in L1-W9-002.",
  "Inventory hits (check_w9.py C): kai_eidon at 20:1, and meta_tauta_any (a vision-family key) at 20:3, mid-verse, with no verb of seeing, and outside the strategy's VISION_META_TAUTA verses (4:1 7:1 7:9 15:5 18:1 19:1); sweep.py finds the phrase at Rev.20.3. The row quotes those words as time words, and no onset claim rests on them.",
  "No speech or hymn in 20:1-20:3; outside the rule 7 spans.",
  "No septet member; 20:1 is a kai eidon run verse, cited as a list.",
  "Inside P33; the onset is on the C seam at medium_low, which C12 allows, with the rival named; the second rival, 20:1-20:6 on the thousand-years phrase (20:2 to 20:7, reproduced by check_w9.py F), is named; unit_type vision_report.",
  "The time words ἄχρι τελεσθῇ τὰ χίλια ἔτη and μετὰ ταῦτα of 20:3 are quoted, not paraphrased; 'the angel's one act runs from ... to ...' describes the narration; the dragon, the devil and Satan are named by the text's words; no school or book name.",
  None],
 "W9-004": [
  "20:3/20:4: far side, the time words of 20:3; near side, Καὶ εἶδον θρόνους with new participants (those seated, the souls) at 20:4 and an RP pilcrow at 20:4. 20:6/20:7: near side, the beatitude and the reign phrase of 20:6; far side, Καὶ ὅταν τελεσθῇ τὰ χίλια ἔτη with the new subject ὁ Σατανᾶς at 20:7 and an RP pilcrow at 20:7.",
  "Inventory hits (check_w9.py C): kai_eidon at 20:4, beatitude_any and beatitude_makarios at 20:6, and nothing at 20:5. The BEATITUDE is named and weighed: no speech formula heads 20:6, so under limit (d) of the plan's cal_no_onset rule it opens no row.",
  "No speech-introducing form in 20:4-20:6; the beatitude stands in narration; not a hymn; outside the rule 7 spans.",
  "No septet member; 20:4 is a kai eidon run verse, cited as a list.",
  "Inside P33; neither edge is a parent seam; medium, with the merge rival 20:1-20:6 named; unit_type vision_report.",
  "The time words of 20:5 and 20:7 are quoted; 'the other dead' renders RP 20:5's οἱ λοιποὶ τῶν νεκρῶν, which RP prints; no millennial school or referent name (check_w9.py H).",
  None],
 "W9-005": [
  "20:6/20:7: far side, the reign phrase of 20:6; near side, the temporal clause and the new subject at 20:7, with an RP pilcrow at 20:7; no device at 20:7, as the row states (check_w9.py C). 20:10/20:11: near side, the devil cast in with the two of 19:20 and the duration phrase; far side, Καὶ εἶδον θρόνον μέγαν λευκόν at 20:11 and an RP pilcrow at 20:11; seam graded B.",
  "Inventory hits (check_w9.py C): eis_tous_aionas_ton_aionon (a DOXOLOGY member; inventory family hymn) at 20:10, and nothing at 20:7, 20:8 or 20:9. The duration phrase is named and weighed, matching the strategy's P34 row ('the family hit at 20:10 is not a doxology').",
  "No speech-introducing form in 20:7-20:10; not a hymn; outside the rule 7 spans.",
  "No septet member and no kai eidon run verse in the span.",
  "Inside P33; closes on the B seam 20:10/20:11; medium; the rivals 20:4-20:10 and the recorded 19:19-20:10 are named. unit_type vision_report is kept although no verb of seeing stands in 20:7-20:10 and 20:7-20:8 are future in form (INFERRED): no §6 type fits better, and literature_type_guess discloses the verbs.",
  "No order word in the row's own voice; the time words of 20:7 are quoted; Γὼγ and Μαγώγ appear only in Greek as a witness disclosure, and no other book is named (check_w9.py H).",
  None],
 "W9-006": [
  "20:10/20:11: far side, the duration phrase of 20:10; near side, Καὶ εἶδον θρόνον μέγαν λευκόν with the one seated at 20:11 and an RP pilcrow at 20:11 (graded B). 20:15/21:1: near side, the lake at 20:14-20:15 (the lake stem in 19:20, 20:10, 20:14, 20:15 and 21:8, reproduced); far side, Καὶ εἶδον οὐρανὸν καινὸν at 21:1, with no RP pilcrow at 21:1 (graded B).",
  "Inventory hits (check_w9.py C): kai_eidon at 20:11 and 20:12, and nothing at 20:13-20:15. The interior VISION at 20:12 is weighed as row-internal under limit (a) of the device-onset rule, which names 20:12 (book_strategy_Rev.md, verified by grep).",
  "No speech; not a hymn; outside the rule 7 spans. The 20:13 WEB departure is disclosed, and its tiers are L1-W9-003.",
  "No septet member; 20:11 and 20:12 are kai eidon run verses, cited as a list.",
  "P34 whole; medium on two B seams. The one-verse rival at 20:11 is named, and the strategy's one-verse candidates (8:1, 11:14, 11:19, 15:1 and 22:21) are cited correctly. throne_scene is weighed and declined because §6 scopes it to P11, P12, P14 and P31.",
  "'judgment before the throne' is spatial (ἐνώπιον τοῦ θρόνου); 'an earlier verse' and 'a later verse of the part' name text positions; no school or book name (check_w9.py H).",
  None],
 "W9-007": [
  "20:15/21:1: far side, the lake at 20:15; near side, Καὶ εἶδον οὐρανὸν καινὸν at 21:1, with no RP pilcrow and nothing concluded (graded B). 21:4/21:5: near side, ὅτι τὰ πρῶτα ἀπῆλθον takes up the verb of 21:1 (the stem in 21:1 and 21:4, reproduced); far side, Καὶ εἶπεν ὁ καθήμενος ἐπὶ τῷ θρόνῳ with a change of person at 21:5, and no RP pilcrow at 21:5.",
  "Inventory hits (check_w9.py C): kai_eidon at 21:1, eidon_any (control) at 21:2, and kai_ekousa (AUDITION) and idou_any at 21:3. AUDITION at 21:3 is weighed as a rival seam, but its rejection misstates the strategy's rule (L1-W9-005).",
  "The voice's speech begins at λεγούσης in 21:3, and its end signals (a narrative verb with a new subject; a change of person) are named at 21:5; WEB quotation marks decide nothing here; 21:3-21:4 lies outside the rule 7 spans.",
  "No septet member; 21:1 is the eighth kai eidon verse of the run, as the strategy's P35 row counts it, and the register is cited as a list.",
  "Inside P35; medium on the B seam 20:15/21:1 and a row seam at 21:4/21:5; unit_type vision_report; the interior rival at 21:2/21:3 is named as live.",
  "No order word; 'the people of the city' is not the text's words (RP μετὰ τῶν ἀνθρώπων), which is part of L1-W9-005; no school or book name (check_w9.py H).",
  None],
 "W9-008": [
  "21:4/21:5: far side, the voice closes on ὅτι τὰ πρῶτα ἀπῆλθον; near side, a speech formula with a named subject at 21:5, and no RP pilcrow at 21:5; 21:5 is not in cal_no_onset, and no onset device is claimed (C1 holds). 21:8/21:9: near side, ὁ θάνατος ὁ δεύτερος, with no amen and no response; far side, Καὶ ἦλθεν εἷς with DEURO_DEIXO at 21:9 and an RP pilcrow at 21:9 (graded B).",
  "Inventory hits (check_w9.py C): grapson, true_words_alethinoi_kai_pistoi, houtoi_hoi_logoi and idou_any at 21:5; alpha_omega at 21:6; victor_any and victor_ho_nikon at 21:7; deuro_deixo_soi at 21:9; and the SBLGNT-only keys true_words_pistoi_kai_alethinoi at 21:5 and ego_to_alpha at 21:6. All are named. TRUE_WORDS stands later in 21:5, not at its head, so C1 does not bar the onset.",
  "Speakers in 21:5-21:8, all from the closed list with signals that collate to RP: 21:5a the one seated on the throne (Καὶ εἶπεν ὁ καθήμενος ἐπὶ τῷ θρόνῳ); 21:5b contested between the seated one and the angel (Καὶ λέγει μοι, Γράψον; the parallel at 19:9 is byte-checked in RP); 21:6-21:8 the seated one (Γέγονα τὸ Ἄλφα καὶ τὸ Ὦ). The continuity reasoning conflicts with the contested label (L1-W9-006), and the signals sit in curly double quotes (L1-W9-007).",
  "No septet member. VICTOR at 21:7 is the echo outside the seven proclamations that the strategy's family table names; no proclamation row.",
  "Inside P35; ends on the B seam 21:8/21:9; medium_low, as §7 of the strategy expects for 21:5-21:8; unit_type oracle, for which §6 gives 21:5-21:8 as its example; the rivals 21:5-21:6/21:7-21:8 and the parent whole are named.",
  "No order word and no school or referent name; no book name (the Alpha and Omega self-naming is quoted in Greek). The red-letter denial matches rev_lib.WJ_SPACE_VERSES, an empty frozenset (probe_w9.py).",
  None],
}
greek_by_row = {}
for rid in ORDER:
    greek_by_row[rid] = nruns(rid)
tierless = {"W9-006": 4, "W9-008": 2}
web_q = {"W9-006": "the one WEB quotation, 'each one according to his works', is verbatim at 20:13", "W9-008": "the one WEB quotation, 'I will give him these things', is verbatim at 21:7"}
for rid in ORDER:
    C[rid][6] = ("%d Greek runs, all byte-found in the cited witness verse (check_w9.py A); %s; both §3 attribution lines are present; "
                 "the SBLGNT sign-verse and difference lists equal pmarks_Rev.json for the span (check_w9.py E); every MEASURED stem count in the row is reproduced by check_w9.py F; "
                 "%s.") % (greek_by_row[rid], web_q.get(rid, "no WEB quotation"),
                           ("%d sentences carry no tier word (see the finding)" % tierless[rid]) if rid in tierless else "every prose sentence carries a tier word (check_w9.py H2)")
rows_checked = [{"row_id": rid, "checks": [{"step": S[i], "result": C[rid][i]} for i in range(7)]} for rid in ORDER]
for rc in rows_checked:
    for ch in rc["checks"]:
        for m in GRUN.finditer(ch["result"]):
            pass

targets = [
 {"target": "17:1-19:10 Babylon and the 18:9-19 dirge; 19:11-20:15 the seven 'and I saw' visions and the recapitulation question",
  "rows": ["W9-001", "W9-002", "W9-003", "W9-004", "W9-005", "W9-006", "W9-007"], "follows_disposition": True,
  "evidence": ["P32 to P35 are held by the 8 rows of W9 (check_tiling.py GREEN 34/34; _validate_writer_part_rev.py --part W9: tiling EXACT); no row crosses 19:21/20:1, 20:10/20:11 or 20:15/21:1 (check_w9.py E).",
               "check_w9.py F: kai eidon on the RP and SBLGNT skeletons at 19:11 19:17 19:19 20:1 20:4 20:11 20:12 21:1, seven in 19:11-20:15 and the eighth at 21:1; every row holding one cites the §5 register as a list of formula verses, not a numbered series.",
               "Recapitulation: the rule 4 lexicon scan finds no order word in the rows' own voice (check_w9.py H); the time words of 20:3, 20:5 and 20:7 are quoted in Greek, not paraphrased, and no school is named. The question stays undecided, as the disposition requires. The form concerns L1-W9-001 and L1-W9-002 do not touch the disposition."]},
 {"target": "21:1-22:5 new creation and city; 22:6-21 epilogue speaker frames",
  "rows": ["W9-007", "W9-008"], "follows_disposition": True,
  "evidence": ["P35 (21:1-21:8) is held by W9-007 and W9-008; P36 to P38 are W10's and are not reviewed here.",
               "In 21:5-21:8, W9-008 names each speaker from the closed list of §8 rule 7 with a quoted signal that collates to RP 21:5 and 21:6 (check_w9.py A); the angel candidate rests on the parallel formula of RP 19:9 (Καὶ λέγει μοι, Γράψον, byte-checked), and that speaker is written contested.",
               "Residual concerns: the continuity reasoning for 21:6-21:8 (L1-W9-006) and the curly quotes around the Greek signals (L1-W9-007); the voice of 21:3-21:4 in W9-007 lies outside the rule 7 spans."]},
 {"target": "Majority-text vs NA28 readings disclosed at every affected row",
  "rows": ORDER, "follows_disposition": True,
  "evidence": ["check_w9.py E: in all 8 rows the listed SBLGNT sign verses and RP/SBLGNT difference verses equal pmarks_Rev.json for the span; the sign verses without a difference (20:6 and 20:14) are written UNAVAILABLE.",
               "21:3, a reading the disposition names, is in W9-007: the SBLGNT wording, θρόνου (sbl:Rev.21.3) for the voice's source and λαοὶ (sbl:Rev.21.3) for the people, is disclosed against RP, with the WEB following RP (EXTRACTED from the strategy).",
               "c6_w9.py: of 91 distinct RP-cited runs at difference verses, 30 are not contiguous in SBLGNT and 2 cross a sign; every one stands at a verse where its row writes an sbl: disclosure. Whether each disclosure covers its own phrase (C6 duty b, phrase by phrase) is the original-language lens's and is not tested here."]},
]

tool_runs = [
 {"tool": "Get-FileHash (PowerShell)", "args": "25 pinned inputs + the brief + the continuation contract", "rc": 0, "result": "brief and contract digests equal the launch message; 25 of 25 pins match; the private copy work\\W9_rows.jsonl hashes to the pinned digest"},
 {"tool": "work\\inspect_w9.py", "args": "keys | row <id> | rulings | plan P31..P36 W9", "rc": 0, "result": "8 rows (23 fields each) dumped into work\\dump_W9-00N.txt; T1B, T3B and FXB binding keys printed; P31-P36 and W9 plan entries printed"},
 {"tool": "work\\probe_w9.py", "args": "(none)", "rc": 0, "result": "key shapes of the inventory, pmarks, departures and plan; rev_lib.WJ_SPACE_VERSES = frozenset()"},
 {"tool": "work\\check_w9.py", "args": "work\\check_out.txt", "rc": 0, "result": "219 Greek runs, 219 byte-found in the cited witness verse, 0 failures; 2 WEB quotations verbatim; RP pilcrow disclosure (first, interior, after) complete and correct in 8 of 8 rows; sign and difference lists equal pmarks in 8 of 8; all MEASURED stem claims reproduced; lexicon: no rule 4, rule 5 or book-name hit in the rows' own voice; 6 tierless sentences (W9-006 4, W9-008 2)"},
 {"tool": "Rev/tools/run_validator_suite.py", "args": "work\\W9_rows.jsonl", "rc": 0, "result": "hard_status GREEN; dead_members none; normalizer ok=247 fixed=0 defects=0; triage_flags 405: register 399 (governance_tooling 247, staged_file_stem 152; the file and script names §8 rule 3 requires), web_quotes 5 (two A6 on the copied departure lines, three e15b on curly-quoted Greek in W9-008), universals 1 ('each' inside the quoted WEB words of 20:13)"},
 {"tool": "Rev/tools/check_tiling.py", "args": "work\\W9_rows.jsonl --range Rev.19.11-Rev.21.8", "rc": 0, "result": "GREEN; 34 of 34 verses; 8 decisions; 0 problems"},
 {"tool": "Rev/tools/citation_sweep.py", "args": "work\\W9_rows.jsonl", "rc": 0, "result": "GREEN; problems 0; nfd_degraded 0; sbl_sigla_stripped 0; zone_ref_warns 0; prose_pair_problems 0; web_footnote_quote_warns 0"},
 {"tool": "Rev/tools/check_marks.py", "args": "work\\W9_rows.jsonl", "rc": 0, "result": "GREEN; 8 rows checked, 8 citing marks; 0 flags; 0 warns"},
 {"tool": "Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work\\W9_rows.jsonl --part W9", "rc": 0, "result": "verdict GREEN; tiling EXACT 34/34; confidence medium 5, medium_low 3; problems 0; 11 T3B-2 warnings, hand-inspected: each is the dotted seam-pair notation of a WARRANT-rival token (for example 19.21/20.1), not a decimal"},
 {"tool": "Rev/tools/sweep.py", "args": "--greek \"μετὰ ταῦτα\"", "rc": 0, "result": "byte 5, accent_stripped 5 and skeleton 8 hits book-wide; Rev.20.3 among them"},
 {"tool": "work\\summ_w9.py", "args": "(reads work outputs)", "rc": 0, "result": "member-level summary of the suite report and the citation-sweep JSON"},
 {"tool": "work\\c6_w9.py", "args": "work\\c6_out.txt", "rc": 0, "result": "91 distinct RP-cited runs at difference verses; 30 non-contiguous in SBLGNT and 2 crossing a sign, all at verses with an sbl: disclosure in the row; RP heads of 19:17 and 20:1; angel stem at 19:17, 20:1 and 21:9; abyss stem in none of 19:11-19:21"},
 {"tool": "work\\build_w9.py", "args": "(writes the deliverable, items.jsonl and cursor.json)", "rc": 0, "result": "every correction 'old' asserted unique in its field; every Greek run in the deliverable re-collated (greek_collation)"},
]

unres = [
 {"what": "The OUT work\\ directory that the brief's affirmative no-check line says the orchestrator created did not exist: Copy-Item into it failed with 'Could not find a part of the path'. This lane then created it with New-Item inside its authorized OUT, ran no existence check, and wrote nothing outside OUT.",
  "why_it_matters": "The brief's pre-launch statement was false at run time; either the pre-launch step did not run or the scratch area was cleared, and the orchestrator may want to check its launch path."},
 {"what": "Whether the writers were bound to copy the rev_web_departures.v1.json disclosure_line verbatim (the writer brief is not pinned to this lane: UNAVAILABLE).",
  "why_it_matters": "L1-W9-003 and L1-W9-004 append a tier sentence rather than edit the copied line, so they hold either way; the A6 convention (curly double quotes plus an in-field web: ref) cannot be met fully without editing the copied line, which is the BOSS's call."},
 {"what": "measure_w9.py, the writer's script behind the rows' MEASURED claims, is not pinned to this lane (UNAVAILABLE).",
  "why_it_matters": "Every stem and count claim was re-measured independently by check_w9.py and reproduces; the writer's script itself was not seen."},
 {"what": "Typing questions left as checks, not findings: W9-005 is a vision_report without a verb of seeing, with future-form verbs at 20:7-20:8; W9-006 declines throne_scene because §6 scopes that type to P11, P12, P14 and P31.",
  "why_it_matters": "Both follow the closed §6 list as written; whether §6's scoping is meant to be exhaustive is a strategy question for the BOSS."},
 {"what": "The per-row units in work\\items.jsonl were saved in one pass when the deliverable was built, not after each row was judged.",
  "why_it_matters": "This is procedural only; the units and the deliverable come from the same build and agree."},
]

deliv = {
 "attempt_id": "rev_review_l1_w9_a1", "execution_id": "rev_review_l1_w9_a1#e1",
 "book": "Rev", "lane": "L1", "part": "W9", "model_ordered": "claude-opus-5-5",
 "rows_file": {"path": "Rev/writer_landed/W9/W9_rows.jsonl", "sha256": ROWS_SHA},
 "rows_reviewed": ORDER,
 "findings": F,
 "rows_checked": rows_checked,
 "target_answers": targets,
 "tool_runs": tool_runs,
 "greek_collation": None,
 "summary": None,
 "unresolved_uncertainty": unres,
 "e19_selfreport": "This lane ran no listing and no glob: every Read, Grep and shell call named one exact file path given in the brief or written by this lane in its OUT; no Grep or Glob call carried a glob parameter or a directory path; no shell wildcard was used; no transcript, .output file or compaction summary was opened. The OUT work directory was created by New-Item after a copy into it failed, which was not an existence check.",
 "limit": "one lens; candidate-only, non-authorizing research review",
}

# summary
sm = {"defects": 0, "concerns": 0, "by_tier": {"byte": 0, "row": 0, "tier": 0, "wording": 0}}
for f in F:
    sm["defects" if f["kind"] == "DEFECT" else "concerns"] += 1
    sm["by_tier"][f["tier"]] += 1
deliv["summary"] = sm

# greek collation over the whole deliverable
CITE = re.compile(r"\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
WIN = [cv for cv in RP if (19, 9) <= cv <= (21, 9)]


def walk(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)
    elif isinstance(o, dict):
        for v in o.values():
            yield from walk(v)


n = 0
bad = []
for s in walk(deliv):
    for m in GRUN.finditer(s):
        run = m.group(0).rstrip(" ,.;·")
        n += 1
        c = CITE.match(s[m.end():])
        if c:
            wit = RP if c.group(1) == "rp" else SBL
            ok = run in wit.get((int(c.group(2)), int(c.group(3))), "")
        else:
            ok = any(run in RP[v] or run in SBL.get(v, "") for v in WIN)
        if not ok:
            bad.append(run)
assert not bad, bad
deliv["greek_collation"] = {"strings_checked": n, "all_found": True,
                            "method": "work\\build_w9.py: every Greek-script run in this deliverable (findings, corrections, checks and answers) is tested as an exact byte substring of the Rev_rp.txt or Rev_sbl.txt verse cited right after it, or, where no cite follows, of an RP or SBLGNT verse in 19:9-21:9; Greek in new text is sliced from the witness verse by index after an exact match; the build refuses to write on any miss"}

out = json.dumps(deliv, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in out
with open(OUTD + r"\lens_L1_W9.json", "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
with open(W + r"\items.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for rc in rows_checked:
        unit = {"schema": "l1_w9_review_unit", "reviewer_id": "L1", "execution_id": "rev_review_l1_w9_a1#e1",
                "input_identities": {"W9_rows.jsonl": ROWS_SHA}, "unit_id": rc["row_id"], "checks": rc["checks"],
                "findings": [x for x in F if x["row_id"] == rc["row_id"]], "status": "ready_for_final_check", "accepted": False}
        f.write(json.dumps(unit, ensure_ascii=False) + "\n")
with open(W + r"\cursor.json", "w", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps({"next": "DONE", "saved": len(rows_checked)}) + "\n")
b = open(OUTD + r"\lens_L1_W9.json", "rb").read()
print("written; bytes", len(b), "CR", b.count(b"\r"), "sha256", hashlib.sha256(b).hexdigest(), "greek", n, "summary", sm)
