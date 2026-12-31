"""Per-row checks, layer re-check, target answers; writes items.jsonl, cursor.json and the deliverable."""
import json, re, sys, hashlib, collections
sys.dont_write_bytecode = True
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7\work")
from b1_findings import *
P = SP + r"\Rev\review\extracts\W7_word_study.v1.jsonl"
WD, LM = {}, {}
for i, l in enumerate(open(P, encoding="utf-8")):
    if i == 0: continue
    o = json.loads(l)
    if "id" in o: WD[o["id"]] = o
    else: LM[o["key"]] = o
COL = json.load(open(W + r"\collation.json", encoding="utf-8"))
def C(row, field, a, b):
    """copy a claim from the row: from anchor a through anchor b"""
    for t in ([R[row][field]] if isinstance(R[row][field], str) else R[row][field]):
        i = t.find(a)
        if i >= 0:
            j = t.find(b, i); assert j >= 0, (row, a, b)
            return t[i:j + len(b)]
    raise AssertionError((row, field, a))
def rec(row, field, a, b, toks, lem=(), v="HOLDS", tag=None, pf="parse_code"):
    ids = []
    for t in toks:
        w, r, ix = t.split(":")
        ids += [f"{w}:Rev.{r}:{x}" for x in ix.split(",")]
    lr = []
    for x in ids:
        fs = (pf, "lemma") if pf != "lemma" else ("lemma",)
        for f in fs: lr.append({"row": x, "field": f, "tier": WD[x][f]["tier"], "src": WD[x][f]["src"]})
    for k in lem:
        src = "tbesg"
        if ":" in k: k, src = k.split(":")
        e = LM[k]["lexicon"][src][0]
        lr.append({"row": k, "field": "lexicon." + src, "tier": e["tier"], "src": e["src"]})
    return {"claim": {"field": field, "text": C(row, field, a, b)}, "tokens": ids, "layer_rows": lr, "verdict": v, "finding_id": ID[tag] if tag else None}
L = {}
L["W7-001"] = [
 rec("W7-001", BR, "At 14:4 the demonstrative", "same company in view", ["rp:14.4:0,1"], ["G3778"]),
 rec("W7-001", BR, "the causal clause", "(rp:Rev.14.5)", ["rp:14.5:8,9,10", "sbl:14.5:8,9"], ["G1063"]),
 rec("W7-001", BR, "At 14:6", "brings another angel", ["rp:14.6:1,2", "sbl:14.6:2,3"], ["G0243"], "CONFLICTS", "001a"),
 rec("W7-001", DN, "14:2 carries AUDITION", "a hearing inside the vision", ["rp:14.2:1,2"], ["G0191"]),
 rec("W7-001", SA, "where the demonstrative clauses begin", "begin", ["rp:14.4:0,10"], ["G3778"])]
L["W7-002"] = [
 rec("W7-002", BR, "tie the later messengers", "by ordinal and verb", ["rp:14.8:2,4", "rp:14.9:3,4"], ["G1208", "G5154", "G0190"]),
 rec("W7-002", BR, "The repose promised at 14:13", "at 14:11", ["rp:14.13:22", "rp:14.11:13"], ["G0373", "G0372"]),
 rec("W7-002", RF, "\u2e00", "SBLGNT verb of repose", ["sbl:14.13:22"], ["G0373"]),
 rec("W7-002", SA, "the command", "(rp:Rev.14.13)", ["rp:14.13:7"], ["G1125"]),
 rec("W7-002", SA, "opened by the hearing", "(rp:Rev.14.13)", ["rp:14.13:1"], ["G0191"]),
 rec("W7-002", BR, "the Spirit's reply", "(rp:Rev.14.13)", ["rp:14.13:17,18,19,20"], ["G3483", "G4151"]),
 rec("W7-002", BR, "heads a new vision of a seated figure", "figure", ["rp:14.14:1,10"], ["G2521"])]
L["W7-003"] = [
 rec("W7-003", BR, "a seated figure", "(rp:Rev.14.14)", ["rp:14.14:10,11,12", "sbl:14.14:10,11,12"], ["G2521"]),
 rec("W7-003", RF, G("rp", "14.15", 16, 21), "is the command", ["rp:14.15:16,21"], ["G3992", "G2325"]),
 rec("W7-003", BR, "carries the command out", "out", ["rp:14.16:1,14"], ["G0906", "G2325"]),
 rec("W7-003", SA, "an execution verb", "(rp:Rev.14.16)", ["rp:14.16:1", "rp:14.19:1"], ["G0906"]),
 rec("W7-003", SA, "a vintage in place of grain", "grain", ["rp:14.15:21,26", "rp:14.18:30", "rp:14.19:11"], ["G2325:lsj", "G5166"])]
L["W7-004"] = [
 rec("W7-004", RF, G("rp", "14.18", 23, 30), "is the second command", ["rp:14.18:23,30"], ["G3992", "G5166"]),
 rec("W7-004", BR, "a second sharp sickle", "(rp:Rev.14.17)", ["rp:14.17:11,12,13,14,15"], ["G1407", "G3691"]),
 rec("W7-004", DN, "its onset rests on the new agent and the narrative verb", "verb", ["rp:14.17:1,2,3"], ["G1831"]),
 rec("W7-004", BR, "the measure", "the end of the vintage", ["rp:14.20:18,19,20,21"], ["G4712", "G5166"])]
L["W7-005"] = [
 rec("W7-005", BR, "The completion verb returns", "(EXTRACTED)", ["rp:15.1:20", "rp:15.8:23", "sbl:15.1:20", "sbl:15.8:23"], ["G5055"], "HOLDS", "005c"),
 rec("W7-005", BR, "gives the reason", "reason", ["rp:15.1:17"], ["G3754"]),
 rec("W7-005", BR, "named here by", "and no ordinal", ["rp:15.1:2,3"], ["G0243", "G4592"])]
L["W7-006"] = [
 rec("W7-006", BR, "the victors", "(rp:Rev.15.2)", ["rp:15.2:8,9"], ["G3528"]),
 rec("W7-006", BR, "The ode starts at 15:3", "(rp:Rev.15.3)", ["rp:15.3:1,3"], ["G0103", "G5603"]),
 rec("W7-006", BR, "the speech verb", "(rp:Rev.15.3)", ["rp:15.3:14"], ["G3004"]),
 rec("W7-006", BR, "the narrator's verb", "resumes the narrative", ["rp:15.5:3"], ["G3708"]),
 rec("W7-006", BR, "15:2 lacks a speech verb", "verb", ["rp:15.2:1"], ["G3708"]),
 rec("W7-006", SA, "the hymn stays with its introduction at 15:2", "15:2", ["rp:15.3:1,14"], ["G0103", "G3004"], "CONFLICTS", "006b")]
L["W7-007"] = [
 rec("W7-007", BR, "The completion verb", "(EXTRACTED)", ["rp:15.8:23", "rp:15.1:20"], ["G5055"], "HOLDS", "007c"),
 rec("W7-007", RF, "inside a genitive phrase", "phrase", ["rp:15.7:16,17,18,19"], [], "HOLDS", "007e"),
 rec("W7-007", DN, "a phrase about the living God", "God", ["rp:15.7:17,19"], ["G2198"]),
 rec("W7-007", BR, "the opened sanctuary", "(rp:Rev.15.5)", ["rp:15.5:5,7"], ["G0455", "G3485"]),
 rec("W7-007", BR, "with the sanctuary closed", "closed", ["rp:15.5:5", "rp:15.8:16,17,18"], ["G0455", "G1410", "G1525"], "CONFLICTS", "007d"),
 rec("W7-007", BR, "entry is barred", "(rp:Rev.15.8)", ["rp:15.8:16,17,18,22,23"], ["G1525"])]
L["W7-008"] = [
 rec("W7-008", BR, "charges them", "(rp:Rev.16.1)", ["rp:16.1:11,13", "sbl:16.1:13"], ["G5217", "G1632"]),
 rec("W7-008", BR, "The voice addresses the seven together", "(rp:Rev.16.1)", ["rp:16.1:7,8,9,10"], ["G3004"]),
 rec("W7-008", BR, "follows the closed sanctuary of 15:8", "15:8", ["rp:15.8:16,17,18", "rp:15.5:5"], ["G0455", "G1525"], "CONFLICTS", "008d"),
 rec("W7-008", BR, "begins the executions with an ordinal", "ordinal", ["rp:16.2:1,3"], ["G4413"])]
L["W7-009"] = [
 rec("W7-009", DN, "The ordinal", "(rp:Rev.16.2)", ["rp:16.2:2,3"], ["G4413"]),
 rec("W7-009", BR, "falls on those who bear the beast's brand", "brand", ["rp:16.2:22,24"], ["G5480"]),
 rec("W7-009", SA, "the charge", "(rp:Rev.16.1)", ["rp:16.1:11"], ["G5217"])]
L["W7-010"] = [
 rec("W7-010", BR, "the BOWL formula with its ordinal", "ordinal", ["rp:16.3:2,4"], ["G1208", "G1632"]),
 rec("W7-010", BR, "the verse ends with the death of sea life", "life", ["rp:16.3:18,19,20,23"], ["G0599", "G5590"]),
 rec("W7-010", SA, "both turn water to blood", "(rp:Rev.16.4)", ["rp:16.3:12,13", "rp:16.4:17,18"], ["G1096", "G0129"])]
L["W7-011"] = [
 rec("W7-011", DN, "RP and SBLGNT have a 3sg verb of becoming", "'they became'", ["rp:16.4:17", "sbl:16.4:16"], ["G1096"], "HOLDS", "011a"),
 rec("W7-011", BR, "Two hearings follow", "at 16:7", ["rp:16.5:1", "rp:16.7:1"], ["G0191"]),
 rec("W7-011", SA, "headed by the speech form", "(rp:Rev.16.5)", ["rp:16.5:6"], ["G3004"]),
 rec("W7-011", SA, "the hymn names the judgement of 16:4", "16:4", ["rp:16.5:17,18"], ["G2919"]),
 rec("W7-011", BR, "BOWL with its ordinal", "ordinal", ["rp:16.4:2"], ["G5154"])]
L["W7-012"] = [
 rec("W7-012", BR, "on the refusal", "(rp:Rev.16.9)", ["rp:16.9:22,23,24"], ["G3340"]),
 rec("W7-012", SA, "recur at 16:9 and again at 16:11", "16:11", ["rp:16.9:7,23", "rp:16.11:1,17"], ["G0987", "G3340"]),
 rec("W7-012", "literature_type_guess", "with the refusal to repent", "repent", ["rp:16.9:22,23"], ["G3340"])]
L["W7-013"] = [
 rec("W7-013", BR, "The beast's realm is darkened", "(rp:Rev.16.10)", ["rp:16.10:13,15,17"], ["G0932", "G4656"]),
 rec("W7-013", SA, "echoes the blasphemy of 16:9", "16:9", ["rp:16.11:1", "rp:16.9:7"], ["G0987"]),
 rec("W7-013", DN, "Bowl five is counted by", "(rp:Rev.16.10)", ["rp:16.10:2"], ["G3991"]),
 rec("W7-013", "literature_type_guess", "with the refusal to repent", "repent", ["rp:16.11:16,17"], ["G3340"])]
L["W7-014"] = [
 rec("W7-014", BR, "16:16 resumes the gathering", "(EXTRACTED)", ["rp:16.14:14", "rp:16.16:1"], ["G4863"], "HOLDS", "014a"),
 rec("W7-014", BR, "adds what the dried river prepares", "prepares", ["rp:16.12:14,19,20,21", "rp:16.13:1"], ["G2090", "G3598"], "CONFLICTS", "014b"),
 rec("W7-014", SA, "the war that the dried river makes ready", "ready", ["rp:16.12:19,21", "rp:16.14:14,18"], ["G2090", "G4171"], "CONFLICTS", "014c"),
 rec("W7-014", DN, "a coming saying in the speaker's own voice with a thief simile", "simile", ["rp:16.15:1,2,3"], ["G2064", "G2812"]),
 rec("W7-014", BR, "with the place name", "(rp:Rev.16.16)", ["rp:16.16:5,7,8,9"], ["G0717"]),
 rec("W7-014", SA, "the spirits gather the rulers", "rulers", ["rp:16.14:2,10,14", "rp:16.16:1"], ["G4863", "G0935"])]
L["W7-015"] = [
 rec("W7-015", BR, "the cry", "(rp:Rev.16.17)", ["rp:16.17:12,22,23"], ["G3004", "G1096"]),
 rec("W7-015", BR, "The row closes at 16:21", "(rp:Rev.16.21)", ["rp:16.21:%d" % k for k in range(23, 30) if "rp:Rev.16.21:%d" % k in WD], ["G4127"]),
 rec("W7-015", "literature_type_guess", "the cry from the throne", "throne", ["rp:16.17:12,14,16,19,21"], ["G2362"])]
S4 = {
"W7-001": f"Onset 14:1: {G('rp','14.1',0,3)} with a new subject in view; near side 13:18 ends a saying opened by {G('rp','13.18',0,3)}: the Greek bears the seam. Close 14:5: {G('rp','14.5',8,10)}, a clause with RP's causal particle that SBLGNT lacks; 14:6 reopens on {G('rp','14.6',0,2)}. The demonstratives of 14:4 tie 14:2-14:5 to 14:1, so the rival at 14:2 has only a hearing verb whose song 14:3 gives to the same company, and the rival at 14:4 has no new subject.",
"W7-002": f"Onset 14:6: {G('rp','14.6',0,3)}, a new participant after the descriptive clause of 14:5: borne. Inside, {G('rp','14.8',4)} at 14:8 and 14:9 chains the messengers. Close 14:13: the reply ends {G('rp','14.13',31,33)}, and 14:14 opens {G('rp','14.14',0,3)}: borne. The rival at 14:12/14:13 has a Greek signal, {G('rp','14.13',0,1)}, which the row weighs.",
"W7-003": f"Onset 14:14: {G('rp','14.14',0,3)} with a new figure: borne. Close 14:16: {G('rp','14.16',13,16)}, the command of 14:15 carried out. Far side 14:17 opens on words that stand also at 14:15, so the clause is neutral and the finished execution and the second sickle carry the seam (finding {ID['003c']}).",
"W7-004": f"Onset 14:17: {G('rp','14.17',0,6)} is no formula and recurs (14:15; in part 14:18): neutral; {G('rp','14.17',11,15)} and the execution before it bear the seam (finding {ID['004c']}). Close 14:20: {G('rp','14.20',18,21)} ends a measure, no closing formula; 15:1 opens {G('rp','15.1',0,3)}: borne from the far side only, as the C grade says.",
"W7-005": f"Onset 15:1: {G('rp','15.1',0,3)}, a vision verb with a new object. Close 15:1: the causal clause {G('rp','15.1',17,24)}; 15:2 opens again on {G('rp','15.2',0,1)} with other objects, {G('rp','15.2',8,9)}: the Greek bears the seam by change of participants and not by the formula alone. No numeral stands in 15:1 beyond the two sevens, so 'no ordinal' holds.",
"W7-006": f"Onset 15:2: {G('rp','15.2',0,1)} with new objects after the causal clause of 15:1: borne, though the strategy lists 15:2 as a row-internal case (finding {ID['006c']}). Close 15:4: {G('rp','15.4',23,27)}, the last of its three causal clauses, still in second-person address; 15:5 {G('rp','15.5',0,3)} returns to the first-person narrative verb: borne on rule 6's first signal.",
"W7-007": f"Onset 15:5: {G('rp','15.5',0,3)} after direct speech: borne. Close 15:8: {G('rp','15.8',22,29)}, a limit clause and no closing formula; 16:1 opens {G('rp','16.1',0,3)}. Both sides name the sanctuary, {G('rp','15.8',19,21)} and {G('rp','16.1',4,6)}, so the Greek is divided at 15:8/16:1 and the C grade and medium_low fit.",
"W7-008": f"Onset 16:1: {G('rp','16.1',0,3)}, a hearing with a new speech; near side 15:8 ends a limit clause: weakly borne. Close 16:1: the charge ends {G('rp','16.1',17,23)}; 16:2 opens {G('rp','16.2',0,3)}, a narrative verb with a new subject, so the speech end is marked in the Greek. {G('rp','16.2',1)} also answers {G('rp','16.1',11)}, which is the rival's ground.",
"W7-009": f"Onset 16:2: {G('rp','16.2',0,3)} then {G('rp','16.2',4,8)}: ordinal, narrative verb and formula: borne. Close 16:2 {G('rp','16.2',28,32)}; 16:3 opens {G('rp','16.3',0,3)} with the next ordinal: borne.",
"W7-010": f"Onset 16:3: {G('rp','16.3',0,4)}: borne by ordinal and formula. Close 16:3: {G('rp','16.3',16,23)}; 16:4 opens {G('rp','16.4',0,2)}: borne. The shared result clause {G('rp','16.4',16,18)} at 16:3 and 16:4 joins the two verses in wording only.",
"W7-011": f"Onset 16:4: {G('rp','16.4',0,3)}: borne. Inside, {G('rp','16.5',0,1)} at 16:5 and 16:7 opens two speeches; {G('rp','16.5',16,18)} looks back to 16:4, so the Greek ties the speeches to the bowl. Close 16:7: {G('rp','16.7',11,16)}; 16:8 resumes with {G('rp','16.8',0,4)}: a narrative verb with a new subject ends the speech.",
"W7-012": f"Onset 16:8: {G('rp','16.8',0,4)} after direct speech: borne. Close 16:9: {G('rp','16.9',21,26)}; 16:10 opens {G('rp','16.10',0,3)}: borne. The refusal returns at 16:11 and is neutral between the members.",
"W7-013": f"Onset 16:10: {G('rp','16.10',0,3)}: borne. Close 16:11: {G('rp','16.11',15,21)}; 16:12 opens {G('rp','16.12',0,3)}: borne.",
"W7-014": f"Onset 16:12: {G('rp','16.12',0,3)}: borne. Close 16:16: {G('rp','16.16',6,9)}; 16:17 opens {G('rp','16.17',0,3)}: borne. Inside, {G('rp','16.13',0,1)} at 16:13 is a vision verb with no ordinal, and {G('rp','16.15',0,1)} at 16:15 changes person with no speech form, then 16:16 returns to the third person; the infinitive of 16:14 and the verb of 16:16 hold the saying inside the row.",
"W7-015": f"Onset 16:17: {G('rp','16.17',0,3)}: borne. Close 16:21: {G('rp','16.21',23,29)}, a causal clause and no closing formula; 17:1 opens {G('rp','17.1',0,2)} with a new agent and an address to the seer: borne from the far side. At 16:18 {G('rp','16.18',0,1)} continues without a new agent, so the rival at 16:17/16:18 has no Greek signal."}
S6 = {
"W7-001": f"Departure verses in 14:1-14:5: none (rev_web_departures.v1.json). The WEB follows RP at 14:4 ('redeemed by Jesus'; RP {G('rp','14.4',20,22)}) and at 14:5 ('for they are blameless'); RP's particle is quoted as printed and SBLGNT's lack of it is disclosed. At 14:6 the WEB's 'an angel' agrees with RP against the row's 'another angel'.",
"W7-002": "Departure verses in 14:6-14:13: none. The WEB closes a quotation after 14:12; the row rests nothing on it and leaves the speech end open. The WEB's 'Yes, says the Spirit' is an English order and is not offered as evidence.",
"W7-003": f"Departure verses in 14:14-14:16: none. RP's mixed cases at 14:14 ({G('rp','14.14',10,12)}, then {G('rp','14.14',14)}) are quoted as printed and bear no seam.",
"W7-004": f"Departure verses in 14:17-14:20: none. RP's {G('rp','14.19',19,20)} with {G('rp','14.19',25,26)} at 14:19 is an irregular agreement; the row quotes the first part only and argues nothing from it. The 14:20 footnote is disclosed as no evidence.",
"W7-005": "Departure verses at 15:1: none. The WEB's 'in the sky' at 15:1 and 'in heaven' at 15:5 render one Greek phrase; the row quotes the Greek and does not use the difference.",
"W7-006": f"Departure verses in 15:2-15:4: none. At 15:3 RP reads {G('rp','15.3',32,35)}, SBLGNT {G('sbl','15.3',32,35)} and the WEB 'King of the nations' follows RP; the row gives all three and rests no seam on them. The WEB's 'They sang' is a past for RP's present {G('rp','15.3',1)}, a tense matter the row does not touch.",
"W7-007": "Departure verses in 15:5-15:8: none. The row argues from RP throughout; its 'sanctuary closed' is in neither RP nor the WEB ('No one was able to enter').",
"W7-008": "Departure verse at 16:1: none. Person and number agree (a second-person plural charge in RP, SBLGNT and the WEB).",
"W7-009": "Departure verse at 16:2: none. The WEB's 'it became a harmful and painful sore' and RP's verb agree in number; the row argues from the Greek formula.",
"W7-010": f"Departure verse at 16:3: none. The WEB omits nothing the row rests on; RP's {G('rp','16.3',3)} stands in the WEB ('The second angel') against SBLGNT, which is disclosed.",
"W7-011": f"16:4 is a departure verse: RP and SBLGNT end {G('rp','16.4',16,18)} (singular verb, no stated subject) and the WEB has 'they became blood'. The row carries the pinned line and argues from the Greek; the line has no tier word and no verse (finding {ID['011a']}).",
"W7-012": f"Departure verses in 16:8-16:9: none. At 16:8 the WEB has 'The fourth' without 'angel', with SBLGNT against RP's {G('rp','16.8',2,3)}; the row quotes RP and discloses SBLGNT, and no person, number or speaker is touched.",
"W7-013": "Departure verses in 16:10-16:11: none; the two Greek witnesses print the same words in both verses (no difference, no sign).",
"W7-014": f"Departure verses in 16:12-16:16: none. At 16:16 RP's {G('rp','16.16',1)} has no stated subject and the WEB supplies 'He'; the row's frame argument touches the verb and does not say so (finding {ID['014d']}). At 16:15 the WEB's quotation marks are not used.",
"W7-015": f"Departure verses in 16:17-16:21: none. At 16:17 the WEB's 'temple of heaven' follows RP's {G('rp','16.17',15,18)}; SBLGNT's shorter wording is disclosed. The 16:21 footnote is disclosed as no evidence."}
S7 = {
"W7-001": f"The demonstrative (14:4) and the causal clause (14:5) are INFERRED, as rule 3 wants. The count words at 14:1 and 14:3 are EXTRACTED from Rev_rp.txt. Wrong: the cause given for the missing pilcrow at 14:1 (finding {ID['001c']}).",
"W7-002": "The repose link 14:11/14:13, the end on the Spirit's reply and the open speech end at 14:11/14:12 are INFERRED; the angel chain of 14:8-14:9 is EXTRACTED on quoted bytes, with 'by ordinal and verb' as word-class labels inside it (see unresolved_uncertainty).",
"W7-003": "The quotations at 14:14-14:16 are EXTRACTED from Rev_rp.txt and the panel judgements INFERRED. " + f"The pilcrow source at 14:14 and 14:17 is wrong (finding {ID['003a']}).",
"W7-004": f"Onset at 14:17 is INFERRED in the rationale but EXTRACTED in device_notes (finding {ID['004c']}); pilcrow source at 14:17 and 15:1 wrong (finding {ID['004a']}).",
"W7-005": f"The lemma link 15:1/15:8 is EXTRACTED where the layer gives REPORTED and the judgement is INFERRED (finding {ID['005c']}); pilcrow source at 15:1 wrong (findings {ID['005a']}, {ID['005d']}).",
"W7-006": f"The speech end at 15:4 is INFERRED; the three readings at 15:3 are EXTRACTED with their files; pilcrow source at 15:2 and 15:5 wrong (finding {ID['006a']}).",
"W7-007": f"The lemma link 15:8/15:1 and the case label at 15:7 are EXTRACTED and should be INFERRED (findings {ID['007c']}, {ID['007e']}); pilcrow source at 15:5 and 16:1 wrong (finding {ID['007a']}).",
"W7-008": f"Both faces of 16:1 are INFERRED, as judgements should be; pilcrow source at 16:1 wrong (finding {ID['008a']}).",
"W7-009": f"The effect clause of 16:2 is INFERRED, the formula EXTRACTED from the inventory; pilcrow source at 16:2 and 16:3 wrong (finding {ID['009a']}).",
"W7-010": f"The effect clause of 16:3 is INFERRED, the formula EXTRACTED; pilcrow source at 16:3 wrong, at 16:4 right (finding {ID['010a']}).",
"W7-011": f"The tie of 16:5-16:6 to 16:4 is INFERRED; pilcrows at 16:4 and 16:8 are rightly EXTRACTED from pmarks_Rev.json; the 16:4 departure line has no tier (finding {ID['011a']}).",
"W7-012": f"The refusal at 16:9 is EXTRACTED on quoted bytes; pilcrow source at 16:8 and 16:10 wrong (finding {ID['012a']}).",
"W7-013": f"The refusal at 16:11 is EXTRACTED on quoted bytes and the echo of 16:9 INFERRED; pilcrow source at 16:10 wrong, at 16:12 right (finding {ID['013a']}).",
"W7-014": f"The frame formed by 16:14 and 16:16 is EXTRACTED and should be INFERRED (finding {ID['014a']}); the speaker at 16:15 is contested and INFERRED, with its signal quoted; pilcrows at 16:12 and 16:17 rightly cite pmarks_Rev.json.",
"W7-015": f"The close at 16:21 is INFERRED; the catalogue's direction at 16:18 is EXTRACTED from a file that gives none (finding {ID['015c']}); the cause of the gap at 17:1 is unsupported (finding {ID['015b']}); pilcrow source at 16:17 wrong (finding {ID['015a']})."}
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8")); ST = set(pm["rp_paragraph_starts"]); SG = pm["sbl_variant_sites"]; DF = set(pm["rp_sbl_differences"])
LAST = {14: 20, 15: 8, 16: 21}
def span(r):
    a, b = [tuple(map(int, p.split(".")[1:])) for p in r["span"].split("-")]; return a, b
cite = lambda row: ", ".join(f["id"] for f in F if f["row_id"] == row)
def by(row, tags): return ", ".join(ID[t] for t in tags if t[:3] == row[-3:]) or None
WT = ["001b", "002a", "002b", "008c"]; MK = [f["tag"] for f in F if f["evidence"][0] == PIL or f["evidence"][0] == R9 or f["tag"] in ("002e", "005b", "005d", "004b", "007b", "008b", "009b", "013b", "014e")]
items = []
for r in ROWS:
    d = r["decision_id"]; (c1, v1), (c2, v2) = span(r); vs = [f"{c1}.{v}" for v in range(v1, v2 + 1)]; assert c1 == c2
    nxt = f"{c1}.{v2+1}" if v2 < LAST[c1] else f"{c1+1}.1"
    mine = [x for x in COL if x["row"] == d]; nrp = sum(x["face"] == "rp" for x in mine); nsb = sum(x["face"] == "sbl" for x in mine)
    assert all(x["ok"] for x in mine)
    sg = [v for v in vs if "Rev." + v in SG]; df = [v for v in vs if "Rev." + v in DF]
    du = sorted({(x["ref"][4:], x["duty"]) for x in mine if x.get("duty") not in (None, "clear")})
    col = lambda L_: ", ".join(x.replace(".", ":") for x in L_) or "none"
    vf = {"011": f"; the refs say 'ends' of words that are not verse-final at 16:3 and 16:7 (finding {ID['011b']})", "012": f"; 'ends' at 16:7 is said of the reply's opening words (finding {ID['012b']})", "002": f"; 'end' at 14:13 is said of words that are not verse-final (finding {ID['002c']})", "003": f"; 'ends' at 14:13 likewise (finding {ID['003d']})", "001": f"; the prose beside rp:Rev.14.6 gives RP a word it lacks (finding {ID['001a']})"}.get(d[-3:], "")
    ch = [{"step": "1 splices", "result": f"{len(mine)} Greek strings in {d} ({nrp} bound to RP, {nsb} to SBLGNT), each an exact substring of the verse it cites, from {col([min((x['ref'][4:] for x in mine), key=lambda z: tuple(map(int, z.split('.'))))])} to {col([max((x['ref'][4:] for x in mine), key=lambda z: tuple(map(int, z.split('.'))))])}; 0 misses (work\\s04_collate.py){vf}"},
          {"step": "2 witness differences", "result": f"sign verses {col(sg)}, listed in the row as bare locations; difference verses {col(df)}" + ("; 16:5 is a sign with no difference, and the row says so" if d == "W7-011" else "") + ("; 16:19 differs with no sign and the row quotes nothing there" if d == "W7-015" else "") + (f"; the 14:16 note compares SBLGNT with RP words the row never quotes (finding {ID['003b']})" if d == "W7-003" else "") + "; RP quotations that meet a sign or are not contiguous in SBLGNT: " + ("; ".join(f"{a.replace('.', ':')} {b}" for a, b in du) or "none") + ("; undisclosed wording: findings " + by(d, WT) if by(d, WT) else "; each such wording is disclosed" if du else "; no duty arises")},
          {"step": "3 numbering and standing clause", "result": f"span {r['span']} lies on the WEB face at offset zero inside one parent; no token names 12:18 or chapter 13 beyond 13:18; the row neither holds 13:1 nor ends at 12:17, so rule 11 does not bind it" if d == "W7-001" else f"span {r['span']} lies on the WEB face at offset zero and crosses no parent seam; no token names 12:18 or 13:1, so rule 11 does not bind it"},
          {"step": "4 seam in Greek", "result": S4[d]},
          {"step": "5 marks", "result": f"pmarks_Rev.json: RP pilcrow on the first verse {vs[0].replace('.', ':')}: {'present' if 'Rev.' + vs[0] in ST else 'not present'}; interior: {col([v for v in vs[1:] if 'Rev.' + v in ST])}; on the verse after the row, {nxt.replace('.', ':')}: {'present' if 'Rev.' + nxt in ST else 'not present'}; no mid-verse pilcrow in the span; the row's mark facts and their direction agree" + ("; source, wording or inference at fault: findings " + by(d, MK) if by(d, MK) else "")},
          {"step": "6 versional face", "result": S6[d]},
          {"step": "7 tiers on Greek claims", "result": S7[d]},
          {"step": "8 layer re-check", "result": f"{len(L[d])} grammar, lemma or meaning claims of {r['span']} re-checked against the part's extract: " + ", ".join(f"{k} {v}" for k, v in collections.Counter(x['verdict'] for x in L[d]).items()) + {"W7-003": "; 'grain' at 14:14-14:16 is LSJ's object for the verb of reaping (G2325), not a word of the text", "W7-006": "; at 15:3 one form of the article is parsed neuter for RP and masculine for SBLGNT, because the noun after it differs (end_review)"}.get(d, "")}]
    items.append({"row_id": d, "checks": ch, "layer_recheck": L[d]})
open(W + r"\items.jsonl", "w", encoding="utf-8", newline="\n").close()
for n, it in enumerate(items, 1):
    with open(W + r"\items.jsonl", "a", encoding="utf-8", newline="\n") as f: f.write(json.dumps({**it, "findings": [x for x in F if x["row_id"] == it["row_id"]]}, ensure_ascii=False) + "\n")
    open(W + r"\cursor.json", "w", encoding="utf-8", newline="\n").write(json.dumps({"next": items[n]["row_id"] if n < len(items) else "DONE", "saved": n}) + "\n")
if __name__ == "__main__":
    print(len(items), sum(len(x) for x in L.values()), collections.Counter(y["verdict"] for x in L.values() for y in x))
    for it in items[:15]:
        print(it["row_id"]); [print("  ", c["step"][:2], c["result"][:430]) for c in it["checks"] if c["step"][0] in "1245"]
