import json, re, sys, copy
SPR = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2"
WK = OUT + r"\work"
sys.path.insert(0, SPR + r"\tools")
import rev_lib as L
W = L.load_witnesses(); web = L.load_web_clean(); pm = L.load_pmarks()
rows = {}
for l in open(WK + r"\W2_rows.jsonl", encoding="utf-8"):
    if l.strip():
        d = json.loads(l); rows[d["decision_id"]] = d
words, lem = {}, {}
for i, l in enumerate(open(SPR + r"\review\extracts\W2_word_study.v1.jsonl", encoding="utf-8")):
    d = json.loads(l)
    if i == 0: continue
    if "id" in d: words[d["id"]] = d
    else: lem[d["key"]] = d

def S(w, c, v, i, j=None):
    """slice of witness bytes: whitespace tokens i..j, outer punctuation trimmed, signs kept"""
    t = W[w][(c, v)]
    sp = [m.span() for m in re.finditer(r"\S+", t)]
    j = i if j is None else j
    s = t[sp[i][0]:sp[j][1]].rstrip(",.·;—")
    assert s in t
    return s
def R(w, c, v, i, j=None): return "%s (%s:Rev.%d.%d)" % (S(w, c, v, i, j), w, c, v)
def cut(rid, field, a, b, idx=None):
    s = rows[rid][field] if idx is None else rows[rid][field][idx]
    p = s.index(a); q = s.index(b, p) + len(b)
    x = s[p:q]; assert s.count(x) == 1, (rid, x)
    return x

F = []
def finding(rid, field, kind, tier, ev, old=None, new=None, why=None):
    f = {"id": "L2O-W2-%03d" % (len(F) + 1), "row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": ev}
    if old is None:
        f["exact_correction"] = None; f["no_correction_reason"] = why
    else:
        cur = rows[rid][field]
        if isinstance(cur, str): assert cur.count(old) == 1, (rid, old)
        else: assert cur == old
        f["exact_correction"] = {"field": field, "old": old, "new": new}
    F.append(f); return f["id"]

SRA, BR, DN, REFS, SIG = "strongest_rejected_alternative", "boundary_rationale", "device_notes", "boundary_evidence_refs", "observed_substrate_signals"
EX = "(EXTRACTED)"
# ---------- W2-001
o = cut("W2-001", SRA, "The chief rival denies", "before it (INFERRED).")
f1 = finding("W2-001", SRA, "DEFECT", "row",
  ["The sentence says of the speech in 1:17-1:20 that it has no narrative verb before it. RP 1:17 narrates directly before that speech opens: Rev_rp.txt rp:Rev.1.17 has " + S("rp",1,17,4) + " and " + S("rp",1,17,11,12) + " before " + S("rp",1,17,18) + ".",
   "The SBLGNT line has the same verbs: Rev_sbl.txt sbl:Rev.1.17 has " + S("sbl",1,17,4) + " and " + S("sbl",1,17,11,12) + ".",
   "The strategy's fact is another one: book_strategy_Rev.md section 7 says that the speech that begins at 1:17 has no narrative verb before 4:1. The row's own boundary_rationale states that fact correctly, so the row contradicts itself."],
  o, "The chief rival denies the 1:20/2:1 seam and joins this proclamation to the speech already running from 1:17, with no narrative verb between that speech's opening and 2:1 (INFERRED).")
o = cut("W2-001", SRA, "while 1:17-1:20 interpret", "per book_strategy_Rev.md (EXTRACTED).")
f2 = finding("W2-001", SRA, "CONCERN", "row",
  ["The rejection sets 2:1 apart from 1:17-1:20 by the vision of stars and lampstands, but 2:1 speaks of the same stars and lampstands: Rev_rp.txt rp:Rev.2.1 has " + S("rp",2,1,11,17) + " and " + S("rp",2,1,22,26) + "; rp:Rev.1.20 has " + S("rp",1,20,2,10) + " and " + S("rp",1,20,12,16) + ".",
   "s10_more.py over the skeletons of Rev_rp.txt and Rev_sbl.txt, 1:10 to 2:29: the star stem stands at 1:16, 1:20, 2:1, 2:28; the lampstand stem at 1:12, 1:13, 1:20, 2:1, 2:5; the stem for the right hand at 1:16, 1:17, 1:20, 2:1; the lists are the same in both witnesses (MEASURED).",
   "Inside 1:17-1:20 the stars and the lampstands stand in 1:20 only, so 1:17-1:19 do not interpret them. The shared words tie 2:1 to 1:20 and are counterevidence the row does not disclose; the seam still rests on the commission formula, as the strategy says."],
  o, "while 1:20 explains the stars and lampstands, and the parent plan fixes this seam, per book_strategy_Rev.md (EXTRACTED). The words of 2:1 take up the same images, " + R("rp",2,1,11,13) + " and " + R("rp",2,1,22,24) + ", and that link runs against the seam (INFERRED).")
o = cut("W2-001", SRA, "The turn reads", "(INFERRED).")
f3 = finding("W2-001", SRA, "DEFECT", "tier",
  ["The sentence reports a witness reading and nothing else: Rev_rp.txt rp:Rev.2.4 begins " + S("rp",2,4,0,3) + " (s09_main.py: exact substring).",
   "Strategy section 8 rule 3: a witness reading carries the tier of its source, EXTRACTED with the file named; INFERRED is for a reading of the reviewer's or writer's own. Row W2-003 tiers the same kind of sentence per Rev_rp.txt and Rev_sbl.txt (EXTRACTED)."],
  o, o.replace(" (INFERRED).", ", per Rev_rp.txt (EXTRACTED)."))
o = cut("W2-001", DN, "SBLGNT sign verses in this span", "(EXTRACTED).")
f4 = finding("W2-001", DN, "CONCERN", "row",
  ["The row lists COMING_SOON 2:5 as a signal and in boundary_evidence_refs[6], with no word on the witnesses. The hit is RP's alone: Rev_rp.txt rp:Rev.2.5 has " + S("rp",2,5,14,16) + "; Rev_sbl.txt sbl:Rev.2.5 has " + S("sbl",2,5,14,15) + " and then goes on with " + S("sbl",2,5,16,17) + ".",
   "rev_device_inventory.json, formula coming_soon_any: verses_rp hold 2:5, 2:16, 3:11 in this part and verses_sbl hold 2:16, 3:11. Its how_these_are_used list says: where RP and SBLGNT disagree on a hit, quote RP and disclose the SBLGNT reading.",
   "No seam rests on the hit, so this is a disclosure gap and not a false claim."],
  o, o + "\nThe COMING_SOON hit at 2:5 stands in RP, " + R("rp",2,5,14,16) + ", where SBLGNT prints " + R("sbl",2,5,14,15) + " at a sign and goes on with " + R("sbl",2,5,16,17) + ", per Rev_rp.txt and Rev_sbl.txt (EXTRACTED).")
# ---------- W2-002
o = cut("W2-002", SRA, "Rejected because each half", "per book_strategy_Rev.md (EXTRACTED).")
f5 = finding("W2-002", SRA, "DEFECT", "row",
  ["The only reason given against the rival at 2:9/2:10 is the size of the halves. Strategy section 8 rule 14: length and balance are never reasons; section 6 calls the three-to-nine figure guidance only. boundary_evidence_refs[5] gives the same reason (two-verse halves) and needs the same change.",
   "The Greek supplies a ground the row does not use: the noun of 2:9 returns in 2:10, Rev_rp.txt rp:Rev.2.9 " + S("rp",2,9,5,6) + " and rp:Rev.2.10 " + S("rp",2,10,18,21) + " (layer lemma row G2347: Rev 2:9 and 2:10 in both witnesses, MEASURED), and the address stays second person singular across the line: " + S("rp",2,9,12) + " (rp:Rev.2.9:12, V-PAI-2S), then " + S("rp",2,10,1) + " and " + S("rp",2,10,3) + " (rp:Rev.2.10:1 V-PNM-2S, rp:Rev.2.10:3 V-PAI-2S; REPORTED, A:REV.csv)."],
  o, "Rejected because the same assembly is still addressed across that verse line, and the noun " + R("rp",2,9,6) + " returns on its far side as " + R("rp",2,10,19) + " (INFERRED).")
o = cut("W2-002", BR, "2:7 ends the prior proclamation", "(rp:Rev.2.7)")
f6 = finding("W2-002", BR, "CONCERN", "wording",
  ["The hearing formula is not what ends 2:7. Rev_rp.txt rp:Rev.2.7 opens with " + S("rp",2,7,0,3) + " and then goes on with the victor promise " + S("rp",2,7,10,13) + " to the end of the verse. The order is the same in Rev_sbl.txt sbl:Rev.2.7, " + S("sbl",2,7,10,13) + ".",
   "Strategy section 2 ruling 1: the hearing formula shares its verse with the victor saying in the first three proclamations; the parent table grades this seam near side on HEARING and VICTOR in 2:7. The row names only the first of the two on the far side."],
  o, "2:7 ends the prior proclamation, carrying the hearing formula " + R("rp",2,7,0,3) + " and after it the victor promise " + R("rp",2,7,10,11))
# ---------- W2-003
old = rows["W2-003"][SIG]; new = list(old); new.insert(new.index("REPENT 2:16") + 1, "COMING_SOON 2:16")
f7 = finding("W2-003", SIG, "CONCERN", "row",
  ["The list omits a device hit of the span: Rev_rp.txt rp:Rev.2.16 has " + S("rp",2,16,5,7) + " and Rev_sbl.txt sbl:Rev.2.16 has " + S("sbl",2,16,5,7) + ". rev_device_inventory.json, COMING_SOON_PAIRS, holds [2, 16] (both witnesses).",
   "s09_main.py compared every _PAIRS family of the inventory with the signals of all eight rows: this is the one pair of the part that no signal list names. W2-001 lists COMING_SOON 2:5 and W2-007 lists COMING_SOON 3:11. No other field of W2-003 names it."],
  old, new)
o = cut("W2-003", BR, "2:11 ends the prior proclamation", "(rp:Rev.2.11)")
f8 = finding("W2-003", BR, "CONCERN", "wording",
  ["The hearing formula is not what ends 2:11. Rev_rp.txt rp:Rev.2.11 opens with " + S("rp",2,11,0,3) + " and ends with the victor promise " + S("rp",2,11,10,14) + ". The order is the same in Rev_sbl.txt sbl:Rev.2.11, " + S("sbl",2,11,10,14) + ".",
   "Strategy section 2 ruling 1 and the parent table (HEARING and VICTOR in 2:11) name both; the row names only the first on the far side."],
  o, "2:11 ends the prior proclamation, carrying " + R("rp",2,11,0,3) + " and after it the victor promise " + R("rp",2,11,10,11))
# ---------- W2-004
o = cut("W2-004", BR, "2:17 ends the prior proclamation", "(rp:Rev.2.17)")
f9 = finding("W2-004", BR, "CONCERN", "wording",
  ["The hearing formula is not what ends 2:17. Rev_rp.txt rp:Rev.2.17 opens with " + S("rp",2,17,0,3) + " and goes on with the victor promise " + S("rp",2,17,10,13) + " to the end of the verse. The order is the same in Rev_sbl.txt sbl:Rev.2.17, " + S("sbl",2,17,10,12) + ".",
   "Strategy section 2 ruling 1 and the parent table (HEARING and VICTOR in 2:17) name both; the row names only the first on the far side."],
  o, "2:17 ends the prior proclamation, carrying " + R("rp",2,17,0,3) + " and after it the victor promise " + R("rp",2,17,10,11))
o = cut("W2-004", BR, "Close far side: 2:24 turns", "(rp:Rev.2.24) (INFERRED).")
pl_ev = ["The plural address begins before the seam, in the clause the row itself quotes as the close: Rev_rp.txt rp:Rev.2.23 has " + S("rp",2,23,20,27) + ", the same in Rev_sbl.txt sbl:Rev.2.23, " + S("sbl",2,23,20,27) + ".",
   "Layer, RP parses (REPORTED, A:REV.csv): every second person token from 2:18 to 2:22 is singular; rp:Rev.2.23:22 P-2DP and rp:Rev.2.23:27 P-2GP are the first plurals; rp:Rev.2.24:0 P-2DP and rp:Rev.2.24:26 P-2AP follow. The SBLGNT twins of these pronouns have the same case and number (s06_layer.py, s10_more.py). The WEB has the one form you for both numbers, so its reader does not see the shift."]
f10 = finding("W2-004", BR, "CONCERN", "row",
  pl_ev + ["The seam is still carried in Greek by " + S("rp",2,24,0,2) + " and the named group " + S("rp",2,24,3,7) + " (rp:Rev.2.24). What the Greek does not support is reading the plural itself as the mark of new addressees at 2:24; the row does not disclose the plural of 2:23."],
  o, o + " The clause that ends 2:23 already has the plural address, " + R("rp",2,23,22,23) + ", so the turn rests on the particle, the verb of speaking and the named group, not on the number of the pronoun (INFERRED).")
# ---------- W2-005
o = cut("W2-005", BR, "The row's opening verse belongs", "per rev_device_inventory.json (EXTRACTED).")
f11 = finding("W2-005", BR, "DEFECT", "tier",
  ["One tier word covers two claims. That 2:24 is in no onset family is in rev_device_inventory.json (s09_main.py: no _PAIRS family holds [2, 24]). That the onset rests on the change of addressee is the writer's reading of Rev_rp.txt rp:Rev.2.24, " + S("rp",2,24,0,7) + ", and no inventory key says it.",
   "Strategy section 8 rule 3: a reading of one's own is INFERRED, and each denial has its own sentence."],
  o, "The row's opening verse belongs to no onset family, per rev_device_inventory.json (EXTRACTED). So the onset rests on that change of addressee inside the continuing speech (INFERRED).")
o = cut("W2-005", BR, "Onset far side: 2:23 closes", "(rp:Rev.2.23) (INFERRED).")
f12 = finding("W2-005", BR, "CONCERN", "row",
  pl_ev + ["This row rests its whole onset on the change of addressee at 2:24, so the plural of 2:23 bears on it directly (the same fact as " + f10 + " on W2-004, seen from the far side)."],
  o, o + " That clause already speaks to a plural addressee, so the turn at 2:24 rests on " + R("rp",2,24,1,2) + " with the named group and not on the plural (INFERRED).")
o = cut("W2-005", SRA, "A merge with 2:18-2:23", "per book_strategy_Rev.md (EXTRACTED).")
f13 = finding("W2-005", SRA, "DEFECT", "row",
  ["The merge is rejected on its verse count alone. Strategy section 8 rule 14: length and balance are never reasons; section 6 says that a row is never a verse count and calls the nine-verse figure guidance only. boundary_evidence_refs[8] gives the same reason and needs the same change.",
   "The Greek supplies a ground: Rev_rp.txt rp:Rev.2.24 turns with " + S("rp",2,24,0,2) + " to the group it names, " + S("rp",2,24,3,7) + "; the same words stand in Rev_sbl.txt sbl:Rev.2.24, " + S("sbl",2,24,0,7) + "."],
  o, "A merge with 2:18-2:23 into one twelve-verse row is the other rival, rejected because 2:24 turns with " + R("rp",2,24,0,2) + " to a group it names, " + R("rp",2,24,3,7) + " (INFERRED).")
# ---------- W2-007
o = cut("W2-007", SRA, "The formula reads", "(INFERRED).")
f14 = finding("W2-007", SRA, "DEFECT", "tier",
  ["The sentence reports a witness reading and nothing else: Rev_rp.txt rp:Rev.3.11 begins " + S("rp",3,11,0,1) + " (s09_main.py: exact substring).",
   "Strategy section 8 rule 3: a witness reading is EXTRACTED with its file named; INFERRED is for a reading of one's own. Row W2-003 tiers the same kind of sentence per Rev_rp.txt and Rev_sbl.txt (EXTRACTED)."],
  o, o.replace(" (INFERRED).", ", per Rev_rp.txt (EXTRACTED)."))
# ---------- W2-008
old = rows["W2-008"][REFS]; new = list(old); ent = old[3]
new[3] = ent.replace(", a first-person narrative verb, per rev_device_inventory.json (EXTRACTED)", ", per rev_device_inventory.json (EXTRACTED); its verb is read as a first-person narrative verb (INFERRED)")
assert new[3] != ent
f15 = finding("W2-008", REFS, "DEFECT", "tier",
  ["boundary_evidence_refs[3] gives a grammatical label the tier EXTRACTED from rev_device_inventory.json. The inventory's entry for the verse lists the hit " + S("rp",4,1,0,2) + " (rp:Rev.4.1) under meta_tauta_eidon and has no key for a person (p2.py printed the entry); the words first person stand in that file only in its notes on 13:1 (text search of the file).",
   "Strategy section 8 rule 3: a grammatical label is the writer's reading of the bytes and is INFERRED. The row's own boundary_rationale gives the same label the tier INFERRED, so the two fields disagree. The word row for 4:1 lies outside this part's extract, so the layer tier is not available here."],
  old, new)

# ---------------- layer records
def fld(rid, row):  # (id, field) -> record with the row's own tier and source
    if row in words:
        d = words[row]["parse_decoded"]
        if d.get("value") is None:
            d = words[row]["parse_code"]; return {"row": row, "field": "parse_code", "tier": d["tier"], "src": d["src"]}
        return {"row": row, "field": "parse_decoded", "tier": d["tier"], "src": d["src"]}
    e = lem[row]["lexicon"]["tbesg"]; e = e[0] if isinstance(e, list) else e
    return {"row": row, "field": "lexicon.tbesg.text (gloss column: %s)" % e["text"].split("\t")[6], "tier": e["tier"], "src": e["src"]}
def rec(rid, field, text, toks, lemmas, verdict, fid=None, twins=True):
    s = rows[rid][field]; s = s if isinstance(s, str) else "\n".join(s)
    assert text in s, (rid, text)
    tk = list(toks)
    if twins:
        for t in toks:
            tw = (words[t].get("twin") or {}).get("value")
            if tw in words and tw not in tk: tk.append(tw)
    return {"claim": {"field": field, "text": text}, "tokens": tk, "layer_rows": [fld(rid, t) for t in tk] + [fld(rid, k) for k in lemmas], "verdict": verdict, "finding_id": fid}
c = cut
LR = {
 "W2-001": [
  rec("W2-001", SRA, "which has no narrative verb before it", [], [], "UNAVAILABLE", f1),
  rec("W2-001", BR, "No narrative verb stands between that speech's opening and 4:1", [], [], "UNAVAILABLE"),
  rec("W2-001", BR, c("W2-001", BR, "the victor promise", "(rp:Rev.2.7)"), ["rp:Rev.2.7:11"], ["G3528"], "HOLDS"),
  rec("W2-001", BR, c("W2-001", BR, "the hearing formula", "(rp:Rev.2.7)"), ["rp:Rev.2.7:3"], ["G0191"], "HOLDS"),
  rec("W2-001", SRA, c("W2-001", SRA, "the writing command", "(rp:Rev.1.19)"), [], ["G1125"], "UNAVAILABLE"),
  rec("W2-001", SRA, "the call to repent in 2:5", ["rp:Rev.2.5:5"], ["G3340"], "HOLDS"),
  rec("W2-001", SRA, "ALLA_ECHO turns from praise to charge", ["rp:Rev.2.4:0"], ["G0235"], "HOLDS")],
 "W2-002": [
  rec("W2-002", SRA, "to commands about coming suffering", ["rp:Rev.2.10:1", "rp:Rev.2.10:3", "rp:Rev.2.10:4", "rp:Rev.2.10:22"], ["G3958"], "HOLDS"),
  rec("W2-002", BR, c("W2-002", BR, "the hearing formula", "(rp:Rev.2.7)"), ["rp:Rev.2.7:3"], ["G0191"], "HOLDS", f6)],
 "W2-003": [
  rec("W2-003", SRA, c("W2-003", SRA, "(rp:Rev.2.16), the call", "answers it"), ["rp:Rev.2.16:0"], ["G3340"], "HOLDS"),
  rec("W2-003", SRA, "ALLA_ECHO turns from praise to charge", ["rp:Rev.2.14:0"], ["G0235"], "HOLDS")],
 "W2-004": [
  rec("W2-004", BR, c("W2-004", BR, "to new addressees,", "(rp:Rev.2.24)"), ["rp:Rev.2.24:0", "rp:Rev.2.24:3", "rp:Rev.2.24:4", "rp:Rev.2.24:5"], ["G3062"], "HOLDS", f10),
  rec("W2-004", SRA, "2:24 carries a clear change of addressee", ["rp:Rev.2.23:22", "rp:Rev.2.23:27", "rp:Rev.2.24:0", "rp:Rev.2.24:4"], [], "UNAVAILABLE", f10),
  rec("W2-004", REFS, "the until-phrases bind the two verses", ["rp:Rev.2.25:4", "rp:Rev.2.26:6"], ["G0891"], "HOLDS")],
 "W2-005": [
  rec("W2-005", BR, c("W2-005", BR, "names new addressees,", "(rp:Rev.2.24)"), ["rp:Rev.2.24:0", "rp:Rev.2.24:3", "rp:Rev.2.24:4", "rp:Rev.2.24:5"], ["G3062"], "HOLDS", f12),
  rec("W2-005", BR, c("W2-005", BR, "the speech formula", "(rp:Rev.2.24)"), ["rp:Rev.2.24:2"], ["G3004"], "HOLDS"),
  rec("W2-005", REFS, "the until-phrases bind the two verses", ["rp:Rev.2.25:4", "rp:Rev.2.26:6"], ["G0891"], "HOLDS"),
  rec("W2-005", DN, "RP has a 3sg passive verb", ["rp:Rev.2.27:11"], ["G4937"], "HOLDS"),
  rec("W2-005", DN, "the neuter-plural vessels of the simile", ["rp:Rev.2.27:8"], ["G4632"], "HOLDS"),
  rec("W2-005", DN, "whose subject is the neuter-plural vessels of the simile", ["rp:Rev.2.27:8", "rp:Rev.2.27:11"], [], "UNAVAILABLE"),
  rec("W2-005", DN, "the WEB has an active participle with a 3pl object (the nations)", [], [], "UNAVAILABLE"),
  rec("W2-005", DN, "SBLGNT as RP in number (another form of the verb, at a sign)", ["rp:Rev.2.27:11", "sbl:Rev.2.27:11"], [], "HOLDS"),
  rec("W2-005", DN, "end the verse with a 1sg clause that SBLGNT prints at the head of its 2:28", ["rp:Rev.2.27:14", "sbl:Rev.2.28:2"], [], "HOLDS")],
 "W2-006": [
  rec("W2-006", SRA, "the call to repent", ["rp:Rev.3.3:9"], ["G3340"], "HOLDS"),
  rec("W2-006", SRA, "3:4 still speaks to the same assembly", ["rp:Rev.3.4:2", "sbl:Rev.3.4:1"], [], "HOLDS")],
 "W2-007": [
  rec("W2-007", SRA, "the COMING_SOON formula", ["rp:Rev.3.11:0", "rp:Rev.3.11:1"], ["G2064", "G5035"], "HOLDS"),
  rec("W2-007", BR, c("W2-007", BR, "The VICTOR promise", "(rp:Rev.3.12)"), ["rp:Rev.3.12:1"], ["G3528"], "HOLDS")],
 "W2-008": [
  rec("W2-008", BR, c("W2-008", BR, "the speaker's self-designation", "away from the verse head"), ["rp:Rev.3.14:11"], ["G0281"], "HOLDS"),
  rec("W2-008", BR, "the first-person narrative verb of 4:1", [], [], "UNAVAILABLE"),
  rec("W2-008", REFS, "a first-person narrative verb, per rev_device_inventory.json (EXTRACTED)", [], [], "UNAVAILABLE", f15),
  rec("W2-008", SRA, c("W2-008", SRA, "widen the address", "to any hearer"), ["rp:Rev.3.20:8", "rp:Rev.3.20:9", "rp:Rev.3.20:0"], ["G5100"], "HOLDS"),
  rec("W2-008", SRA, "the call to repent that ends 3:19 completes the counsel that 3:18 gives", ["rp:Rev.3.19:10", "rp:Rev.3.18:0"], ["G3340", "G4823"], "HOLDS")],
}
# ---------------- computed per-row facts
GR = r"\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f"
RUN = re.compile(r"[⸀⸂⸃" + GR + r"][⸀⸁⸂⸃⸄⸅" + GR + r"’ʼ·,; —]*[⸀⸂⸃" + GR + r"’ʼ]|[" + GR + r"]")
T = lambda s: tuple(int(x) for x in re.findall(r"\d+", s)[-2:])
dif = {T(x) for x in pm["rp_sbl_differences"]}; sg = {T(x) for x in pm["sbl_variant_sites"]}; st = {T(x) for x in pm["rp_paragraph_starts"]}
mid = {T(k): v for k, v in pm["rp_paragraph_midverse_offsets"].items()}; fn = {T(x) for x in pm["web_footnote_verses"]}
nruns = {}
for rid, r in rows.items():
    n = 0
    for v in r.values():
        for s in (v if isinstance(v, list) else [v]):
            if isinstance(s, str): n += len(RUN.findall(s))
    nruns[rid] = n
def vs(t): return ", ".join("%d:%d" % x for x in sorted(t)) or "none"
def span(rid):
    a = re.findall(r"Rev\.(\d+)\.(\d+)", rows[rid]["span"]); return tuple(map(int, a[0])), tuple(map(int, a[1]))
C2 = {
 "W2-001": "The commission quoted at 2:1 and at 2:8 meets SBLGNT's sign before the article, " + R("sbl",2,1,2) + " and " + R("sbl",2,8,3) + "; neither verse is a difference verse, so rule 10 asks no second reading and the content of the variant is UNAVAILABLE. The quotations at 1:17, 1:19, 1:20, 2:4, 2:5 and 2:7 are contiguous in SBLGNT and off every sign. COMING_SOON 2:5 is an RP-only hit and undisclosed: " + f4 + ".",
 "W2-002": "The commission quoted at 2:8 meets SBLGNT's sign " + R("sbl",2,8,3) + " at a verse that is not a difference verse. At 2:9 the one quoted word is " + R("rp",2,9,0) + ", contiguous in SBLGNT; the sign falls on the next word. No disclosure duty is missed.",
 "W2-003": "At 2:14 the RP turn " + R("rp",2,14,0,3) + " is not contiguous in SBLGNT, and the row discloses " + R("sbl",2,14,0,3) + " in two fields: duty met. At 2:13 the row names OIDA without a quotation; SBLGNT reads " + R("sbl",2,13,0,1) + " where RP has " + R("rp",2,13,0,3) + ", and the family OIDA holds in both.",
 "W2-004": "At 2:20 the RP turn " + R("rp",2,20,0,3) + " is not contiguous in SBLGNT, and the row discloses " + R("sbl",2,20,0,3) + ": duty met. At 2:23 both quoted clauses are contiguous; the difference there is one unquoted word without a sign, and the row names 2:20 and 2:23 as difference verses.",
 "W2-005": "At 2:27 the row quotes RP " + R("rp",2,27,6,11) + " and discloses " + R("sbl",2,27,9,11) + " with its sign; it quotes the clause RP has at the end of 2:27 and SBLGNT at the head of 2:28, " + R("sbl",2,28,0,6) + ". Both duties met; 2:27 is the one sign verse in the span.",
 "W2-006": "The quotations at the difference verses 3:3 " + R("rp",3,3,9) + " and 3:5 " + R("rp",3,5,0,1) + " are contiguous in SBLGNT and off every sign; 3:1 is neither a sign verse nor a difference verse. No duty is missed.",
 "W2-007": "The commission quoted at 3:7 is contiguous in SBLGNT and off its signs; at 3:8 and 3:12 the quoted words are contiguous too. 3:8 is a difference verse without a sign, " + R("rp",3,8,9) + " against " + R("sbl",3,8,9) + ", at a word the row does not quote.",
 "W2-008": "The quotations at 3:14, 3:19 and 3:20 are contiguous in SBLGNT and off every sign: at 3:19 SBLGNT's signed word is " + R("sbl",3,19,7) + ", which the row does not quote. At 4:1 the quoted formula " + R("rp",4,1,0,2) + " stands in both witnesses.",
}
KAI = "Six of the seven commissions open with a connective; 2:1 alone opens without one (MEASURED, s11_build.py)"
com = [k for k in ((2,1),(2,8),(2,12),(2,18),(3,1),(3,7),(3,14)) if not W["rp"][k].split()[0] == S("rp",2,8,0)]
assert com == [(2, 1)]
C4 = {
 "W2-001": "Onset 1:20/2:1. Far: 1:20 ends " + R("rp",1,20,len(W["rp"][(1,20)].split())-2,len(W["rp"][(1,20)].split())-1) + ", an explanation inside the speech begun at 1:17. Near: 2:1 opens " + R("rp",2,1,0,1) + " with " + R("rp",2,1,6) + " and no connective. " + KAI + ". The formula bears the seam; the running speech, the repeated command of 1:19 " + R("rp",1,19,0) + " and the shared stars and lampstands tell against it (" + f2 + "); medium is right. Close 2:7/2:8: the victor promise ends 2:7 and " + R("rp",2,8,0,2) + " opens 2:8: the Greek bears it.",
 "W2-002": "Onset 2:7/2:8: " + R("rp",2,8,0,2) + " with " + R("rp",2,8,7) + " after a closed promise in 2:7: bears. Close 2:11/2:12: 2:11 ends " + R("rp",2,11,15,19) + " and 2:12 opens " + R("rp",2,12,0,2) + ": bears. Rival 2:9/2:10: 2:10 opens " + R("rp",2,10,0,1) + " without a connective, but the second person singular and the noun of 2:9 run on; inside 2:10 the address turns plural at " + R("rp",2,10,16) + " and singular again at " + R("rp",2,10,22) + ": the Greek is against that seam (" + f5 + ").",
 "W2-003": "Onset 2:11/2:12: " + R("rp",2,12,0,2) + " with " + R("rp",2,12,7) + " after the victor promise that ends 2:11: bears. Close 2:17/2:18: 2:17 ends " + R("rp",2,17,33,36) + " and 2:18 opens " + R("rp",2,18,0,2) + ": bears. Rival 2:13/2:14: the conjunction " + R("rp",2,14,0) + " ties the charge to the praise, and " + R("rp",2,16,0,1) + " draws the consequence: the row's rejection stands in the Greek.",
 "W2-004": "Onset 2:17/2:18: " + R("rp",2,18,0,2) + " with " + R("rp",2,18,7) + ": bears. Close 2:23/2:24: near, the clause " + R("rp",2,23,20,27) + "; far, " + R("rp",2,24,0,2) + " and the named group " + R("rp",2,24,3,7) + ". The particle, the verb of speaking and the group bear a seam inside the speech; the plural does not, because it begins in 2:23 (" + f10 + ").",
 "W2-005": "Onset 2:23/2:24: as for W2-004, borne by the particle, the verb of speaking and the group, not by the plural (" + f12 + "). Close 2:29/3:1: 2:29 is the hearing formula alone and 3:1 opens " + R("rp",3,1,0,2) + ": bears. Rival 2:25/2:26: of the five victor sayings that open a verse (2:26, 3:5, 3:12, 3:21 and, outside the part, 21:7) only " + R("rp",2,26,0,2) + " opens with the connective (MEASURED, s09_main.py), which joins it to 2:25: the Greek is against that seam, as the row holds.",
 "W2-006": "Onset 2:29/3:1: " + R("rp",3,1,0,2) + " with " + R("rp",3,1,7) + " after the hearing formula that is the whole of 2:29: bears. Close 3:6/3:7: 3:6 is the hearing formula and 3:7 opens " + R("rp",3,7,0,2) + ": bears. Rival 3:3/3:4: the conjunction " + R("rp",3,4,0) + " and the singular " + R("rp",3,4,2) + " tie 3:4 to 3:3: the Greek is against that seam, as the row holds.",
 "W2-007": "Onset 3:6/3:7: " + R("rp",3,7,0,2) + " with " + R("rp",3,7,7) + ": bears. Close 3:13/3:14: the hearing formula is the whole of 3:13 and 3:14 opens " + R("rp",3,14,0,2) + ": bears. Rival 3:10/3:11: " + R("rp",3,11,0,1) + " has no connective in either witness, but " + R("rp",3,11,2,4) + " keeps the second person singular: the Greek is neutral to weakly against that seam.",
 "W2-008": "Onset 3:13/3:14: " + R("rp",3,14,0,2) + " with " + R("rp",3,14,7) + ": bears. Close 3:22/4:1: the hearing formula is the whole of 3:22, and " + R("rp",4,1,0,2) + " opens narration after a speech: bears. Rival 3:19/3:20: " + R("rp",3,20,0) + " without a connective and " + R("rp",3,20,7,9) + " in the third person; the generalising " + R("rp",3,19,0,3) + " already stands in 3:19 before the singular command: the Greek gives the rival some support, which the row discloses and answers.",
}
C6 = {k: "rev_web_departures.v1.json has one entry in this part, at 2:27, outside this span; no departure is missed and the row offers no feature of the WEB as Greek evidence." for k in rows}
C6["W2-004"] += " The WEB's one form you hides the change of number in 2:23: " + f10 + "."
C6["W2-005"] = "The one departure entry of the part is at 2:27. The row copies its disclosure line byte for byte, quotes RP and SBLGNT and gives the WEB wording shattering them like clay pots, an exact substring of web:Rev.2.27; no seam is argued from it. The WEB's one form you hides the plural of 2:23: " + f12 + "."
C6["W2-008"] += " Its two WEB quotations are exact substrings of web:Rev.4.1 and web:Rev.3.20, each beside an RP quotation."
C7 = {
 "W2-001": "Witness reading at 2:4 tiered INFERRED where EXTRACTED is right: " + f3 + ". The reading of 1:19 as the rival's best warrant and the readings of 1:17 and 1:20 are INFERRED, as rule 3 asks.",
 "W2-002": "Device claims at 2:7, 2:8, 2:9, 2:11, 2:12 are EXTRACTED with the inventory named; the reading of 2:10 as commands is INFERRED: right.",
 "W2-003": "The two witness readings at 2:14 are EXTRACTED with both files named; the judgment on 2:16 is INFERRED: right.",
 "W2-004": "The readings of 2:23 and 2:24 are INFERRED and the SBLGNT wording of 2:20 is EXTRACTED from Rev_sbl.txt: right.",
 "W2-005": "An inference on 2:24 carries EXTRACTED beside a denial: " + f11 + ". The grammatical labels at 2:27 are EXTRACTED as rev_web_departures.v1.json's own words, with that file named: right.",
 "W2-006": "The readings of 3:3 and 3:4 are INFERRED, the device claims at 3:1, 3:3, 3:5 and 3:6 EXTRACTED with the inventory named: right.",
 "W2-007": "Witness reading at 3:11 tiered INFERRED where EXTRACTED is right: " + f14 + ".",
 "W2-008": "A grammatical label at 4:1 tiered EXTRACTED in boundary_evidence_refs[3]: " + f15 + "; boundary_rationale tiers the same label INFERRED.",
}
prev = {"W2-001": (1,20)}
nxt = {"W2-001": (2,8), "W2-002": (2,12), "W2-003": (2,18), "W2-004": (2,24), "W2-005": (3,1), "W2-006": (3,7), "W2-007": (3,14), "W2-008": (4,1)}
items, checks = [], []
open(WK + r"\items.jsonl", "wb").close()
ids = list(rows)
for n, rid in enumerate(ids):
    a, b = span(rid); r = rows[rid]; inr = lambda t: a <= t <= b
    s_ = {t for t in sg if inr(t)}; m_ = {t: v for t, v in mid.items() if inr(t)}; N = nxt[rid]
    assert ("SBLGNT sign verses in this span: " + vs(s_) + ",") in r[DN]
    for t, v in m_.items(): assert ("mid-verse at recorded offset %d" % v[0]) in r[DN]
    ck = [
     {"step": "1 splices", "result": "All %d Greek runs of the row are exact substrings of the verse each cites in Rev_rp.txt or Rev_sbl.txt, from %d:%d to %d:%d and the verses beside the span (s09_main.py); none is bad." % (nruns[rid], *a, *b)},
     {"step": "2 witness differences", "result": "SBLGNT sign verses in the span: %s; the row lists exactly these. RP/SBLGNT difference verses: %s. " % (vs(s_), vs({t for t in dif if inr(t)})) + C2[rid]},
     {"step": "3 numbering and the standing clause", "result": "Span %d:%d-%d:%d on the WEB face at offset zero; no token at 12:18, 13:1 or 12:17, so the standing clause is not touched; citation_sweep.py and check_tiling.py GREEN; no parent seam is straddled (%s)." % (*a, *b, r["parent_collection"])},
     {"step": "4 the seam in Greek, from both sides", "result": C4[rid]},
     {"step": "5 marks in both directions", "result": "pmarks_Rev.json: RP verse-start pilcrow at the first verse %d:%d: %s; interior verse starts: %s; mid-verse: %s; at the next verse %d:%d: verse start %s%s. What the row says of these marks agrees with the file, and it concludes nothing from an absence. WEB footnote verses in the span: %s. SBLGNT signs are kept apart from pilcrows." % (*a, "yes" if a in st else "no", vs({t for t in st if a < t <= b}), "; ".join("%d:%d offset %d" % (*t, v[0]) for t, v in m_.items()) or "none", *N, "yes" if N in st else "no", (" (3:1 has a mid-verse pilcrow at offset 48, interior to the next row and not named here)" if N == (3,1) else ""), vs({t for t in fn if inr(t)}))},
     {"step": "6 the versional face", "result": C6[rid]},
     {"step": "7 tiers on Greek claims", "result": C7[rid]},
     {"step": "8 layer re-check", "result": "%d grammar, lemma or meaning claims re-checked against W2_word_study.v1.jsonl for %d:%d-%d:%d: %s. Both twins' parses were read for each token." % (len(LR[rid]), *a, *b, ", ".join("%d %s" % (sum(x["verdict"] == v for x in LR[rid]), v) for v in ("HOLDS", "CONFLICTS", "UNAVAILABLE")))}]
    if rid == "W2-001": ck[7]["result"] += " The word rows for 1:17-1:20 and 4:1 lie outside the part's extract, so claims on them are UNAVAILABLE here and not filled from memory."
    if rid == "W2-004": ck[7]["result"] += " The layer gives case, number and person but no referent: it shows the second person plural on both sides of 2:23/2:24, so a change of addressee is UNAVAILABLE from it as such."
    if rid == "W2-001": ck[4]["result"] += " The row also says rightly that 1:20 has no RP pilcrow."
    if rid == "W2-008": ck[7]["result"] += " The word row for 4:1 lies outside the part's extract. The RP code HEB at 3:14 is left undecoded, as the layer rules ask; the record rests on the lemma row alone."
    if rid == "W2-005": ck[7]["result"] += " The layer has no syntax and no English parse, so the subject relation at 2:27 and the WEB's participle are UNAVAILABLE."
    it = {"row_id": rid, "checks": ck, "layer_recheck": LR[rid]}
    checks.append(it)
    with open(WK + r"\items.jsonl", "ab") as f:
        f.write((json.dumps({"execution_id": "rev_review_l2o_w2_a1#e1", "row": it, "findings": [x for x in F if x["row_id"] == rid], "accepted": False}, ensure_ascii=False) + "\n").encode("utf-8"))
    with open(WK + r"\cursor.json", "wb") as f:
        f.write((json.dumps({"next": ids[n + 1] if n + 1 < len(ids) else "DONE", "saved": n + 1}) + "\n").encode("utf-8"))

def er(rid, ids_, rule="parse_disagreement"):
    out = []
    for t in ids_:
        tw = words[t]["twin"]["value"]
        out.append("%s %s: RP %s (%s), SBLGNT %s (%s)" % (t, words[t]["token"], words[t]["parse_code"]["value"], words[t]["parse_decoded"].get("summary") or " ".join(words[t]["parse_decoded"]["value"].values()), words[tw]["parse_code"]["value"], " ".join(words[tw]["parse_decoded"]["value"].values())))
    tk = [x for t in ids_ for x in (t, words[t]["twin"]["value"])]
    return {"rule": rule, "row_id": rid, "tokens": tk, "layer_rows": tk, "what": "The two editions parse the identical form differently and this lane chooses neither. " + "; ".join(out)}
end_review = [er("W2-006", ["rp:Rev.3.4:11"]), er("W2-002", ["rp:Rev.2.10:5", "rp:Rev.2.10:24"]), er("W2-004", ["rp:Rev.2.22:0"]), er("W2-005", ["rp:Rev.2.25:4", "rp:Rev.2.26:6"]), er("W2-007", ["rp:Rev.3.8:4", "rp:Rev.3.9:0", "rp:Rev.3.9:17"]), er("W2-008", ["rp:Rev.3.15:10", "rp:Rev.3.20:0"])]
end_review[0]["what"] += ". This is the one twin pair of the part whose decoded case, gender or number differs (s06_layer.py)."

target = [{"target": "2:1-3:22 seven proclamations: the seven-part formula as the tier-1 seam law", "rows": ids, "follows_disposition": True, "evidence": [
  "C14 holds in both witnesses: the first rows of P04 to P10 open at 2:1, 2:8, 2:12, 2:18, 3:1, 3:7, 3:14, the LETTER_COMMISSION verses of the inventory, each with " + S("rp",2,1,7,8) + " (rp:Rev.2.1) later in the verse; the last rows end at 2:7, 2:11, 2:17, 2:29, 3:6, 3:13, 3:22, the HEARING verses, where rp:Rev.2.29 reads " + S("rp",2,29,0,3) + ".",
  "Five parts stand in all seven in RP and in SBLGNT: commission, the speech formula, OIDA (2:2 2:9 2:13 2:19 3:1 3:8 3:15), VICTOR (2:7 2:11 2:17 2:26 3:5 3:12 3:21) and HEARING; ALLA_ECHO stands in three and REPENT in four (rev_device_inventory.json, letter_* and victor_any verse lists, read by s03_facts.py).",
  "P07 is the one parent cut in two, W2-004 and W2-005; the first opens at its commission verse and the second ends at its hearing verse, so C14 holds, and the inner seam 2:23/2:24 rests on no family of the formula (" + f10 + ", " + f11 + ", " + f12 + ").",
  "P04 is the parent graded B: 2:1 alone lacks the connective the other six commissions open with, and its row is medium. The order of the last two parts changes: the victor promise ends the verse at 2:7, 2:11 and 2:17 and the hearing formula ends the proclamation from 2:29 on; three far-side sentences miss this (" + f6 + ", " + f8 + ", " + f9 + ")."]}]

unres = [
 {"what": "The content of SBLGNT's sign on the article in the commission at 2:1, 2:8 and 2:18 is UNAVAILABLE (no apparatus is staged). The rows list the sign verses and quote RP across the site; both witnesses print the same words there.", "why_it_matters": "The commission is the onset warrant of W2-001, W2-002 and W2-004. Rule 10 asks no more than the rows give, but the seam warrant itself stands on a variant site."},
 {"what": "Whom the plural of 2:23 names, the members of the assembly in Thyatira or all the assemblies of the clause before it, is not settled by the Greek.", "why_it_matters": "If it names all the assemblies, 2:24 turns back to one assembly and the seam is a little stronger; if it names Thyatira, 2:24 narrows an address already plural."},
 {"what": "Outside this lens and not counted as findings: W2-004 cites a nine-verse ceiling per book_strategy_Rev.md (EXTRACTED), and that file has no ceiling (the word does not occur in it; section 6 gives three to nine verses as guidance only); W2-004 also gives length as one of two reasons against its chief rival, and six rows (W2-001, W2-002, W2-003, W2-006, W2-007, W2-008) state in boundary_rationale that their verse count fits the guidance range.", "why_it_matters": "Strategy section 8 rule 14 says length and balance are never reasons. The literary-form lens owns this; the BOSS may want it checked there."},
 {"what": "W2-001, W2-005 and W2-006 write No verse-start pilcrow. The T3B ruling's list of denial forms has no such form; its form with is absent would serve (an RP verse-start pilcrow is absent at 2:1). The listed form no RP pilcrow would be false at 2:1 and 3:1, which have mid-verse pilcrows.", "why_it_matters": "The rows say something true that the bound list does not allow in those words. I record it and raise no finding; the BOSS may rule the form."},
 {"what": "No rule among my inputs says that observed_substrate_signals must list every device pair of the span.", "why_it_matters": f7 + " rests on the practice of the other seven rows, so it is a CONCERN and not a DEFECT."},
 {"what": "Word rows for 1:17-1:20 and 4:1 lie outside W2_word_study.v1.jsonl (range 2:1-3:22).", "why_it_matters": "Claims of W2-001 and W2-008 on those verses are tested against the witness bytes only, never against a parse."},
 {"what": "end_review lists the one case, gender or number disagreement of the part, the seven verb/particle pairs and the three adverb/preposition pairs. The other 67 part-of-speech label differences, 13 tense and 15 voice differences between the twins look like scheme labels and are not listed one by one; no harmonisation is staged.", "why_it_matters": "If the BOSS reads the brief's every token literally, the list can be printed from work/s06_layer.py and s08_gloss.py."},
]
tools = json.load(open(WK + r"\tool_runs.json", encoding="utf-8"))
by = {t: sum(f["tier"] == t for f in F) for t in ("byte", "row", "tier", "wording")}
D = {"attempt_id": "rev_review_l2o_w2_a1", "execution_id": "rev_review_l2o_w2_a1#e1", "book": "Rev", "lane": "L2O", "part": "W2", "model_ordered": "claude-opus-5-5",
 "rows_file": {"path": "Rev/writer_landed/W2/W2_rows.jsonl", "sha256": "e0df9368edd03594eeaffa26d6cc305d6b027774ecf28995341ff390e8b53526"},
 "rows_reviewed": ids, "findings": F, "rows_checked": checks, "target_answers": target, "tool_runs": tools,
 "greek_collation": {"strings_checked": 0, "all_found": False, "method": ""}, "end_review": end_review,
 "summary": {"defects": sum(f["kind"] == "DEFECT" for f in F), "concerns": sum(f["kind"] == "CONCERN" for f in F), "by_tier": by},
 "unresolved_uncertainty": unres,
 "e19_selfreport": "I ran no listing, no glob, no existence check and no recursive search, on SP, on OUT or anywhere else; every file was opened by one exact path named in the brief or by the exact path of a file I wrote under OUT/work.",
 "limit": "one lens; candidate-only, non-authorizing research review"}
# collation of every Greek run of the deliverable
cnt = 0; miss = []; weak = 0
def walk(x, ctx):
    global cnt, weak
    if isinstance(x, dict):
        for v in x.values(): walk(v, ctx)
    elif isinstance(x, list):
        for v in x: walk(v, ctx)
    elif isinstance(x, str):
        refs = {(w, int(c), int(v)) for w, c, v in re.findall(r"(rp|sbl):Rev\.(\d+)\.(\d+)", x)}
        for m in RUN.finditer(x):
            q = m.group(0).strip(" ,.·;—"); cnt += 1
            if any(q in W[w][(c, v)] for w, c, v in refs): continue
            if any(q in t for w in ("rp", "sbl") for t in W[w].values()): weak += 1; weakl.append((q, x[:60]))
            else: miss.append((q, x[:80]))
weakl = []
walk(D, None)
D["greek_collation"] = {"strings_checked": cnt, "all_found": not miss, "method": "s11_build.py slices every Greek string of this lane by token index from Rev_rp.txt or Rev_sbl.txt and then looks for each Greek run of the finished object as an exact substring of a verse its own string cites (%d runs) or, where the string cites no verse (row text copied whole), of any verse of the two files (%d runs)" % (cnt - weak - len(miss), weak)}
open(OUT + r"\lens_L2O_W2.json", "wb").write((json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("runs", cnt, "weak", weak, weakl[:8], "miss", miss)
print(json.dumps(D["summary"]))
for f in F:
    ec = f["exact_correction"]
    print(f["id"], f["row_id"], f["field"], f["kind"], f["tier"], "|", (ec["new"] if isinstance(ec["new"], str) else "LIST")[:330].replace("\n", " // "))
# corrected private copy
cr = copy.deepcopy(rows)
for f in F:
    ec = f["exact_correction"]
    if isinstance(ec["old"], str):
        assert cr[f["row_id"]][f["field"]].count(ec["old"]) == 1
        cr[f["row_id"]][f["field"]] = cr[f["row_id"]][f["field"]].replace(ec["old"], ec["new"])
    else: cr[f["row_id"]][f["field"]] = ec["new"]
open(WK + r"\W2_rows_corrected.jsonl", "wb").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in cr.values()).encode("utf-8"))
