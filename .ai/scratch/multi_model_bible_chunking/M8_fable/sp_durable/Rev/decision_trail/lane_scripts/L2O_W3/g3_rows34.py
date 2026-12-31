from g1_common import *
BR, SR, DN, RF = "boundary_rationale", "strongest_rejected_alternative", "device_notes", "boundary_evidence_refs"
F = {"W3-003": [], "W3-004": []}
def add(n, rid, field, kind, tier, ev, fx):
    F[rid].append({"id": "L2O-W3-%03d" % n, "row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": ev, "exact_correction": fx})
    return "L2O-W3-%03d" % n
r = "W3-003"; rf = R[r][RF]
o = "RP has a 3pl object pronoun and a 3pl verb where the WEB has 'us' and 'we';"
i13 = add(13, r, DN, "CONCERN", "wording", [
    "Row bytes: the disclosure line of rev_web_departures.v1.json for Rev.5.10 is pasted after the attribution lines with no verse, no file and no tier word: '" + f(r, DN, "RP has a 3pl object pronoun", "argue from the third person.") + "'",
    "In this row the line is not self-explaining: Rev_rp.txt Rev.5.9 has another object pronoun in the same song, " + s("rp", "5.9", 17, 21) + ", which rp:Rev.5.9:21 parses as first person plural (REPORTED), and Rev.5.10 has " + s("rp", "5.10", 0, 2) + ". Read without its verse, the line is false of 5:9.",
    "_validate_writer_part_rev.py (rule WRB) requires the line verbatim, so the remedy only prefixes it; its last sentence is an instruction to a writer and stays because the pinned line holds it. book_strategy_Rev.md §8 rule 3 asks a tier word for a witness reading."],
    fix(r, DN, o, "Departure verse 5:10, the disclosure line of rev_web_departures.v1.json (EXTRACTED): " + o))
ob1 = c("rp", "5.9", 17, 21); ob3 = c("rp", "5.10", 0, 2); vb = c("rp", "5.10", 9, 13)
L3 = [
 rec(r, BR, "the narrative verb in the first person at 5:1", ["rp:Rev.5.1:1"], [wr("rp:Rev.5.1:1"), wr("sbl:Rev.5.1:1")], "HOLDS"),
 rec(r, BR, f(r, BR, "the object turns from the first person, ", ob1), ["rp:Rev.5.9:21"], [wr("rp:Rev.5.9:21")], "HOLDS"),
 rec(r, BR, f(r, BR, "to the third, ", ob3), ["rp:Rev.5.10:2"], [wr("rp:Rev.5.10:2"), wr("sbl:Rev.5.10:2")], "UNAVAILABLE"),
 rec(r, BR, "the second-person address goes on", ["rp:Rev.5.9:18", "rp:Rev.5.10:1"], [wr("rp:Rev.5.9:18"), wr("sbl:Rev.5.9:18"), wr("rp:Rev.5.10:1"), wr("sbl:Rev.5.10:1")], "HOLDS"),
 rec(r, BR, "These are narrative verbs in the first person", ["rp:Rev.5.11:1", "rp:Rev.5.11:3"], [wr("rp:Rev.5.11:1"), wr("sbl:Rev.5.11:1"), wr("rp:Rev.5.11:3"), wr("sbl:Rev.5.11:3")], "HOLDS"),
 rec(r, RF, rf[6], ["sbl:Rev.5.6:16"], [wr("rp:Rev.5.6:16"), wr("sbl:Rev.5.6:16")], "HOLDS"),
 rec(r, RF, rf[11], ["rp:Rev.5.9:21"], [wr("rp:Rev.5.9:21")], "HOLDS"),
 rec(r, RF, rf[12], ["sbl:Rev.5.9:20"], [wr("sbl:Rev.5.9:20")], "HOLDS"),
 rec(r, RF, rf[17], ["sbl:Rev.5.11:3", "sbl:Rev.5.11:4", "rp:Rev.5.11:4"], [wr("sbl:Rev.5.11:3"), wr("sbl:Rev.5.11:4"), wr("rp:Rev.5.11:4")], "HOLDS"),
 rec(r, DN, "RP has a 3pl object pronoun", ["rp:Rev.5.10:2"], [wr("rp:Rev.5.10:2"), wr("sbl:Rev.5.10:2")], "UNAVAILABLE", i13),
 rec(r, DN, "a 3pl verb where the WEB has 'us' and 'we'; SBLGNT agrees with RP in person", ["rp:Rev.5.10:10", "sbl:Rev.5.10:10"], [wr("rp:Rev.5.10:10"), wr("sbl:Rev.5.10:10")], "HOLDS", i13),
 rec(r, DN, f(r, DN, "RP speaks of the redeemed in the third person at 5:10", vb), ["rp:Rev.5.10:2", "rp:Rev.5.10:10"], [wr("rp:Rev.5.10:2"), wr("rp:Rev.5.10:10")], "HOLDS"),
 rec(r, DN, f(r, DN, "At 5:9 RP has the first person plural object, ", ob1), ["rp:Rev.5.9:21"], [wr("rp:Rev.5.9:21")], "HOLDS"),
 rec(r, DN, "its signs at the noun and at the verb", ["sbl:Rev.5.10:6", "sbl:Rev.5.10:10"], [wr("sbl:Rev.5.10:6"), wr("sbl:Rev.5.10:10")], "HOLDS"),
 rec(r, DN, f(r, DN, "opens 5:6 with a narrative verb", "in the first person"), ["rp:Rev.5.6:1"], [wr("rp:Rev.5.6:1"), wr("sbl:Rev.5.6:1")], "HOLDS"),
]
C3 = [
 ch(STEP[0], "72 Greek strings, each cited to its verse, are exact substrings of Rev_rp.txt or Rev_sbl.txt (s07_collate.py, 0 misses); the row reports 72. The three WEB quotations, two at 5:10 and one at 5:9, are in Rev_web_clean.txt."),
 ch(STEP[1], "Sign verses computed over 5:1-5:10 are 5:1-5:6 and 5:8-5:10, difference verses the same without 5:4, the row's two lists; the sign at 5:4 with no difference is named as UNAVAILABLE in content. RP words that SBLGNT does not print as a run, or that fall on a sign, stand at 5:2, 5:6, 5:8, 5:9, 5:10 and 5:11, and SBLGNT's wording is disclosed at each. The turn of person in the song is a fact of RP alone, since SBLGNT has no pronoun at 5:9 (" + s("sbl", "5.9", 18, 24) + "); the row discloses that and rests no rejection on it."),
 ch(STEP[2], "Span Rev.5.1-Rev.5.10 opens at the parent seam 4:11/5:1 and lies inside P12 (5:1-5:14); offset zero on the WEB face; no token at 12:18. The series register lists no member in the span, as the row says."),
 ch(STEP[3], "Onset 4:11/5:1: the Greek bears it. 4:11 ends a speech in the second person, " + s("rp", "4.11", 23, 30) + ", and 5:1 opens " + s("rp", "5.1", 0, 1) + " in both witnesses. Interior 5:5/5:6: the same formula, " + s("rp", "5.6", 0, 1) + ", after a finished speech and with a new noun, so the Greek would bear a seam there too; the row weighs it and keeps it internal under §2 limit (a). Close 5:10/5:11: the Greek bears it, with the song ending on " + s("rp", "5.10", 9, 13) + " (SBLGNT " + s("sbl", "5.10", 9, 13) + ") and two first-person verbs in 5:11, " + s("rp", "5.11", 0, 3) + "."),
 ch(STEP[4], "pmarks_Rev.json: no RP pilcrow at 5:1, at any of 5:2-5:10 or at 5:11, and none mid-verse, as the row says; nothing is concluded at 5:1, a chapter's first verse. WEB starts at 5:1, 5:6 and 5:11 are named and not used, also where the rival seam 5:5/5:6 is weighed."),
 ch(STEP[5], "5:10 is in rev_web_departures.v1.json. The row quotes RP, " + s("rp", "5.10", 0, 2) + " and " + s("rp", "5.10", 9, 13) + ", discloses the WEB's 'us' and 'we', and argues from the third person, as §8 rule 10 asks. At 5:9 the WEB's 'us' follows RP's " + s("rp", "5.9", 21) + " and the row says so. The pasted disclosure line names no verse (" + i13 + ")."),
 ch(STEP[6], "Person labels at 5:1, 5:9, 5:10 and 5:11 carry INFERRED in the sentence or in the sentence directly beside it; witness readings carry EXTRACTED with the file. The pasted line carries no tier word (" + i13 + ")."),
 ch(STEP[7], "Fifteen claims re-checked; thirteen hold. For two, that the object pronoun of 5:10 is third person, the parses of rp:Rev.5.10:2 and sbl:Rev.5.10:2 give case, number and gender and no person, so the layer is silent; the third person plural verb of the same verse is REPORTED in both. The two editions parse the Lamb and its two participles at 5:6 in different cases; no claim of the row rests on the case, and the three tokens are listed in end_review."),
]
r = "W3-004"; rf = R[r][RF]
eld = c("sbl", "5.14", 6, 11)
o14 = eld + " (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt."
i14 = add(14, r, BR, "CONCERN", "tier", [
    "Row bytes: '" + f(r, BR, "The elders then act with narrative verbs", "from Rev_rp.txt and Rev_sbl.txt.") + "' The words are EXTRACTED; that they are narrative verbs, an end signal of §8 rule 6, is a reading. The same row stamps the same reading (INFERRED) for 5:11 and for 6:1.",
    "The reading is sound: rp:Rev.5.14:10, rp:Rev.5.14:12 and their twins are third person plural aorist indicatives (REPORTED) in both witnesses. Only the tier word is other than its evidence (§8 rule 3)."],
    fix(r, BR, o14, eld + " (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt, read as narrative verbs (INFERRED)."))
lst = list(rf); nl = list(lst); assert nl[7].endswith("per rev_device_inventory.json (EXTRACTED).")
tl = ", then narrative verbs with a new subject, " + s("rp", "5.14", 7, 12) + ", per rev_device_inventory.json (EXTRACTED)."
assert nl[7].endswith(tl)
nl[7] = nl[7][:-len(tl)] + ", per rev_device_inventory.json (EXTRACTED), then narrative verbs with a new subject, " + s("rp", "5.14", 7, 12) + ", read in Rev_rp.txt (INFERRED)."
i15 = add(15, r, RF, "CONCERN", "tier", [
    "Entry [7]: '" + lst[7] + "' rev_device_inventory.json carries the AMEN hit at Rev.5.14 (AMEN_PAIRS) and no family for the falling of the elders, so the second half is not extracted from the file it names; 'narrative verbs with a new subject' is a reading of Rev_rp.txt Rev.5.14.",
    "s09_lex.py on citation_sweep_constants: the only family at 5:14 is AMEN."], fix(r, RF, lst, nl))
L4 = [
 rec(r, BR, "with a sign at the verb", ["sbl:Rev.5.11:3"], [wr("sbl:Rev.5.11:3")], "HOLDS"),
 rec(r, BR, "the narrative verbs in the first person at 5:11", ["rp:Rev.5.11:1", "rp:Rev.5.11:3"], [wr("rp:Rev.5.11:1"), wr("sbl:Rev.5.11:1"), wr("rp:Rev.5.11:3"), wr("sbl:Rev.5.11:3")], "HOLDS"),
 rec(r, BR, f(r, BR, "The elders then act with narrative verbs", eld), ["rp:Rev.5.14:10", "rp:Rev.5.14:12", "sbl:Rev.5.14:9", "sbl:Rev.5.14:11"], [wr("rp:Rev.5.14:10"), wr("rp:Rev.5.14:12"), wr("sbl:Rev.5.14:9"), wr("sbl:Rev.5.14:11")], "HOLDS", i14),
 rec(r, RF, rf[1], ["sbl:Rev.5.11:3", "sbl:Rev.5.11:4", "rp:Rev.5.11:4"], [wr("sbl:Rev.5.11:3"), wr("sbl:Rev.5.11:4"), wr("rp:Rev.5.11:4")], "HOLDS"),
 rec(r, RF, rf[7], ["rp:Rev.5.14:9", "rp:Rev.5.14:10", "rp:Rev.5.14:12"], [wr("rp:Rev.5.14:9"), wr("rp:Rev.5.14:10"), wr("rp:Rev.5.14:12")], "HOLDS", i15),
 rec(r, DN, f(r, DN, "opens 6:1 with a narrative verb", "in the first person"), [], [], "UNAVAILABLE"),
]
C4 = [
 ch(STEP[0], "38 Greek strings, each cited to its verse, are exact substrings of Rev_rp.txt or Rev_sbl.txt (s07_collate.py, 0 misses); the row reports 38. The one WEB quotation, at 5:11, is in Rev_web_clean.txt."),
 ch(STEP[1], "Sign verses and difference verses over 5:11-5:14 are all four verses, the row's lists. RP words that meet a sign or are not a run in SBLGNT stand at 5:10, 5:11, 5:13, 5:14 and 6:1, and SBLGNT is disclosed at each. The amen of 5:13 is in RP alone (SBLGNT ends " + s("sbl", "5.13", 45, 49) + "); the row rests its close on the amen of 5:14, which both print. The quotation " + s("rp", "5.12", 3, 8) + " is a run in SBLGNT, clear of the sign of 5:12."),
 ch(STEP[2], "Span Rev.5.11-Rev.5.14 ends at the parent seam 5:14/6:1 and straddles nothing; offset zero on the WEB face; no token at 12:18; 6:1 is named as the opening seal verse of the §5 register and no member is claimed for the span."),
 ch(STEP[3], "Onset 5:10/5:11: the Greek bears it. The song ends on " + s("rp", "5.10", 9, 13) + " and 5:11 opens " + s("rp", "5.11", 0, 3) + " in both witnesses, with a new group in " + s("rp", "5.11", 6, 7) + "; RP sets " + s("rp", "5.11", 4) + " before the noun and SBLGNT does not. Close 5:14/6:1: the Greek bears it. The amen and two third person plural verbs end 5:14, " + s("rp", "5.14", 7, 12) + ", and 6:1 opens " + s("rp", "6.1", 0, 1) + " in both witnesses; RP then has " + s("rp", "6.1", 2) + " where SBLGNT has " + s("sbl", "6.1", 2) + ", disclosed."),
 ch(STEP[4], "pmarks_Rev.json: no RP pilcrow at 5:11, 5:12, 5:13, 5:14 or 6:1 and none mid-verse, as the row says; nothing is concluded at 6:1, a chapter's first verse. WEB starts at 5:11, 5:13, 5:14 and 6:1 are named and not used, although two of them fall inside the row."),
 ch(STEP[5], "rev_web_departures.v1.json lists no departure in 5:11-5:14. The WEB's 'something like a voice' at 5:11 follows RP's " + s("rp", "5.11", 4, 5) + "; the row quotes it as a face only."),
 ch(STEP[6], "The narrative verbs of 5:14 stand under EXTRACTED in the rationale (" + i14 + ") and in entry [7] (" + i15 + "); those of 5:11 and 6:1 stand under INFERRED. The absence of the amen at 5:13 in SBLGNT is MEASURED with its script named, and s07_collate.py finds the same."),
 ch(STEP[7], "Six claims re-checked; five hold on both witnesses' parses. The sixth, the first person at 6:1, has no word row to test it: 6:1 lies outside the part's extract (4:1-5:14), so it is UNAVAILABLE here and not counted against the row. RP's word for amen at 5:14 (rp:Rev.5.14:6) carries a code the layer leaves undecoded; the row makes no parse claim on it."),
]
if __name__ == "__main__":
    done = [l for l in open(W + r"\items.jsonl", encoding="utf-8").read().splitlines() if json.loads(l)["row_id"] in ("W3-001", "W3-002")]
    assert len(done) == 2
    for rid, cks, lrs, nxt in (("W3-003", C3, L3, "W3-004"), ("W3-004", C4, L4, "DONE")):
        done.append(json.dumps({"row_id": rid, "findings": F[rid], "rows_checked": {"row_id": rid, "checks": cks, "layer_recheck": lrs}}, ensure_ascii=False))
        open(W + r"\items.jsonl", "wb").write(("\n".join(done) + "\n").encode("utf-8"))
        open(W + r"\cursor.json", "wb").write(json.dumps({"next": nxt, "saved": len(done)}).encode("utf-8"))
        print(rid, "findings", len(F[rid]), "claims", len(lrs), [x["verdict"] for x in lrs])
