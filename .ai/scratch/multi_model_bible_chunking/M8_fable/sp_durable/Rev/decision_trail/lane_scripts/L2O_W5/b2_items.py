"""Builds work/items.jsonl (one finished record per row) and work/cursor.json."""
from lib_l2o import *
FD = json.load(open(W + "/findings.json", encoding="utf-8"))
nruns = dict(re.findall(r"^(W5-\d+) greek runs bound: (\d+)$", open(W + "/collate.txt", encoding="utf-8").read(), re.M))
FID = lambda n: "L2O-W5-%03d" % n
def key(t):
    face, ref, i = t.split(":")
    return words["%s:Rev.%s:%s" % (face, ref, i)]["lexeme_keys"][0]
def C(rid, field, start, end, toks, lex, verdict, n=None, idx=None):
    ids, lr = [], []
    for t in toks:
        face, ref, i = t.split(":")
        k = "%s:Rev.%s:%s" % (face, ref, i)
        d = words[k]["parse_code"]; ids.append(k)
        lr.append({"row": k, "field": "parse_code", "tier": d["tier"], "src": d["src"]})
    for t in lex:
        o = lem[key(t)]
        part = next(p for p in ("abbott_smith", "tbesg") if [e for e in o["lexicon"][p] if e["key"] != "K_AS_LEMMA_UNNUMBERED"])
        e = [e for e in o["lexicon"][part] if e["key"] != "K_AS_LEMMA_UNNUMBERED"][0]
        lr.append({"row": o["key"], "field": "lexicon." + part, "tier": e["tier"], "src": e["src"]})
    return {"claim": {"field": field, "text": cut(rid, field, start, end, idx)}, "tokens": ids, "layer_rows": lr, "verdict": verdict, "finding_id": FID(n) if n else None}
RAT, SRA, DEV, REF = "boundary_rationale", "strongest_rejected_alternative", "device_notes", "boundary_evidence_refs"
def ridx(rid, head):
    return [i for i, e in enumerate(rows[rid][REF]) if e.startswith(head)][0]
L = {}
L["W5-001"] = [
    C("W5-001", RAT, "w5_measure.py finds the noun", "and not at 8:7", tw("8.7", 2, 3) + tw("8.8", 2, 3) + tw("8.10", 2, 3) + tw("8.12", 2, 3) + tw("9.1", 2, 3) + tw("9.13", 2, 3), ["rp:8.8:3"], "HOLDS"),
    C("W5-001", RAT, "This row reads the noun-less ordinal at 8:7", None, tw("8.7", 2, 3), ["rp:8.7:2"], "HOLDS"),
    C("W5-001", RAT, "the third burning", None, tw("8.7", 22, 28, 33), ["rp:8.7:33"], "HOLDS"),
    C("W5-001", SRA, "8:6 narrates readiness,", "(rp:Rev.8.6)", tw("8.6", 9), ["rp:8.6:9"], "HOLDS"),
    C("W5-001", DEV, "RP and SBLGNT have a 3sg passive verb after the paired subject (hail and fire)", None, tw("8.7", 6, 8, 13), [], "HOLDS", 1),
    C("W5-001", DEV, "the text numbers its sounding", "(rp:Rev.8.7)", tw("8.7", 2), ["rp:8.7:2"], "HOLDS")]
L["W5-002"] = [
    C("W5-002", RAT, "8:9 closes on the ships,", "and its verb", ["rp:8.9:16", "rp:8.9:17", "sbl:8.9:17", "sbl:8.9:18"], ["rp:8.9:16"], "HOLDS", 2),
    C("W5-002", DEV, "and the text gives its ordinal as", "(rp:Rev.8.8)", tw("8.8", 2), ["rp:8.8:2"], "HOLDS"),
    C("W5-002", RAT, "the next TRUMPET verse with its ordinal", None, tw("8.10", 2), ["rp:8.10:2"], "HOLDS")]
L["W5-003"] = [
    C("W5-003", RAT, "8:9 closes on the ships,", "and a verb", ["rp:8.9:16", "rp:8.9:17", "sbl:8.9:17", "sbl:8.9:18"], ["rp:8.9:16"], "HOLDS", 2),
    C("W5-003", RAT, "8:11 names the fallen star,", "(rp:Rev.8.11)", tw("8.11", 2, 4), ["rp:8.11:2", "rp:8.11:4"], "HOLDS"),
    C("W5-003", DEV, "8:10 is a trumpet verse whose ordinal the text gives as", "(rp:Rev.8.10)", tw("8.10", 2), ["rp:8.10:2"], "HOLDS")]
L["W5-004"] = [
    C("W5-004", DEV, "with the ordinal", "(rp:Rev.8.12)", tw("8.12", 2), ["rp:8.12:2"], "HOLDS"),
    C("W5-004", RAT, "the night's share in the darkening", None, tw("8.12", 22, 36, 37), ["rp:8.12:36", "rp:8.12:22"], "HOLDS"),
    C("W5-004", RAT, "which counts off a woe that 8:13 announced", None, tw("9.12", 3), ["rp:9.12:3"], "HOLDS")]
L["W5-005"] = [
    C("W5-005", RAT, "A speech form,", "(rp:Rev.8.13)", tw("8.13", 9), ["rp:8.13:9"], "HOLDS"),
    C("W5-005", RAT, "brings in the eagle's cry", None, tw("8.13", 5), ["rp:8.13:5"], "HOLDS"),
    C("W5-005", RAT, "a narrative verb with a new subject", None, tw("9.1", 3, 4), [], "HOLDS", 5),
    C("W5-005", DEV, "gives the woes no ordinal there", None, tw("8.13", 12, 13, 14), [], "HOLDS")]
L["W5-006"] = [
    C("W5-006", DEV, "9:1 is a trumpet verse with the ordinal", "(rp:Rev.9.1)", tw("9.1", 2), ["rp:9.1:2"], "HOLDS"),
    C("W5-006", DEV, "9:12 is a woe notice whose ordinal the text gives as", "(rp:Rev.9.12)", tw("9.12", 3), ["rp:9.12:3"], "HOLDS"),
    C("W5-006", RAT, "so the locusts' term of torment spans the middle of the row", None, ["rp:9.5:9", "sbl:9.5:9"] + tw("9.5", 10, 11) + tw("9.10", 15, 18, 19), ["rp:9.5:9", "rp:9.10:15"], "HOLDS")]
L["W5-007"] = [
    C("W5-007", DEV, "the text giving the ordinal", "(rp:Rev.9.13)", tw("9.13", 2), ["rp:9.13:2"], "HOLDS"),
    C("W5-007", RAT, "The voice addresses the angel of this sounding,", "(rp:Rev.9.14)", tw("9.14", 2, 3, 4, 5), [], "HOLDS"),
    C("W5-007", RAT, "and its command", "(rp:Rev.9.14)", tw("9.14", 8), ["rp:9.14:8"], "HOLDS"),
    C("W5-007", RAT, "9:15 narrates with a new subject,", "(rp:Rev.9.15)", tw("9.15", 1, 4), [], "HOLDS"),
    C("W5-007", RAT, "restates the seeing inside the scene", None, tw("9.17", 2), ["rp:9.17:2"], "HOLDS"),
    C("W5-007", RAT, "and their refusal", "(rp:Rev.9.20)", ["rp:9.20:12", "rp:9.20:13", "sbl:9.20:12", "sbl:9.20:13"], ["rp:9.20:13"], "CONFLICTS", 7)]
L["W5-008"] = [
    C("W5-008", RAT, "The angel's open scroll,", "(rp:Rev.10.2)", ["rp:10.2:6", "rp:10.2:7", "sbl:10.2:6", "sbl:10.2:7"], ["rp:10.2:6", "rp:10.2:7"], "HOLDS"),
    C("W5-008", RAT, "which forbids the writing with", "(rp:Rev.10.4)", tw("10.4", 15, 22, 24), ["rp:10.4:15"], "CONFLICTS", 8),
    C("W5-008", RAT, "takes the angel of 10:1 back up by a relative clause", None, tw("10.5", 3, 4), ["rp:10.5:3"], "HOLDS"),
    C("W5-008", RAT, "10:6 holds the oath", None, tw("10.6", 1), ["rp:10.6:1"], "HOLDS"),
    C("W5-008", RAT, "with a duration phrase", None, tw("10.6", 4, 6, 8), ["rp:10.6:6"], "HOLDS"),
    C("W5-008", RAT, "with a comparison clause after it to the verse's end", None, tw("10.7", 18, 19), ["rp:10.7:18"], "HOLDS")]
L["W5-009"] = [
    C("W5-009", RAT, "a comparison clause ends the verse", None, tw("10.7", 18, 19), ["rp:10.7:18"], "HOLDS"),
    C("W5-009", RAT, "and its command", "(rp:Rev.10.8)", tw("10.8", 14, 15), [], "HOLDS"),
    C("W5-009", RAT, "10:9-10:10 narrate the act in the first person", None, ["rp:10.9:1", "sbl:10.9:1"] + tw("10.10", 1, 10, 23), [], "HOLDS"),
    C("W5-009", RAT, "and the angel's words", "come true in", tw("10.9", 14, 16, 19) + tw("10.10", 25), ["rp:10.9:19"], "CONFLICTS", 9),
    C("W5-009", RAT, "a plural verb with no subject named", None, tw("10.11", 1), [], "HOLDS"),
    C("W5-009", RAT, "the peoples over whom the seer must prophesy", None, tw("10.11", 7, 8), ["rp:10.11:7"], "HOLDS")]
L["W5-010"] = [
    C("W5-010", RAT, "the speech form", "(rp:Rev.11.1)", tw("11.1", 6, 9), ["rp:11.1:6"], "HOLDS"),
    C("W5-010", RAT, "The one who speaks with", "is not named in the text", tw("11.1", 3, 6), [], "HOLDS"),
    C("W5-010", RAT, "a first-person future", None, tw("11.3", 1), [], "HOLDS"),
    C("W5-010", REF, "first person inside the same speech", None, tw("11.3", 1, 5), [], "HOLDS", 11, ridx("W5-010", "rp:Rev.11.3 ")),
    C("W5-010", SRA, "its first-person", "(rp:Rev.11.3)", tw("11.3", 5), [], "HOLDS"),
    C("W5-010", SRA, "who then stay the subject through 11:13", None, tw("11.5", 2, 6) + tw("11.7", 7) + tw("11.10", 2) + tw("11.11", 7, 22) + tw("11.13", 6), [], "CONFLICTS", 10)]
allv = tw("11.4", 1) + tw("11.5", 4, 7, 13, 20, 24) + ["sbl:11.5:20"] + tw("11.6", 1, 9, 17, 31)
have = set(allv)
for i in range(40):
    o = words.get("sbl:Rev.11.6:%d" % i)
    if o and (o["parse_decoded"]["value"] or {}).get("person") and "sbl:11.6:%d" % i not in have:
        allv.append("sbl:11.6:%d" % i)
assert all("3" in words["%s:Rev.%s:%s" % tuple(t.split(":"))]["parse_code"]["value"] for t in allv)
for ref in ("11.4", "11.5", "11.6"):      # no first- or second-person form anywhere in either witness
    for k, o in words.items():
        if o["ref"] == "Rev." + ref:
            p = str((o["parse_decoded"].get("value") or {}).get("person", "")).lower()
            assert not p.startswith(("1", "2", "first", "second")), (k, p)
            assert "G1473" not in o["lexeme_keys"], k
L["W5-011"] = [
    C("W5-011", RAT, "with a first-person future", None, tw("11.3", 1), [], "HOLDS"),
    C("W5-011", RAT, "11:4 names them by a deictic,", "(rp:Rev.11.4)", tw("11.4", 0) + tw("11.6", 0), ["rp:11.4:0"], "HOLDS"),
    C("W5-011", RAT, "the witnesses staying the subject throughout", None, tw("11.5", 2, 6, 19) + tw("11.6", 8), [], "CONFLICTS", 13),
    C("W5-011", RAT, "and a clause of frequency", None, ["rp:11.6:29", "sbl:11.6:33"], ["rp:11.6:29"], "HOLDS", 12),
    C("W5-011", RAT, "a temporal clause that moves the narration to the end of their testimony", None, tw("11.7", 1, 2), ["rp:11.7:2"], "HOLDS"),
    C("W5-011", SRA, "the tense moves from the present of", "(rp:Rev.11.7)", tw("11.6", 1) + tw("11.7", 13) + tw("11.3", 1, 7), [], "HOLDS", 14),
    C("W5-011", DEV, "this lane reads no first person in 11:4-11:6", None, allv, [], "HOLDS")]
L["W5-012"] = [
    C("W5-012", RAT, "and a clause of frequency", None, ["rp:11.6:29", "sbl:11.6:33"], ["rp:11.6:29"], "HOLDS", 12),
    C("W5-012", REF, "a temporal clause", None, tw("11.7", 1, 2), [], "HOLDS", None, ridx("W5-012", "rp:Rev.11.7 ")),
    C("W5-012", RAT, "11:9 and 11:11 both give the span of days,", "(rp:Rev.11.9)", ["rp:11.9:14", "rp:11.9:15", "rp:11.9:16", "sbl:11.9:14", "sbl:11.9:15", "sbl:11.9:17"], ["rp:11.9:16"], "CONFLICTS", 16),
    C("W5-012", RAT, "At 11:11 the narration turns to aorists with a new subject", None, tw("11.11", 7, 12, 16), [], "HOLDS", 17),
    C("W5-012", RAT, "the first-person", "(rp:Rev.11.12)", ["rp:11.12:1", "sbl:11.12:1"], [], "HOLDS", 17),
    C("W5-012", RAT, "a narrative verb with a new subject", None, ["rp:11.12:1", "sbl:11.12:1"] + tw("11.12", 12), [], "HOLDS", 17),
    C("W5-012", RAT, "11:13 ends with a response by another group", None, tw("11.13", 25, 29), ["rp:11.13:25"], "HOLDS"),
    C("W5-012", DEV, "a third-person plural where RP's", "is first person", ["sbl:11.12:1", "rp:11.12:1"], [], "HOLDS", 18),
    C("W5-012", DEV, "where 11:11 resumes narration in the aorist", None, tw("11.11", 12), [], "HOLDS")]
L["W5-013"] = [
    C("W5-013", RAT, "11:13 ends with the survivors' response", None, tw("11.13", 25, 29), ["rp:11.13:25"], "HOLDS"),
    C("W5-013", RAT, "The verse then announces the third,", "(rp:Rev.11.14)", ["rp:11.14:8", "sbl:11.14:9"] + tw("11.14", 10), ["rp:11.14:8"], "HOLDS"),
    C("W5-013", DEV, "the text numbers the departed woe", "(rp:Rev.11.14)", tw("11.14", 3), ["rp:11.14:3"], "HOLDS"),
    C("W5-013", DEV, "announces the next as", "(rp:Rev.11.14)", ["rp:11.14:8", "sbl:11.14:9"], ["rp:11.14:8"], "HOLDS")]

S = {}   # steps 2, 4, 5, 6, 7 by hand; 1, 3, 8 by script
S["W5-001"] = {
 2: "Sign verse in span: 8:6, listed. It is a difference verse (RP %s, SBLGNT %s); the 8:6 quotations stop before that word and are contiguous and unsigned in SBLGNT. 8:7 carries no sign and no skeleton difference." % (g("rp", "8.6", 10), g("sbl", "8.6", 10)),
 4: "8:5/8:6: near side, the nominative catalogue ends 8:5 alike in both witnesses; far side, 8:6 opens on the plain connective and an articular subject, %s, whose articles look back to 8:2. No new formula, no change of person: the Greek is neutral on the seam and its back-reference favours the rival 8:2-8:6, which the row states and holds open. 8:7/8:8: ordinal, noun and aorist, %s, bear the close. Inside, the ordinal at 8:7 has no noun in either witness, so it leans on the noun of 8:6; the Greek supports keeping 8:6 with 8:7." % (g("rp", "8.6", 0, 8), g("rp", "8.8", 0, 4)),
 5: "RP verse-start pilcrows at 8:6 (onset), 8:7 (interior) and 8:8 (next verse) are all in rp_paragraph_starts and all named; no mid-verse site in the part; SBLGNT sign 8:6 named; WEB starts are not used.",
 6: "8:7 is the part's one entry in rev_web_departures.v1.json. The disclosure line is present but has no source or tier in that field and RP's verb is not quoted (L2O-W5-001). The argument does not rest on it.",
 7: "Device, mark and witness sentences carry EXTRACTED with the file named; the six-of-seven count is MEASURED and I re-measured it from both witness files. One stretch has no tier word (L2O-W5-001)."}
S["W5-002"] = {
 2: "Sign verses 8:8 and 8:9 listed. No quotation falls on a sign, but the close names 8:9's last word only as 'its verb', and that word is the signed difference: RP %s, SBLGNT %s (L2O-W5-002)." % (g("rp", "8.9", 17), g("sbl", "8.9", 18)),
 4: "8:7/8:8 and 8:9/8:10: each far side opens on the connective, an ordinal, the noun and the aorist (%s, and %s), the same in both witnesses. 8:9 opens on a lower-case connective in RP and continues the sentence. The Greek bears both seams and tells against a cut at 8:8/8:9." % (g("rp", "8.8", 0, 4), g("rp", "8.10", 0, 4)),
 5: "RP pilcrows at 8:8 (onset) and 8:10 (next verse) are in rp_paragraph_starts and named; 8:9 has none and the row says so; the four pilcrows of the rejected alternative (8:7, 8:8, 8:10, 8:12) are all in the list.",
 6: "No entry of rev_web_departures.v1.json falls in 8:8-8:9; the row quotes no WEB.",
 7: "Labels are plain (ordinal, verb); tiers match sources."}
S["W5-003"] = {
 2: "Sign verse 8:11 listed. 8:11 is not a difference verse (skeletons equal), so the sign before %s is a variant site whose content is UNAVAILABLE, and the row says exactly that. The 8:9 wording on the far side is the one named in L2O-W5-002." % g("rp", "8.11", 6, 7),
 4: "8:9/8:10 and 8:11/8:12 both turn on the ordinal formula in both witnesses (%s). 8:11 opens on the name of the star of 8:10, an articular genitive that looks back, so the Greek tells against a cut at 8:10/8:11." % g("rp", "8.12", 0, 4),
 5: "RP pilcrows at 8:10 (onset) and 8:12 (next verse) confirmed and named; none at 8:11, as stated.",
 6: "No departure entry in 8:10-8:11; no WEB quoted.",
 7: "The UNAVAILABLE at 8:11 is the right tier for the sign's content; other tiers match their files."}
S["W5-004"] = {
 2: "Sign verse 8:12 listed. The words quoted, %s and the formula, lie outside the signed span; the span itself (SBLGNT's order %s) is not quoted and not argued from." % (g("rp", "8.12", 34, 37), g("sbl", "8.12", 27, 33)),
 4: "8:11/8:12: the ordinal formula bears the onset. 8:12/8:13: near side ends on an adverb that closes the list, %s; far side turns from third person to first, %s, in both witnesses. The Greek bears the seam; the ordinal formula at 9:1 is the rival's evidence and the row says so." % (g("rp", "8.12", 34, 37), g("rp", "8.13", 0, 3)),
 5: "RP pilcrows at 8:12 (onset) and 8:13 (next verse) confirmed and named.",
 6: "No departure entry at 8:12; no WEB quoted.",
 7: "The C grade, the one-verse candidacy and the recorded rival are EXTRACTED and agree with book_strategy_Rev.md sections 5 and 6."}
S["W5-005"] = {
 2: "Sign verse 8:13 listed. The signed difference (RP %s, SBLGNT %s) is not quoted; the two stretches of the cry that are quoted are contiguous in SBLGNT." % (g("rp", "8.13", 15, 16), g("sbl", "8.13", 15, 16)),
 4: "8:12/8:13: first-person aorists open 8:13 in both witnesses and the near side is complete, so the Greek bears the onset. 8:13/9:1: the cry ends on an infinitive that looks ahead, %s, and 9:1 resumes the ordinal formula; the change of speaker and person bears a close, while the cry's forward reference ties it to what follows, which the row grants." % g("rp", "8.13", 29, 31),
 5: "RP pilcrows at 8:13 and 9:13 confirmed. The row denies a pilcrow at 9:1, which is true, but then concludes that the paragraph runs on: 9:1 is a chapter's first verse, where rule 9 bars any conclusion (L2O-W5-003, L2O-W5-004).",
 6: "No departure entry at 8:13; the WEB's footnote there is not used.",
 7: "A verb-and-subject label stands under EXTRACTED (L2O-W5-005)."}
S["W5-006"] = {
 2: "Sign verses 9:2, 9:4, 9:5, 9:6, 9:7, 9:10, 9:11 all listed in device_notes; all seven are difference verses. The quotations at 9:5, 9:7 and 9:10 are contiguous and unsigned in SBLGNT. 9:12 carries no sign and no difference. The field observed_substrate_signals lists none of the seven; that list is not the disclosure.",
 4: "8:13/9:1: ordinal formula, both witnesses. 9:12/9:13: 9:12 opens without a connective, %s, and 9:13 opens with the formula, so the Greek bears the close. At 9:11/9:12 the missing connective would support a notice standing apart, as at 11:14; at 9:6/9:7 the far side has only the connective and a new topic, with no formula." % g("rp", "9.12", 0, 4),
 5: "RP pilcrow at 9:13 confirmed and named; none from 9:1 to 9:12, as stated. The inference from the silence at 9:1 that the paragraph runs through is barred by rule 9 (L2O-W5-006).",
 6: "No departure entry in 9:1-9:12; no WEB quoted.",
 7: "The shared phrase %s at 9:5 and 9:10 is MEASURED; my own sweep finds it at those two verses and nowhere else in either witness." % g("rp", "9.5", 10, 11)}
S["W5-007"] = {
 2: "Sign verses 9:13, 9:14, 9:15, 9:16, 9:18, 9:19, 9:20, 9:21 all listed. 10:1 is quoted from RP and SBLGNT's %s is disclosed in two fields. At 9:20 the quotation is clipped to the verb, which drops RP's negative and the signed difference with it (L2O-W5-007)." % g("sbl", "10.1", 2, 3),
 4: "9:12/9:13: the near side is a notice without connective, the far side the ordinal formula; borne by the Greek. 9:21/10:1: the near side ends a chain of negatives; the far side turns to the first person with an anarthrous new participant, %s, in both witnesses; borne. At 9:19/9:20 the demonstrative in %s points back to the plagues of 9:18, so the Greek tells against the cut the row rejects." % (g("rp", "10.1", 0, 3), g("rp", "9.20", 8, 11)),
 5: "RP pilcrow at 9:13 confirmed and named; none at 10:1, disclosed as a chapter's first verse with nothing concluded, as rule 9 asks.",
 6: "No departure entry in 9:13-9:21; no WEB quoted.",
 7: "The grammatical sentence on 9:14-9:15 is INFERRED as rule 3 asks; the 9:20 sentence is EXTRACTED and its meaning claim fails on the bytes (L2O-W5-007)."}
S["W5-008"] = {
 2: "Sign verses 10:1, 10:2, 10:6, 10:7 listed. RP quotations at 10:1 and 10:2 are not contiguous in SBLGNT and both SBLGNT wordings are disclosed. 10:6 has a sign without a difference and is given as UNAVAILABLE. 10:4 differs without a sign (RP %s, SBLGNT %s); the row does not quote that word." % (g("rp", "10.4", 6), g("sbl", "10.4", 6)),
 4: "9:21/10:1: first-person formula and new participant, in both witnesses; borne. 10:7/10:8: the far side opens on a nominative with a relative clause that looks back, %s, and an adverb of repetition; there is no new formula. The Greek is neutral: the voice is resumed, not introduced, which is the wider rival's evidence, and the row says so; its reason against that rival overlooks the command of 10:4 (L2O-W5-019)." % g("rp", "10.8", 1, 6),
 5: "No RP pilcrow at 10:1 (chapter's first verse, nothing concluded) or 10:8 (not a chapter head; disclosed, decides nothing). Both denials are true in pmarks_Rev.json.",
 6: "No departure entry in 10:1-10:7; no WEB quoted.",
 7: "The relative clause and comparison clause are INFERRED, as rule 3 asks. The sentence on 10:4 gives the ban on writing to the verb of sealing (L2O-W5-008)."}
S["W5-009"] = {
 2: "Sign verses 10:8, 10:9, 10:10, 10:11 listed. RP %s is not contiguous in SBLGNT and %s is disclosed. The 10:11 quotations stand on either side of SBLGNT's sign, never across it, and are contiguous." % (g("rp", "10.8", 8, 9), g("sbl", "10.8", 8, 9)),
 4: "10:7/10:8: far side resumes a voice already heard (relative clause and %s); the seer is commanded, as he was at 10:4, and now acts in the first person. Weakly borne. 10:11/11:1: both sides have the seer in the dative, %s and %s; a new object enters, and no new formula of seeing. The Greek is neutral, and the row's medium_low fits." % (g("rp", "10.8", 8), g("rp", "10.11", 1, 2), g("rp", "11.1", 1, 2)),
 5: "No RP pilcrow at 10:8 or 11:1, both true; 11:1 is disclosed as a chapter's first verse with nothing concluded.",
 6: "No departure entry in 10:8-10:11; no WEB quoted.",
 7: "Person and number labels are INFERRED. One sentence says that two imperatives come true (L2O-W5-009)."}
S["W5-010"] = {
 2: "Sign verses 11:1 and 11:2 listed. The command is quoted from its second verb on, past the signed first one (RP %s, SBLGNT %s), and the count at 11:2 is named as 'the count of months' past a signed word (RP %s, SBLGNT %s). Both differences are of form or of a connective and carry no weight here." % (g("rp", "11.1", 7), g("sbl", "11.1", 7), g("rp", "11.2", 24, 26), g("sbl", "11.2", 24, 25)),
 4: "10:11/11:1: neutral, as for W5-009. 11:2/11:3: the far side is %s, a connective and a first-person future with no new speech verb; nothing in the Greek ends the speech. The Greek tells against a strong seam, and the row says the cut falls inside one speech and holds its confidence below medium." % g("rp", "11.3", 0, 5),
 5: "No RP pilcrow at 11:1 (chapter's first verse, nothing concluded) or 11:3; both denials true.",
 6: "No entry of rev_web_departures.v1.json at 11:1-11:3. The WEB supplies a subject at 11:1 (“Someone said”) for the bare participle %s; the list does not count it, so it is recorded under unresolved_uncertainty and not as a finding." % g("rp", "11.1", 6),
 7: "Person label under EXTRACTED in one refs entry (L2O-W5-011); a subject claim under EXTRACTED in the rejected alternative (L2O-W5-010)."}
S["W5-011"] = {
 2: "Sign verses 11:3, 11:4, 11:5, 11:6 listed; 11:3 has a sign without a difference and is given as UNAVAILABLE. The near-side close at 11:6 is described in SBLGNT's word order while RP is the witness cited (L2O-W5-012).",
 4: "11:2/11:3: inside one speech; the Greek does not bear it, and the row calls the edge weak. 11:6/11:7: the far side has a temporal clause and a new nominative, %s, which bear a turn of scene; the verb is future, as at 11:3, so the tense adds nothing (L2O-W5-014)." % g("rp", "11.7", 6, 7),
 5: "No RP pilcrow at 11:3 or 11:7; both denials true in pmarks_Rev.json.",
 6: "No departure entry in 11:3-11:6; no WEB quoted.",
 7: "All grammatical labels are INFERRED, as rule 3 asks. 'Staying the subject' fails as grammar (L2O-W5-013). Three ends of the speech are left open with a signal for one (L2O-W5-015)."}
S["W5-012"] = {
 2: "Sign verses 11:9, 11:10, 11:11, 11:12, 11:13 listed. At 11:12 both RP quotations that miss SBLGNT are disclosed, but the effect of %s on the argument is not (L2O-W5-017). At 11:9 the quotation stops at the sign and loses the half day (L2O-W5-016)." % g("sbl", "11.12", 1),
 4: "11:6/11:7: as for W5-011. 11:13/11:14: near side ends on aorists with a plural subject, %s; far side opens without a connective, %s, in both witnesses; borne by the Greek. At 11:10/11:11 presents and futures give way to aorists in both witnesses, the strongest Greek signal inside the row; the row weighs that cut and keeps it open for Fable." % (g("rp", "11.13", 24, 27), g("rp", "11.14", 0, 4)),
 5: "RP pilcrow at 11:14 confirmed and named; none at 11:7, true.",
 6: "No departure entry in 11:7-11:13. The WEB's “I heard” at 11:12 is byte-exact in Rev_web_clean.txt and follows RP.",
 7: "Person labels under EXTRACTED in two fields (L2O-W5-017, L2O-W5-018)."}
S["W5-013"] = {
 2: "Sign verse 11:14 listed. RP %s is not contiguous in SBLGNT, and SBLGNT's order, %s, is disclosed beside it in the rationale and the refs." % (g("rp", "11.14", 5, 11), g("sbl", "11.14", 5, 11)),
 4: "11:13/11:14: no connective at the head of 11:14 in either witness, which sets the notice off; borne. 11:14/11:15: connective, ordinal, noun and aorist, %s; borne. The notice itself is two verbs, one past and one present, with no event narrated." % g("rp", "11.15", 0, 4),
 5: "RP pilcrows at 11:14 (onset) and 11:15 (next verse) confirmed and named; none at 9:12, true, and 9:12 is no chapter head, so the remark that RP sets that notice inside a paragraph is allowed.",
 6: "No departure entry at 11:14; no WEB quoted.",
 7: "Readings and order are EXTRACTED from the two witness files; the unit type is marked ASSUMED."}
NAMES = {1: "1 Splices", 2: "2 Witness differences", 3: "3 Numbering and the standing clause", 4: "4 The seam in Greek, from both sides",
         5: "5 Marks in both directions", 6: "6 The versional face", 7: "7 Tiers on Greek claims", 8: "8 Layer re-check (F-03)"}
out = []
for rid, r in rows.items():
    toks = re.findall(r"(web|rp|sbl):Rev\.(\d+)\.(\d+)", json.dumps(r, ensure_ascii=False))
    assert not any((c, v) in (("12", "18"), ("13", "1")) for _, c, v in toks)
    for f, c, v in toks:
        assert 1 <= int(v) <= R.LAST_VERSE[int(c)]
    n = {f: sum(1 for t in toks if t[0] == f) for f in ("web", "rp", "sbl")}
    S[rid][1] = "%s Greek runs across the rationale, refs, rejected alternative and device notes; each is an exact substring of the RP or SBLGNT verse its token or entry names (verses %s; work/s05_collate.py, 0 failures)." % (nruns[rid], ", ".join(sorted({c + "." + v for f, c, v in toks if f != "web"}, key=lambda q: tuple(map(int, q.split("."))))))
    S[rid][3] = "Span %s on the WEB face; %d web:, %d rp: and %d sbl: tokens, each a verse on its own face at offset zero; no token at 12:18 or 13:1, and the standing clause lies outside this row." % (r["span"], n["web"], n["rp"], n["sbl"])
    v = [x["verdict"] for x in L[rid]]
    S[rid][8] = "%d claims re-checked against the part's extract: %d HOLDS, %d CONFLICTS, %d UNAVAILABLE%s. Verses touched: %s." % (
        len(v), v.count("HOLDS"), v.count("CONFLICTS"), v.count("UNAVAILABLE"),
        "" if v.count("CONFLICTS") == 0 else " (" + ", ".join(x["finding_id"] for x in L[rid] if x["verdict"] == "CONFLICTS") + ")", ", ".join(sorted({t.split(":")[1][4:] for x in L[rid] for t in x["tokens"]}, key=lambda q: tuple(map(int, q.split("."))))))
    out.append({"row_id": rid, "checks": [{"step": NAMES[i], "result": S[rid][i]} for i in range(1, 9)], "layer_recheck": L[rid]})
ids = list(rows)
with open(W + "/items.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for i, o in enumerate(out):
        f.write(json.dumps({"reviewer_id": "L2O", "execution_id": "rev_review_l2o_w5_a1#e1", "row": o, "findings": [x for x in FD if x["row_id"] == o["row_id"]]}, ensure_ascii=False) + "\n")
        f.flush()
        open(W + "/cursor.json", "w", encoding="utf-8", newline="\n").write(json.dumps({"next": ids[i + 1] if i + 1 < len(ids) else "DONE", "saved": i + 1}))
print(len(out), {o["row_id"]: len(o["layer_recheck"]) for o in out}, "claims", sum(len(o["layer_recheck"]) for o in out))
from collections import Counter
print(Counter(x["verdict"] for o in out for x in o["layer_recheck"]))
for o in out:
    print(o["row_id"]); [print("  ", c["step"][:2], c["result"]) for c in o["checks"] if c["step"][0] in "2456"]
    for x in o["layer_recheck"]:
        print("     -", x["verdict"], x["finding_id"], "|", x["claim"]["text"][:110], "|", ",".join(y["row"] for y in x["layer_rows"] if y["row"].startswith("G")))
