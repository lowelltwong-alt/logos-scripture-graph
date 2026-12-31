"""Build the L1 W4 deliverable (rev_review_l1_w4_a1#e1). Greek is sliced from Rev_rp.txt by word index, never typed.
Writes work/items.jsonl, work/cursor.json and lens_L1_W4.json (LF only). Refuses on any unverified Greek or bad 'old'."""
import hashlib, json, re, sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
OUTD = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W4")
sys.path.insert(0, str(SP / "Rev" / "tools"))
import rev_lib as RL  # noqa: E402

W = RL.load_witnesses()
ROWS_PATH = OUTD / "work" / "W4_rows.copy.jsonl"
ROWS_SHA = hashlib.sha256(ROWS_PATH.read_bytes()).hexdigest()
assert ROWS_SHA == "00a16dc98635cc5c64ccc4b17c69717d4625e936f08f47db5d4b9041a6237a09"
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in ROWS_PATH.read_text(encoding="utf-8").splitlines() if l.strip()}
EX = "rev_review_l1_w4_a1#e1"


def g(c, v, i, j):
    """words i..j (inclusive) of RP c:v, trailing punctuation stripped, with its ref token."""
    s = " ".join(W["rp"][(c, v)].split(" ")[i:j + 1]).rstrip(",·.;")
    assert s in W["rp"][(c, v)]
    return "%s (rp:Rev.%d.%d)" % (s, c, v)


def gb(c, v, i, j):
    return g(c, v, i, j).rsplit(" (", 1)[0]


A = {
 "seal1": g(6, 1, 6, 10), "seal2": g(6, 3, 4, 4), "seal3": g(6, 5, 6, 6), "seal4": g(6, 7, 6, 6), "seal5": g(6, 9, 4, 4),
 "seal6": g(6, 12, 7, 7), "seal7": g(8, 1, 5, 6), "v82": g(8, 2, 0, 4), "v615": g(6, 15, 0, 4), "v616": g(6, 16, 0, 1),
 "v713": g(7, 13, 0, 5), "v715": g(7, 15, 0, 1), "v83": g(8, 3, 0, 3),
}
print({k: v for k, v in A.items()})

CHECKS = {
 "W4-001": [
  "seam both sides: onset 5:14/6:1, near side AMEN pair at 5:14 with the prostration verbs, far side VISION and SEAL pairs at 6:1 (rev_device_inventory.json); close 6:2/6:3, 6:2 holds only KAI_IDOU and KAI_EDOTHE (no closing family), 6:3 holds SEAL with the ordinal and an RP verse-start pilcrow (pmarks_Rev.json). Both sides of both seams are argued",
  "devices: every device the row names is in the inventory at the verse it names (AMEN 5:14; VISION, AUDITION, SEAL, SEAL_ERCHOU 6:1; KAI_IDOU, KAI_EDOTHE 6:2); its 'VISION in SBLGNT at 6:2' is in VISION_SBL_ONLY_PAIRS [6,2] (s3_collate.py). No unweighed device in 6:1-6:2",
  "hymns/speakers: no hymn in 6:1-6:2; the creature's summons at 6:1 is speech inside the member; 6:1-6:2 is outside the speaker spans of §8 rule 7, so no speaker naming is owed",
  "series: 6:1 is the first SEAL verse of the §5 register; the row gives the text's own form " + A["seal1"] + " and cites the register; it says nothing of what lies between members",
  "parents/typing/confidence: 6:1-6:2 inside P13 (6:1-6:17); septet_member is in the §6 list; the parent seam 5:14/6:1 is graded A in §5; medium with the four-horsemen rival 6:1-6:8 named fits the §6 grouping rival",
  "order/reception/allusions: the lexicon sweep of s2_review.py finds no event-order term in the row's own voice (one 'before' names the scene narrated before 5:14/6:1), no school, referent or book name",
  "quotations/tiers: all Greek quote units of the row byte-exact at their cited verse (s3_collate.py), both attribution lines present; the onset side labels in prose run opposite to the role tokens (finding L1-W4-003)"],
 "W4-002": [
  "seam both sides: onset 6:2/6:3, 6:2 ends on the rider going out with no closing family, 6:3 SEAL with ordinal and RP verse-start pilcrow; close 6:4/6:5, 6:4 holds only KAI_EDOTHE, 6:5 SEAL with ordinal and RP pilcrow. Both sides argued",
  "devices: SEAL and SEAL_ERCHOU at 6:3 and KAI_EDOTHE at 6:4 are in the inventory pairs as named; no other family in 6:3-6:4",
  "hymns/speakers: no hymn; the summons at 6:3 is the second creature's one-word speech inside the member; outside the §8 rule 7 speaker spans",
  "series: 6:3 is the second SEAL verse of the register; ordinal given as " + A["seal2"] + " with the register cited",
  "parents/typing/confidence: inside P13; septet_member; 6:2/6:3 and 6:4/6:5 are no parent seams; medium with the 6:1-6:8 and 6:3-6:6 rivals named; a two-verse member row matches the §6 default (6:3-6:4 is the §6 example)",
  "order/reception/allusions: no event-order term in own voice (one 'after' names the verse after the row); no reception or book name",
  "quotations/tiers: Greek units byte-exact (s3_collate.py); SBLGNT wording at the 6:3 sign disclosed; attribution lines present; tiers carried"],
 "W4-003": [
  "seam both sides: onset 6:4/6:5 (no closing family at 6:4; SEAL with ordinal and RP pilcrow at 6:5); close 6:6/6:7 (the voice's saying ends 6:6, no closing family; SEAL with ordinal and RP pilcrow at 6:7). Both sides argued",
  "devices: KAI_IDOU, SEAL, SEAL_ERCHOU at 6:5 and AUDITION at 6:6 are in the inventory pairs; 'VISION in SBLGNT at 6:5' is in VISION_SBL_ONLY_PAIRS [6,5]; the AUDITION at 6:6 is weighed as a rival and set aside under the §2 AUDITION role (opens a row only with a new speaker or scene), which book_strategy_Rev.md line 46 states",
  "hymns/speakers: the voice of 6:6 speaks from among the creatures inside the third seal; no hymn; outside the speaker spans",
  "series: 6:5 is the third SEAL verse; ordinal " + A["seal3"] + " with the register cited",
  "parents/typing/confidence: inside P13; septet_member; medium with the 6:5/6:6 and 6:1-6:8 rivals named",
  "order/reception/allusions: no event-order, reception or book term in own voice",
  "quotations/tiers: Greek units byte-exact; SBLGNT wording at the 6:5 and 6:6 signs disclosed; tiers carried"],
 "W4-004": [
  "seam both sides: onset 6:6/6:7 (saying ends 6:6, no closing family; SEAL with ordinal and RP pilcrow at 6:7); close 6:8/6:9 (6:8 holds only KAI_IDOU and KAI_EDOTHE; SEAL with ordinal and RP pilcrow at 6:9) and the far-side test that SEAL_ERCHOU stops at 6:7. Both sides argued",
  "devices: SEAL and SEAL_ERCHOU at 6:7, KAI_IDOU and KAI_EDOTHE at 6:8 as named; 'VISION in SBLGNT at 6:8' is in VISION_SBL_ONLY_PAIRS [6,8]; SEAL_ERCHOU pairs are 6:1 6:3 6:5 6:7 and not 6:9, as the row says",
  "hymns/speakers: no hymn; outside the speaker spans",
  "series: 6:7 is the fourth SEAL verse; ordinal " + A["seal4"] + " with the register cited",
  "parents/typing/confidence: inside P13; septet_member; medium with the four-horsemen grouping named as the strongest rival",
  "order/reception/allusions: no event-order term in own voice ('after' names the verse after the row); the row names Death and Hades by the text's words; no reception or book name",
  "quotations/tiers: Greek units byte-exact; SBLGNT wording at the 6:8 sign disclosed; tiers carried"],
 "W4-005": [
  "seam both sides: onset 6:8/6:9 (no closing family at 6:8; SEAL with ordinal and RP pilcrow at 6:9, and the SEAL_ERCHOU run not reaching 6:9); close 6:11/6:12 (the answer of 6:11 completes the cry of 6:10; VISION and SEAL with ordinal and RP pilcrow at 6:12). Both sides argued",
  "devices: SEAL at 6:9 and KAI_EDOTHE at 6:11 as named; KAI_EDOTHE weighed as a rival and kept row-internal as §2 line 51 records",
  "hymns/speakers: the cry of 6:10 is introduced by a speech form and answered in 6:11; the row keeps the exchange whole; no hymn row; outside the speaker spans",
  "series: 6:9 is the fifth SEAL verse; ordinal " + A["seal5"] + " with the register cited",
  "parents/typing/confidence: inside P13; septet_member; high rests on a SEAL formula with ordinal and an RP verse-start pilcrow on both seams and one exchange inside (MEASURED against pmarks_Rev.json and the inventory by s2_review.py); no parent seam touched; supported",
  "order/reception/allusions: the row's own voice uses the text's words (the souls, the altar); no event-order, reception or book term",
  "quotations/tiers: Greek units byte-exact; SBLGNT wording at the 6:11 sign disclosed; tiers carried"],
 "W4-006": [
  "seam both sides: onset 6:11/6:12 (no closing family at 6:11; VISION and SEAL with ordinal and RP pilcrow at 6:12); close 6:17/7:1, a parent seam graded B in §5: near side the question that ends 6:17 with no closing family, far side VISION_META_TAUTA at 7:1 with new participants; no pilcrow at 7:1 (a chapter's first verse) and nothing concluded from that",
  "devices: VISION and SEAL at 6:12 and VISION_META_TAUTA at 7:1 as named; no family in 6:13-6:17 (inventory pairs), as the row says",
  "hymns/speakers: the speech of 6:16-6:17 opens at " + A["v616"] + "; its subject is the list that 6:15 opens with " + A["v615"] + ", which the row names 'the kings' (finding L1-W4-005); outside the §8 rule 7 speaker spans",
  "series: 6:12 is the sixth SEAL verse; ordinal " + A["seal6"] + " with the register cited",
  "parents/typing/confidence: 6:12-6:17 ends at the P13/P14 seam without straddling it; septet_member; medium with the 6:14/6:15 rival and the parent-level rival named",
  "order/reception/allusions: no event-order term in own voice; no reception or book name; the 6:14 WEB departure is disclosed with RP quoted",
  "quotations/tiers: Greek units byte-exact; 2 WEB quotes found in Rev_web_clean.txt (s3_collate.py); the copied 6:14 disclosure line stands without a tier word (finding L1-W4-004)"],
 "W4-007": [
  "seam both sides: onset 6:17/7:1 as in W4-006 from the near side (question, no closing family) and VISION_META_TAUTA with four new participants at 7:1; close 7:8/7:9, the tribe list ends at 7:8 and 7:9 heads with VISION_META_TAUTA and KAI_IDOU, a new participant and an RP verse-start pilcrow. Both sides argued",
  "devices: VISION_META_TAUTA 7:1, VISION 7:2, AUDITION 7:4 as named; 7:2 kept row-internal under limit (a) of the §2 device-onset decision (book_strategy_Rev.md line 93), 7:4 under the §2 AUDITION role; the writer's MEASURED stem and tribe-item claims re-measured true by s3_collate.py (three items per verse; each mid-verse offset at the head of the second or third item once pilcrow characters are counted)",
  "hymns/speakers: the command of 7:2-7:3 is introduced by speech forms; no hymn; outside the speaker spans",
  "series: no numbered member in 7:1-7:8; the row makes no claim about what lies between the sixth and seventh seals",
  "parents/typing/confidence: inside P14; vision_report in the §6 list; medium on a B-graded parent seam with three rivals named; the 7:5-7:8 pilcrows read as list items as §6 states",
  "order/reception/allusions: no event-order term in own voice; the tribes are named only in quoted Greek; no reception or book name",
  "quotations/tiers: Greek units byte-exact; 1 WEB quote found; all 4 verse-start and 8 mid-verse RP pilcrows disclosed with offsets; tiers carried"],
 "W4-008": [
  "seam both sides: onset 7:8/7:9 (list end; VISION_META_TAUTA and KAI_IDOU, new participant, RP pilcrow at 7:9); close 7:12/7:13 (AMEN and DOXOLOGY pairs at 7:12; at 7:13 a narrative verb with a new subject and a speech formula to the seer, " + A["v713"] + ", with an RP pilcrow). Both sides argued",
  "devices: VISION_META_TAUTA, KAI_IDOU and NATIONS_LIST at 7:9 and AMEN and DOXOLOGY at 7:12 are in the inventory pairs as named; the writer's robe-word claim (7:9, 7:13) re-measured true",
  "hymns/speakers: the acclamations of 7:10 and 7:12 stay in the scene row with their speech introductions (§2 ruling 3, line 87); the end signal named is an amen and a narrative verb with a new subject (§8 rule 6); 7:13 is the verse §7 line 255 lists after a hymn",
  "series: no numbered member in 7:9-7:12",
  "parents/typing/confidence: inside P14; throne_scene is listed for P14 in §6; high with the 7:9-7:17 and 7:9-7:10/7:11-7:12 rivals named and formulae or closing families on each side of both seams; supported",
  "order/reception/allusions: 'before they speak' and 'after an amen' describe narrated order inside 7:11-7:13; no reception or book name; the multitude named by the text's words",
  "quotations/tiers: Greek units byte-exact; SBLGNT wording at 7:10, 7:11 and the 7:8 sign disclosed; tiers carried"],
 "W4-009": [
  "seam both sides: onset 7:12/7:13 (AMEN at 7:12; new speaker and speech formula at 7:13 with RP pilcrow); close 7:17/8:1, the C-graded P14/P15 seam: near side the elder's words end on a third-person clause with no closing family, far side SEAL with ordinal at 8:1; no pilcrow at 8:1 and nothing concluded from it",
  "devices: no family in 7:13-7:17 (inventory pairs) and SEAL at 8:1, as named; the writer's claim of no speech form in 7:15-7:17 re-measured true on the skeleton (s3_collate.py)",
  "hymns/speakers: the elder's speech runs from 7:13; two endings (7:14, 7:17) are named with the signal or its absence for each, as §8 rule 6 requires; " + A["v715"] + " ties 7:15 to 7:14; this voice-extent question is the one §7 line 269 lists",
  "series: the row ends before the seventh SEAL verse and says nothing of what the series contains",
  "parents/typing/confidence: inside P14; interpretation, whose §6 example is 7:13-7:17; medium_low on a C-graded seam with the recorded rival named (C12 met)",
  "order/reception/allusions: no event-order term in own voice ('after' names a file); the robed ones named by the text's words; no reception or book name",
  "quotations/tiers: Greek units byte-exact; SBLGNT wording at 7:14, 7:17 and 8:1 disclosed; tiers carried"],
 "W4-010": [
  "seam both sides: onset 7:17/8:1 (C-graded; no closing family at 7:17; SEAL with ordinal at 8:1); close 8:1/8:2 (the silence clause ends 8:1; VISION at 8:2 with seven new participants; no pilcrow at 8:1 or 8:2, the RP paragraph running 7:13-8:2 by pmarks_Rev.json, which the row weighs against both seams)",
  "devices: SEAL at 8:1 and VISION at 8:2 as named; 8:2 is in the cal_no_onset list, 8:3 is not",
  "hymns/speakers: no speech in 8:1; outside the speaker spans",
  "series: 8:1 is the seventh SEAL verse; ordinal " + A["seal7"] + " with the register cited; transition parent P15",
  "parents/typing/confidence: P15; a one-verse septet_member row, a §6 candidate (8:1), with both faces warranted; medium_low on a C-graded seam with the recorded rival named; the three §7 rivals are named; the ground given against 8:1-8:2 and 8:1-8:5 over-reads §1 and §8 rule 12 (finding L1-W4-001)",
  "order/reception/allusions: the text's time words are quoted from the WEB, not paraphrased; no event-order, reception or book term",
  "quotations/tiers: Greek units byte-exact; 1 WEB quote found; SBLGNT wording at the 8:1 sign disclosed; tiers carried"],
 "W4-011": [
  "seam both sides: onset 8:1/8:2 (the silence clause; VISION at 8:2, called weak alone, with new participants); close 8:5/8:6, the C-graded P15/P16 seam: near side THEOPHANY_CATALOGUE ends 8:5, far side 8:6 resumes 8:2 with no family and an RP pilcrow. W5-001 (context only) reads the same two verses the same way from the far side",
  "devices: VISION 8:2, KAI_EDOTHE 8:3, THEOPHANY_CATALOGUE 8:5 as named; the catalogue's role is the §2 'closing-side texture at 8:5' (line 66); the writer's claims on the repeated phrase of 8:2/8:4 and the angel and trumpet words of 8:2/8:6 re-measured true",
  "hymns/speakers: no speech in 8:2-8:5; outside the speaker spans",
  "series: no numbered member; the row says nothing of what the series contains",
  "parents/typing/confidence: P15, ending at 8:5 without straddling 8:5/8:6; vision_report; low on a C-graded seam with the 8:2-8:6 rival named; the reasons given against the 8:3-8:5 rival do not discriminate (finding L1-W4-002)",
  "order/reception/allusions: 'again' describes a repeated phrase, not event order; no reception or book name",
  "quotations/tiers: Greek units byte-exact; 1 WEB quote found; interior pilcrow at 8:3 and the pilcrow at 8:6 disclosed; tiers carried"],
}
STEPS = ["1 seam from both sides", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations",
         "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]


def corr(rid, field, old, new):
    val = rows[rid][field]
    assert isinstance(val, str) and val.count(old) == 1, (rid, field, old[:60], val.count(old) if isinstance(val, str) else None)
    return {"field": field, "old": old, "new": new}


F = []
F.append({"id": "L1-W4-001", "row_id": "W4-010", "field": "strongest_rejected_alternative", "kind": "CONCERN", "tier": "row",
 "evidence": [
  "book_strategy_Rev.md line 11 (§1 item 1): the spine does not say that a septet 'contains, or does not contain, what stands between its sixth and seventh members'; §8 rule 12 (line 287): a series row 'does not say what the series contains between members'. Both bound what stands BETWEEN members; 8:2 stands after the seventh",
  "book_strategy_Rev.md line 253 (§7) records 8:1-8:2 and 8:1-8:5 as rivals inside P15 and says 'None is pre-decided'; the row rejects both on a ground ('a containment claim') that would bar the strategy's own recorded rivals",
  "W4-010 strongest_rejected_alternative paraphrases §1 as 'whether a septet contains what stands between its members' (EXTRACTED), dropping 'sixth and seventh'",
  "the discriminating evidence the row already holds: VISION at 8:2 (" + A["v82"] + "), in the cal_no_onset list of strategy_plan_Rev.json, with seven new participants"],
 "exact_correction": corr("W4-010", "strongest_rejected_alternative",
  "I reject the rival because joining 8:2 to the seventh seal would assert by grouping that the giving of the trumpets belongs to that seal, which is a containment claim (INFERRED).",
  "I reject the rival because 8:2 heads with VISION, " + A["v82"] + ", and seven angels enter as new participants, while 8:1 carries its own SEAL formula and ordinal (INFERRED).")})
F.append({"id": "L1-W4-002", "row_id": "W4-011", "field": "strongest_rejected_alternative", "kind": "CONCERN", "tier": "row",
 "evidence": [
  "same scope over-reading as L1-W4-001: §1 item 1 (line 11) and §8 rule 12 (line 287) bound what stands between members, and §7 line 253 records 8:1-8:2 then 8:3-8:5 as an open rival",
  "the second ground, that the rival 'would part 8:2 from the 8:6 that resumes it', holds equally of this row: its span Rev.8.2-Rev.8.5 also ends before 8:6, which opens P16 (strategy_plan_Rev.json parents), so it does not discriminate",
  "discriminating facts: 8:2 is in the cal_no_onset list of strategy_plan_Rev.json and 8:3 is not; 8:3 holds only KAI_EDOTHE in rev_device_inventory.json (texture, row-internal per book_strategy_Rev.md line 51), and opens " + A["v83"]],
 "exact_correction": corr("W4-011", "strongest_rejected_alternative",
  "I reject this rival because it would put the giving of the trumpets in the seventh seal's row, a containment claim made by grouping, and would part 8:2 from the 8:6 that resumes it (INFERRED).",
  "I reject this rival because 8:2 heads with VISION, " + A["v82"] + ", with seven new participants and a place in the cal_no_onset list of strategy_plan_Rev.json, while 8:3 heads with no onset family of rev_device_inventory.json and its RP pilcrow informs without deciding (EXTRACTED).")})
F.append({"id": "L1-W4-003", "row_id": "W4-001", "field": "boundary_rationale", "kind": "CONCERN", "tier": "wording",
 "evidence": [
  "W4-001 boundary_rationale: 'Onset, near side of 5:14/6:1: rev_device_inventory.json lists AMEN at 5:14' and 'Onset, far side: 6:1 heads'; its boundary_evidence_refs tag rp:Rev.6.1 [WARRANT-onset:near] and rp:Rev.5.14 [WARRANT-onset:far]: the two fields name opposite verses as the onset's near side",
  "the same inversion stands in all 11 rows of the part (each rationale's 'Onset, near side of X/Y' is X, each refs list tags Y as onset:near); the close-side labels agree in every row",
  "book_strategy_Rev.md §5 table header (line 155) defines 'near side (close of the parent before) // far side (onset)', which the prose follows; the role tokens follow the other sense, and role_tokens is GREEN on the copy (run_validator_suite.py)",
  "the W5-001 context row (read-only) labels 8:6, its own first verse, 'Onset, near side' in prose and in tokens"],
 "exact_correction": None,
 "no_correction_reason": "The swap is needed in two phrases of every row's boundary_rationale (or in every onset token), and which sense of near/far governs, §5's or the role-token convention's, is a convention choice for the BOSS; no single-field change installs it."})
F.append({"id": "L1-W4-004", "row_id": "W4-006", "field": "device_notes", "kind": "DEFECT", "tier": "tier",
 "evidence": [
  "W4-006 device_notes carries two sentences with no tier word and no file name: 'RP and SBLGNT have a 3pl verb and a 3pl possessive after the paired subject with 'every'; the WEB has a singular verb and 'its'.' and 'The referent is unchanged.' (s2_review.py UNTIERED count 2)",
  "s3_collate.py: the two sentences are, verbatim, the disclosure_line of the Rev.6.14 entry in rev_web_departures.v1.json",
  "§8 rule 3 (binding): every witness reading carries its tier word, EXTRACTED naming the file; a value from another file is EXTRACTED as to what the file says"],
 "exact_correction": corr("W4-006", "device_notes", "The referent is unchanged. RP reads",
  "The referent is unchanged. These two sentences are the 6:14 disclosure line of rev_web_departures.v1.json, copied whole (EXTRACTED). RP reads")})
F.append({"id": "L1-W4-005", "row_id": "W4-006", "field": "boundary_rationale", "kind": "CONCERN", "tier": "wording",
 "evidence": [
  "Rev_rp.txt 6:15 lists the subject: " + A["v615"] + ", then the great ones, the chiliarchs, the rich, the strong and every slave and free; 6:16 continues " + A["v616"] + " with that whole subject",
  "W4-006 says 'the kings speak' (boundary_rationale), 'the kings' speech' (boundary_evidence_refs) and 'the kings' question' (literature_type_guess); W4-007 repeats 'the kings' speech' in its boundary_rationale and refs",
  "§8 rule 5 asks that figures be named by the text's words; naming one member of the list for the whole narrows the speakers"],
 "exact_correction": corr("W4-006", "boundary_rationale", "the kings speak,",
  "the kings of the earth and the others listed with them in 6:15 speak,")})

for f in F:
    if f.get("exact_correction") is not None:
        f.pop("no_correction_reason", None)

TARGETS = [
 {"target": "6:1-8:1 seals with the 7:1-17 interlude and the 8:1 seventh seal",
  "rows": ["W4-001", "W4-002", "W4-003", "W4-004", "W4-005", "W4-006", "W4-007", "W4-008", "W4-009", "W4-010", "W4-011"],
  "follows_disposition": True,
  "evidence": [
   "P13 6:1-6:17 holds W4-001 to W4-006, P14 7:1-7:17 holds W4-007 to W4-009, P15 8:1-8:5 holds W4-010 and W4-011; no row straddles 6:17/7:1 or 7:17/8:1 (check_tiling.py GREEN 39/39; _validate_writer_part_rev.py EXACT)",
   "the seventh seal's membership is carried by the register: W4-010 cites §5 and gives " + A["seal7"],
   "where 8:1 faces: W4-010 is the one-verse row and names the three recorded rivals (with the six, alone, toward 8:2-8:5) for Fable; the ground it gives against grouping is a concern (L1-W4-001, L1-W4-002)",
   "P15 confidences: W4-010 medium_low, W4-011 low, as the disposition expects"]},
 {"target": "8:2-11:19 trumpets with the 10:1-11:14 interlude and 11:15-19 seventh trumpet",
  "rows": ["W4-011"],
  "follows_disposition": True,
  "evidence": [
   "the parents this target names (P16 to P20) hold no W4 row; W4-011 ends at 8:5 and touches the target only at the C-graded 8:5/8:6 seam",
   "W4-011 argues that seam from both sides (THEOPHANY_CATALOGUE ending 8:5; 8:6 resuming 8:2 with no family and an RP pilcrow), names the 8:2-8:6 rival and holds low; the W5-001 context row reads the same two verses the same way from the far side",
   "no W4 row cites a TRUMPET verse as a member or says what the trumpet series contains"]},
]

TOOL_RUNS = [
 {"tool": "PowerShell Get-FileHash (SHA256) on the 26 pinned inputs and the brief", "args": "exact paths from the brief", "rc": 0, "result": "brief 51a5d9a7 match; 26 of 26 pins match"},
 {"tool": "work/s1_struct.py", "args": "(none; fixed exact paths)", "rc": 0, "result": "structure survey of pmarks, device inventory, departures, plan, offset map; output saved to work/s1_struct.out.txt and filtered"},
 {"tool": "work/s1b_keys.py", "args": "(none)", "rc": 0, "result": "top-level keys of the device inventory, departures and plan; attribution lines read"},
 {"tool": "work/s2_review.py", "args": "work/W4_rows.copy.jsonl work/s2_out.txt", "rc": 0, "result": "11 rows dumped; facts 5:14-8:8; 216 GREEK_RUN tokens, 211 byte at cited verse, 5 unbound fragments split at SBLGNT signs (resolved by s3); mark disclosure complete in every row; sign verses listed in every row; 2 untiered sentences (W4-006)"},
 {"tool": "work/s3_collate.py", "args": "work/W4_rows.copy.jsonl", "rc": 0, "result": "196 of 196 Greek quote units byte-exact at their cited verse (signs kept); 7 of 7 WEB quotes found; VISION_SBL_ONLY_PAIRS 6:2 6:5 6:8; every writer MEASURED claim re-measured true"},
 {"tool": "SP/Rev/tools/run_validator_suite.py", "args": "work/W4_rows.copy.jsonl", "rc": 0, "result": "hard_status GREEN; dead members 0; greek_normalize ok=216 fixed=0 defects=0; triage flags 489 (universals FLAGS 39, register FLAGS 450: staged file names the strategy requires)"},
 {"tool": "SP/Rev/tools/check_tiling.py", "args": "work/W4_rows.copy.jsonl --range Rev.6.1-Rev.8.5", "rc": 0, "result": "GREEN, 39 of 39 verses, 11 decisions, 0 problems"},
 {"tool": "SP/Rev/tools/citation_sweep.py", "args": "work/W4_rows.copy.jsonl", "rc": 0, "result": "GREEN; zone_ref_warns 0; nfd_degraded 0; sbl_sigla_stripped 0; prose_pair_problems 0"},
 {"tool": "SP/Rev/tools/check_marks.py", "args": "work/W4_rows.copy.jsonl", "rc": 0, "result": "GREEN; 11 rows checked, 11 citing marks, 0 flags, 0 warns"},
 {"tool": "SP/Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W4_rows.copy.jsonl --part W4", "rc": 0, "result": "GREEN; tiling EXACT 39/39; confidence high 2, medium 6, medium_low 2, low 1; 0 problems"},
 {"tool": "work/s4_build.py", "args": "(none)", "rc": 0, "result": "builds this file; Greek sliced from Rev_rp.txt by word index; every 'old' verified to occur once; deliverable Greek re-collated before write"},
]

summary = {"defects": sum(f["kind"] == "DEFECT" for f in F), "concerns": sum(f["kind"] == "CONCERN" for f in F),
           "by_tier": {t: sum(f["tier"] == t for f in F) for t in ("byte", "row", "tier", "wording")}}
D = {"attempt_id": "rev_review_l1_w4_a1", "execution_id": EX, "book": "Rev", "lane": "L1", "part": "W4",
     "model_ordered": "claude-opus-5-5",
     "rows_file": {"path": "Rev/writer_landed/W4/W4_rows.jsonl", "sha256": ROWS_SHA},
     "rows_reviewed": list(rows),
     "findings": F,
     "rows_checked": [{"row_id": rid, "checks": [{"step": STEPS[i], "result": CHECKS[rid][i]} for i in range(7)]} for rid in rows],
     "target_answers": TARGETS, "tool_runs": TOOL_RUNS,
     "greek_collation": None, "summary": summary,
     "unresolved_uncertainty": [
      {"what": "The brief says OUT and OUT\\work existed before launch; the first copy into work\\ failed with DirectoryNotFound, so this lane created work\\ with one New-Item -Force inside its own OUT (no listing or probe).", "why_it_matters": "The orchestrator's pre-launch state differs from the brief's affirmative line; nothing outside OUT was written."},
      {"what": "The writer's script gen_w4_rows.py is not pinned to this lane; its MEASURED claims were re-measured by s3_collate.py and hold, but its per-row quote counts were not re-run.", "why_it_matters": "A MEASURED tier names a script the review cannot open; the facts stand on this lane's own re-measure."},
      {"what": "Whether the first four seals take one row or four (6:1-6:8) stays open; the rows follow the §6 default and route it to Fable.", "why_it_matters": "It moves four rows and their confidences in P13."},
      {"what": "The 489 suite triage flags (register 450, universals 39) were read by class, not one by one.", "why_it_matters": "A flag is a question; a register flag on a staged file name is expected under §8 rule 3."}],
     "e19_selfreport": "This lane ran no listing and no glob: every Read, Grep, hash and tool call named one exact file path given in the brief or written by this lane in its own OUT; no Glob call, no directory path, no wildcard. It opened no transcript, .output file or compaction summary.",
     "limit": "one lens; candidate-only, non-authorizing research review"}

# Greek collation of the deliverable itself
GREEK = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF]")
LATIN = re.compile(r"[A-Za-z0-9(\[']")
TOK = re.compile(r"\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
checked = 0
bad = []


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)


allrp = "\n".join(W["rp"].values()) + "\n" + "\n".join(W["sbl"].values())
for s in strings(D):
    for m in TOK.finditer(s):
        pre = s[:m.start()]
        i = len(pre)
        while i > 0 and not LATIN.match(pre[i - 1]):
            i -= 1
        unit = pre[i:].strip().strip(",;:").strip()
        if GREEK.search(unit):
            checked += 1
            if unit not in W[m.group(1)][(int(m.group(2)), int(m.group(3)))]:
                bad.append(unit)
    for run in re.findall(r"[\u0370-\u03FF\u1F00-\u1FFF][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F’ ,·]*", s):
        run = run.strip(" ,·")
        if run and run not in allrp:
            bad.append(run)
if bad:
    raise SystemExit("REFUSED: unverified Greek %r" % bad)
D["greek_collation"] = {"strings_checked": checked, "all_found": True,
 "method": "s4_build.py slices every Greek string from Rev_rp.txt by word index; before writing, each Greek unit before an (rp:|sbl:Rev.C.V) token is tested as a byte substring of that verse, and every Greek run in the file is tested against Rev_rp.txt and Rev_sbl.txt"}

items = OUTD / "work" / "items.jsonl"
with open(items, "w", encoding="utf-8", newline="\n") as fh:
    for rc in D["rows_checked"]:
        fh.write(json.dumps({"execution_id": EX, "reviewer": "L1", "rows_sha256": ROWS_SHA, "row_id": rc["row_id"], "checks": rc["checks"],
                             "findings": [f for f in F if f["row_id"] == rc["row_id"]]}, ensure_ascii=False) + "\n")
(OUTD / "work" / "cursor.json").write_bytes(json.dumps({"next": "DONE", "saved": len(rows)}).encode("utf-8"))
out = OUTD / "lens_L1_W4.json"
data = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in data
out.write_bytes(data)
print("wrote", out, hashlib.sha256(data).hexdigest(), "greek units", checked, "findings", len(F), summary)
