# L1F W8 deliverable builder. Every Greek string is sliced from a witness file or from a row field; none is typed.
import hashlib
import json
import re
import sys

SP = "C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable\\sp_durable"
OUT = "C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\436798171448\\scratchpad\\rev_r\\lane_L1F_W8"
WORK = OUT + "\\work"
ROWS_SHA = "451afa3a3307c50ddd4b36d911d7de9b1012a7a00a8b38c134453c2c8b152481"
ATT = "rev_review_l1f_w8_a1"
EXE = "rev_review_l1f_w8_a1#e1"


def read_tsv(p):
    d = {}
    with open(p, "r", encoding="utf-8", newline="") as f:
        for line in f.read().split("\n"):
            if line.strip():
                ref, _, text = line.partition("\t")
                m = re.match(r"Rev\.(\d+)\.(\d+)$", ref)
                d[(int(m.group(1)), int(m.group(2)))] = text
    return d


RP = read_tsv(SP + "\\Rev\\Rev_rp.txt")
SBL = read_tsv(SP + "\\Rev\\Rev_sbl.txt")
ORDER = sorted(RP.keys())
IDX = {k: i for i, k in enumerate(ORDER)}
with open(WORK + "\\W8_rows.jsonl", "rb") as f:
    rb = f.read()
assert hashlib.sha256(rb).hexdigest() == ROWS_SHA
ROWS = {}
for line in rb.decode("utf-8").split("\n"):
    if line.strip():
        o = json.loads(line)
        ROWS[o["decision_id"]] = o
with open(SP + "\\Rev\\book_strategy_Rev.md", "r", encoding="utf-8", newline="") as f:
    STRAT = f.read()
with open(SP + "\\Rev\\pmarks_Rev.json", "r", encoding="utf-8") as f:
    PM = json.load(f)
with open(SP + "\\Rev\\rev_device_inventory.json", "r", encoding="utf-8") as f:
    CSC = json.load(f)["citation_sweep_constants"]
with open(WORK + "\\W8_rows.jsonl.validator_report.json", "r", encoding="utf-8") as f:
    SUITE = json.load(f)


def T(c, v, i, j):
    s = " ".join(RP[(c, v)].split(" ")[i:j]).rstrip(",.;\u00b7\u0387")
    assert s and s in RP[(c, v)], (c, v, i, j)
    return s


def Q(rid, field, frag):
    val = ROWS[rid][field]
    hay = val if isinstance(val, str) else "\n".join(val)
    assert frag in hay, ("row quote not found", rid, field, frag)
    return frag


def SQ(frag):
    assert frag in STRAT, ("strategy quote not found", frag)
    return frag


G = {
    "g1716": T(17, 16, 0, 9), "g1712": T(17, 12, 0, 6), "klm1715": T(17, 15, 0, 3),
    "dote": T(18, 7, 6, 7), "hex": T(18, 8, 5, 6), "kata": T(18, 8, 17, 18),
    "klau": T(18, 9, 1, 2), "kops": T(18, 9, 3, 4), "basil": T(18, 9, 6, 10),
    "s17a": T(18, 17, 0, 7), "s17b": T(18, 17, 7, 10), "estesan": T(18, 17, 25, 26),
    "euph": T(18, 20, 0, 4), "ouai": T(18, 19, 14, 16), "ekrinen": T(18, 20, 14, 15),
    "edothe": T(19, 8, 0, 3), "chair": T(19, 7, 0, 1), "domen": T(19, 7, 4, 5),
    "synd": T(19, 10, 13, 25), "theo": T(19, 10, 25, 28), "podon": T(19, 10, 2, 6), "klm199": T(19, 9, 0, 3),
}
print("SLICES:", json.dumps(G, ensure_ascii=False))

R14 = SQ("Length and balance are never reasons.")
GRAN = SQ("A row is a literary unit and never a verse count; length and balance license nothing. As guidance only: most rows should run from three to nine verses.")
ONEV = SQ("A one-verse row is allowed only where both faces carry a stated warrant; the candidates this record expects are 8:1, 11:14, 11:19, 15:1 and 22:21, each to be argued and none prescribed.")
R6B = SQ("Where two endings remain possible, or no signal stands where a speech may end (14:11/14:12; 18:23/18:24), say so and name the signal for each.")
R6A = SQ("WEB quotation marks decide nothing")
R9 = SQ("Never conflate an RP pilcrow, a WEB paragraph start and an SBLGNT sign.")
INTERP = SQ("| interpretation | an explanation given to the seer (1:20, 7:13-7:17, 17:7-17:18) |")
LOWREG = SQ("18:20 and 18:21 at the end of the laments")
PARSE = ("W8_word_study.v1.jsonl rp word rows (parse_code tier REPORTED, src A:REV.csv): the last second-person verb before 18:9 is %(dote)s (rp:Rev.18.7; row rp:Rev.18.7:6, V-2AAM-2P); "
         "18:8 has %(hex)s (rp:Rev.18.8; row rp:Rev.18.8:5, V-FAI-3P) and %(kata)s (rp:Rev.18.8; row rp:Rev.18.8:17, V-FPI-3S); "
         "18:9 has %(klau)s (rp:Rev.18.9; row rp:Rev.18.9:1, V-FAI-3P) and %(kops)s (rp:Rev.18.9; row rp:Rev.18.9:3, V-FDI-3P).") % G

F = []


def add(row, field, kind, tier, evidence, old=None, new=None, reason=None):
    fid = "L1F-W8-%03d" % (len(F) + 1)
    val = ROWS[row][field]
    if old is None:
        assert reason
        corr = None
    else:
        if isinstance(val, str):
            assert val.count(old) == 1, ("old not unique", fid, val.count(old))
        else:
            assert old == val, ("old is not the whole value", fid)
        assert new != old
        corr = {"field": field, "old": old, "new": new}
    d = {"id": fid, "row_id": row, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": corr}
    if corr is None:
        d["no_correction_reason"] = reason
    F.append(d)
    return fid


def swap(lst, a, b):
    assert lst.count(a) == 1
    return [b if x == a else x for x in lst]


# 001
add("W8-001", "strongest_rejected_alternative", "CONCERN", "tier", [
    "W8-001 strongest_rejected_alternative: '" + Q("W8-001", "strongest_rejected_alternative", "m_w8.py finds the stem of the harlot word at 17:1, 17:2, 17:4 and 17:5, binding both halves to one figure (MEASURED)") + "'.",
    "s02_measure.py item a on Rev_rp.txt: the accent-stripped stem stands in chapter 17 at 17:1, 17:2 (twice), 17:4, 17:5, 17:15 and 17:16, so the count inside 17:1-17:6 is as the row says (MEASURED). That the recurrence binds the invitation to the showing is a reading of the count (INFERRED); §8 rule 3 gives each claim its own tier word, and here the reading stands under the count's word.",
], old=", binding both halves to one figure (MEASURED).", new=" (MEASURED). That recurrence binds both halves to one figure (INFERRED).")
# 002
add("W8-002", "strongest_rejected_alternative", "DEFECT", "wording", [
    "W8-002 strongest_rejected_alternative: '" + Q("W8-002", "strongest_rejected_alternative", "That span would run to twelve verses, past the three to nine that book_strategy_Rev.md gives as guidance (REPORTED).") + "' It is the first reason given for not taking the rival 17:7-17:18.",
    "book_strategy_Rev.md §8 rule 14: '" + R14 + "' §6 Granularity: '" + GRAN + "'",
    "The count is right (17:7-17:18 is twelve verses on the WEB face); its use as a reason is what the binding strategy bars.",
], old="(REPORTED). That span would run to twelve verses, past the three to nine that book_strategy_Rev.md gives as guidance (REPORTED). The renewed", new="(REPORTED). The renewed")
# 003
add("W8-002", "span", "CONCERN", "row", [
    "Seam 17:14/17:15, between W8-002 and W8-003. W8-002 boundary_rationale: '" + Q("W8-002", "boundary_rationale", "the speaker of 17:15 goes unnamed and is most naturally the same angel, so 17:14/17:15 is a pause within one explanation") + "'; W8-003 strongest_rejected_alternative: '" + Q("W8-003", "strongest_rejected_alternative", "The speaker does not change at that seam (INFERRED).") + "' Neither row names an end signal of §8 rule 6 at 17:14.",
    ("Rev_rp.txt Rev.17.16 opens %(g1716)s (rp:Rev.17.16), which takes up again the horns of Rev.17.12, %(g1712)s (rp:Rev.17.12); s02_measure.py item p: the horn stem stands in chapter 17 at 17:3, 17:7, 17:12 and 17:16 (MEASURED). " % G)
    + "So W8-002's entry '" + Q("W8-002", "boundary_evidence_refs", "the explanation of the horns ends on") + "' and W8-003's anchor '" + Q("W8-003", "boundary_evidence_refs", "the verse before the row, where the account of the horns ends") + "' name a close that 17:16 reopens; W8-003 itself writes '" + Q("W8-003", "boundary_rationale", "The speech returns to the horns and the beast with") + "'.",
    ("s02_measure.py item b: the you-saw verb form of 17:8 stands at 17:8, 17:12, 17:15, 17:16 and 17:18 (and at 1:19 and 1:20), so the run W8-002 reports as MEASURED crosses this seam. Item c: the formula of 17:15, %(klm1715)s (rp:Rev.17.15), stands twice in 19:9 and once in 19:10, where W8-012 opens no row at its second or third use." % G),
    "book_strategy_Rev.md §6 unit_type table: '" + INTERP + "'. With the verse-count reason of finding L1F-W8-002 removed, the rival 17:7-17:18 is turned down only on '" + Q("W8-002", "strongest_rejected_alternative", "The renewed formula at 17:15 offers a plain pause inside the speech (INFERRED).") + "'",
    "Both rows carry medium_low and name the merge rival, so they may stand; the risk the BOSS should weigh is an over-split inside one speech by one speaker to one addressee.",
], reason="the remedy is either to merge W8-002 and W8-003 into one row 17:7-17:18 or to keep the split on a re-argued warrant; a merge moves a span and removes a row, which is the BOSS's ruling and not a text replacement")
# 004
add("W8-004", "strongest_rejected_alternative", "CONCERN", "wording", [
    "W8-004 strongest_rejected_alternative: '" + Q("W8-004", "strongest_rejected_alternative", "pmarks_Rev.json records a paragraph mark at that verse (EXTRACTED)") + "'.",
    "pmarks_Rev.json: Rev.18.4 stands in rp_paragraph_starts and also in web_paragraph_starts (s02_measure.py MARKS: RP starts 18:4, 18:21, 19:11; WEB starts include 18:4). §8 rule 9: '" + R9 + "' WEB paragraphing is never evidence, and the unqualified phrase does not say which of the two marks the rival is turned down on. The row's boundary_rationale names the RP pilcrow at 18:4.",
], old="records a paragraph mark at that verse", new="records an RP pilcrow at that verse")
# 005
add("W8-005", "strongest_rejected_alternative", "DEFECT", "wording", [
    "W8-005 strongest_rejected_alternative: '" + Q("W8-005", "strongest_rejected_alternative", "It is not taken because such a row would run to seventeen verses and because book_strategy_Rev.md divides the laments into rows by their woe refrains (REPORTED).") + "'",
    "book_strategy_Rev.md §8 rule 14: '" + R14 + "' §6 Granularity: '" + GRAN + "'",
    "The count is right (18:4-18:20 is seventeen verses); its use as a reason is what the binding strategy bars. The second reason, the strategy's division of the laments, stands without it.",
], old="because such a row would run to seventeen verses and because book_strategy_Rev.md", new="because book_strategy_Rev.md")
# 006
sig5 = ROWS["W8-005"]["observed_substrate_signals"]
add("W8-005", "observed_substrate_signals", "CONCERN", "row", [
    "W8-005 observed_substrate_signals: '" + Q("W8-005", "observed_substrate_signals", "third-person turn at 18:9 (verse after)") + "'.",
    PARSE + (" The turn from second-person address to third-person statement therefore stands at 18:7/18:8, inside the row; 18:9 continues the third-person futures of 18:8 with a new group as subject, %(basil)s (rp:Rev.18.9)." % G),
    "Read strictly, the signal places a turn of person at the close seam that the bytes do not show there. The continuity of the futures across 18:8/18:9 is evidence for the rival that runs the voice of 18:4 on; the row's device_notes already call the voice's extent open.",
], old=sig5, new=swap(sig5, "third-person turn at 18:9 (verse after)", "new group as subject at 18:9 (verse after)"))
# 007
br6 = ROWS["W8-006"]["boundary_rationale"]
a = br6.index(", addressed in the second person (INFERRED).")
b = br6.index(", a change of person (INFERRED).") + len(", a change of person (INFERRED).")
old7 = br6[a:b]
new7 = old7.replace(", addressed in the second person (INFERRED).", " (INFERRED).").replace(", a change of person (INFERRED).", ", a new subject whose verbs stay in the third person as those of 18:8 do (INFERRED).")
add("W8-006", "boundary_rationale", "DEFECT", "row", [
    "W8-006 boundary_rationale says of 18:8 '" + Q("W8-006", "boundary_rationale", "addressed in the second person (INFERRED)") + "' and of 18:9 '" + Q("W8-006", "boundary_rationale", "a change of person (INFERRED)") + "'.",
    PARSE + " The two pronouns of 18:8 are third person as well (rows rp:Rev.18.8:8, P-GSF, and rp:Rev.18.8:25, P-ASF).",
    "No second-person form stands in Rev.18.8, so the verse is not addressed in the second person, and third-person future verbs stand on both sides of 18:8/18:9: the person does not change there. A change of grammatical person is an end signal of §8 rule 6 that this seam cannot claim; what 18:9 brings is a new group as subject (the parse labels are REPORTED from the layer; the reading is INFERRED).",
    "The seam itself is the strategy's (§6 gives 18:4-18:8 as an audition example and the target divides the laments by their refrains); the defect is in the stated signal. The row's second rival ('" + Q("W8-006", "strongest_rejected_alternative", "A second rival joins 18:9-18:10 to the voice of 18:4") + "') gains the continuity of the futures as evidence the row does not weigh.",
], old=old7, new=new7)
# 008
sig6 = ROWS["W8-006"]["observed_substrate_signals"]
add("W8-006", "observed_substrate_signals", "DEFECT", "row", [
    "W8-006 observed_substrate_signals: '" + Q("W8-006", "observed_substrate_signals", "change of person at 18:9") + "'. Same fact as finding L1F-W8-007, at its second locus in the row.",
    PARSE,
], old=sig6, new=swap(sig6, "change of person at 18:9", "new group as subject at 18:9"))
# 009
add("W8-007", "strongest_rejected_alternative", "CONCERN", "wording", [
    "W8-007 strongest_rejected_alternative: '" + Q("W8-007", "strongest_rejected_alternative", "It is not taken because 18:17 cannot be divided, and its larger part, from") + "' ... '" + Q("W8-007", "strongest_rejected_alternative", "onward, belongs to the third group (INFERRED).") + "'",
    "book_strategy_Rev.md §8 rule 14: '" + R14 + "' Which side an undivided verse joins is argued here from the size of its parts.",
    ("Rev_rp.txt Rev.18.17 prints two sentences: %(s17a)s (rp:Rev.18.17) ends at a full stop (the seventh token of the verse line), and the second opens %(s17b)s (rp:Rev.18.17) and is not closed inside the verse, whose last word %(estesan)s (rp:Rev.18.17) is followed by a comma (MEASURED for the stops, s03_detail.py TOKEN INDEX; the reading is INFERRED). The text signal is that the second sentence names the new group and runs on into 18:18." % G),
], old="and its larger part, from", new="and its second sentence, from")
# 010
add("W8-008", "strongest_rejected_alternative", "CONCERN", "row", [
    "W8-008 strongest_rejected_alternative: '" + Q("W8-008", "strongest_rejected_alternative", "It is not taken because a one-verse row at 18:20 would stand outside the one-verse candidates listed in book_strategy_Rev.md (REPORTED).") + "'",
    "book_strategy_Rev.md §6 Granularity: '" + ONEV + "' The test is a stated warrant on both faces; the list is what the record expects and it prescribes none, so it is not a closed list.",
    ("Both faces of 18:20 carry signals the row itself states: the third WOE refrain and the one-hour clause end 18:19 (rev_device_inventory.json WOE pairs 18:10, 18:16, 18:19; s02_measure.py item e), and 18:21 has an RP pilcrow (pmarks_Rev.json rp_paragraph_starts) with a new participant and narrative verbs. Rev_rp.txt Rev.18.20 opens %(euph)s (rp:Rev.18.20), a call to a new addressee, where the verse before has the refrain %(ouai)s (rp:Rev.18.19)." % G),
    "The row types 18:17-18:20 dirge though its last verse calls for rejoicing, and §7 lists '" + LOWREG + "' among its added low-confidence regions. The row is low and names both open edges, so it may stand; the BOSS should weigh the placements of 18:20 (with 18:17-18:19, alone, or facing 18:21) on signals and not on the list.",
], reason="where 18:20 attaches is a seam judgment; re-arguing the rival needs a ruling on that placement, and moving 18:20 would change two spans")
# 011
add("W8-008", "strongest_rejected_alternative", "CONCERN", "tier", [
    "W8-008 strongest_rejected_alternative: '" + Q("W8-008", "strongest_rejected_alternative", "counts the verb of judging of 18:20 in two verses, 18:20 and 19:2, which ties 18:20 forward to the acclamation (MEASURED)") + "'.",
    ("sweep.py --greek on %(ekrinen)s (sliced from rp:Rev.18.20): byte, accent-stripped and skeleton counts 2, refs Rev.18.20 and Rev.19.2 (MEASURED). The count is confirmed; that it ties 18:20 forward is a reading of the count (INFERRED) standing under the count's tier word (§8 rule 3)." % G),
], old=", which ties 18:20 forward to the acclamation (MEASURED).", new=" (MEASURED). That shared verb form ties 18:20 forward to the acclamation (INFERRED).")
# 012
old12 = "The speech has two possible endings, at 19:7/19:8 or at 19:8/19:9, and the row takes the later one (INFERRED)."
new12 = old12 + ("\nThe signal for the earlier ending is the narrative verb at the head of 19:8, %(edothe)s (rp:Rev.19.8), after the first-person plural verbs of 19:7, and the signal for the later ending is the speech formula turned to the seer at 19:9 (INFERRED)." % G)
add("W8-011", "device_notes", "DEFECT", "row", [
    "W8-011 device_notes: '" + Q("W8-011", "device_notes", old12) + "' book_strategy_Rev.md §8 rule 6: '" + R6B + "'",
    "For the later ending the row names its signal (boundary_rationale: '" + Q("W8-011", "boundary_rationale", "19:9 has a change of addressee") + "'). For the earlier ending the only ground named is in strongest_rejected_alternative: '" + Q("W8-011", "strongest_rejected_alternative", "m_w8.py finds that WEB closes its quotation at the end of 19:7 in Rev_web_clean.txt (MEASURED). The main rival ends the hymn there and gives 19:8 to the narrator") + "'. §8 rule 6: '" + R6A + "'. No signal of the Greek is named for 19:7/19:8.",
    ("The Greek signal stands in the row's own verses: Rev_rp.txt Rev.19.8 opens %(edothe)s (rp:Rev.19.8), a third-person narrative verb (row rp:Rev.19.8:1, V-API-3S; parse_code tier REPORTED, src A:REV.csv), after the first-person plural verbs of 19:7, %(chair)s (rp:Rev.19.7; row rp:Rev.19.7:0, V-PAS-1P) and %(domen)s (rp:Rev.19.7; row rp:Rev.19.7:4, V-2AAS-1P). rev_device_inventory.json lists 19:8 under KAI_EDOTHE, and s03_detail.py finds the same two opening words at the head of six other verses of that family (6:11, 9:5, 11:1, 13:5, 13:7, 13:15; MEASURED)." % G),
    "The row cites that verb as its close warrant ('" + Q("W8-011", "boundary_evidence_refs", "with its gloss ends the hymn") + "') and does not weigh it as the signal of the earlier ending. For its own choice it could also name that third-person verbs already stand in the ground clause of 19:7 (rows rp:Rev.19.7:9, V-2AAI-3S, and rp:Rev.19.7:18, V-AAI-3S); it names neither.",
], old=old12, new=new12)
# 013
add("W8-012", "device_notes", "DEFECT", "row", [
    "W8-012 device_notes: '" + Q("W8-012", "device_notes", "Speaker: contested (the angel or Jesus) (INFERRED).") + "' §8 rule 7 asks for contested 'with the two candidates' and for the signal of the Greek the row rests on.",
    ("Rev_rp.txt Rev.19.10: the self-naming the row quotes in part runs %(synd)s (rp:Rev.19.10) and goes on %(theo)s (rp:Rev.19.10): the speaker names Jesus in the third person and sends the worship to God (first-person verb at row rp:Rev.19.10:15, V-PAI-1S; parse_code tier REPORTED, src A:REV.csv; the reading is INFERRED)." % G),
    ("The seer falls %(podon)s (rp:Rev.19.10), a pronoun that looks back to the speaker of 19:9, and the three uses of %(klm199)s (rp:Rev.19.9) in 19:9 and 19:10 (s02_measure.py item c: twice in 19:9, once in 19:10) carry no stated subject and no signal of a new speaker between them (INFERRED). On the row's own one-speaker statement, the candidate Jesus is excluded by the signal the row quotes." % G),
    "The write command the row gives for that candidate also stands outside chapters 1 to 3, at 14:13 and 21:5 (s02_measure.py item k, twelve verses, as the row lists them); who gives it there was not re-read by this lane. The refusal clause stands in two verses, 19:10 and 22:9 (item k), and the row itself notes the angel named at 22:8.",
    "W8-012 strongest_rejected_alternative names a third candidate: '" + Q("W8-012", "strongest_rejected_alternative", "reads the unnamed speaker of 19:9 as the voice from the throne") + "'. That candidate is neither of the two in device_notes nor a member of rule 7's closed list, so the speaker statement and the rival do not agree on who the candidates are.",
], reason="the label is a speaker ruling for the BOSS: 'the angel' on the self-naming and the refusal shared with 22:9, or 'contested' with another second candidate from the closed list; the red-letter sentence of device_notes follows from that ruling, so this lane can ground no single replacement")

# ---------- rows_checked ----------
GKC = "\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05"
RUN = re.compile("[" + GKC + "](?:[" + GKC + "\u2019,\u00B7\u0387;. ]*[" + GKC + "])?")
FAM = {k[:-6]: set((x, y) for x, y in v) for k, v in CSC.items() if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS")}
rps = set(PM["rp_paragraph_starts"])
sig = set(PM["sbl_variant_sites"].keys())


def vs(k):
    return "%d:%d" % k


def span_of(r):
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"])
    return ORDER[IDX[(int(m.group(1)), int(m.group(2)))]:IDX[(int(m.group(3)), int(m.group(4)))] + 1]


def nruns(r):
    n = 0
    for v in r.values():
        for s in ([v] if isinstance(v, str) else (v if isinstance(v, list) else [])):
            if isinstance(s, str):
                n += len(RUN.findall(s))
    return n


M = {
 "W8-001": {1: "Near side 16:21: the row cites the end of the hail report. Far side 17:1: a new arrival at the head of the verse with the DEURO_DEIXO invitation, an inventory pair at 17:1. Close 17:6/17:7: the seer's wonder ends 17:6 and a speech formula naming the angel opens 17:7 (s02 item c). Both seams are argued from both sides; no RP pilcrow stands from 17:1 to 17:7 and the row claims none.",
            2: "VISION at 17:6 is treated as row-internal (limit a of the device-onset rule: the woman is already in view); EN_PNEUMATI at 17:3 is cited as [WARRANT-onset:interior] and opens nothing (limit b).",
            3: "No hymn and no rule 7 span in 17:1-17:6. The angel's words of 17:1-17:2 follow the participle of saying at 17:1 (s02 item m); the seer narrates 17:3-17:6 in the first person, as the row says.",
            5: "Parent seam 16:21/17:1 is graded B in §5, so C12 does not bind; confidence medium with the 17:2/17:3 rival named and weighed.",
            7: "Finding L1F-W8-001: in the rival field a reading stands under MEASURED; the count it follows is confirmed (stem at 17:1, 17:2, 17:4 and 17:5 in the row)."},
 "W8-002": {1: "Onset 17:6/17:7: the wonder on the near side and a speech formula naming the angel at the head of 17:7; argued from both sides. Close 17:14/17:15: the row calls it a pause within one explanation; no rule 6 end signal stands at 17:14, the you-saw clause runs 17:8, 17:12, 17:15, 17:16, 17:18 across it, and the horns of 17:12 return at 17:16. Finding L1F-W8-003.",
            2: "The call for insight at 17:9 (the word stands at 17:9 only in this part, s02 item p) is treated as opening nothing, as §2 says of the hode sayings.",
            3: "Speech begins at 17:7 on its formula; the row says the angel speaks 17:7-17:14 and names no end signal at 17:14 because the speech goes on at 17:15.",
            5: "§6 gives 17:7-17:18 as its interpretation example and the row splits it at 17:14/17:15; medium_low with the merge rival named. Finding L1F-W8-002: the rival is turned down first on a verse count.",
            7: "The kings clause disclosure at 17:9/17:10 collates on both witnesses (s02 binding)."},
 "W8-003": {1: "Onset 17:14/17:15: only the renewed formula at the head of 17:15 (stripped form at 10:9, 17:15, 19:9 twice, 19:10, 21:5, 22:6, 22:9, 22:10, as the row lists) and the turn to the waters; the row says the speaker does not change. Close 17:18/18:1: the identification of the woman ends the speech and 18:1 has a first-person seeing verb with a new participant (VISION_META_TAUTA at 18:1; the row quotes the words without the family name). The close is a parent seam argued from both sides; the onset is the weak seam of finding L1F-W8-003.",
            2: "The row's sentence that the speech returns to the horns and the beast at 17:16 stands against its anchor that the account of the horns ends at 17:14 (horn stem at 17:3, 17:7, 17:12 and 17:16, s02 item p).",
            3: "The angel's speech ends at 17:18/18:1 on a narrative verb in the first person at 18:1, a rule 6 signal the row names.",
            5: "Last row of P29, ending on the parent seam at 17:18; medium_low with the merge rival kept live.",
            7: "The 17:17 disclosure collates on both witnesses (s02 binding)."},
 "W8-004": {1: "Onset 17:18/18:1: a completed speech on the near side; VISION_META_TAUTA at the head of 18:1 with a new participant (parent seam P29/P30, graded B). Close 18:3/18:4: the cry ends on its cause clause; 18:4 has a first-person hearing (AUDITION), another voice and an RP pilcrow (RP starts in this part: 18:4 and 18:21). Both seams are argued from both sides.",
            2: "VISION_META_TAUTA 18:1 and AUDITION 18:4 are named with their verses.",
            3: "The cry is introduced at 18:2 (participle of saying and verb of crying, s02 item m); its end at 18:3 is argued from the first-person narrative verb at 18:4, a rule 6 signal the row names.",
            5: "Confidence high: each seam has a formula at the head of the far-side verse with a change of speaker or participant, the close has the RP pilcrow, and the 18:1-18:8 rival is named. I do not find high stronger than that evidence; C12 does not bind (B grade).",
            7: "WEB 'Fallen, fallen is Babylon the great' is exact at web 18:2; the verb stands once in RP 18:2 and twice in SBLGNT 18:2 (s02 item d). Finding L1F-W8-004: 'a paragraph mark' in the rival field does not say which mark."},
 "W8-005": {1: "Onset 18:3/18:4: AUDITION at the head of 18:4, another voice and the RP pilcrow at 18:4; the cry's cause clause on the near side. Close 18:8/18:9: no speech formula at 18:9, and no change of person either: the last second-person verb is at 18:7 and the verbs of 18:8 and 18:9 are third-person futures (extract parse codes, REPORTED). The row leaves the voice's extent open. Finding L1F-W8-006.",
            2: "AUDITION is an evidence family; the row opens on it with a new speaker, as §2 allows. 18:4 is not in cal_no_onset, which is bound to the ten onset families; the rule's wording covers the row.",
            3: "Speech begins at 18:4 on the participle of saying; the change of addressee at 18:6 is treated as interior (rule 6). No rule 6 signal stands at 18:8 and the row says the extent is open, calling WEB's punctuation an editor's reading (WEB opens a quotation at 18:4 and prints no closing mark before the end of 18:20, s02 item l).",
            5: "§6 gives 18:4-18:8 as an audition example; medium_low. Finding L1F-W8-005: the 18:4-18:20 rival is turned down partly on a verse count.",
            7: "The 18:4 SBLGNT disclosure collates with its signs (s02 binding)."},
 "W8-006": {1: "Onset 18:8/18:9: the row rests it on a change of person that the bytes do not show (findings L1F-W8-007 and L1F-W8-008): 18:8 has no second-person form and both verses have third-person future verbs; 18:9 brings a new group as subject. Close 18:10/18:11: the WOE refrain and the one-hour clause end 18:10 and a second group is named at 18:11; argued from both sides.",
            2: "The one-hour phrase at 18:10, 18:17 and 18:19 (s02 item e) and standing far off at 18:10, 18:15 and 18:17 (item n) are as the rows say.",
            3: "The kings' cry is introduced at 18:10 (participle of saying) and ends with the verse; who speaks 18:9 is open, and the row says no speech formula marks a new speaker.",
            5: "A two-verse dirge row: §6 and the target divide the laments by their refrains, so the short row follows the strategy and not a verse count. medium_low with the one-lament-row rival and the 18:4-voice rival named.",
            7: "The 18:11 disclosure collates on both witnesses; the row has no SBLGNT sign verse and says so."},
 "W8-007": {1: "Onset 18:10/18:11: the refrain and one-hour clause on the near side, the second group named at 18:11. Close 18:16/18:17: the refrain stands at 18:16 but the cry's closing clause is the first sentence of 18:17; the row discloses the straddle and ends on the refrain verse.",
            2: "The three second-person singular pronouns of 18:14 are confirmed (s02 item f).",
            3: "The traders' cry is introduced at 18:16 (participle of saying) and runs into 18:17; the turn to the city at 18:14 is treated as interior. Who speaks 18:14 is not argued.",
            5: "medium_low; rivals 18:11-18:17 and 18:11-18:19 named. Finding L1F-W8-009: the 18:17 rival is turned down on the verse's 'larger part'.",
            7: "The 18:11 tense disclosure collates on both witnesses."},
 "W8-008": {1: "Onset 18:16/18:17: the refrain on the near side; the third group enters at the second sentence of 18:17. Close 18:20/18:21: a new participant with narrative verbs and an RP pilcrow at 18:21. Inside the row the third refrain stands at 18:19, and 18:20 changes addressee and calls for rejoicing with no speech formula.",
            2: "WOE 18:19 and the one-hour phrase at 18:17 and 18:19 are as the row says.",
            3: "The seafarers' cry is introduced at 18:18 and 18:19 and ends on the refrain and one-hour clause of 18:19. 18:20 has no introduction and the row says its speaker is not named.",
            5: "dirge for a row whose last verse is a call to rejoice; confidence low with both edges named as open. Finding L1F-W8-010: the one-verse rival at 18:20 is dismissed on a list that §6 calls expected and not prescribed.",
            7: "Finding L1F-W8-011: a reading stands under MEASURED; the count (the verb form in 18:20 and 19:2 only) is confirmed by sweep.py."},
 "W8-009": {1: "Onset 18:20/18:21: a new participant, narrative verbs and the RP pilcrow at 18:21. Close 18:24/19:1: a parent seam; 19:1 has a first-person hearing (VISION_META_TAUTA at 19:1; the row quotes the words). Both seams are argued from both sides.",
            2: "No inventory pair stands in 18:21-18:24. The address phrase with its time adverb stands three times in 18:22 and twice in 18:23 (s02 item h), as the row says.",
            3: "Speech begins at 18:21 on the participle of saying. For 18:23/18:24, which rule 6 names, both endings are stated with a signal each: the change from second to third person at 18:24 for the earlier, the new hearing at 19:1 for the later; the row takes the later.",
            5: "vision_report: 18:21 has no first-person seeing verb, but it is the nearest type in the §6 list and I raise no finding. medium_low with the 18:23 rival named.",
            7: "The 18:24 number disclosure collates on both witnesses."},
 "W8-010": {1: "Onset 18:24/19:1: a parent seam (B); VISION_META_TAUTA in its hearing form at the head of 19:1. Close 19:4/19:5: the elders' amen at 19:4, a response by another group (rule 6), and a narrative verb with a new subject at 19:5.",
            2: "ALLELUIA at 19:1, 19:3 and 19:4, AMEN at 19:4 and DOXOLOGY at 19:3 are inventory pairs; the row does not rest on the DOXOLOGY hit, which §2 calls a duration phrase outside 1:6, 5:13 and 7:12.",
            3: "Speech-introducing forms stand at 19:1, 19:3 and 19:4 (s02 item m). P31 opens on the hearing formula and not on the hymn (§2 ruling 3). The end signal, the amen of another group, is named.",
            5: "throne_scene, a type §6 places in P31. §7 calls 19:1-19:8 four turns in one scene; the row cuts at 19:4/19:5 on two rule 6 signals and names the one-scene rival. medium_low.",
            7: "WEB 'A second said' is exact at web 19:3; the 19:3 and 19:4 SBLGNT disclosures collate."},
 "W8-011": {1: "Onset 19:4/19:5: the amen response on the near side; a narrative verb with a new subject and a participle of saying at 19:5. Close 19:8/19:9: a speech formula turned to the seer at the head of 19:9.",
            2: "AUDITION and ALLELUIA at 19:6 and KAI_EDOTHE at 19:8 are inventory pairs; PANTOKRATOR_TITLE at 19:6 is an SBLGNT-only pair, as the row's signal says. KAI_EDOTHE is cited as the hymn's close, while the same verb at the head of 19:8 is the Greek signal for the earlier ending (finding L1F-W8-012).",
            3: "C2: the hymn row begins at a verse with a speech-introducing form (19:5) and names an end signal for 19:8/19:9. Two endings are declared, but for 19:7/19:8 the only ground named is WEB's closing quotation mark; no signal of the Greek is named. Finding L1F-W8-012.",
            5: "§6 allows a hymn row when its introduction verse opens it and a narrative verb follows it; both hold at 19:5 and 19:9. medium_low.",
            7: "The 19:5 case disclosure collates on both witnesses."},
 "W8-012": {1: "Onset 19:8/19:9: the gloss ends 19:8 and a speech formula at the head of 19:9 turns to the seer (limit d of the device-onset rule lets a beatitude verse open a row where a speech formula heads it, naming 19:9). Close 19:10/19:11: VISION at 19:11 with an RP pilcrow, a parent seam (B).",
            2: "BEATITUDE and GRAPSON at 19:9 are inventory pairs; the write command in twelve verses and the refusal clause at 19:10 and 22:9 are confirmed (s02 item k). The second formula inside 19:9 opens no row.",
            3: "A rule 7 span. The row writes 'contested (the angel or Jesus)' and quotes its signals, both of which collate (C3's form is met). The self-naming it quotes names Jesus in the third person and sends the worship to God, and nothing divides the three formulas, so the second candidate is not borne by the Greek; the rival field names a third candidate, the voice from the throne. Finding L1F-W8-013.",
            5: "audition; medium_low, as §7 expects for 19:9-19:10.",
            7: "No angel stem stands in 19:1-19:10 (s02 item j: 17:1, 17:7, 18:1, 18:21 in this part), as the row says."},
}
STEPS = {1: "1 the seam from both sides", 2: "2 devices", 3: "3 hymns, speech extent and speakers", 4: "4 series, transitions and proclamations", 5: "5 parents, typing and confidence", 6: "6 narrated order, reception and allusions", 7: "7 quotations and tiers"}
SERIES = ("SEAL", "TRUMPET", "BOWL", "WOE_DEPARTED", "LETTER_OPENING", "HEARING", "SIGN_OPHTHE")
rows_checked = []
for rid in sorted(ROWS):
    r = ROWS[rid]
    sp = span_of(r)
    ext = [ORDER[IDX[sp[0]] - 1]] + sp + [ORDER[IDX[sp[-1]] + 1]]
    hits = ["%s %s" % (fm, vs(k)) for k in ext for fm in sorted(FAM) if k in FAM[fm]]
    ser = [fm for fm in SERIES if any(k in FAM[fm] for k in sp)]
    assert not ser
    owed = [vs(k) for k in sp + [ext[-1]] if "Rev.%d.%d" % k in rps]
    sg = [vs(k) for k in sp if "Rev.%d.%d" % k in sig]
    woe = [vs(k) for k in sp if k in FAM["WOE"]]
    m = M[rid]
    c = [
        {"step": STEPS[1], "result": m[1]},
        {"step": STEPS[2], "result": "Inventory pairs in %s-%s and its two neighbour verses: %s. Every family the row names with a verse is a pair of that family (s02 DEVICES: no mismatch). %s" % (vs(sp[0]), vs(sp[-1]), "; ".join(hits) if hits else "none", m[2])},
        {"step": STEPS[3], "result": m[3]},
        {"step": STEPS[4], "result": "No SEAL, TRUMPET, BOWL, WOE_DEPARTED, SIGN_OPHTHE, LETTER_OPENING or HEARING pair stands in %s-%s (rev_device_inventory.json pairs), so no ordinal, register citation or proclamation edge is owed and the row gives none.%s" % (vs(sp[0]), vs(sp[-1]), (" The WOE pair at %s is a lament refrain, not a numbered woe of the §5 register, and the row treats it so." % ", ".join(woe)) if woe else "")},
        {"step": STEPS[5], "result": "Span %s-%s lies inside %s and straddles no parent seam (check_tiling GREEN, part validator GREEN); unit_type %s is in the §6 list; confidence %s. %s" % (vs(sp[0]), vs(sp[-1]), r["parent_collection"].split(" ")[0], r["unit_type"], r["confidence"], m[5])},
        {"step": STEPS[6], "result": "In %s-%s the row uses none of the order words of §8 rule 4, no school name and no other biblical book's name in any field (s02 register scan), and names figures by the text's words%s; no allusion is offered as evidence." % (vs(sp[0]), vs(sp[-1]), " (Jesus stands only as a rule 7 speaker label)" if rid == "W8-012" else "")},
        {"step": STEPS[7], "result": "%d Greek runs in the row, each an exact substring of the verse it cites (s02 binding; citation_sweep GREEN). RP starts owed at first verse, interior or the verse after: %s; SBLGNT sign verses in span: %s, matching the row. Every sentence of the three prose fields carries a tier word and both attribution lines are present. %s" % (nruns(r), (", ".join(owed) + ", disclosed by the row") if owed else "none", ", ".join(sg) if sg else "none", m[7])},
    ]
    rows_checked.append({"row_id": rid, "checks": c})

uflags = SUITE["universals"]["flags"]
print("UNIVERSALS FLAGS:", json.dumps([(x.get("path"), x.get("claim")) for x in uflags], ensure_ascii=False))
ALL = sorted(ROWS)
T1 = "17:1-19:10 Babylon and the 18:9-19 dirge; 19:11-20:15 the seven 'and I saw' visions and the recapitulation question"
T2 = "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers"
targets = [
    {"target": T1, "rows": ALL, "follows_disposition": True, "evidence": [
        "check_tiling.py --range Rev.17.1-Rev.19.10: 52 of 52 verses, 12 decisions, GREEN; _validate_writer_part_rev.py --part W8: tiling EXACT, verdict GREEN. W8-001 to W8-003 carry P29, W8-004 to W8-009 P30, W8-010 to W8-012 P31, and row edges stand on both internal parent seams (17:18/18:1 between W8-003 and W8-004; 18:24/19:1 between W8-009 and W8-010).",
        "The laments are three rows inside P30: W8-006 ends on the WOE refrain verse 18:10, W8-007 on the refrain verse 18:16, and W8-008 holds the refrain of 18:19 (rev_device_inventory.json WOE pairs 18:10, 18:16, 18:19). Two edges are imperfect on the verse face and both are disclosed by the rows: the traders' closing clause is the first sentence of 18:17, and 18:20, a call to rejoice with no speech formula, rides with the third lament (findings L1F-W8-009 and L1F-W8-010).",
        "Wording guard (§8 rule 4, C7): the s02 register scan finds none of sequel, flashback, recapitulation, parallel account, cycle or restart and no school name in any field of the 12 rows. W8-012 names VISION at 19:11 only as the verse after its close and says nothing of the run from 19:11, which is W9's.",
        "Findings on the target's rows that do not break the disposition: L1F-W8-005 (a verse count as a reason) and L1F-W8-006 to L1F-W8-008 (the person signal claimed at 18:8/18:9).",
    ]},
    {"target": T2, "rows": ["W8-001", "W8-010", "W8-011"], "follows_disposition": False, "evidence": [
        "Speech-introducing forms in RP (s02 item m): 19:1, 19:3, 19:4, 19:5 and 19:6. W8-010 (throne_scene) opens P31 at 19:1 on its hearing formula, VISION_META_TAUTA in the inventory, not on the hymn, and its end signal is the amen of another group at 19:4. W8-011 (hymn) begins at 19:5, a verse with a speech-introducing form, as C2 requires, and names an end signal at 19:8/19:9.",
        "W8-011 does not follow §8 rule 6 in full: it declares two possible endings (19:7/19:8 and 19:8/19:9) and names a signal of the Greek only for the later; the earlier rests on WEB's closing quotation mark (finding L1F-W8-012). That one row is why this answer is false; W8-001 and W8-010 follow the disposition.",
        "EN_PNEUMATI: s02 item o finds the phrase in the book at 1:10, 4:2, 17:3 and 21:10. W8-001 holds 17:3 inside 17:1-17:6, opens at 17:1 on DEURO_DEIXO, cites EN_PNEUMATI as [WARRANT-onset:interior] and declines the 17:2/17:3 split; the marker opens nothing and stands at no parent's first verse.",
    ]},
]
dn2 = ROWS["W8-002"]["device_notes"]
k_s = [m.group(0) for m in RUN.finditer(dn2) if dn2[m.end():].startswith(" (sbl:Rev.17.9)")]
k_r = [m.group(0) for m in RUN.finditer(dn2) if dn2[m.end():].startswith(" (rp:Rev.17.10)")]
KINGS = (len(k_s) == 1 and SBL[(17, 9)].rstrip().rstrip(".,;··").endswith(k_s[0]), len(k_r) == 1 and RP[(17, 10)].startswith(k_r[0]))
print("KINGS", KINGS, len(k_s), len(k_r))
dn2 = ROWS["W8-002"]["device_notes"]
k_s = [m.group(0) for m in RUN.finditer(dn2) if dn2[m.end():].startswith(" (sbl:Rev.17.9)")]
k_r = [m.group(0) for m in RUN.finditer(dn2) if dn2[m.end():].startswith(" (rp:Rev.17.10)")]
KINGS = (len(k_s) == 1 and SBL[(17, 9)].rstrip().rstrip(".,;\u00b7\u0387").endswith(k_s[0]), len(k_r) == 1 and RP[(17, 10)].startswith(k_r[0]))
print("KINGS", KINGS, len(k_s), len(k_r))
tool_runs = [
    {"tool": "sha256sum", "args": "BRIEF_L1F_W8.md and REVIEWER_CONTINUATION_CONTRACT.v1.md, each by exact path", "rc": 0, "result": "both digests equal the launch message's"},
    {"tool": "work/s01_setup.py", "args": "none", "rc": 0, "result": "26 of 26 pinned inputs matched their digests (work/pins.json); rows copied to work/W8_rows.jsonl, copy sha256 451afa3a...2481, 52265 bytes, 0 CR bytes, 12 rows"},
    {"tool": "check_tiling.py", "args": "work/W8_rows.jsonl --range Rev.17.1-Rev.19.10 (run from work/s02_measure.py)", "rc": 0, "result": "GREEN: verses_expected 52, verses_covered 52, decisions 12, problems 0"},
    {"tool": "citation_sweep.py", "args": "work/W8_rows.jsonl", "rc": 0, "result": "GREEN: rows 12, problems 0, nfd_degraded 0, sbl_sigla_stripped 0, zone_ref_warns 0, web_footnote_quote_warns 0"},
    {"tool": "check_marks.py", "args": "work/W8_rows.jsonl", "rc": 0, "result": "GREEN: rows_checked 12, rows_citing_marks 12, flags 0, warns 0"},
    {"tool": "_validate_writer_part_rev.py", "args": "work/W8_rows.jsonl --part W8", "rc": 0, "result": "GREEN: rows 12, assigned 52, covered 52, tiling EXACT, problems 0, warnings 0; confidence spread high 1, medium 1, medium_low 9, low 1"},
    {"tool": "run_validator_suite.py", "args": "work/W8_rows.jsonl (report written beside the copy in work/)", "rc": 0, "result": "hard_status GREEN, dead_members 0; triage_flags 175: universals FLAGS (%d denial claims: %s) and register FLAGS (170: governance_tooling 114, staged_file_stem 56, file and script names beside tier words). The eight other status members are GREEN and greek_normalize_dryrun reports ok=183 fixed=0 defects=0. The flags were read as questions; none is carried as a finding by itself." % (len(uflags), " | ".join(str(x.get("claim")) for x in uflags))},
    {"tool": "sweep.py", "args": "--greek %(ekrinen)s (the verb form sliced from rp:Rev.18.20)" % G, "rc": 0, "result": "byte 2, accent_stripped 2, skeleton 2; refs Rev.18.20, Rev.19.2"},
    {"tool": "work/s02_measure.py", "args": "none", "rc": 0, "result": "Greek binding: 171 runs in the 12 rows, 171 exact in the cited verse, 0 failures, 0 uncited. WEB quotations: 2, both exact. Device names: 0 mismatches against the inventory pairs. Marks: RP starts in 16:21-19:11 at 18:4, 18:21, 19:11; every RP and sign statement of the rows agrees with pmarks_Rev.json. The rows' m_w8.py counts re-measured (items a to l): all confirmed; items m to p are this lane's own measures."},
    {"tool": "work/s04_deliver.py", "args": "none", "rc": 0, "result": "built this file, work/items.jsonl (12 lines) and work/cursor.json; every quoted row fragment and strategy sentence asserted present in its source; every exact_correction asserted (old once in a string field, or equal to the whole list); Greek collation as recorded below. W8-002's verse-line claim at 17:9/17:10 measured here: its SBLGNT words end sbl 17:9 (%s) and its RP words open rp 17:10 (%s)." % KINGS},
    {"tool": "work/s03_detail.py", "args": "none", "rc": 0, "result": "suite flags listed by class; rp parse codes of 18:4-18:10 and 19:6-19:10 read from the word-study extract (296 rows, all tier REPORTED, src A:REV.csv); token indexes of 13 RP verse lines; first words of the 14 KAI_EDOTHE verses"},
]
doc = {
    "attempt_id": ATT, "execution_id": EXE, "book": "Rev", "lane": "L1F", "part": "W8", "model_ordered": "Fable",
    "rows_file": {"path": "Rev/writer_landed/W8/W8_rows.jsonl", "sha256": ROWS_SHA},
    "rows_reviewed": ALL, "findings": F, "rows_checked": rows_checked, "target_answers": targets, "tool_runs": tool_runs,
    "greek_collation": None, "summary": None,
    "unresolved_uncertainty": [
        {"what": "Whether 17:7-17:18 should be one row or two (finding L1F-W8-003).", "why_it_matters": "It decides whether P29 has three rows or two; this lens sees no rule 6 end signal at 17:14 but a merge is the BOSS's to order."},
        {"what": "Where 18:20 attaches and who speaks 18:9-18:20 (findings L1F-W8-006 to L1F-W8-008 and L1F-W8-010).", "why_it_matters": "The Greek gives no speech formula at 18:9 or 18:20 and the futures run on from 18:8; the rows' seams follow the strategy's refrain division, which this lane did not re-argue."},
        {"what": "The speaker label of 19:9-19:10 (finding L1F-W8-013).", "why_it_matters": "It governs the rule 7 statement and the red-letter sentence; this lane shows the Jesus candidate is not borne by the quoted signal but does not choose the label."},
        {"what": "The person and mood labels cited are the layer's parse codes (tier REPORTED, src A:REV.csv), not this lane's own morphology; what each signal means is INFERRED.", "why_it_matters": "Findings L1F-W8-006, -007, -008, -012 and -013 rest on those labels."},
        {"what": "m_w8.py, the writer's script, is not pinned to this lane; its counts were re-measured by work/s02_measure.py, not read.", "why_it_matters": "The rows' MEASURED claims are confirmed as to their numbers, not as to how the writer obtained them."},
        {"what": "The other KAI_EDOTHE verses were read only at their first five words, and the speakers of the write command at 14:13 and 21:5 were not re-read.", "why_it_matters": "Finding L1F-W8-012 cites where the formula heads a verse, not how each of those verses is voiced; finding L1F-W8-013 cites where the command stands, not who gives it."},
        {"what": "Greek byte and grammar questions outside a form claim were left to the original-language lens (for example the label 'negated futures' in W8-009 and the witness readings disclosed in device_notes).", "why_it_matters": "This lens checked that every Greek run collates; it did not judge the grammatical labels the rows give them."},
    ],
    "e19_selfreport": "I ran no listing, no glob, no existence check and no recursive search. Every Read, every file my scripts opened and every tool argument named one exact file path given in the brief, or a file of my own under OUT. I opened no transcript, no .output file and no compaction summary.",
    "limit": "one lens; candidate-only, non-authorizing research review",
}
bt = {"byte": 0, "row": 0, "tier": 0, "wording": 0}
for x in F:
    bt[x["tier"]] += 1
doc["summary"] = {"defects": sum(1 for x in F if x["kind"] == "DEFECT"), "concerns": sum(1 for x in F if x["kind"] == "CONCERN"), "by_tier": bt}


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, list):
        for x in o:
            yield from strings(x)
    elif isinstance(o, dict):
        for x in o.values():
            yield from strings(x)


runs = [m.group(0) for s in strings(doc) for m in RUN.finditer(s)]
miss = [g for g in runs if not any(g in t for t in RP.values()) and not any(g in t for t in SBL.values())]
print("GREEK RUNS", len(runs), "MISSING", miss)
if miss:
    sys.exit(3)
doc["greek_collation"] = {"strings_checked": len(runs), "all_found": True, "method": "work/s04_deliver.py: every Greek-script run in every string of this deliverable tested as an exact substring of a verse line of Rev_rp.txt or, failing that, Rev_sbl.txt (signs kept); each run was sliced by token index from Rev_rp.txt or copied by offset from a row field, never typed"}
for x in F:
    assert (x["exact_correction"] is None) == ("no_correction_reason" in x)
    assert x["evidence"]
assert len(rows_checked) == 12 and all(len(x["checks"]) == 7 for x in rows_checked)
out = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in out
with open(OUT + "\\lens_L1F_W8.json", "wb") as f:
    f.write(out)
lines = []
for rc_ in rows_checked:
    rec = {"schema": "l1f_item.v1", "reviewer_id": "L1F", "execution_id": EXE, "rows_file_sha256": ROWS_SHA, "row_id": rc_["row_id"], "checks": rc_["checks"], "findings": [x for x in F if x["row_id"] == rc_["row_id"]], "accepted": False}
    lines.append(json.dumps(rec, ensure_ascii=False))
with open(WORK + "\\items.jsonl", "wb") as f:
    f.write(("\n".join(lines) + "\n").encode("utf-8"))
with open(WORK + "\\cursor.json", "wb") as f:
    f.write((json.dumps({"next": "DONE", "saved": len(lines)}) + "\n").encode("utf-8"))
json.loads(out.decode("utf-8"))
print("WROTE", len(out), "bytes; sha256", hashlib.sha256(out).hexdigest())
print("SUMMARY", json.dumps(doc["summary"]), "findings", [(x["id"], x["row_id"], x["kind"], x["tier"], x["exact_correction"] is not None) for x in F])
print("NEW7:", new7)
