from g1_common import *
import sys
BR, SR, DN, RF = "boundary_rationale", "strongest_rejected_alternative", "device_notes", "boundary_evidence_refs"
QN = "The correction changes the row's Greek quotations, so the sentence 'Quotation check' at the end of device_notes must be recounted when it is applied."
F = {}
def add(n, rid, field, kind, tier, ev, fx, why=None):
    d = {"id": "L2O-W3-%03d" % n, "row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": ev, "exact_correction": fx}
    if fx is None: d["no_correction_reason"] = why
    F.setdefault(rid, []).append(d); return d["id"]
fall = c("rp", "4.10", 0, 4)
# ---------------- W3-001
r = "W3-001"
old = f(r, DN, "its words, ", "follows, " + c("rp", "4.2", 0, 2) + " (INFERRED).")
new = ("its words run from " + c("rp", "4.1", 23, 24) + " to " + c("rp", "4.1", 25, 32) + " at the end of the verse in RP, where a narrative verb in the first person follows, "
       + c("rp", "4.2", 0, 2) + " (INFERRED). A second ending is possible, because SBLGNT prints a full stop before the last two words of the verse, " + c("sbl", "4.1", 31, 32)
       + " (EXTRACTED) from Rev_sbl.txt. Under that punctuation those two words open the report of 4:2 and the speech ends before them (INFERRED).")
i1 = add(1, r, DN, "DEFECT", "row", [
    "Rev_rp.txt Rev.4.1 ends: " + s("rp", "4.1", 28, 32) + " (full stop after the last word), so the row's quoted end, " + s("rp", "4.1", 25, 30) + ", stops two words before the verse does, while the row says the words 'end with the verse'.",
    "Rev_sbl.txt Rev.4.1 ends: " + s("sbl", "4.1", 28, 32) + " (full stop before the last two words, none after them), and Rev.4.2 opens " + s("sbl", "4.2", 0, 1) + ". The letters are the same in both witnesses; only the punctuation differs at this point; the one difference of letters in the verse is at the participle of the door (both lines printed by s03_witness.py and read).",
    "book_strategy_Rev.md §8 rule 6: where two endings remain possible, the row says so and names the signal for each. No field of W3-001 names the second ending. " + QN],
    fix(r, DN, old, new))
tail = fall + " (EXTRACTED) from Rev_rp.txt, and SBLGNT reads"
i2 = add(2, r, BR, "DEFECT", "tier", [
    "Row bytes: '" + f(r, BR, "Close, far side (4:9): ", fall + " (EXTRACTED) from Rev_rp.txt") + "'. Rev_rp.txt Rev.4.9 and Rev.4.10 print the words; that they form a temporal clause with its main verbs and a new subject in the next verse is a reading of syntax, which the file does not state.",
    "book_strategy_Rev.md §8 rule 3: a grammatical label is the writer's reading of the bytes and is INFERRED. The companion entry boundary_evidence_refs[0] of W3-002 stamps the same claim (INFERRED)."],
    fix(r, BR, tail, fall + ", a reading of the syntax (INFERRED) on words of Rev_rp.txt, and SBLGNT reads"))
lst = list(R[r][RF]); nl = list(lst)
assert nl[4].endswith("per Rev_rp.txt (EXTRACTED).") and nl[7].endswith("per Rev_rp.txt (EXTRACTED).") and nl[9].endswith("per Rev_rp.txt (EXTRACTED).")
for k in (4, 7, 9): nl[k] = nl[k].replace("per Rev_rp.txt (EXTRACTED).", "read in Rev_rp.txt (INFERRED).")
i3 = add(3, r, RF, "DEFECT", "tier", [
    "Entry [4]: '" + lst[4] + "' The rationale of the same row stamps the same claim, that the adverb binds 4:2 to 4:1, (INFERRED).",
    "Entries [7] and [9]: '" + lst[7] + "' and '" + lst[9] + "' Both state clause structure (temporal clause, main verb, new subject), a reading and not a content of Rev_rp.txt; W3-002 stamps the temporal clause (INFERRED) in its entry [0].",
    "book_strategy_Rev.md §8 rule 3 (a grammatical label is INFERRED)."], fix(r, RF, lst, nl))
o4 = fall + " (EXTRACTED) from Rev_rp.txt. The verbs also turn"
i4 = add(4, r, SR, "DEFECT", "tier", [
    "Row bytes: '" + f(r, SR, "Against it: the speech of 4:8 ends there", fall + " (EXTRACTED) from Rev_rp.txt.") + "'. The file prints the words of 4:10; that the speech of 4:8 has ended, on signals of §8 rule 6, is a conclusion.",
    "The row's own boundary_rationale stamps the same conclusion (INFERRED): '" + f(r, BR, "Under §8 rule 6 these are", "(INFERRED)") + "'."],
    fix(r, SR, o4, fall + ", read as those signals (INFERRED) on words of Rev_rp.txt. The verbs also turn"))
o5 = "a reading of tense, since no morphology layer is staged (INFERRED)."
i5 = add(5, r, SR, "CONCERN", "row", [
    "Rev_rp.txt Rev.4.9 opens " + s("rp", "4.9", 0, 2) + " and Rev_sbl.txt Rev.4.9 opens " + s("sbl", "4.9", 0, 2) + "; the sentence runs over the comma at the verse end into " + s("rp", "4.10", 0, 4) + " in Rev.4.10, in both witnesses.",
    "Layer (REPORTED): rp:Rev.4.10:0, rp:Rev.4.10:12 and rp:Rev.4.10:21 and their SBLGNT twins are all future indicatives; rp:Rev.4.9:2 is an aorist subjunctive and its twin sbl:Rev.4.9:2 a future indicative. Lemma row G3752, Abbott-Smith (REPORTED, K_AS_STRONG): the particle is used 'usually of things expected to occur in an indefinite future', 'whenever', and the entry lists Re 4:9 for its use with the future.",
    "So the futures of 4:10 answer the temporal clause of 4:9. The row counts the turn from present to future against the one-row rival and does not say that the clause itself accounts for the turn. The seam keeps its other signal, the response by another group. " + QN],
    fix(r, SR, o5, o5 + " That future answers the temporal clause of 4:9, " + c("rp", "4.9", 0, 2) + ", so the turn of tense is weak evidence for a seam (INFERRED)."))
o6 = "is rejected because " + c("rp", "4.2", 0, 2) + " binds 4:2 to 4:1 (INFERRED)"
i6 = add(6, r, SR, "CONCERN", "row", [
    "Rev_rp.txt Rev.4.2 opens " + s("rp", "4.2", 0, 2) + "; Rev_sbl.txt Rev.4.2 opens " + s("sbl", "4.2", 0, 1) + ", without the conjunction. s07_collate.py: the row's three words are not contiguous in SBLGNT.",
    "book_strategy_Rev.md §8 rule 2: a rival is never rejected on a word SBLGNT lacks. This field rejects the rival '4:1 as a row alone' on a phrase whose first word SBLGNT lacks; the rationale names the adverb as the ground, and both witnesses print the adverb, so the rejection stands once it is rested there."],
    fix(r, SR, o6, "is rejected because the adverb " + c("rp", "4.2", 1) + ", which both witnesses print, binds 4:2 to 4:1 (INFERRED)"))
L1 = [
 rec(r, BR, f(r, BR, "the VISION_META_TAUTA formula ", "stands at the head of the verse"), ["rp:Rev.4.1:0", "rp:Rev.4.1:1", "rp:Rev.4.1:2"], [wr("rp:Rev.4.1:2"), wr("sbl:Rev.4.1:2")], "HOLDS"),
 rec(r, BR, f(r, BR, "Close, far side (4:9): ", fall), ["rp:Rev.4.9:1", "rp:Rev.4.9:2", "rp:Rev.4.10:0", "rp:Rev.4.10:4"], [wr("rp:Rev.4.9:1"), wr("sbl:Rev.4.9:1"), wr("rp:Rev.4.9:2"), wr("sbl:Rev.4.9:2"), wr("rp:Rev.4.10:0"), wr("sbl:Rev.4.10:0"), wr("rp:Rev.4.10:4"), wr("sbl:Rev.4.10:4"), lx("G3752", "abbott_smith")], "HOLDS", i2),
 rec(r, BR, f(r, BR, "Under §8 rule 6 these are", "a response by another group"), ["rp:Rev.4.10:0", "rp:Rev.4.10:12", "rp:Rev.4.10:21"], [wr("rp:Rev.4.10:0"), wr("sbl:Rev.4.10:0"), wr("rp:Rev.4.10:12"), wr("sbl:Rev.4.10:12"), wr("rp:Rev.4.10:21"), wr("sbl:Rev.4.10:21")], "UNAVAILABLE", i5),
 rec(r, BR, f(r, BR, "The adverb in ", "binds 4:2 to the summons of 4:1"), ["rp:Rev.4.2:1"], [wr("rp:Rev.4.2:1"), wr("sbl:Rev.4.2:0"), lx("G2112", "abbott_smith")], "HOLDS"),
 rec(r, RF, lst[4], ["rp:Rev.4.2:0", "rp:Rev.4.2:1"], [wr("rp:Rev.4.2:0"), wr("rp:Rev.4.2:1")], "HOLDS", i3),
 rec(r, RF, lst[5], ["sbl:Rev.4.2:0"], [wr("sbl:Rev.4.2:0")], "HOLDS"),
 rec(r, RF, lst[7], ["rp:Rev.4.9:1", "rp:Rev.4.9:2"], [wr("rp:Rev.4.9:1"), wr("rp:Rev.4.9:2")], "HOLDS", i3),
 rec(r, RF, lst[8], ["sbl:Rev.4.9:2"], [wr("sbl:Rev.4.9:2")], "HOLDS"),
 rec(r, RF, lst[9], ["rp:Rev.4.10:0", "rp:Rev.4.10:4"], [wr("rp:Rev.4.10:0"), wr("rp:Rev.4.10:4"), wr("sbl:Rev.4.10:4")], "HOLDS", i3),
 rec(r, SR, f(r, SR, "The verbs also turn from the present of 4:8", c("rp", "4.10", 11, 12)), ["rp:Rev.4.8:19", "rp:Rev.4.10:12"], [wr("rp:Rev.4.8:19"), wr("sbl:Rev.4.8:20"), wr("rp:Rev.4.10:12"), wr("sbl:Rev.4.10:12")], "HOLDS", i5),
 rec(r, DN, f(r, DN, "At 4:1 the witnesses differ at the participle of the door", "SBLGNT prints no sign in that verse"), ["rp:Rev.4.1:6", "sbl:Rev.4.1:6"], [wr("rp:Rev.4.1:6"), wr("sbl:Rev.4.1:6")], "HOLDS"),
 rec(r, DN, f(r, DN, "where a narrative verb in the first person follows", c("rp", "4.2", 0, 2)), ["rp:Rev.4.2:2"], [wr("rp:Rev.4.2:2"), wr("sbl:Rev.4.2:1")], "HOLDS", i1),
]
C1 = [
 ch(STEP[0], "41 Greek strings in four fields, each cited to its verse, are exact substrings of Rev_rp.txt or Rev_sbl.txt (s07_collate.py, 0 misses); the row reports 41. The one WEB quotation, at 4:1, is in Rev_web_clean.txt."),
 ch(STEP[1], "Sign verses computed from Rev_sbl.txt over 4:1-4:8 are 4:2, 4:3, 4:4, 4:5, 4:7 and 4:8, the row's list; difference verses add 4:1, also listed. RP words that SBLGNT does not print as a run stand at 4:2 (" + s("rp", "4.2", 0, 2) + ") and 4:9 (" + s("rp", "4.9", 0, 2) + "); SBLGNT's wording is disclosed for both, in boundary_evidence_refs [5] and [8]. The quotations at 4:4, 4:5 and 4:8 are contiguous in SBLGNT and meet no sign. The second rival is rejected on a phrase that includes a word SBLGNT lacks at 4:2 (" + i6 + ")."),
 ch(STEP[2], "Span Rev.4.1-Rev.4.8 lies inside P11 (4:1-4:11) on the WEB face at offset zero; tokens name 1:10, 3:22, 4:1, 4:2, 4:4, 4:5, 4:8, 4:9 and 4:10, all verses of their faces. No token stands at 12:18 and the standing clause is not touched."),
 ch(STEP[3], "Onset 3:22/4:1: the Greek bears it. 3:22 opens with the hearing formula, " + s("rp", "3.22", 0, 3) + ", and 4:1 opens with no connective on " + s("rp", "4.1", 0, 2) + " and a first-person verb, in both witnesses. Close 4:8/4:9: the Greek is divided. For it, the speech of 4:8 is complete and 4:10 has a new subject, " + s("rp", "4.10", 1, 4) + "; against it, 4:9 is joined by " + s("rp", "4.9", 0) + ", is a dependent clause, and has the subject of 4:8, " + s("rp", "4.9", 3, 4) + ". The voice of 4:1 has two possible ends, which the row does not say (" + i1 + ")."),
 ch(STEP[4], "pmarks_Rev.json: no RP pilcrow at 4:1, at any of 4:2-4:8, or at 4:9, and no mid-verse pilcrow in the span, as the row says. The row draws nothing from the absence at 4:1, a chapter's first verse. WEB starts at 4:1, 4:2 and 4:9 are named and set aside as no evidence; SBLGNT signs are listed apart from both."),
 ch(STEP[5], "rev_web_departures.v1.json lists no departure in 4:1-4:8. The row quotes the WEB once, at 4:1, and says it is a face and not evidence; every argument is made on RP words."),
 ch(STEP[6], "The syntax of 4:9-4:10 is stamped EXTRACTED in the rationale (" + i2 + "), in entries [7] and [9] with the binding adverb of entry [4] (" + i3 + "), and the end of the speech of 4:8 in the rejected alternative (" + i4 + "). The tense reading of 4:8 against 4:10 is stamped INFERRED, as §8 rule 3 asks."),
 ch(STEP[7], "Twelve claims re-checked. Eleven hold: the first-person verbs at 4:1 and 4:2, the adverb at 4:2, the temporal particle at 4:9, the future at 4:10 and the present at 4:8 are REPORTED in both witnesses' parses. For one, that the verb of 4:10 is a narrative verb, the layer has no such category; it reports futures (" + i5 + ")."),
]
# ---------------- W3-002
r = "W3-002"
o7 = fall + " (EXTRACTED) from Rev_rp.txt. SBLGNT reads"
i7 = add(7, r, BR, "DEFECT", "tier", [
    "Row bytes: '" + f(r, BR, "Onset, near side (4:9): ", fall + " (EXTRACTED) from Rev_rp.txt.") + "'. The same row stamps the same claim (INFERRED) in boundary_evidence_refs[0]: '" + R[r][RF][0] + "'",
    "book_strategy_Rev.md §8 rule 3: a grammatical label is a reading of the bytes and is INFERRED. Rev_rp.txt Rev.4.9-Rev.4.10 prints the words and no clause structure."],
    fix(r, BR, o7, fall + ", a reading of the syntax (INFERRED) on words of Rev_rp.txt. SBLGNT reads"))
bib = c("rp", "5.1", 10, 11)
o8 = ", a narrative verb in the first person, with a new object, " + bib + " (EXTRACTED) per rev_device_inventory.json and Rev_rp.txt."
i8 = add(8, r, BR, "DEFECT", "tier", [
    "Row bytes: '" + f(r, BR, "Close, far side (5:1): ", "Rev_rp.txt.") + "' A person label stands under EXTRACTED.",
    "book_strategy_Rev.md §8 rule 3 names person among the labels that are INFERRED. W3-003 stamps the same label on the same verb at 5:1 (INFERRED): '" + f("W3-003", BR, "the narrative verb in the first person at 5:1", "(INFERRED)") + "'. The label itself is right: rp:Rev.5.1:1 and sbl:Rev.5.1:1 are first person singular (REPORTED)."],
    fix(r, BR, o8, " with a new object, " + bib + " (EXTRACTED) per rev_device_inventory.json and Rev_rp.txt. Its verb is a narrative verb in the first person (INFERRED)."))
i9 = add(9, r, BR, "CONCERN", "row", [
    "Rev_rp.txt Rev.4.9: " + s("rp", "4.9", 0, 5) + "; Rev_sbl.txt Rev.4.9: " + s("sbl", "4.9", 0, 5) + ". The subject of the row's first verse is the group that speaks in 4:8; the new subject stands only in Rev.4.10: " + s("rp", "4.10", 0, 4) + ".",
    "Layer (REPORTED): the three main verbs of 4:10 (rp:Rev.4.10:0, :12, :21 and their twins) are futures, and lemma row G3752 in Abbott-Smith (K_AS_STRONG) gives 'whenever' and lists Re 4:9. The sentence states what follows whenever the creatures give glory; the row rests its onset on 'a narrative verb with a new subject' (§8 rule 6) and does not disclose, under 'Against the onset', that these verbs are futures answering a temporal clause.",
    "The other signal, a response by another group, stands in both witnesses, so the seam is weakened and not removed. " + QN],
    fix(r, BR, "Also against it: ", "Also against it: the main verbs of 4:10 are futures that answer the temporal clause of 4:9, and the subject of that clause, " + c("rp", "4.9", 3, 4) + ", is the group that spoke in 4:8, so the signal of a narrative verb with a new subject is weaker here than at a past narrative verb (INFERRED). Further against it: "))
o10 = f(r, BR, "Under §6 of book_strategy_Rev.md a hymn with its introduction", "does (EXTRACTED).")
N6 = "a hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it (EXTRACTED). "
i10 = add(10, r, BR, "DEFECT", "row", [
    "book_strategy_Rev.md §6, Granularity: 'A hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it; otherwise it stays in the row of the scene it answers.' The row reports one of the two conditions, stamps it EXTRACTED, and leaves out the other condition and the 'otherwise'.",
    "The condition left out is the one the Greek does not meet: the first speech-introducing form of the span is " + s("rp", "4.10", 28) + " at Rev.4.10 in both witnesses, and the row opens at Rev.4.9. The row says so itself one sentence earlier ('" + f(r, BR, "4:9, its opening verse, lacks", "(MEASURED)") + "').",
    "The type throne_scene is right on that ground; what fails is the use of the hymn clause to support the row. " + QN],
    fix(r, BR, o10, "Under §6 of book_strategy_Rev.md " + N6 + "Here " + c("rp", "5.1", 0, 1) + " meets the second condition, but " + c("rp", "4.10", 28) + " stands one verse after the opening, so the clause gives this row no support as a hymn row (INFERRED)."))
o11 = f(r, SR, "Against it: the speech of 4:8 is closed", "does (EXTRACTED).")
i11 = add(11, r, SR, "DEFECT", "row", [
    "The same report of §6 as in L2O-W3-010, here as a reason against the one-row rival: '" + o11 + "' book_strategy_Rev.md §6 makes the hymn row depend on its introduction verse opening it; " + s("rp", "4.10", 28) + " stands at Rev.4.10 and the row opens at Rev.4.9. By the rule's own 'otherwise' the clause speaks for the rival, the scene the hymn answers.",
    "The first half of the sentence, that the speech of 4:8 is closed by a response by another group, is a conclusion under §8 rule 6 and stands under the one tier word EXTRACTED; the rationale stamps it INFERRED. " + QN],
    fix(r, SR, o11, "Against it: the speech of 4:8 is closed by a response by another group, " + fall + " (INFERRED). §6 of book_strategy_Rev.md gives no support against it: " + N6 + "The introduction " + c("rp", "4.10", 28) + " stands at 4:10, one verse after this row opens (EXTRACTED) from Rev_rp.txt."))
o12 = "which a row never does under book_strategy_Rev.md §5 (EXTRACTED)"
st = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
sec = {}; cur = ""
for n, l in enumerate(st, 1):
    if l.startswith("## "): cur = l[3:5]
    if "straddl" in l: sec.setdefault(cur, []).append(n)
print("straddl by section", sec); assert "§5" not in sec and "§8" in sec
i12 = add(12, r, SR, "DEFECT", "wording", [
    "g2_rows12.py on book_strategy_Rev.md: the stem 'straddl' stands in §1 (line 7), §8 (line 276) and §9 (line 293), and nowhere in §5. The rule the row extracts is §8 rule 1: 'A row never straddles a parent seam.'",
    "The seam 4:11/5:1 itself is in the §5 table, so only the section named for the rule is wrong."],
    fix(r, SR, o12, "which a row never does under book_strategy_Rev.md §8 rule 1 (EXTRACTED)"))
rf = R[r][RF]
L2 = [
 rec(r, BR, f(r, BR, "Onset, near side (4:9): ", fall), ["rp:Rev.4.9:1", "rp:Rev.4.9:2", "rp:Rev.4.10:0", "rp:Rev.4.10:4"], [wr("rp:Rev.4.9:1"), wr("sbl:Rev.4.9:1"), wr("rp:Rev.4.9:2"), wr("sbl:Rev.4.9:2"), wr("rp:Rev.4.10:0"), wr("sbl:Rev.4.10:0"), wr("rp:Rev.4.10:4"), wr("sbl:Rev.4.10:4")], "HOLDS", i7),
 rec(r, BR, f(r, BR, "their verb is a narrative verb", "with a new subject"), ["rp:Rev.4.10:0", "rp:Rev.4.10:12", "rp:Rev.4.10:21"], [wr("rp:Rev.4.10:0"), wr("sbl:Rev.4.10:0"), wr("rp:Rev.4.10:12"), wr("sbl:Rev.4.10:12"), wr("rp:Rev.4.10:21"), wr("sbl:Rev.4.10:21"), lx("G3752", "abbott_smith")], "UNAVAILABLE", i9),
 rec(r, BR, f(r, BR, "a narrative verb in the first person, with a new object", bib), ["rp:Rev.5.1:1", "rp:Rev.5.1:10"], [wr("rp:Rev.5.1:1"), wr("sbl:Rev.5.1:1"), wr("rp:Rev.5.1:10"), wr("sbl:Rev.5.1:10")], "HOLDS", i8),
 rec(r, RF, rf[0], ["rp:Rev.4.9:1", "rp:Rev.4.9:2"], [wr("rp:Rev.4.9:1"), wr("rp:Rev.4.9:2")], "HOLDS"),
 rec(r, RF, rf[1], ["sbl:Rev.4.9:2"], [wr("sbl:Rev.4.9:2")], "HOLDS"),
 rec(r, SR, f(r, SR, "the temporal clause ", "has its main verbs in 4:10"), ["rp:Rev.4.9:1", "rp:Rev.4.10:0", "rp:Rev.4.10:12", "rp:Rev.4.10:21"], [wr("rp:Rev.4.9:1"), wr("rp:Rev.4.10:0"), wr("rp:Rev.4.10:12"), wr("rp:Rev.4.10:21")], "HOLDS"),
 rec(r, DN, f(r, DN, "with a sign at the pronoun", "before the infinitive"), ["sbl:Rev.4.11:7", "sbl:Rev.4.11:8", "rp:Rev.4.11:10"], [wr("sbl:Rev.4.11:7"), wr("sbl:Rev.4.11:8"), wr("rp:Rev.4.11:10")], "HOLDS"),
 rec(r, DN, f(r, DN, "opens 5:1 with a narrative verb", "in the first person"), ["rp:Rev.5.1:1"], [wr("rp:Rev.5.1:1"), wr("sbl:Rev.5.1:1")], "HOLDS"),
 rec(r, DN, f(r, DN, "The creatures spoke of God in the third person at 4:8", c("rp", "4.11", 19, 21)), ["rp:Rev.4.8:33", "rp:Rev.4.11:1", "rp:Rev.4.11:20", "rp:Rev.4.11:21"], [wr("rp:Rev.4.8:33"), wr("sbl:Rev.4.8:34"), wr("rp:Rev.4.11:1"), wr("sbl:Rev.4.11:1"), wr("rp:Rev.4.11:20"), wr("rp:Rev.4.11:21"), wr("sbl:Rev.4.11:19")], "HOLDS"),
]
C2 = [
 ch(STEP[0], "34 Greek strings, each cited to its verse, are exact substrings of Rev_rp.txt or Rev_sbl.txt (s07_collate.py, 0 misses); the row reports 34 and no WEB quotation, and has none."),
 ch(STEP[1], "Sign verses and difference verses of 4:9-4:11 computed from the witnesses are 4:9 and 4:11, the row's lists. Only " + s("rp", "4.9", 0, 2) + " at 4:9 is not contiguous in SBLGNT, and " + s("sbl", "4.9", 0, 2) + " is disclosed. At 4:11 SBLGNT's reading at the pronoun is disclosed with its two words fewer, which the bytes bear out; the second sign of 4:11 stands directly after the quoted " + s("rp", "4.11", 19, 21) + " and no quoted word falls on it. No rival is rejected on a word SBLGNT lacks: the particle of 4:9 is in both."),
 ch(STEP[2], "Span Rev.4.9-Rev.4.11 ends at the parent seam 4:11/5:1 and straddles nothing; offset zero on the WEB face; no token at 12:18. The rule against straddling is cited to §5 and stands in §8 rule 1 (" + i12 + ")."),
 ch(STEP[3], "Onset 4:8/4:9: the Greek is divided. 4:9 opens with a connective and a dependent clause, " + s("rp", "4.9", 0, 2) + ", whose subject is the speaker of 4:8; the new subject, " + s("rp", "4.10", 1, 4) + ", and the introduction " + s("rp", "4.10", 28) + " come in 4:10, and the futures of 4:10 answer the clause (" + i9 + "). The close of 4:8 is a finished speech, " + s("rp", "4.8", 32, 39) + ". Close 4:11/5:1: the Greek bears it, with a speech in the second person ending on " + s("rp", "4.11", 30) + " and " + s("rp", "5.1", 0, 1) + " opening 5:1 in the first person in both witnesses; against it, " + s("rp", "5.1", 5, 9) + " continues, as the row says."),
 ch(STEP[4], "pmarks_Rev.json: no RP pilcrow at 4:9, 4:10, 4:11 or 5:1 and none mid-verse in the span, as the row says; nothing is concluded at 5:1, a chapter's first verse. WEB starts at 4:9 and 5:1 are named and not used. At 4:9 a WEB start stands where RP has no pilcrow, and the row does not let the one stand for the other."),
 ch(STEP[5], "rev_web_departures.v1.json lists no departure in 4:9-4:11; the row quotes no WEB wording and argues from RP, with the second person of 4:11 read in " + s("rp", "4.11", 19, 21) + "."),
 ch(STEP[6], "The clause structure of 4:9-4:10 is EXTRACTED in the rationale and INFERRED in entry [0] (" + i7 + "); the person label at 5:1 stands under EXTRACTED (" + i8 + "). The person labels of 4:8 and 4:11 in device_notes are INFERRED, as §8 rule 3 asks."),
 ch(STEP[7], "Nine claims re-checked. Eight hold on both witnesses' parses: the particle and verb of 4:9, the main verbs of 4:10, the infinitive and pronoun of 4:11, third person at 4:8 against second person at 4:11, first person at 5:1. For one, 'a narrative verb' at 4:10, the layer has no such category and reports futures (" + i9 + ")."),
]
if __name__ == "__main__":
    for rid, cks, lrs, nxt, n in (("W3-001", C1, L1, "W3-002", 1), ("W3-002", C2, L2, "W3-003", 2)):
        it = {"row_id": rid, "findings": F[rid], "rows_checked": {"row_id": rid, "checks": cks, "layer_recheck": lrs}}
        mode = "wb" if n == 1 else "ab"
        open(W + r"\items.jsonl", mode).write((json.dumps(it, ensure_ascii=False) + "\n").encode("utf-8"))
        open(W + r"\cursor.json", "wb").write(json.dumps({"next": nxt, "saved": n}).encode("utf-8"))
        print(rid, "findings", len(F[rid]), "claims", len(lrs), "verdicts", [x["verdict"] for x in lrs])
