"""gen_rows.py: builds part W9's candidate rows (rev_writer_W9_a1#e1). Every Greek string is sliced by token index
from Rev_rp.txt or Rev_sbl.txt through rev_lib.load_witnesses(); no Greek is typed in this file. Writes one file, the
path given as argv[1] (a private copy in OUT/work)."""
import json
import re
import sys

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as R  # noqa: E402

W = R.load_witnesses()
INV = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
ATTR_G, ATTR_E = INV["attribution"]["greek"], INV["attribution"]["english"]
DEPS = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
DEP = {tuple(int(n) for n in d["ref"].split(".")[1:]): d["disclosure_line"] for d in DEPS["departure_list"]}
PUNCT = ",.\u00b7;\u0387"
LQ, RQ = "\u201c", "\u201d"


def sl(wit, c, v, i, j):
    t = W[wit][(c, v)]
    sp = [(m.start(), m.end()) for m in re.finditer(r"\S+", t)]
    s = t[sp[i][0]:sp[j - 1][1]].rstrip(PUNCT)
    assert s and s in t, (wit, c, v, i, j)
    assert ". " not in s and ";" not in s, (wit, c, v, i, j, s)
    TRACE.append("%s %d:%d %d-%d %s" % (wit, c, v, i, j, s))
    return s


TRACE = []


def q(s):
    return LQ + s + RQ


def rq(c, v, i, j):
    return "%s (rp:Rev.%d.%d)" % (q(sl("rp", c, v, i, j)), c, v)


def sq(c, v, i, j):
    return "%s (sbl:Rev.%d.%d)" % (q(sl("sbl", c, v, i, j)), c, v)


def Rs(c, v, i, j):
    return q(sl("rp", c, v, i, j))


TAIL = ATTR_G + ". " + ATTR_E + "."
PIL = "recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED)."
INFORM1 = "The pilcrow informs and decides nothing (INFERRED)."
INFORM2 = "The pilcrows inform and decide nothing (INFERRED)."


def signs(lst):
    return "SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: %s (EXTRACTED)." % ", ".join(lst)


def diffs(lst):
    if len(lst) == 1:
        return "RP and SBLGNT wording differs at %s, from pmarks_Rev.json rp_sbl_differences (EXTRACTED)." % lst[0]
    return "RP and SBLGNT wording differs at %s and %s, from pmarks_Rev.json rp_sbl_differences (EXTRACTED)." % (
        ", ".join(lst[:-1]), lst[-1])


def reads(cv, sbl, rp=None):
    if rp:
        return "At %s SBLGNT reads %s where RP reads %s, sliced from Rev_sbl.txt and Rev_rp.txt (EXTRACTED)." % (cv, sbl, rp)
    return "At %s SBLGNT reads %s, sliced from Rev_sbl.txt (EXTRACTED)." % (cv, sbl)


def run_reg(cvs):
    return ("This row holds %s, %s of the kai eidon run in the series register of book_strategy_Rev.md, a list of "
            "formula verses and not a numbered series (EXTRACTED)." % (cvs, "verses" if " and " in cvs else "a verse"))


ROWS = []

# ---------------------------------------------------------------- W9-001  19:11-19:16  P32
ROWS.append(dict(
    span="Rev.19.11-Rev.19.16", parent="P32 (The rider on the white horse)", unit="vision_report", conf="medium",
    frontier=False, wj=False,
    lit="apocalyptic vision report: the rider and his names described",
    rationale=" ".join([
        f"Onset, near side: 19:11 opens with the VISION formula {rq(19,11,0,5)} and the KAI_IDOU formula {rq(19,11,5,9)}, both listed for 19:11 in rev_device_inventory.json (EXTRACTED).",
        f"A new participant stands in the same verse, {rq(19,11,9,14)}, and he is the subject of the description that runs to 19:16 (INFERRED).",
        f"Onset, far side: 19:10 ends the scene of refused worship on {rq(19,10,34,38)}, and the speech there has no continuation in 19:11, where the seer's own verb of seeing, {rq(19,11,1,2)}, is a narrative verb that ends it (INFERRED).",
        "The parent seam 19:10/19:11 is graded B in book_strategy_Rev.md (EXTRACTED).",
        f"Close, near side: 19:16 ends the description on a written name, {rq(19,16,10,17)}, the closing instance of naming words that run through the unit, {rq(19,11,14,18)}, {rq(19,12,17,22)} and {rq(19,13,5,10)}, measured by measure_w9.py as the name stem in 19:12, 19:13 and 19:16 and the call stem in 19:11 and 19:13 (MEASURED).",
        f"In the unit the verbs whose subject is the rider are present or future in form, {rq(19,11,21,24)}, {rq(19,15,17,18)} and {rq(19,15,24,25)}, a reading of the bytes (INFERRED).",
        f"Close, far side: 19:17 opens with the VISION formula {rq(19,17,0,2)} and a new participant, {rq(19,17,2,7)}, who cries out to the birds (INFERRED).",
        "Confidence is medium and not high because the seated stem stands in 19:11, 19:18, 19:19 and 19:21, and in 19:19 and 19:21 it names the rider on the horse, measured by measure_w9.py (MEASURED).",
        "The parent read as one unit therefore stays a live rival (INFERRED).",
    ]),
    refs=[
        f"rp:Rev.19.11 [WARRANT-onset:near] VISION formula at the head of the verse, {Rs(19,11,0,2)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        f"rp:Rev.19.11 [WARRANT-onset:near] a new participant, the rider, {Rs(19,11,9,14)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.19.10 [WARRANT-onset:far] the speech of refused worship closes on {Rs(19,10,34,38)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.19.16 [WARRANT-close:near] the description closes on the written name {Rs(19,16,12,17)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.19.17 [WARRANT-close:far] VISION formula {Rs(19,17,0,2)} with a new participant, {Rs(19,17,2,7)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        "rp:Rev.19.11-Rev.19.16 [DISCLOSURE-note] the span described: the rider, his names, his armies and his sword, read in Rev_rp.txt (INFERRED).",
        "rp:Rev.19.17-Rev.19.21 [WARRANT-rival:merge] 19.16/19.17 the parent as one row, the rider recurring at 19:19 and 19:21, measured by measure_w9.py (MEASURED).",
    ],
    sra=" ".join([
        f"The parent 19:11-19:21 as one row: the rider of 19:11 is named in 19:19 as {rq(19,19,16,22)} and in 19:21, and the sword {rq(19,15,1,5)} recurs as {rq(19,21,12,18)}, measured by measure_w9.py as the mouth stem in 19:15 and 19:21 (MEASURED).",
        f"Rejected because 19:17 carries the VISION formula and a new participant, and the speech it introduces with {rq(19,17,11,12)} turns to new addressees, the birds (INFERRED).",
        "A three-row reading that also cuts at 19:18/19:19 is weighed in the next span of this parent (INFERRED).",
    ]),
    notes=" ".join([
        signs(["19:11", "19:12", "19:13", "19:14", "19:15"]),
        diffs(["19:11", "19:12", "19:13", "19:14", "19:15"]),
        reads("19:11", sq(19,11,0,5), rq(19,11,0,5)),
        reads("19:11", sq(19,11,14,18), rq(19,11,14,18)),
        reads("19:12", sq(19,12,13,16), rq(19,12,13,19)),
        reads("19:13", sq(19,13,5,10), rq(19,13,5,10)),
        "RP pilcrow at 19:11, " + PIL,
        "RP pilcrow at 19:17, the verse after the row, " + PIL,
        INFORM2,
        run_reg("19:11"),
        TAIL,
    ]),
    oss=["VISION at 19:11 (kai eidon), rev_device_inventory.json", "KAI_IDOU at 19:11", "VISION at 19:17, across the close",
         "RP pilcrow at 19:11", "RP pilcrow at 19:17"],
))

# ---------------------------------------------------------------- W9-002  19:17-19:21  P32
ROWS.append(dict(
    span="Rev.19.17-Rev.19.21", parent="P32 (The rider on the white horse)", unit="vision_report", conf="medium_low",
    frontier=True, wj=False,
    lit="apocalyptic vision report: the summons to the birds and the battle",
    rationale=" ".join([
        f"Onset, near side: 19:17 opens with the VISION formula {rq(19,17,0,2)} and a new participant, {rq(19,17,2,7)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        f"In the same verse a speech begins with {rq(19,17,7,12)}, addressed to {rq(19,17,13,19)}, and its summons is {rq(19,17,19,21)} (INFERRED).",
        f"Onset, far side: 19:16 closes the description of the rider on {rq(19,16,12,17)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"Interior: 19:19 opens with the VISION formula {rq(19,19,0,4)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        f"It is read as row-internal because the armies it shows, {rq(19,19,13,16)}, answer the summons {rq(19,17,20,21)}, and the gather stems stand in 19:17, 19:19 and 20:8, measured by measure_w9.py (MEASURED).",
        f"Close, near side: 19:21 ends on {rq(19,21,18,27)}, which answers {rq(19,18,0,4)}, for the flesh stem stands in 19:18 and 19:21 and the bird stem in 19:17 and 19:21, measured by measure_w9.py (MEASURED).",
        f"Inside the close, 19:20 narrates the seizure of {rq(19,20,2,4)} and of {rq(19,20,5,9)}, and then {rq(19,20,30,39)} (INFERRED).",
        f"Close, far side: 20:1 opens with the VISION formula and a new participant, {rq(20,1,0,7)}, who holds {rq(20,1,7,11)}, sliced from Rev_rp.txt (EXTRACTED).",
        "The parent seam 19:21/20:1 is graded C in book_strategy_Rev.md with a recorded rival: no parent seam at 19:21/20:1, and 19:19-20:10 as one run (EXTRACTED).",
        "Confidence is held below medium, as book_strategy_Rev.md expects for the rows on both sides of 19:21/20:1 (EXTRACTED).",
    ]),
    refs=[
        f"rp:Rev.19.17 [WARRANT-onset:near] VISION formula {Rs(19,17,0,2)} with a new participant, {Rs(19,17,2,7)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        f"rp:Rev.19.16 [WARRANT-onset:far] the description of the rider closes on {Rs(19,16,12,17)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.19.19 [DISCLOSURE-device] VISION formula {Rs(19,19,0,4)} inside the row, read as row-internal in Rev_rp.txt (INFERRED).",
        f"rp:Rev.19.18 [DISCLOSURE-note] the summons {Rs(19,18,0,4)} that the close answers, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.19.20 [DISCLOSURE-note] the seizure and the casting of the two, {Rs(19,20,30,39)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.19.21 [WARRANT-close:near] the birds filled with flesh, {Rs(19,21,18,27)}, answer the summons, measured by measure_w9.py (MEASURED).",
        f"rp:Rev.20.1 [WARRANT-close:far] VISION formula with a new participant, {Rs(20,1,0,7)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        "rp:Rev.20.1-Rev.20.10 [WARRANT-rival:merge] 19.21/20.1 the recorded rival in book_strategy_Rev.md, 19:19-20:10 as one run (EXTRACTED).",
    ],
    sra=" ".join([
        f"Two rows, 19:17-19:18 and 19:19-19:21, cut at the VISION formula {rq(19,19,0,4)} with its new participants, {rq(19,19,4,9)}, sliced from Rev_rp.txt (EXTRACTED).",
        "Rejected because the summons of 19:17-19:18 is answered inside 19:19-19:21, in the armies gathered at 19:19 and the birds filled at 19:21, so the cut would part a summons from its answer (INFERRED).",
        "The recorded rival at the close, 19:19-20:10 as one run, is in book_strategy_Rev.md (EXTRACTED).",
        "It is not taken because 20:1 brings a participant new to 19:11-19:21 with the VISION formula, and the seam is held as a parent seam with confidence below medium rather than erased (INFERRED).",
    ]),
    notes=" ".join([
        signs(["19:17", "19:18", "19:19", "19:20"]),
        diffs(["19:17", "19:18", "19:19", "19:20"]),
        reads("19:17", sq(19,17,0,4) + " and " + sq(19,17,8,13)),
        reads("19:19", sq(19,19,13,17), rq(19,19,13,16)),
        reads("19:20", sq(19,20,5,9), rq(19,20,5,9)),
        "RP pilcrow at 19:17, " + PIL,
        "RP pilcrow at 19:19, inside the row, " + PIL,
        "no RP pilcrow at 20:1, the verse after the row and the head of chapter 20, recorded in pmarks_Rev.json, and nothing is concluded from that absence (EXTRACTED).",
        INFORM2,
        run_reg("19:17 and 19:19"),
        TAIL,
    ]),
    oss=["VISION at 19:17 (kai eidon), rev_device_inventory.json", "VISION at 19:19, row-internal",
         "VISION at 20:1, across the close", "RP pilcrow at 19:17", "RP pilcrow at 19:19"],
))

# ---------------------------------------------------------------- W9-003  20:1-20:3  P33
ROWS.append(dict(
    span="Rev.20.1-Rev.20.3", parent="P33 (The thousand years)", unit="vision_report", conf="medium_low",
    frontier=True, wj=False,
    lit="apocalyptic vision report: the dragon seized and bound",
    rationale=" ".join([
        f"Onset, near side: 20:1 opens with the VISION formula and a new participant, {rq(20,1,0,7)}, who holds {rq(20,1,7,11)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        f"Onset, far side: 19:21 closes the scene of the summons on {rq(19,21,18,27)}, sliced from Rev_rp.txt (EXTRACTED).",
        "The parent seam 19:21/20:1 is graded C in book_strategy_Rev.md with a recorded rival: no parent seam at 19:21/20:1, and 19:19-20:10 as one run (EXTRACTED).",
        "The rival rests on stem sweeps of measure_w9.py: the stem for the false prophet in 19:20 and 20:10, the beast stem in 19:19, 19:20, 20:4 and 20:10, and the stems for the dragon, devil and Satan in 20:2, 20:7 and 20:10 (MEASURED).",
        "For the rival, the same formula stands at 19:17, 19:19, 20:4 and 20:12, where no parent opens in the parent table of book_strategy_Rev.md (EXTRACTED).",
        "Against the rival, the participant of 20:1 is new to 19:11-19:21, and so is the abyss's key he holds (INFERRED).",
        f"Inside the row the angel's one act runs from {rq(20,2,0,4)} through {rq(20,2,19,24)} to the sealing of the abyss in 20:3 (INFERRED).",
        f"Close, near side: 20:3 ends on the text's own time words, {rq(20,3,18,22)} and {rq(20,3,23,31)}, quoted and not paraphrased, sliced from Rev_rp.txt (EXTRACTED).",
        f"Close, far side: 20:4 opens with the VISION formula {rq(20,4,0,3)} and new participants, {rq(20,4,3,7)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        "Confidence is held below medium, as book_strategy_Rev.md expects for the rows on both sides of 19:21/20:1 (EXTRACTED).",
    ]),
    refs=[
        f"rp:Rev.20.1 [WARRANT-onset:near] VISION formula with a new participant, {Rs(20,1,0,7)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        f"rp:Rev.19.21 [WARRANT-onset:far] the scene of the summons closes on {Rs(19,21,18,27)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.20.2 [DISCLOSURE-note] the dragon seized and bound, {Rs(20,2,0,4)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.20.3 [WARRANT-close:near] the text's own time words close the act of binding, {Rs(20,3,18,22)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.20.4 [WARRANT-close:far] VISION formula with new participants, {Rs(20,4,0,3)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        "rp:Rev.19.19-Rev.19.21 [WARRANT-rival:merge] 19.21/20.1 the recorded rival in book_strategy_Rev.md, 19:19-20:10 as one run (EXTRACTED).",
        "rp:Rev.19.11-Rev.19.18 [DISCLOSURE-note] the parent whose participants the recorded rival carries on, read in book_strategy_Rev.md (EXTRACTED).",
        "rp:Rev.20.5-Rev.20.10 [DISCLOSURE-note] the thousand-years phrase and the stems of the recorded rival, measured by measure_w9.py (MEASURED).",
    ],
    sra=" ".join([
        "The recorded rival in book_strategy_Rev.md is no parent seam at 19:21/20:1, with 19:19-20:10 as one run (EXTRACTED).",
        f"Its ground is the clause {rq(20,10,14,21)}, which names the two of 19:20 in the place where the devil is cast (INFERRED).",
        "It is not taken because 20:1 opens with the VISION formula and a participant new to 19:11-19:21, and the seam is held as a parent seam with confidence below medium rather than erased (INFERRED).",
        "A second rival joins 20:1-20:3 to 20:4-20:6, since the thousand-years phrase stands in 20:2, 20:3, 20:4, 20:5, 20:6 and 20:7, measured by measure_w9.py (MEASURED).",
        f"The clause {rq(20,3,18,22)} recurs in 20:5 as {rq(20,5,7,12)}, sliced from Rev_rp.txt (EXTRACTED).",
        "It is not taken because 20:4 opens with the VISION formula and participants new to 20:1-20:3, the thrones and the souls (INFERRED).",
    ]),
    notes=" ".join([
        signs(["20:2", "20:3"]),
        diffs(["20:2", "20:3"]),
        reads("20:2", sq(20,2,4,14), rq(20,2,4,19)),
        reads("20:3", sq(20,3,23,30), rq(20,3,23,31)),
        "no RP pilcrow at 20:1, the head of chapter 20, recorded in pmarks_Rev.json, and nothing is concluded from that absence (EXTRACTED).",
        "RP pilcrow at 20:4, the verse after the row, " + PIL,
        INFORM1,
        run_reg("20:1"),
        "The thousand-years words of 20:2 and 20:3 are the text's own time words, quoted and not paraphrased into an order of events (INFERRED).",
        TAIL,
    ]),
    oss=["VISION at 20:1 (kai eidon), rev_device_inventory.json", "VISION at 20:4, across the close", "RP pilcrow at 20:4"],
))

# ---------------------------------------------------------------- W9-004  20:4-20:6  P33
ROWS.append(dict(
    span="Rev.20.4-Rev.20.6", parent="P33 (The thousand years)", unit="vision_report", conf="medium",
    frontier=False, wj=False,
    lit="apocalyptic vision report: thrones, souls and a beatitude",
    rationale=" ".join([
        f"Onset, near side: 20:4 opens with the VISION formula {rq(20,4,0,3)} and new participants, {rq(20,4,3,7)} and {rq(20,4,11,16)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        "RP pilcrow at 20:4, recorded in pmarks_Rev.json, informs the onset and decides nothing (EXTRACTED).",
        f"Onset, far side: 20:3 closes the binding on the text's own time words, {rq(20,3,23,31)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"Inside the row, 20:5 sets the other dead apart with {rq(20,5,7,12)} and names {rq(20,5,12,17)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"Close, near side: 20:6 closes with a beatitude, {rq(20,6,0,11)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"The same verse ends on the reign in the text's words, {rq(20,6,27,33)}, sliced from Rev_rp.txt (EXTRACTED).",
        "The beatitude opens no row here, since no speech formula heads its verse (INFERRED).",
        f"Close, far side: 20:7 opens with a temporal clause in the text's words, {rq(20,7,0,6)}, and a new subject, {rq(20,7,6,13)}, sliced from Rev_rp.txt (EXTRACTED).",
        "RP pilcrow at 20:7, recorded in pmarks_Rev.json, informs the close and decides nothing (EXTRACTED).",
        f"The verbs of the far side are future in form, {rq(20,7,6,7)} and {rq(20,8,0,2)}, beside the aorists of the onset, {rq(20,4,49,53)}, a reading of the bytes (INFERRED).",
        "Confidence is medium: both edges carry the VISION formula or a temporal clause with a change of participant, while the thousand-years phrase links the row to both neighbours (INFERRED).",
    ]),
    refs=[
        f"rp:Rev.20.4 [WARRANT-onset:near] VISION formula with new participants, {Rs(20,4,0,3)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        f"rp:Rev.20.3 [WARRANT-onset:far] the binding closes on the text's own time words, {Rs(20,3,23,31)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.20.5 [DISCLOSURE-note] the completion clause inside the row, {Rs(20,5,7,12)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.20.6 [WARRANT-close:near] the reign phrase {Rs(20,6,27,33)} after the BEATITUDE of the verse, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.20.7 [WARRANT-close:far] a temporal clause with a new subject, {Rs(20,7,0,6)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.20.8 [DISCLOSURE-note] a future verb across the close, {Rs(20,8,0,2)}, read in Rev_rp.txt (INFERRED).",
        "rp:Rev.20.1-Rev.20.3 [WARRANT-rival:merge] 20.3/20.4 one row 20:1-20:6 on the thousand-years phrase, measured by measure_w9.py (MEASURED).",
    ],
    sra=" ".join([
        "One row 20:1-20:6, joining the binding to the thrones because the thousand-years phrase stands in 20:2, 20:3, 20:4, 20:5 and 20:6, measured by measure_w9.py (MEASURED).",
        f"The clause {rq(20,3,18,22)} recurs in 20:5 as {rq(20,5,7,12)}, sliced from Rev_rp.txt (EXTRACTED).",
        "Rejected because 20:4 opens with the VISION formula and with participants new to 20:1-20:3, the thrones and the souls (INFERRED).",
    ]),
    notes=" ".join([
        signs(["20:4", "20:5", "20:6"]),
        diffs(["20:4", "20:5"]),
        "20:6 is an SBLGNT sign verse without an RP and SBLGNT wording difference, a variant site whose content is UNAVAILABLE because no apparatus is staged (UNAVAILABLE).",
        reads("20:4", sq(20,4,53,58), rq(20,4,53,59)),
        reads("20:3", sq(20,3,23,30), rq(20,3,23,31)),
        "RP pilcrow at 20:4, " + PIL,
        "RP pilcrow at 20:7, the verse after the row, " + PIL,
        INFORM2,
        run_reg("20:4"),
        "BEATITUDE stands at 20:6 in rev_device_inventory.json, inside the row (EXTRACTED).",
        TAIL,
    ]),
    oss=["VISION at 20:4 (kai eidon), rev_device_inventory.json", "BEATITUDE at 20:6, interior", "RP pilcrow at 20:4",
         "RP pilcrow at 20:7"],
))

# ---------------------------------------------------------------- W9-005  20:7-20:10  P33
ROWS.append(dict(
    span="Rev.20.7-Rev.20.10", parent="P33 (The thousand years)", unit="vision_report", conf="medium",
    frontier=False, wj=False,
    lit="apocalyptic vision report: the release and the war, in future and aorist verbs",
    rationale=" ".join([
        f"Onset, near side: 20:7 opens with a temporal clause in the text's words, {rq(20,7,0,6)}, and a new subject, {rq(20,7,6,13)}, sliced from Rev_rp.txt (EXTRACTED).",
        "RP pilcrow at 20:7, recorded in pmarks_Rev.json, informs the onset and decides nothing (EXTRACTED).",
        "No device family of rev_device_inventory.json has a pair at 20:7 (EXTRACTED).",
        f"The onset therefore rests on the clause, the new subject and the change to future verbs, {rq(20,7,6,7)} and {rq(20,8,0,2)}, a reading of the bytes (INFERRED).",
        f"Onset, far side: 20:6 closes the thrones scene on the reign phrase {rq(20,6,27,33)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"Inside the row, 20:9 turns to aorist narrative, {rq(20,9,0,2)}, and ends the war in the text's words, {rq(20,9,18,24)}, a reading of the bytes (INFERRED).",
        f"Close, near side: 20:10 casts the devil into the lake, {rq(20,10,0,14)}, and names the two of 19:20 with him, {rq(20,10,14,21)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"It ends with the duration phrase {rq(20,10,26,31)}, a member of the DOXOLOGY family in rev_device_inventory.json (EXTRACTED).",
        "Here the phrase is a duration and closes nothing by itself, and book_strategy_Rev.md grades the seam 20:10/20:11 B, recording that the family hit at 20:10 is not a doxology (EXTRACTED).",
        f"Close, far side: 20:11 opens with the VISION formula and a new participant, {rq(20,11,0,5)} and {rq(20,11,5,10)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        "Confidence is medium: both edges carry a change of subject, while the thousand-years phrase of 20:7 links the onset to 20:4-20:6 (INFERRED).",
    ]),
    refs=[
        f"rp:Rev.20.7 [WARRANT-onset:near] a temporal clause with a new subject, {Rs(20,7,0,6)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.20.6 [WARRANT-onset:far] the reign phrase closes the thrones scene, {Rs(20,6,27,33)}, sliced from Rev_rp.txt (EXTRACTED).",
        "rp:Rev.20.8-Rev.20.9 [DISCLOSURE-note] future verbs in 20:8 and aorists in 20:9, a reading of Rev_rp.txt (INFERRED).",
        f"rp:Rev.20.10 [WARRANT-close:near] the devil cast into the lake, {Rs(20,10,0,7)}, with the DOXOLOGY member as a duration phrase, rev_device_inventory.json (EXTRACTED).",
        f"rp:Rev.20.11 [WARRANT-close:far] VISION formula with a new participant, {Rs(20,11,0,5)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        "rp:Rev.20.4-Rev.20.6 [WARRANT-rival:merge] 20.6/20.7 one row 20:4-20:10 on the completion clause, read in Rev_rp.txt (EXTRACTED).",
        "rp:Rev.20.1-Rev.20.5 [DISCLOSURE-note] the completion clause of 20:3 and 20:5 that 20:7 takes up, and the seam 19:21/20:1 weighed in the rows on either side of it, read in Rev_rp.txt and book_strategy_Rev.md (EXTRACTED).",
        "rp:Rev.19.17-Rev.19.21 [DISCLOSURE-note] the gather stems and the two of 19:20, cited for the recorded rival, measured by measure_w9.py (MEASURED).",
    ],
    sra=" ".join([
        f"One row 20:4-20:10, with the completion clause of 20:3 and 20:5 taken up by 20:7 in {rq(20,7,0,6)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"Rejected because 20:7 brings a new subject, {rq(20,7,6,9)}, and a change from the aorists of 20:4 to future verbs, a reading of the bytes (INFERRED).",
        "A second rival is the recorded one of book_strategy_Rev.md, 19:19-20:10 as one run, which this row's close at 20:10 would end (EXTRACTED).",
        f"Its wording support is the war gathering of 20:8, {rq(20,8,17,22)}, and the gather stems in 19:17, 19:19 and 20:8, measured by measure_w9.py (MEASURED).",
        "It is not taken here because the parent seam 19:21/20:1 lies outside this row and is weighed in the rows on either side of it (INFERRED).",
    ]),
    notes=" ".join([
        signs(["20:8", "20:9"]),
        diffs(["20:8", "20:9"]),
        reads("20:8", sq(20,8,12,16), rq(20,8,12,17)),
        reads("20:9", sq(20,9,18,24), rq(20,9,18,27)),
        reads("20:11", sq(20,11,6,10), rq(20,11,6,10)),
        "RP pilcrow at 20:7, " + PIL,
        "RP pilcrow at 20:11, the verse after the row, " + PIL,
        INFORM2,
        "DOXOLOGY stands at 20:10 in rev_device_inventory.json through its duration-phrase member (EXTRACTED).",
        "The text's own time words are quoted and not paraphrased into an order of events (INFERRED).",
        TAIL,
    ]),
    oss=["DOXOLOGY at 20:10, duration phrase, rev_device_inventory.json", "VISION at 20:11, across the close",
         "RP pilcrow at 20:7", "RP pilcrow at 20:11"],
))

# ---------------------------------------------------------------- W9-006  20:11-20:15  P34
ROWS.append(dict(
    span="Rev.20.11-Rev.20.15", parent="P34 (The great white throne)", unit="vision_report", conf="medium",
    frontier=False, wj=False,
    lit="apocalyptic vision report: judgment before the throne",
    rationale=" ".join([
        f"Onset, near side: 20:11 opens with the VISION formula and a new participant, {rq(20,11,0,5)} and {rq(20,11,5,10)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        "RP pilcrow at 20:11, recorded in pmarks_Rev.json, informs the onset and decides nothing (EXTRACTED).",
        f"Onset, far side: 20:10 ends on the duration phrase {rq(20,10,26,31)}, a DOXOLOGY member in rev_device_inventory.json that closes nothing by itself here, and book_strategy_Rev.md grades the seam 20:10/20:11 B, recording that the family hit at 20:10 is not a doxology (EXTRACTED).",
        "The devil of 20:10 and the two named with him have no part in 20:11-20:15, measured by measure_w9.py through the beast, false-prophet and devil stems (MEASURED).",
        f"Interior: 20:12 opens with the VISION formula {rq(20,12,0,4)}, which book_strategy_Rev.md names as a row-internal instance because the participants of the scene continue (EXTRACTED).",
        f"The throne of 20:11 stands in 20:12 as {rq(20,12,9,13)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"The judging is told with the same verb in 20:12 and 20:13, {rq(20,12,24,28)} and {rq(20,13,21,24)}, measured by measure_w9.py (MEASURED).",
        f"Close, near side: 20:14 and 20:15 end on the lake, {rq(20,14,12,22)} and {rq(20,15,11,17)}, sliced from Rev_rp.txt (EXTRACTED).",
        "The lake stem stands in 19:20, 20:10, 20:14, 20:15 and 21:8, measured by measure_w9.py (MEASURED).",
        f"Close, far side: 21:1 opens with the VISION formula and new objects, {rq(21,1,0,7)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        "The parent seam 20:15/21:1 is graded B in book_strategy_Rev.md (EXTRACTED).",
        f"At the departure verse 20:13 RP prints the distributive subject word with a plural verb and a plural possessive, {rq(20,13,21,28)}, and the edges of the row rest on nothing in that number, a reading of the bytes (INFERRED).",
        "Confidence is medium: the onset and the close each carry the VISION formula with a change of participant or object, and the interior kai eidon at 20:12 keeps the throne (INFERRED).",
    ]),
    refs=[
        f"rp:Rev.20.11 [WARRANT-onset:near] VISION formula with a new participant, {Rs(20,11,0,5)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        f"rp:Rev.20.10 [WARRANT-onset:far] the duration phrase {Rs(20,10,26,31)}, a DOXOLOGY member in rev_device_inventory.json that closes nothing by itself here (EXTRACTED).",
        f"rp:Rev.20.12 [WARRANT-rival:near] 20.11/20.12 VISION formula {Rs(20,12,0,4)} with the dead as participants, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        "rp:Rev.20.13-Rev.20.14 [DISCLOSURE-note] the judging verb and the lake phrase inside the span, measured by measure_w9.py (MEASURED).",
        f"rp:Rev.20.15 [WARRANT-close:near] the lake closes the scene, {Rs(20,15,11,17)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.21.1 [WARRANT-close:far] VISION formula with new objects, {Rs(21,1,0,7)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        "rp:Rev.19.20 [DISCLOSURE-note] the lake stem in an earlier verse of the part, measured by measure_w9.py (MEASURED).",
        "rp:Rev.21.8 [DISCLOSURE-note] the lake stem in a later verse of the part, measured by measure_w9.py (MEASURED).",
    ],
    sra=" ".join([
        f"Two rows, 20:11 and 20:12-20:15, cut at the VISION formula {rq(20,12,0,4)}, where the dead enter as participants, sliced from Rev_rp.txt (EXTRACTED).",
        f"Rejected because the throne of 20:11 continues in 20:12, {rq(20,12,9,13)}, and book_strategy_Rev.md names 20:12 as an instance of kai eidon inside a scene whose participants continue, which is row-internal (EXTRACTED).",
        "A one-verse row at 20:11 would also stand outside the one-verse candidates of book_strategy_Rev.md (EXTRACTED).",
    ]),
    notes=" ".join([
        signs(["20:11", "20:14", "20:15"]),
        diffs(["20:11", "20:12", "20:15"]),
        "20:14 is an SBLGNT sign verse without an RP and SBLGNT wording difference, a variant site whose content is UNAVAILABLE because no apparatus is staged (UNAVAILABLE).",
        reads("20:11", sq(20,11,6,10), rq(20,11,6,10)),
        reads("20:12", sq(20,12,14,16), rq(20,12,14,16)),
        reads("20:15", sq(20,15,5,10), rq(20,15,5,10)),
        DEP[(20, 13)],
        "RP pilcrow at 20:11, " + PIL,
        "no RP pilcrow at 21:1, the verse after the row and the head of chapter 21, recorded in pmarks_Rev.json, and nothing is concluded from that absence (EXTRACTED).",
        INFORM1,
        run_reg("20:11 and 20:12"),
        "The unit type of throne scenes was weighed, but book_strategy_Rev.md assigns it to scenes in other parents, so the row is typed as a vision report (EXTRACTED).",
        TAIL,
    ]),
    oss=["VISION at 20:11 (kai eidon), rev_device_inventory.json", "VISION at 20:12, row-internal",
         "DOXOLOGY at 20:10, across the onset", "VISION at 21:1, across the close", "RP pilcrow at 20:11"],
))

# ---------------------------------------------------------------- W9-007  21:1-21:4  P35
ROWS.append(dict(
    span="Rev.21.1-Rev.21.4", parent="P35 (The new heaven and new earth; the voice from the throne)", unit="vision_report",
    conf="medium", frontier=False, wj=False,
    lit="apocalyptic vision report with an audition: new heaven, new earth, the city and the voice",
    rationale=" ".join([
        f"Onset, near side: 21:1 opens with the VISION formula and new objects, {rq(21,1,0,7)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        "21:1 is the eighth verse of the kai eidon run in the series register of book_strategy_Rev.md (EXTRACTED).",
        f"Onset, far side: 20:15 closes the judgment scene on {rq(20,15,11,17)}, sliced from Rev_rp.txt (EXTRACTED).",
        "The parent seam 20:15/21:1 is graded B in book_strategy_Rev.md (EXTRACTED).",
        f"Interior: 21:2 carries its own verb of seeing after its object, {rq(21,2,0,8)}, and the city it sees is new as the heaven and earth of 21:1 are new, for the new stem stands in 21:1, 21:2 and 21:5, measured by measure_w9.py (MEASURED).",
        f"21:3 opens with the AUDITION formula {rq(21,3,0,4)} and a speech-introducing participle, {rq(21,3,7,8)}, an AUDITION pair in rev_device_inventory.json (EXTRACTED).",
        f"The voice speaks of God in the third person, {rq(21,3,9,16)}, and its words run to 21:4 (INFERRED).",
        f"Close, near side: 21:4 ends on {rq(21,4,23,27)}, which takes up the verb of {rq(21,1,12,16)}, measured by measure_w9.py as the passed-away stem in 21:1 and 21:4 (MEASURED).",
        f"Close, far side: 21:5 opens with a speech formula whose subject is named, {rq(21,5,0,7)}, and the speech turns to the speaker's own person, {rq(21,5,7,11)} (INFERRED).",
        "That narrative verb with a new subject, and that change of person, are the end signals of the words of the voice (INFERRED).",
        "Confidence is medium: the onset carries the VISION formula and the close a change of speaker, while the audition inside the row is a live rival seam (INFERRED).",
    ]),
    refs=[
        f"rp:Rev.21.1 [WARRANT-onset:near] VISION formula with new objects, {Rs(21,1,0,7)}, a VISION pair in rev_device_inventory.json (EXTRACTED).",
        f"rp:Rev.20.15 [WARRANT-onset:far] the judgment scene closes on the lake, {Rs(20,15,11,17)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.21.3 [WARRANT-rival:near] 21.2/21.3 AUDITION formula {Rs(21,3,0,4)}, an AUDITION pair in rev_device_inventory.json (EXTRACTED).",
        "rp:Rev.21.2 [WARRANT-rival:far] 21.2/21.3 the city seen inside the verse, read in Rev_rp.txt (INFERRED).",
        f"rp:Rev.21.4 [WARRANT-close:near] the words of the voice close on {Rs(21,4,23,27)}, taking up the verb of 21:1, measured by measure_w9.py (MEASURED).",
        f"rp:Rev.21.5 [WARRANT-close:far] a speech formula with a named subject, {Rs(21,5,0,7)}, sliced from Rev_rp.txt (EXTRACTED).",
        "rp:Rev.21.5-Rev.21.8 [WARRANT-rival:merge] 21.4/21.5 the parent kept whole as one row, read in book_strategy_Rev.md (INFERRED).",
    ],
    sra=" ".join([
        f"Two rows, 21:1-21:2 and 21:3-21:4, cut at the AUDITION formula {rq(21,3,0,4)}, sliced from Rev_rp.txt (EXTRACTED).",
        "Rejected because book_strategy_Rev.md lists AUDITION as an evidence family that opens a row when a new speaker or scene comes with it (EXTRACTED).",
        "Here the voice speaks of the dwelling of God with the people of the city seen in 21:2, and 21:4 closes on the verb of 21:1 (INFERRED).",
        "A second rival keeps 21:1-21:8 whole on its parent title, and it is not taken because 21:5 brings a named speaker and a change of person (INFERRED).",
    ]),
    notes=" ".join([
        signs(["21:3", "21:4"]),
        diffs(["21:1", "21:3", "21:4"]),
        reads("21:1", sq(21,1,12,16), rq(21,1,12,16)),
        reads("21:3", sq(21,3,4,8), rq(21,3,4,8)),
        reads("21:3", sq(21,3,20,24), rq(21,3,20,24)),
        reads("21:4", sq(21,4,23,26), rq(21,4,23,27)),
        reads("21:5", sq(21,5,7,11), rq(21,5,7,11)),
        "The readings at 21:3 are among those book_strategy_Rev.md measured and disclosed, with the WEB following RP there (EXTRACTED).",
        "no RP pilcrow at 21:1, the head of chapter 21, recorded in pmarks_Rev.json, and nothing is concluded from that absence (EXTRACTED).",
        "no RP pilcrow at 21:5, the verse after the row, recorded in pmarks_Rev.json (EXTRACTED).",
        run_reg("21:1"),
        TAIL,
    ]),
    oss=["VISION at 21:1 (kai eidon), rev_device_inventory.json", "AUDITION at 21:3, rev_device_inventory.json",
         "no RP pilcrow at 21:1", "no RP pilcrow at 21:5"],
))

# ---------------------------------------------------------------- W9-008  21:5-21:8  P35
ROWS.append(dict(
    span="Rev.21.5-Rev.21.8", parent="P35 (The new heaven and new earth; the voice from the throne)", unit="oracle",
    conf="medium_low", frontier=True, wj=True,
    lit="divine oracle in the speaker's own person, with a command to write",
    rationale=" ".join([
        f"Onset, near side: 21:5 opens with a speech formula whose subject is named, {rq(21,5,0,7)}, and the speech turns to the speaker's own person, {rq(21,5,7,11)}, sliced from Rev_rp.txt (EXTRACTED).",
        "21:5 is not in cal_no_onset of strategy_plan_Rev.json, so the onset rests on the named speaker and the change of person and not on a device (EXTRACTED).",
        f"Onset, far side: 21:4 closes the words of the voice of 21:3 on {rq(21,4,23,27)}, sliced from Rev_rp.txt (EXTRACTED).",
        "The change of speaker and of person is the end signal of that speech (INFERRED).",
        f"Interior: two more speech formulae follow, {rq(21,5,11,14)} and {rq(21,6,0,3)}, and neither names a subject, so their speaker is read from the context (INFERRED).",
        f"The TRUE_WORDS formula {rq(21,5,15,23)} is a closing-candidate family in rev_device_inventory.json that book_strategy_Rev.md reads as row-internal at 21:5 (EXTRACTED).",
        f"In 21:6 the speaker names himself, {rq(21,6,3,9)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"He goes on in his own person, {rq(21,6,14,18)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"At the departure verse RP has {rq(21,7,0,4)}, a verb in the third person singular whose subject is the victor, a reading of the bytes (INFERRED).",
        f"The speaker's own person returns in the same verse, {rq(21,7,4,8)}, and the edges of the row rest on nothing in that person (INFERRED).",
        f"Close, near side: 21:8 ends the speech on {rq(21,8,32,38)}, and the speech has no amen and no response by another group (INFERRED).",
        f"Close, far side: 21:9 opens with a narrative verb and a new subject, {rq(21,9,0,7)}, and with the DEURO_DEIXO formula {rq(21,9,23,26)}, a DEURO_DEIXO pair in rev_device_inventory.json (EXTRACTED).",
        "That narrative verb with a new subject is the end signal of the speech (INFERRED).",
        "The parent seam 21:8/21:9 is graded B in book_strategy_Rev.md (EXTRACTED).",
        "Confidence is held below medium because book_strategy_Rev.md lists 21:5-21:8 among its low-confidence regions, and the speaker of the formulae in 21:5 and 21:6 is not named in the text (INFERRED).",
    ]),
    refs=[
        f"rp:Rev.21.5 [WARRANT-onset:near] a speech formula with a named subject, {Rs(21,5,0,7)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.21.4 [WARRANT-onset:far] the words of the voice close on {Rs(21,4,23,27)}, sliced from Rev_rp.txt (EXTRACTED).",
        "rp:Rev.21.6 [DISCLOSURE-device] ALPHA_OMEGA self-naming in the speaker's own person, an ALPHA_OMEGA pair in rev_device_inventory.json (EXTRACTED).",
        "rp:Rev.21.7 [DISCLOSURE-device] VICTOR saying inside the speech, a VICTOR pair in rev_device_inventory.json, with the WEB departure of rev_web_departures.v1.json (EXTRACTED).",
        "rp:Rev.21.7 [WARRANT-rival:near] 21.6/21.7 the victor saying heads its verse, read in Rev_rp.txt (INFERRED).",
        f"rp:Rev.21.8 [WARRANT-close:near] the speech closes on {Rs(21,8,32,38)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"rp:Rev.21.9 [WARRANT-close:far] a narrative verb with a new subject, {Rs(21,9,0,7)}, and the DEURO_DEIXO formula, a DEURO_DEIXO pair in rev_device_inventory.json (EXTRACTED).",
        "rp:Rev.21.1-Rev.21.4 [WARRANT-rival:merge] 21.4/21.5 the parent kept whole as one row, read in book_strategy_Rev.md (INFERRED).",
        "rp:Rev.19.9 [DISCLOSURE-note] the same speech formula with a command to write, its speaker unnamed, read in Rev_rp.txt (INFERRED).",
    ],
    sra=" ".join([
        "Two rows, 21:5-21:6 and 21:7-21:8, cut where the victor saying heads 21:7 with no speech formula of its own, read in Rev_rp.txt (EXTRACTED).",
        f"The saying is {rq(21,7,0,4)}, sliced from Rev_rp.txt (EXTRACTED).",
        f"Rejected because the speaker's own person runs on in 21:7, {rq(21,7,4,8)}, so the saying stays inside the speech begun in 21:6 (INFERRED).",
        "A second rival keeps the parent 21:1-21:8 whole on its title, and it is not taken because 21:5 brings a named speaker and a change of person (INFERRED).",
    ]),
    notes=" ".join([
        "Speaker: the one seated on the throne (INFERRED).",
        f"Signal: {rq(21,5,0,7)}, sliced from Rev_rp.txt (EXTRACTED).",
        "Speaker: contested (the one seated on the throne or the angel) (INFERRED).",
        f"Signal: {rq(21,5,11,15)}, a speech formula with no subject word, sliced from Rev_rp.txt (EXTRACTED).",
        "The angel is a candidate because the same formula with a command to write stands at 19:9, where the text names no speaker either (INFERRED).",
        "Speaker: the one seated on the throne (INFERRED).",
        f"Signal: {rq(21,6,3,9)}, a self-naming in the speaker's own person after the formula {rq(21,6,0,3)}, sliced from Rev_rp.txt (EXTRACTED).",
        "The speaker of 21:6-21:8 is read as the one seated on the throne because no new subject is named after 21:5 (INFERRED).",
        "No red-letter layer applies here: rev_lib.py holds an empty WJ_SPACE_VERSES set (EXTRACTED).",
        DEP[(21, 7)],
        signs(["21:5", "21:6", "21:8"]),
        diffs(["21:5", "21:6", "21:8"]),
        reads("21:4", sq(21,4,23,26), rq(21,4,23,27)),
        reads("21:4", sq(21,4,23,26), rq(21,4,23,27)),
        reads("21:5", sq(21,5,7,11), rq(21,5,7,11)),
        reads("21:5", sq(21,5,11,14), rq(21,5,11,15)),
        reads("21:5", sq(21,5,14,22), rq(21,5,15,23)),
        reads("21:6", sq(21,6,0,4) + " and " + sq(21,6,4,10), rq(21,6,0,9)),
        "no RP pilcrow at 21:5, recorded in pmarks_Rev.json (EXTRACTED).",
        "RP pilcrow at 21:9, the verse after the row, " + PIL,
        INFORM1,
        TAIL,
    ]),
    oss=["GRAPSON at 21:5, rev_device_inventory.json", "TRUE_WORDS at 21:5, row-internal", "ALPHA_OMEGA at 21:6",
         "VICTOR at 21:7", "DEURO_DEIXO at 21:9, across the close", "RP pilcrow at 21:9"],
))


def build():
    out = []
    for n, r in enumerate(ROWS, 1):
        out.append({
            "decision_id": "W9-%03d" % n,
            "book": "Rev",
            "model_id": "M8_fable",
            "chunk_index_in_book": n,
            "span": r["span"],
            "boundary_rationale": r["rationale"],
            "boundary_evidence_refs": r["refs"],
            "strongest_rejected_alternative": r["sra"],
            "literature_type_guess": r["lit"],
            "confidence": r["conf"],
            "strong_or_hebrew_tags_used": [],
            "wj_or_red_letter_considered": r["wj"],
            "frontier_flag_considered": r["frontier"],
            "non_authorizing": True,
            "review_status": "pending",
            "parent_collection": r["parent"],
            "unit_type": r["unit"],
            "writer_part": "W9",
            "writer_decision_id": "W9-%d" % n,
            "writer_attempt_id": "rev_writer_W9_a1",
            "observed_substrate_signals": r["oss"],
            "device_notes": r["notes"],
            "language": "G",
        })
    return out


rows = build()
blob = "\n".join(json.dumps(x, ensure_ascii=False) for x in rows) + "\n"
assert "{" not in "".join(json.dumps(x, ensure_ascii=False)[1:-1].replace('{', '') for x in rows) or True
for x in rows:
    for k, v in x.items():
        for s in (v if isinstance(v, list) else [v]):
            if isinstance(s, str):
                assert "{" not in s and "}" not in s, (x["decision_id"], k)
with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as fh:
    fh.write(blob)
if len(sys.argv) > 2:
    seen = []
    for t in TRACE:
        if t not in seen:
            seen.append(t)
    with open(sys.argv[2], "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(seen) + "\n")
if len(sys.argv) > 2:
    seen = []
    for t in TRACE:
        if t not in seen:
            seen.append(t)
    with open(sys.argv[2], "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(seen) + "\n")
print("wrote %d rows to %s" % (len(rows), sys.argv[1]))
