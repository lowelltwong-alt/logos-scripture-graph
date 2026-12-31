"""Shared helpers and the findings of lane L2O on W7. Greek is sliced from the witnesses or copied from the rows, never typed."""
import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7"
W = OUT + r"\work"
def load(p):
    d = {}
    for l in open(p, encoding="utf-8", newline=""):
        l = l.rstrip("\n")
        if "\t" in l: k, v = l.split("\t", 1); d[k] = v
    return d
WIT = {"rp": load(SP + r"\Rev\Rev_rp.txt"), "sbl": load(SP + r"\Rev\Rev_sbl.txt")}
ROWS = [json.loads(l) for l in open(W + r"\W7_rows.jsonl", encoding="utf-8") if l.strip()]
R = {r["decision_id"]: r for r in ROWS}
def G(w, ref, a, b=None):
    v = WIT[w]["Rev." + ref]; t = v.split(" "); b = a if b is None else b
    s = " ".join(t[a:b + 1]).rstrip(" ,.;\u00b7\u0387\u2014-")
    assert s and s in v, (w, ref, a, b)
    return s
BR, SA, DN, RF = "boundary_rationale", "strongest_rejected_alternative", "device_notes", "boundary_evidence_refs"
F = []
def add(tag, row, field, kind, tier, ev, old=None, new=None, why=None):
    cur = R[row][field]
    if old is None: corr = None
    else:
        if isinstance(cur, str): assert cur.count(old) == 1, (tag, cur.count(old))
        else: assert old == cur, tag
        assert old != new
        corr = {"field": field, "old": old, "new": new}
    f = {"tag": tag, "row_id": row, "field": field, "kind": kind, "tier": tier, "evidence": ev, "exact_correction": corr}
    if corr is None: f["no_correction_reason"] = why
    F.append(f)
def refswap(row, start, a, b):
    """copy of the refs list with a replaced by b inside the one entry that begins with start"""
    L = list(R[row][RF]); h = [i for i, e in enumerate(L) if e.startswith(start)]; assert len(h) == 1, (row, start, h)
    assert L[h[0]].count(a) == 1, (row, a); L[h[0]] = L[h[0]].replace(a, b); return L
PIL = "work\\s08_tests.py T1 over Rev_rp.txt (404 lines): U+00B6 count 0; TOOLKIT.md data-file table: in Rev_rp.txt the pilcrows are removed and live in pmarks_Rev.json. The file the sentence names cannot show a pilcrow or the lack of one"
R9 = "book_strategy_Rev.md \u00a78 rule 9: conclude nothing from the absence of a pilcrow at a chapter's first verse, its cause is UNAVAILABLE; \u00a74: the absence counts neither for nor against a seam"
def pil(tag, row, facts, old, new):
    add(tag, row, BR, "DEFECT", "tier", [PIL, "pmarks_Rev.json rp_paragraph_starts: " + facts + " (the mark facts stand; their named source is wrong)"], old, new)

# ---- W7-001
add("001a", "W7-001", BR, "DEFECT", "byte",
    [f"Rev_rp.txt Rev.14.6 opens {G('rp','14.6',0,3)}: RP has no word for another there",
     f"Rev_sbl.txt Rev.14.6 reads {G('sbl','14.6',2,3)}: the word the row gives to rp:Rev.14.6 is SBLGNT's alone",
     "word-study extract: no rp word row of Rev.14.6 carries G0243; sbl:Rev.14.6:2 does; the WEB has 'I saw an angel'"],
    "brings another angel, and", "brings an angel, and")
add("001b", "W7-001", DN, "CONCERN", "byte",
    [f"Rev_rp.txt Rev.14.1 and Rev.14.3 read {G('rp','14.1',16)}, inside the number the row quotes as its tie between the two verses",
     f"Rev_sbl.txt Rev.14.1 and Rev.14.3 read {G('sbl','14.1',15)}; work\\s04_collate.py: the quoted number is NOT_CONTIGUOUS in SBLGNT at both verses (rule 10, C6)",
     "the row's sbl: notes at 14:1 and 14:3 disclose other words; the difference is one of spelling (both words carry G5062 in the extract), so no argument moves"],
    "where RP differs (EXTRACTED). For 14:4",
    f"where RP differs (EXTRACTED). In the number SBLGNT spells {G('sbl','14.1',15)} (sbl:Rev.14.1) at 14:1 and {G('sbl','14.3',26)} (sbl:Rev.14.3) at 14:3, per Rev_sbl.txt (EXTRACTED). For 14:4")
add("001c", "W7-001", BR, "DEFECT", "tier",
    [R9, "pmarks_Rev.json rp_paragraph_starts holds no chapter's first verse (14:1 among them) and names no cause; the sentence gives the chapter opening as the cause and grades it INFERRED"],
    "A chapter opening accounts for that gap, so the gap decides nothing (INFERRED).",
    "The staged files give no cause for that gap, and it decides nothing here (UNAVAILABLE).")
# ---- W7-002
d2 = R["W7-002"][DN]; i = d2.index("For 14:8 the SBLGNT wording"); o2 = d2[i:d2.index("(EXTRACTED).", i) + 12]
add("002a", "W7-002", DN, "CONCERN", "byte",
    [f"Rev_rp.txt Rev.14.8: the row quotes {G('rp','14.8',0,4)} as the chain that holds 14:6-14:13 together",
     f"Rev_sbl.txt Rev.14.8 sets the span signs round {G('sbl','14.8',2,3)}; work\\s04_collate.py returns ON_SIGN at this difference verse, so rule 10 asks for SBLGNT's wording at those words",
     f"the row's only sbl: wording at 14:8 is {G('sbl','14.8',6,7)}, which touches no word it quotes; both witnesses print the same two words, so the chain itself stands"],
    o2, o2 + f" The signs round {G('sbl','14.8',2,3)} (sbl:Rev.14.8) fall on the chain words quoted here, which SBLGNT prints as RP does, per Rev_sbl.txt (EXTRACTED).")
o2 = d2[d2.index("Rev_sbl.txt reads"):]; o2 = o2[:o2.index("(EXTRACTED).") + 12]
add("002b", "W7-002", DN, "DEFECT", "byte",
    [f"Rev_rp.txt Rev.14.13 reads {G('rp','14.13',17,20)}, the row's closing warrant in its rationale and its refs",
     f"Rev_sbl.txt Rev.14.13 reads {G('sbl','14.13',17,20)}: another order, across a span sign; work\\s04_collate.py returns NOT_CONTIGUOUS",
     "no field of W7-002 gives SBLGNT's wording at these words (rule 10, C6); its sbl:Rev.14.13 note covers the verb of repose only, while W7-003 does disclose them"],
    o2, o2 + f" At the Spirit's reply SBLGNT reads {G('sbl','14.13',17,18)} (sbl:Rev.14.13), another order than RP's, per Rev_sbl.txt (EXTRACTED).")
g = f"{G('rp','14.13',8,10)} and {G('rp','14.13',17,20)} end the heavenly exchange"
add("002c", "W7-002", RF, "CONCERN", "wording",
    [f"Rev_rp.txt Rev.14.13: after {G('rp','14.13',17,20)} the verse runs on and ends {G('rp','14.13',31,33)} (work\\s08_tests.py T4: neither quoted string is verse-final)",
     "the entry says in Rev_rp.txt (EXTRACTED) that the two strings end the exchange; they open the beatitude and the reply"],
    R["W7-002"][RF], refswap("W7-002", "rp:Rev.14.13 [WARRANT-close:near]", g, f"{G('rp','14.13',17,20)} opens the Spirit's reply and {G('rp','14.13',31,33)} ends it"))
add("002d", "W7-002", BR, "CONCERN", "row",
    ["book_strategy_Rev.md \u00a78 rule 6: where two endings remain possible (14:11/14:12 is named) say so and name the signal for each; the row says the end stays open and names no signal for an end at 14:12",
     f"Rev_rp.txt: 14:12 opens {G('rp','14.12',0,2)} with no speech form and no narrative verb; 14:13 opens {G('rp','14.13',0,1)}, the first first-person narrative verb after 14:9"],
    "Where the third angel's speech ends, at 14:11 or at 14:12, stays open, and the row holds both verses either way (INFERRED).",
    f"Where the third angel's speech ends stays open, since the saying at 14:12 may mark an end at 14:11, while {G('rp','14.13',0,1)} (rp:Rev.14.13) ends it at 14:12 at the latest, and the row holds both verses either way (INFERRED).")
add("002e", "W7-002", BR, "CONCERN", "row",
    ["pmarks_Rev.json rp_paragraph_starts holds 14:8 and 14:9 as well as 14:6 and 14:13: two interior marks that divide 14:7 from 14:8 and 14:8 from 14:9 inside this row",
     "book_strategy_Rev.md \u00a78 rule 9 asks the row to say what it concludes from each mark separately; the row concludes from 14:13 only. This is the part's one row with interior pilcrows; on their onset and end marks the other fourteen rows also state no conclusion, though those marks fall on the rows' own seams",
     f"the Greek that answers the two marks is in the row already: {G('rp','14.8',4)} at 14:8 and {G('rp','14.9',4,5)} at 14:9"],
    "per pmarks_Rev.json (EXTRACTED). The next RP pilcrow sits at 14:14",
    "per pmarks_Rev.json (EXTRACTED). The RP pilcrows at 14:8 and 14:9 each set off one messenger and open no row here, because the verb of following ties both to 14:6 (INFERRED). The next RP pilcrow sits at 14:14")
# ---- W7-003
pil("003a", "W7-003", "14:14 and 14:17 are present", "as Rev_rp.txt shows (EXTRACTED). Beyond the row, Rev_rp.txt has an RP pilcrow at 14:17 (EXTRACTED).",
    "on the record of pmarks_Rev.json (EXTRACTED). Beyond the row, pmarks_Rev.json has an RP pilcrow at 14:17 (EXTRACTED).")
add("003b", "W7-003", DN, "DEFECT", "wording",
    [f"the row quotes two strings from rp:Rev.14.16, {G('rp','14.16',0,1)} and {G('rp','14.16',13,16)}, and neither holds RP's words at the signed place",
     f"Rev_rp.txt Rev.14.16 reads {G('rp','14.16',4,6)} where Rev_sbl.txt reads {G('sbl','14.16',4,6)}; the RP wording said to be 'quoted here' stands nowhere in the row (work\\collation.json)"],
    "against the RP wording quoted here (EXTRACTED)", f"where RP reads {G('rp','14.16',5,6)} (rp:Rev.14.16) (EXTRACTED)")
CL = f"Rev_rp.txt: {G('rp','14.17',0,6)} stands word for word at Rev.14.15 and at Rev.14.17, and its first four words at Rev.14.18 also (work\\s08_tests.py T3); SBLGNT prints the same seven words at 14:15 and 14:17"
add("003c", "W7-003", SA, "CONCERN", "row",
    [CL, "the rival 14:14-14:20 is rejected 'because 14:17 brings a new agent with a new command', but 14:15 inside this row also brings a new agent with a command, so the clause cannot bear the seam alone",
     f"what the Greek does give at 14:17 is the finished execution before it, {G('rp','14.16',13,16)}, and the second blade, {G('rp','14.17',11,15)}"],
    "so the two panels read as two units (INFERRED).", "so the two panels read as two units (INFERRED). The words that open 14:17 stand at 14:15 too, inside this row, as Rev_rp.txt reads (EXTRACTED).")
add("003d", "W7-003", RF, "CONCERN", "wording",
    [f"Rev_rp.txt Rev.14.13 ends {G('rp','14.13',31,33)}, and the words {G('rp','14.13',17,20)} open the reply and is not the end of the prior exchange (work\\s08_tests.py T4)"],
    R["W7-003"][RF], refswap("W7-003", "rp:Rev.14.13 [WARRANT-onset:far]", f"{G('rp','14.13',17,20)} ends the prior exchange", f"{G('rp','14.13',17,20)} opens the last turn of the prior exchange and {G('rp','14.13',31,33)} ends it"))
# ---- W7-004
pil("004a", "W7-004", "14:17 is present and 15:1 is not", "RP prints a pilcrow at 14:17 in Rev_rp.txt (EXTRACTED). Rev_rp.txt shows no RP pilcrow at 15:1 (EXTRACTED).",
    "RP prints a pilcrow at 14:17 per pmarks_Rev.json (EXTRACTED). The marks file pmarks_Rev.json has no RP pilcrow at 15:1 (EXTRACTED).")
WEAK = "That gap coincides with a chapter opening and informs the seam weakly (INFERRED)."
def weak(tag, row, at, new):
    add(tag, row, BR, "DEFECT", "row", [R9, f"the row lets the missing pilcrow at {at} inform the seam, if weakly; pmarks_Rev.json rp_paragraph_starts holds no chapter's first verse at all, so the gap at {at} carries no information on this seam"], WEAK, new)
weak("004b", "W7-004", "15:1", "That gap falls at a chapter opening and is evidence for neither side of the seam (INFERRED).")
add("004c", "W7-004", DN, "CONCERN", "row",
    [CL, "the row rests its onset on 'the new agent and the narrative verb'; both stand in the same words at 14:15, where the part draws no seam, and the agent clause returns at 14:18 inside this row",
     "that resting is a judgement and is marked EXTRACTED; rev_device_inventory.json supports only the first half (no family pair at 14:17, work\\s08_tests.py T2)"],
    ", so its onset rests on the new agent and the narrative verb (EXTRACTED).",
    " (EXTRACTED). Its first seven words stand at 14:15 too, inside the row before, as Rev_rp.txt reads (EXTRACTED). The onset therefore rests on the completed reaping of 14:16 and on the second sickle (INFERRED).")
# ---- W7-005
pil("005a", "W7-005", "15:1 is not present; 15:2 is", "Rev_rp.txt shows no RP pilcrow at 15:1 (EXTRACTED).", "The marks file pmarks_Rev.json has no RP pilcrow at 15:1 (EXTRACTED).")
weak("005b", "W7-005", "15:1", "That gap falls at a chapter opening, so nothing is concluded from it (INFERRED).")
add("005c", "W7-005", BR, "DEFECT", "tier",
    [f"that {G('rp','15.1',20)} (rp:Rev.15.1:20) and {G('rp','15.8',23)} (rp:Rev.15.8:23) are one verb is a lemma claim: the extract gives G5055 for both at tier REPORTED; Rev_rp.txt holds the two forms and no lemma",
     "that the pair 'frames the parent' is a judgement; book_strategy_Rev.md \u00a78 rule 3 makes a grammatical label INFERRED, and the sentence is marked EXTRACTED 'as Rev_rp.txt reads'"],
    "which frames the parent from this heading, as Rev_rp.txt reads (EXTRACTED)", "which frames the parent from this heading (INFERRED)")
add("005d", "W7-005", SA, "DEFECT", "row",
    ["pmarks_Rev.json: a mark at verse N divides N-1 from N, so 15:1 speaks to the seam 14:20/15:1 and says nothing on joining 15:1 to 15:2; the mark that bears on this rival is the RP pilcrow at 15:2, which is present and stands against it",
     R9 + "; here the absence is a stated ground of the rival", "Rev_rp.txt, the source named, holds no pilcrow anywhere (count 0)"],
    " and there is no RP pilcrow at 15:1, per Rev_rp.txt (EXTRACTED).", ", as Rev_rp.txt reads (EXTRACTED). Against it, an RP pilcrow at 15:2 divides the two verses, per pmarks_Rev.json (EXTRACTED).")
# ---- W7-006
pil("006a", "W7-006", "15:2 and 15:5 are present", "as Rev_rp.txt shows (EXTRACTED). Beyond the row, Rev_rp.txt has an RP pilcrow at 15:5 (EXTRACTED).",
    "as pmarks_Rev.json shows (EXTRACTED). Beyond the row, pmarks_Rev.json has an RP pilcrow at 15:5 (EXTRACTED).")
add("006b", "W7-006", SA, "DEFECT", "row",
    [f"Rev_rp.txt: the forms that introduce the ode, {G('rp','15.3',1,3)} and {G('rp','15.3',14)}, both stand at Rev.15.3; Rev.15.2 has no verb of singing or speaking (extract: rp:Rev.15.3:1 G0103 and rp:Rev.15.3:14 G3004, neither lexeme at 15:2)",
     "so a row 15:3-15:4 would hold its introduction verse (\u00a78 rule 6), and the rival is refused on a false ground; the row's own rationale says the ode starts at 15:3 and that 15:2 lacks a speech verb",
     f"the Greek ground for keeping 15:2 is another: {G('rp','15.3',1)} (V-PAI-3P, REPORTED) has no stated subject and leans on {G('rp','15.2',8,9)} of 15:2"],
    "because the hymn stays with its introduction at 15:2 (INFERRED)", "because 15:3 states no singers of its own and leans on the victors of 15:2, so the hymn stays in the row that brings them in (INFERRED)")
add("006c", "W7-006", SA, "CONCERN", "row",
    ["book_strategy_Rev.md \u00a72, device-onset decision, limit (a): the vision formula inside a scene whose participants continue is row-internal, 'for example 5:2, 5:6, 15:2, 20:12'; the row opens at 15:2 on that formula and does not name the limit",
     f"the Greek answers it, since the objects change from {G('rp','15.1',10,11)} at 15:1 to {G('rp','15.2',8,9)} at 15:2, and \u00a76 lists 15:1 as a one-verse candidate; the same seam closes W7-005"],
    "while 15:1 states the plague subject (INFERRED).", "while 15:1 states the plague subject (INFERRED). The device rule of book_strategy_Rev.md lists 15:2 among its examples of a formula inside a row (EXTRACTED). That rule turns on participants who continue, and the victors of 15:2 are new to the scene (INFERRED).")
# ---- W7-007
pil("007a", "W7-007", "15:5 is present and 16:1 is not", "RP prints a pilcrow at 15:5 in Rev_rp.txt (EXTRACTED). Rev_rp.txt shows no RP pilcrow at 16:1 (EXTRACTED).",
    "RP prints a pilcrow at 15:5 per pmarks_Rev.json (EXTRACTED). The marks file pmarks_Rev.json has no RP pilcrow at 16:1 (EXTRACTED).")
weak("007b", "W7-007", "16:1", "That gap falls at a chapter opening and has no bearing on the seam (INFERRED).")
add("007c", "W7-007", BR, "DEFECT", "tier",
    [f"extract: rp:Rev.15.8:23 {G('rp','15.8',23)} and rp:Rev.15.1:20 {G('rp','15.1',20)} share G5055 at tier REPORTED; that one 'echoes' the other is a judgement, and Rev_rp.txt 'reads' neither the lemma nor the echo",
     "book_strategy_Rev.md \u00a78 rule 3: a reading of the author's own is INFERRED"],
    "at 15:1, as Rev_rp.txt reads (EXTRACTED).", "at 15:1 (INFERRED).")
CLO = [f"Rev_rp.txt Rev.15.5 {G('rp','15.5',4,7)}: the sanctuary is opened; Rev.15.8 says {G('rp','15.8',16,18)}: no one was able to enter, and no verb of closing stands in 15:5-15:8 (extract: no lemma row G2808 for the part; rp:Rev.15.5:5 is G0455)",
       f"at Rev.16.1 a voice still comes {G('rp','16.1',4,6)}"]
add("007d", "W7-007", BR, "CONCERN", "wording", CLO + ["the phrase also stands under EXTRACTED, which covers the plan file only"], "with the sanctuary closed, and", "with entry to the sanctuary barred, and")
add("007e", "W7-007", RF, "DEFECT", "tier",
    ["book_strategy_Rev.md \u00a78 rule 3: a case label is the author's reading of the bytes and is INFERRED; the entry gives 'genitive phrase in Rev_rp.txt (EXTRACTED)'",
     "the reading itself holds: extract rp:Rev.15.7:17 N-GSM and rp:Rev.15.7:19 V-PAP-GSM, tier REPORTED"],
    R["W7-007"][RF], refswap("W7-007", "rp:Rev.15.7 [DISCLOSURE-device]", "inside a genitive phrase in Rev_rp.txt (EXTRACTED)", "inside a genitive phrase, as the bytes of Rev_rp.txt are read here (INFERRED)"))
# ---- W7-008
pil("008a", "W7-008", "16:1 is not present; 16:2 is", "Rev_rp.txt shows no RP pilcrow at 16:1 (EXTRACTED).", "The marks file pmarks_Rev.json has no RP pilcrow at 16:1 (EXTRACTED).")
weak("008b", "W7-008", "16:1", "That gap falls at a chapter opening and carries no weight here (INFERRED).")
add("008c", "W7-008", DN, "DEFECT", "byte",
    [f"Rev_rp.txt Rev.16.1 reads {G('rp','16.1',11,16)}, the charge the row quotes in its rationale and as its closing warrant",
     f"Rev_sbl.txt Rev.16.1 reads {G('sbl','16.1',11,16)}, with a sign on the differing verb form; work\\s04_collate.py returns NOT_CONTIGUOUS",
     f"the row discloses only {G('sbl','16.1',2,3)} at 16:1, so the second difference its words cross is undisclosed (rule 10, C6)"],
    "at 16:1, where RP differs (EXTRACTED).", f"at 16:1, where RP differs (EXTRACTED). In the charge SBLGNT reads {G('sbl','16.1',13)} (sbl:Rev.16.1) for the RP verb form quoted here, per Rev_sbl.txt (EXTRACTED).")
add("008d", "W7-008", BR, "CONCERN", "wording", CLO + ["the phrase is the row's whole opening-face warrant, so it should say what 15:8 says"], "follows the closed sanctuary of 15:8 (INFERRED)", "follows the barred entry of 15:8 (INFERRED)")
# ---- W7-009
pil("009a", "W7-009", "16:2 and 16:3 are present", "as Rev_rp.txt shows (EXTRACTED). Beyond the row, Rev_rp.txt has an RP pilcrow at 16:3 (EXTRACTED).",
    "on the record of pmarks_Rev.json (EXTRACTED). Beyond the row, pmarks_Rev.json has an RP pilcrow at 16:3 (EXTRACTED).")
T3B = "t3_ruling_t3b.json writer_brief_bindings item 1: write a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'"
add("009b", "W7-009", BR, "DEFECT", "wording", [T3B + "; the row writes 'lacks a sign'", "the fact stands: Rev_sbl.txt Rev.16.2 carries no U+2E00-U+2E05 and 16:2 is not in pmarks_Rev.json sbl_variant_sites (work\\s04_collate.py)"],
    "In Rev_sbl.txt the SBLGNT text lacks a sign at 16:2 (EXTRACTED).", "Rev_sbl.txt shows no SBL sign at 16:2 (EXTRACTED).")
# ---- W7-010
pil("010a", "W7-010", "16:3 is present", "RP prints a pilcrow at 16:3 in Rev_rp.txt (EXTRACTED).", "RP prints a pilcrow at 16:3 as pmarks_Rev.json has it (EXTRACTED).")
# ---- W7-011
add("011a", "W7-011", DN, "CONCERN", "tier",
    ["the WEB/RP departure line, copied verbatim from rev_web_departures.v1.json as the part validator requires, carries no tier word and names no verse; rule 3 and C9 want a tier on every sentence that states a reading (work\\s08_tests.py T5: the only sentence of the part without one)",
     f"Rev_rp.txt and Rev_sbl.txt Rev.16.4 both end {G('rp','16.4',16,18)}; the line is right on the Greek (extract rp:Rev.16.4:17 V-2ADI-3S and sbl:Rev.16.4:16 3AMI-S, REPORTED). The correction keeps the pinned line whole and adds its source after it"],
    "the WEB has 'they became'. Rev_sbl.txt gives", "the WEB has 'they became'. That line on 16:4 is the entry of rev_web_departures.v1.json (EXTRACTED). Rev_sbl.txt gives")
n11 = refswap("W7-011", "rp:Rev.16.3 [WARRANT-onset:far]", f"{G('rp','16.3',12,15)} ends bowl two", f"{G('rp','16.3',21,23)} ends bowl two")
h = [k for k, e in enumerate(n11) if e.startswith("rp:Rev.16.7 [WARRANT-close:near]")][0]
assert n11[h].count(G('rp','16.7',5,10)) == 1; n11[h] = n11[h].replace(G('rp','16.7',5,10), G('rp','16.7',11,16))
add("011b", "W7-011", RF, "DEFECT", "byte",
    [f"Rev_rp.txt Rev.16.3: after {G('rp','16.3',12,15)} a further clause with its own subject and verb follows, {G('rp','16.3',16,23)}, and that ends bowl two; the entry's 'ends bowl two in Rev_rp.txt (EXTRACTED)' is false of the words it quotes",
     f"Rev_rp.txt Rev.16.7: {G('rp','16.7',5,10)} opens the altar's reply, which ends {G('rp','16.7',11,16)} (work\\s08_tests.py T4)"],
    R["W7-011"][RF], n11)
# ---- W7-012
pil("012a", "W7-012", "16:8 and 16:10 are present", "as Rev_rp.txt shows (EXTRACTED). Beyond the row, Rev_rp.txt has an RP pilcrow at 16:10 (EXTRACTED).",
    "as pmarks_Rev.json shows (EXTRACTED). Beyond the row, pmarks_Rev.json has an RP pilcrow at 16:10 (EXTRACTED).")
add("012b", "W7-012", RF, "CONCERN", "wording",
    [f"Rev_rp.txt Rev.16.7 ends {G('rp','16.7',11,16)}, and the words {G('rp','16.7',5,10)} open the reply and does not end the exchange (work\\s08_tests.py T4)"],
    R["W7-012"][RF], refswap("W7-012", "rp:Rev.16.7 [WARRANT-onset:far]", G('rp','16.7',5,10), G('rp','16.7',11,16)))
# ---- W7-013
pil("013a", "W7-013", "16:10 is present", "RP prints a pilcrow at 16:10 in Rev_rp.txt (EXTRACTED).", "RP prints a pilcrow at 16:10 as pmarks_Rev.json has it (EXTRACTED).")
add("013b", "W7-013", BR, "DEFECT", "wording", [T3B + "; the row writes 'no SBLGNT sign'", "the fact stands: Rev_sbl.txt Rev.16.10 and Rev.16.11 carry no U+2E00-U+2E05 (work\\s04_collate.py)"],
    "Rev_sbl.txt shows no SBLGNT sign at 16:10 and 16:11 (EXTRACTED).", "Rev_sbl.txt shows no SBL sign at 16:10 and 16:11 (EXTRACTED).")
# ---- W7-014
add("014a", "W7-014", BR, "DEFECT", "tier",
    [f"that {G('rp','16.14',14)} (rp:Rev.16.14:14) and {G('rp','16.16',1)} (rp:Rev.16.16:1) are one verb is a lemma fact the extract gives at tier REPORTED (G4863); that the verb 'frames the interjection' is a judgement",
     "Rev_rp.txt 'reads' neither; book_strategy_Rev.md \u00a78 rule 3 makes such a reading INFERRED, and the sentence is marked EXTRACTED"],
    "so the verb of 16:14 frames the interjection, as Rev_rp.txt reads (EXTRACTED).", "so the verb of 16:14 frames the interjection (INFERRED).")
DRY = [f"Rev_rp.txt Rev.16.12: the purpose clause after the drying is {G('rp','16.12',18,23)}: what is made ready is the way of the kings (extract rp:Rev.16.12:19 V-APS-3S, rp:Rev.16.12:21 N-NSF, REPORTED)",
       f"the war first stands at Rev.16.14, {G('rp','16.14',14,18)}, and it is the spirits who go out to gather for it; no word of 16:12-16:14 says that the drying prepares the war or the spirits"]
add("014b", "W7-014", BR, "DEFECT", "row", DRY, "adds what the dried river prepares", "opens a further sight inside bowl six")
add("014c", "W7-014", SA, "DEFECT", "row", DRY + [f"the clause is the row's ground for refusing the 16:12/16:13 rival; firmer ground in the Greek is that kings are named at both verses, {G('rp','16.12',22,23)} and {G('rp','16.14',9,10)} (G0935 in both, REPORTED), and that the next BOWL pair is 16:17"],
    "It falls because the spirits gather the rulers for the war that the dried river makes ready, so 16:13-16:16 completes bowl six (INFERRED).",
    "It falls because the next ordinal and BOWL formula stand at 16:17, and 16:14 names kings again after the kings of 16:12, so 16:13-16:16 stays in bowl six (INFERRED).")
add("014d", "W7-014", BR, "CONCERN", "row",
    [f"Rev_rp.txt and Rev_sbl.txt Rev.16.16 open with {G('rp','16.16',1,2)} and state no subject (extract rp:Rev.16.16:1 V-2AAI-3S, sbl:Rev.16.16:1 3AAI-S); the WEB has 'He gathered them together'",
     f"the row's frame argument needs the gatherers of 16:14 to be the gatherers of 16:16; the singular allows it, since at Rev.16.14 the neuter plural spirits already take a singular verb, {G('rp','16.14',6,7)} (R-NPN, V-PNI-3S), but the WEB's 'He' reads otherwise, and the row says nothing of it",
     "rev_web_departures.v1.json does not list 16:16 (no difference of person or number), so this is a risk to weigh and not a breach of rule 10"],
    "The row closes at 16:16 with the place name", "At 16:16 the WEB has \u201cHe gathered them together\u201d (web:Rev.16.16), per Rev_web_clean.txt (EXTRACTED). RP states no subject there, and its singular verb also suits the spirits of 16:14 (INFERRED). The row closes at 16:16 with the place name")
add("014e", "W7-014", SA, "CONCERN", "wording",
    ["pmarks_Rev.json rp_paragraph_starts: 16:13 is not present, as the row says; the sentence stands between the rival and 'It falls because', so the absence reads as a count against the rival, and a missing mark is never counter-evidence (\u00a78 rule 9; \u00a72 ruling 5: a pilcrow informs and never decides)"],
    "There is no RP pilcrow at 16:13 per pmarks_Rev.json (EXTRACTED).", "There is no RP pilcrow at 16:13 per pmarks_Rev.json (EXTRACTED). That fact counts neither way (INFERRED).")
# ---- W7-015
pil("015a", "W7-015", "16:17 is present", "as Rev_rp.txt shows (EXTRACTED). There is no RP pilcrow at 17:1", "as pmarks_Rev.json gives it (EXTRACTED). There is no RP pilcrow at 17:1")
add("015b", "W7-015", BR, "DEFECT", "tier", [R9, "pmarks_Rev.json names no cause for the missing pilcrow at 17:1; the sentence gives the chapter opening as the cause and grades it INFERRED"],
    "A chapter opening accounts for that gap, so the gap decides nothing (INFERRED).", "No staged file gives the cause of that gap, and it decides nothing at this seam (UNAVAILABLE).")
add("015c", "W7-015", SA, "DEFECT", "tier",
    ["rev_device_inventory.json citation_sweep_constants.family_role.THEOPHANY_CATALOGUE is \"evidence\", with no direction; its pairs hold 16:18 (work\\s08_tests.py T2)",
     "the closing-side reading is book_strategy_Rev.md \u00a72's ('closing-side texture at 8:5 and 11:19 ... and 16:18'), so EXTRACTED names a file that does not say it"],
    "THEOPHANY_CATALOGUE is evidence for a close, per rev_device_inventory.json (EXTRACTED)", "THEOPHANY_CATALOGUE is closing-side texture at 16:18, per book_strategy_Rev.md (EXTRACTED)")
ID = {}
for n, f in enumerate(F, 1):
    f["id"] = f"L2O-W7-{n:03d}"; ID[f["tag"]] = f["id"]
if __name__ == "__main__":
    import collections
    print(len(F), collections.Counter(f["kind"] for f in F), collections.Counter((f["kind"], f["tier"]) for f in F))
    new = json.loads(json.dumps(ROWS)); N = {r["decision_id"]: r for r in new}
    for f in F:
        c = f["exact_correction"]; cur = N[f["row_id"]][f["field"]]
        if isinstance(cur, str): assert cur.count(c["old"]) == 1, f["tag"]; N[f["row_id"]][f["field"]] = cur.replace(c["old"], c["new"])
        else: assert cur == c["old"], f["tag"]; N[f["row_id"]][f["field"]] = c["new"]
    open(W + r"\corrected_probe.jsonl", "w", encoding="utf-8", newline="\n").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in new))
    print("all corrections apply in sequence; probe written")
