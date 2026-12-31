"""Build the L2O_W6 deliverable. Every Greek string is sliced from a witness file or from a row field; none is typed."""
import copy, hashlib, json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + r"\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W6"
W = OUT + r"\work"
sys.path.insert(0, R + r"\tools")
import rev_lib as rl
wit = rl.load_witnesses()
sk = rl.skeleton
rows = {r["decision_id"]: r for r in (json.loads(x) for x in open(W + r"\W6_rows.copy.jsonl", encoding="utf-8") if x.strip())}
words, lem = {}, {}
for i, l in enumerate(open(R + r"\review\extracts\W6_word_study.v1.jsonl", encoding="utf-8")):
    r = json.loads(l)
    if i == 0: continue
    (words.__setitem__(r["id"], r) if "id" in r else lem.__setitem__(r["key"], r))

def G(face, c, v, i, j=None):
    """slice tokens i..j (inclusive) of a verse, byte-exact, trailing punctuation left off"""
    t = wit[face][(c, v)]
    sp = [m.span() for m in re.finditer(r"\S+", t)]
    j = i if j is None else j
    s = t[sp[i][0]:sp[j][1]].rstrip(",.;\u00b7\u2014")
    assert s in t
    return f"{s} ({face}:Rev.{c}.{v})"

def stem(face, st, lo, hi):
    return [f"{a}:{b}" for (a, b), t in sorted(wit[face].items()) if lo <= (a, b) <= hi and any(w.startswith(st) for w in sk(t).split())]
ST = {"drak": sk(words["rp:Rev.13.4:3"]["token"]).strip()[:4], "ther": sk(words["rp:Rev.13.12:5"]["token"]).strip()[:4], "polem": sk(words["rp:Rev.13.5:12"]["token"]).strip()[:5]}
DR = stem("rp", ST["drak"], (13, 1), (13, 18)); TH = stem("rp", ST["ther"], (13, 1), (13, 12)); THS = stem("sbl", ST["ther"], (13, 1), (13, 12)); PO = stem("rp", ST["polem"], (13, 1), (13, 18)); POS = stem("sbl", ST["polem"], (13, 1), (13, 18))
print("drak", DR, "ther", TH, THS, "polem", PO, POS)
assert not any(x in DR for x in ("13:5", "13:6", "13:7", "13:8", "13:9", "13:10"))
assert not any(x in TH for x in ("13:5", "13:6", "13:7", "13:8", "13:9", "13:10"))
assert "13:5" in PO and "13:5" not in POS

F = []
def fnd(rid, field, kind, tier, ev, old=None, new=None, why=None):
    v = rows[rid][field]
    n = f"L2O-W6-{len(F) + 1:03d}"
    if old is None:
        corr = None
        assert why
    else:
        if isinstance(v, str):
            assert v.count(old) == 1, (n, v.count(old), old[:80])
        else:
            assert v == old, n
        assert old != new
        corr = {"field": field, "old": old, "new": new}
        assert why is None
    d = {"id": n, "row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": ev, "exact_correction": corr}
    if corr is None: d["no_correction_reason"] = why
    F.append(d)
    return n
def cut(rid, field, a, b, incl=True, idx=None):
    t = rows[rid][field] if idx is None else rows[rid][field][idx]
    i = t.index(a); j = t.index(b, i)
    return t[i:j + (len(b) if incl else 0)]
def relist(rid, edits):
    v = copy.deepcopy(rows[rid]["boundary_evidence_refs"])
    for i, (a, b) in edits.items():
        assert v[i].count(a) == 1, (rid, i, a)
        v[i] = v[i].replace(a, b)
    return v
BR, RF, SR, DN = "boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative", "device_notes"
RULE3 = "book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED"
def wr(i):
    r = words[i]
    return f"word row {i}: parse {r['parse_code']['value']} (tier {r['parse_code']['tier']}, src {r['parse_code']['src']})"

# ---- W6-001
f11_14 = [f"Rev_rp.txt Rev.11.14, whole verse: {wit['rp'][(11, 14)]}",
          f"s05_collate.py: the notice {G('rp', 11, 14, 0, 4)} stands at character offset 0 and ends at offset 24 of 61; the verse ends {G('rp', 11, 14, 10, 11)}",
          "rev_device_inventory.json formulae.woe_apelthen.positions_rp gives Rev.11.14 as sentence_start"]
assert wit["rp"][(11, 14)].index("\u00b7") == 24 and len(wit["rp"][(11, 14)]) == 61
a1 = fnd("W6-001", BR, "DEFECT", "byte", f11_14 + ["the row says the verse before 'ends on the notice'; the bytes put the notice at its head, and its last clause announces the third woe, as the row's own device_notes quote"],
         "The verse before it ends on the notice", "The verse before it opens with the notice")
a2 = fnd("W6-001", RF, "DEFECT", "byte", f11_14 + ["entry 1 (WARRANT-onset:far) says the notice 'closes the verse before'"],
         rows["W6-001"][RF], relist("W6-001", {1: ("closes the verse before", "opens the verse before")}))
a3 = fnd("W6-001", BR, "CONCERN", "wording", [
         f"Rev_rp.txt Rev.11.19 holds two finite verbs before the catalogue: {G('rp', 11, 19, 1)} and {G('rp', 11, 19, 10)}; the only verb of 11:19 the rationale has quoted at this point is the first",
         "s05_collate.py over RP 11:15-13:18: the form of 11:19 token 10 stands at 11:19, 12:1 and 12:3, and the form of 11:19 token 1 at 11:19 alone; so 'its verb' and 'that verb' in the two sentences read against the wrong word, and the MEASURED sweep cannot be checked from the field"],
         "Seen from 12:1, 11:19 shares its verb with the two sign verses that follow (INFERRED).",
         f"Seen from 12:1, 11:19 shares its second verb, {G('rp', 11, 19, 10)}, with the two sign verses that follow (INFERRED).")
s = cut("W6-001", BR, "11:19 then turns to", "and ends with the storm catalogue")
a4 = fnd("W6-001", BR, "CONCERN", "tier", [RULE3, wr("rp:Rev.11.19:1"), wr("rp:Rev.11.19:3"),
         "the sentence stamps 'a narrative verb with a new subject' EXTRACTED together with the quotations; the quotations are EXTRACTED, the syntactic reading is not. It is also the row's only signal for the end of the elders' speech (§8 rule 6)"],
         s, f"The thanksgiving ends there, since 11:19 turns to a narrative verb with a new subject (INFERRED). 11:19 opens {G('rp', 11, 19, 0, 5)} and ends with the storm catalogue")

# ---- W6-003
s = cut("W6-003", BR, "At 12:8 RP prints", "(EXTRACTED).")
mid = cut("W6-003", BR, " with one subject, the dragon of ", "(rp:Rev.12.7)")
drag = mid.replace(" with one subject, the dragon of ", "")
a5 = fnd("W6-003", BR, "DEFECT", "tier", [RULE3, wr("rp:Rev.12.8:2"), wr("rp:Rev.12.8:6"), wr("sbl:Rev.12.8:6"),
         f"Rev_rp.txt Rev.12.7 ends with a second subject beside the dragon, {G('rp', 12, 7, 20, 23)}; that the singulars of 12:8 mean the dragon alone is a reading, and the sentence stamps it EXTRACTED"],
         s, s.replace(mid, "") + f" RP's verb and pronoun are singular and are read here of one subject, the dragon of {drag} (INFERRED).")
s = cut("W6-003", BR, "to earth and sea, ", "(EXTRACTED).")
a6 = fnd("W6-003", BR, "CONCERN", "wording", [
         f"the words that name the new addressees stand at an SBLGNT sign: {G('rp', 12, 12, 9, 14)} against {G('sbl', 12, 12, 10, 15)}",
         f"the row claims a change of addressee 'to earth and sea' and quotes only {G('rp', 12, 12, 9)}, so the words the claim rests on are neither quoted nor disclosed (§8 rule 10; rule 6 names 12:12)",
         wr("rp:Rev.12.12:11"), wr("sbl:Rev.12.12:12")],
         s, f"to earth and sea, {G('rp', 12, 12, 9, 14)}, where SBLGNT prints {G('sbl', 12, 12, 10, 15)}, as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED).")
s = cut("W6-003", BR, "and 12:13 returns to narration", "(EXTRACTED).")
a7 = fnd("W6-003", BR, "CONCERN", "tier", [RULE3, wr("rp:Rev.12.13:2"), wr("rp:Rev.12.13:4"), "the sentence stamps 'a narrative verb and the dragon as subject' EXTRACTED; only the quoted words are"],
         s, f"and 12:13 opens {G('rp', 12, 13, 0, 4)}, in Rev_rp.txt (EXTRACTED). 12:13 thus returns to narration with a narrative verb and the dragon as subject (INFERRED).")
def bare(face, c, v, i, j): return G(face, c, v, i, j).rsplit(" (", 1)[0]
q1213 = bare("rp", 12, 13, 0, 4)
a8 = fnd("W6-003", RF, "DEFECT", "tier", [RULE3, wr("rp:Rev.12.8:2"), wr("rp:Rev.12.8:6"), wr("rp:Rev.12.13:2"),
         "entry 7 stamps 'RP's singular verb and pronoun' EXTRACTED and entry 3 stamps 'a narrative verb with the dragon as subject' EXTRACTED; the correction keeps the bytes at EXTRACTED and leaves the labels to the rationale, where the two corrections above set them at INFERRED"],
         rows["W6-003"][RF], relist("W6-003", {3: (f"a narrative verb with the dragon as subject, {q1213}, in", f"{q1213} opens the verse after the speech, in"), 7: ("RP's singular verb and pronoun,", "RP's wording at the two sign sites,")}))
a9 = fnd("W6-003", DN, "CONCERN", "tier", ["rev_web_departures.v1.json departure_list Rev.12.8 disclosure_line is three sentences, copied byte for byte into the field; none of the three carries a tier word, and they state grammatical labels and sign facts (§8 rule 3; C9)",
         wr("rp:Rev.12.8:2"), wr("sbl:Rev.12.8:6") + "; the labels hold, so only the tier is missing"],
         "carries this line for Rev.12.8, copied verbatim (EXTRACTED).",
         "carries this line for Rev.12.8, copied verbatim in the next three sentences, whose grammatical labels are REPORTED as to their truth (EXTRACTED).")

# ---- W6-004
s = cut("W6-004", BR, "the narration resumes with a narrative verb", "(EXTRACTED).")
tail = s.split(", and the pursuit, ", 1)[1]
a10 = fnd("W6-004", BR, "CONCERN", "tier", [RULE3, wr("rp:Rev.12.13:2"), wr("rp:Rev.12.13:4"), "the onset warrant stamps 'a narrative verb and the dragon as subject' EXTRACTED; only the quoted words are"],
          s, f"the verse opens {G('rp', 12, 13, 0, 4)} and gives the pursuit, {tail} The narration resumes there with a narrative verb and the dragon as subject (INFERRED).")
s = cut("W6-004", BR, "sbl:Rev.12.18, in the third person, ", "(EXTRACTED).")
a11 = fnd("W6-004", BR, "DEFECT", "tier", [RULE3, wr("sbl:Rev.12.18:1"), "the sentence stamps 'in the third person' EXTRACTED and names Rev_sbl.txt, which prints the word and no person"],
          s, s.replace("sbl:Rev.12.18, in the third person, ", "sbl:Rev.12.18, ") + " Its verb is in the third person (INFERRED).")
a12 = fnd("W6-004", RF, "CONCERN", "tier", [RULE3, wr("rp:Rev.12.13:2"), wr("rp:Rev.12.13:4"), "entry 0 stamps 'a narrative verb with the dragon as subject' EXTRACTED"],
          rows["W6-004"][RF], relist("W6-004", {0: (f"a narrative verb with the dragon as subject after the speech, {q1213}, in", f"{q1213} opens the verse after the speech, in")}))
a13 = fnd("W6-004", DN, "CONCERN", "byte", ["s08_more.py over rev_device_inventory.json formulae: enoixen_any, whose family value is septet_seal_control, lists Rev.12.16 in verses_rp",
          "s04_rulings.py: none of the inventory's _PAIRS lists holds a verse of 12:13-12:17, so the denial is true of the device pairs and false of 'none of its families'"],
          "rev_device_inventory.json lists none of its families in 12:13-12:17 (EXTRACTED).", "rev_device_inventory.json lists no device pair in 12:13-12:17 (EXTRACTED).")
a14 = fnd("W6-004", DN, "CONCERN", "wording", ["t3_ruling_t3b.json writer_brief_bindings item 1: a denial is written only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'; the row writes 'no SBLGNT sign'",
          "pmarks_Rev.json sbl_variant_sites has no key Rev.12.13, so the fact itself holds; check_marks.py passes the sentence (rc 0, 0 flags)"],
          "pmarks_Rev.json lists no SBLGNT sign at 12:13 (EXTRACTED).", "pmarks_Rev.json lists no SBL sign at 12:13 (EXTRACTED).")

# ---- W6-005
a15 = fnd("W6-005", BR, "DEFECT", "row", [
          f"s09_build.py, the dragon's stem over RP 13:1-13:18: {', '.join(DR)}; no hit in 13:5-13:10, and SBLGNT agrees",
          f"the dragon's last two places before the seam: {G('rp', 13, 2, 22, 25)} and {G('rp', 13, 4, 1, 3)}; after it the giver is not named, {G('rp', 13, 5, 0, 2)}",
          "lemma row G1404 book_occurrences.rp.refs (tier MEASURED) gives Rev.13.2, Rev.13.4 and Rev.13.11 in this chapter"],
          "since the dragon and the beast of 13:2-13:4 stay the participants after it", "since the beast of 13:1-13:4 stays the participant after it")
s = cut("W6-005", BR, "Before it RP prints the standing clause in the first person", "(EXTRACTED).")
a16 = fnd("W6-005", BR, "DEFECT", "tier", [RULE3, wr("rp:Rev.13.1:1"), wr("sbl:Rev.12.18:1"), "the sentence stamps both persons EXTRACTED and names the two witness files, which print the words and no person. The persons themselves are right and rule 11 asks for the third"],
          s, s.replace("the standing clause in the first person, ", "the standing clause, ").replace("as sbl:Rev.12.18 in the third person, ", "as sbl:Rev.12.18, ") + " RP's verb is in the first person and SBLGNT's is in the third (INFERRED).")
a17 = fnd("W6-005", RF, "DEFECT", "tier", [RULE3, wr("rp:Rev.13.1:1"), wr("sbl:Rev.12.18:1"), "entries 2 and 3 stamp 'in the first person' and 'in the third person' EXTRACTED; the correction keeps the bytes at EXTRACTED and leaves the persons to the rationale, where the correction above sets them at INFERRED"],
          rows["W6-005"][RF], relist("W6-005", {2: (" in the first person, in Rev_rp.txt", ", in Rev_rp.txt"), 3: ("prints the clause in the third person, ", "prints the clause as ")}))
war = f"RP prints the war already in the verse after the seam, {G('rp', 13, 5, 11, 13)}, where SBLGNT prints {G('sbl', 13, 5, 11, 12)}, as Rev_rp.txt and Rev_sbl.txt print them (EXTRACTED). On RP's wording the verb of the question, {G('rp', 13, 4, 22)}, is taken up in the next verse, which strengthens this rival (INFERRED)."
evwar = [f"Rev_rp.txt Rev.13.5 {G('rp', 13, 5, 11, 13)}; Rev_sbl.txt Rev.13.5 {G('sbl', 13, 5, 11, 12)}; the question of 13:4 ends {G('rp', 13, 4, 22, 24)}",
         f"s09_build.py, the stem of war and making war in chapter 13: RP {', '.join(PO)}; SBLGNT {', '.join(POS)}",
         wr("rp:Rev.13.5:12") + "; twin none: the word is RP's alone among the two staged witnesses, at a sign site"]
a18 = fnd("W6-005", SR, "CONCERN", "row", evwar + ["the rival names only 13:7 as the answer to the question of 13:4; in the primary witness the answer stands one verse after the seam. This is the strongest Greek evidence against 13:4/13:5 and a witness difference the seam touches (§8 rule 10); the row names neither"],
          "answers the worshippers' question of 13:4 (INFERRED).", "answers the worshippers' question of 13:4 (INFERRED). " + war)
a19 = fnd("W6-005", RF, "CONCERN", "wording", ["fx_ruling_fxb.json writer_brief_bindings F03/F05 gives the near side of 12.17/12.18 to the row opening 13:1 and the far side of 12.18/13.1 to the row ending 12:17; entry 4 of this row, which opens at 13:1, is written [WARRANT-rival:far] 12.18/13.1",
          "the entry's own sentence (on SBLGNT's order the row would open after the clause) does fit the pair 12.18/13.1, and run_validator_suite.py reports role_tokens GREEN on it"],
          why="Whether F03's parenthesis is a closed list or two examples is the ruling's to say; if closed, the entry's sentence must change with its token, and that prose rests on the ruling, not on the bytes.")

# ---- W6-006
s = cut("W6-006", BR, "the narration resumes with a passive and the beast as recipient, ", "(EXTRACTED).")
rest = s.replace("the narration resumes with a passive and the beast as recipient, ", "")
a20 = fnd("W6-006", BR, "DEFECT", "tier", [RULE3, wr("rp:Rev.13.5:1"), wr("rp:Rev.13.5:2"), "the onset sentence stamps 'a passive and the beast as recipient' EXTRACTED"],
          s, "the verse opens " + rest + " The narration resumes there with a passive and the beast as recipient (INFERRED).")
a21 = fnd("W6-006", BR, "DEFECT", "tier", [RULE3, wr("rp:Rev.13.8:9"), wr("sbl:Rev.13.8:9"), "the sentence stamps 'with a plural relative' EXTRACTED; the next sentence of the field already states both numbers at INFERRED, so the label can simply leave this one"],
          "(rp:Rev.13.8) with a plural relative after the dwellers, where", "(rp:Rev.13.8) after the dwellers, where")
a22 = fnd("W6-006", BR, "CONCERN", "wording", [f"s05_collate.py: the form of {G('rp', 13, 5, 1)} stands twice in 13:5 and twice in 13:7, and not in 13:6 or 13:8, in both witnesses; the sentence before this one counts 4 in 13:5-13:7",
          f"13:8 opens {G('rp', 13, 8, 0, 1)}, which the same sentence calls the worship that answers the grants; it is no grant"],
          "13:5-13:8 thus runs as one string of grants", "13:5-13:7 thus runs as one string of grants")
evgr = [f"Rev_rp.txt Rev.13.5 holds two grants, {G('rp', 13, 5, 0, 3)} and {G('rp', 13, 5, 8, 11)}; the grant at the head of 13:7, {G('rp', 13, 7, 0, 4)}, is therefore the third of the four",
        "s05_collate.py: RP and SBLGNT both 13:5 x2, 13:7 x2; the row's own rationale counts 4 in 13:5-13:7"]
a23 = fnd("W6-006", SR, "DEFECT", "byte", evgr + ["the miscount passes over the second grant of 13:5, the one that in RP already gives authority for war"], "since 13:7 opens a second grant, ", "since 13:7 opens a third grant, ")
a24 = fnd("W6-006", RF, "DEFECT", "byte", evgr + ["entries 6 and 7 call the grant of 13:7 'a second grant' and 'the second grant'"],
          rows["W6-006"][RF], relist("W6-006", {6: ("a second grant, ", "a third grant, "), 7: ("the second grant", "the third grant")}))
q135, q138 = bare("rp", 13, 5, 0, 5), bare("rp", 13, 8, 9, 13)
assert q135 in rows["W6-006"][RF][0] and q138 in rows["W6-006"][RF][8]
a25 = fnd("W6-006", RF, "DEFECT", "tier", [RULE3, wr("rp:Rev.13.5:1"), wr("rp:Rev.13.8:9"),
          f"entry 0 stamps 'a narrative passive with the beast as recipient after the speech' EXTRACTED; entry 0 could read: rp:Rev.13.5 [WARRANT-onset:near] {q135} opens the verse after the speech, in Rev_rp.txt (EXTRACTED)",
          f"entry 8 stamps 'RP's plural relative' EXTRACTED; entry 8 could read: rp:Rev.13.8 [DISCLOSURE-note] RP's wording, {q138}, in Rev_rp.txt (EXTRACTED)"],
          why=f"The field is a list, so a correction must replace its whole value, and {a24} already does; two whole-value replacements of one field cannot both be installed. The two entry texts are given in the evidence for the BOSS to merge.")
a26 = fnd("W6-006", SR, "CONCERN", "row", evwar + [
          f"s09_build.py, the stem of the noun for the beast: RP {', '.join(TH)} and SBLGNT {', '.join(THS)} in 13:1-13:12, with no hit in 13:5-13:10; so the onset verse names its recipient only by a pronoun, {G('rp', 13, 5, 0, 2)}, whose noun stands across the seam, {G('rp', 13, 4, 12, 13)}",
          "the row weighs the merge on 13:7 alone and states neither fact, though both are the Greek that tells against its onset"],
          "(sbl:Rev.13.4) (INFERRED).", "(sbl:Rev.13.4) (INFERRED). " + war + f" The row names the beast by pronoun and never by noun, so its first recipient, {G('rp', 13, 5, 2)}, points back over the seam (INFERRED).")
a27 = fnd("W6-006", DN, "CONCERN", "tier", ["rev_web_departures.v1.json departure_list Rev.13.8 disclosure_line is two sentences, copied byte for byte into the field; neither carries a tier word, the first states grammatical labels (§8 rule 3; C9), and the second is a note on how a lane found the place, which tells a reader of the row nothing about the text",
          wr("rp:Rev.13.8:9"), wr("sbl:Rev.13.8:14") + "; the labels hold, so only the tier is missing"],
          "carries this line for Rev.13.8, copied verbatim (EXTRACTED).",
          "carries this line for Rev.13.8, copied verbatim in the next two sentences, whose grammatical labels are REPORTED as to their truth (EXTRACTED).")

# ---- W6-007
a28 = fnd("W6-007", BR, "CONCERN", "row", [
          f"Rev_rp.txt Rev.13.12 {G('rp', 13, 12, 1, 9)}: the genitive the row quotes depends on the noun for authority, and the relation the verse states is the preposition at token 8",
          "lemma row G1799, lexicon.abbott_smith and lexicon.tbesg (REPORTED): 'before, in the presence of'; lexicon.lsj (REPORTED): 'face to face', 'in person'; none of the three entries gives 'on behalf of'",
          "the row's own strongest_rejected_alternative says the second beast 'acts in its presence' at the same verse"],
          cut("W6-007", BR, "The second beast works on behalf of", "(INFERRED)."),
          f"The second beast exercises the authority {G('rp', 13, 12, 3, 5)} in its presence, {G('rp', 13, 12, 7, 9)}, and its deeds run through the rest of the row (INFERRED).")
a29 = fnd("W6-007", SR, "CONCERN", "row", [
          f"Rev_rp.txt Rev.13.15: the second beast is only the recipient, token 2; the subject named for the two verbs that follow is {G('rp', 13, 15, 12, 15)}, in {G('rp', 13, 15, 11, 17)}",
          wr("rp:Rev.13.15:2"), wr("rp:Rev.13.15:13"), wr("rp:Rev.13.15:17"), wr("rp:Rev.13.16:1"),
          "13:16 has no expressed subject, so 'the subject of 13:16 is the subject of 13:12-13:15' is a reading that 13:15 does not support as written; it is the ground on which the rival at 13:15/13:16 is declined"],
          "Declined because the subject of 13:16 is the subject of 13:12-13:15, and",
          f"Declined because the subject of 13:16 is read as the beast that is the subject of 13:12-13:14, although the subject named last before it is {G('rp', 13, 15, 12, 15)}, and")

# ==== layer recheck
def L(i, fld="parse_code"):
    if i.startswith(("rp:", "sbl:")):
        e = words[i][fld]; return {"row": i, "field": fld, "tier": e["tier"], "src": e["src"]}
    k, lx = i.split("/")
    if lx == "occ": return {"row": k, "field": "book_occurrences.rp.refs", "tier": lem[k]["book_occurrences"]["tier"], "src": "rev_lemmas.v1.jsonl (" + lem[k]["book_occurrences"]["how"] + ")"}
    e = lem[k]["lexicon"][lx][0]; assert e["key"] != "K_AS_LEMMA_UNNUMBERED"
    return {"row": k, "field": f"lexicon.{lx}", "tier": e["tier"], "src": e["src"]}
def rec(rid, field, text, toks, lrows, verdict="HOLDS", fid=None):
    v = rows[rid][field]
    assert any(text in x for x in (v if isinstance(v, list) else [v])), (rid, field, text)
    for t in toks: assert t in words, t
    lr = []
    for t in toks:
        lr.append(L(t))
        tw = (words[t].get("twin") or {}).get("value")
        if tw and tw in words and tw not in toks: lr.append(L(tw))
    lr += [L(x) for x in lrows]
    return {"claim": {"field": field, "text": text}, "tokens": toks, "layer_rows": lr, "verdict": verdict, "finding_id": fid}
p = lambda *a: [f"rp:Rev.{x}" for x in a]
q = lambda *a: [f"sbl:Rev.{x}" for x in a]
LR = {
 "W6-001": [
  rec("W6-001", BR, "the trumpet formula with the text's own ordinal", p("11.15:2"), ["G1442/tbesg"]),
  rec("W6-001", BR, "their thanksgiving", p("11.17:1"), ["G2168/abbott_smith"]),
  rec("W6-001", BR, "11:19 then turns to a narrative verb with a new subject", p("11.19:1", "11.19:3"), [], fid=a4),
  rec("W6-001", BR, "11:19 shares its verb with the two sign verses that follow", p("11.19:1", "11.19:10", "12.1:3", "12.3:1"), ["G3708/occ", "G0455/occ"], fid=a3),
  rec("W6-001", SR, cut("W6-001", SR, "the verb of ", "(rp:Rev.12.1)"), p("11.19:10", "12.1:3"), ["G3708/occ"]),
  rec("W6-001", DN, cut("W6-001", DN, "the text gives the ordinal as ", "(rp:Rev.11.15)"), p("11.15:2"), ["G1442/tbesg"]),
  rec("W6-001", DN, cut("W6-001", DN, "The WEB's ", "(sbl:Rev.11.19)"), q("11.19:29"), ["G4578/tbesg"]),
  rec("W6-001", DN, "that noun absent from RP 11:19", q("11.19:29"), ["G4578/occ"]),
 ],
 "W6-002": [
  rec("W6-002", BR, "a fresh subject", p("12.1:1", "12.1:7"), []),
  rec("W6-002", BR, cut("W6-002", BR, "the labor, ", "(rp:Rev.12.2)"), p("12.2:7", "12.2:8"), ["G0928/abbott_smith", "G5088/abbott_smith"]),
  rec("W6-002", BR, cut("W6-002", BR, "the dragon set against the woman, ", "(rp:Rev.12.4)"), p("12.4:19", "12.4:20", "12.4:21"), ["G1799/abbott_smith"]),
  rec("W6-002", BR, cut("W6-002", BR, "the birth, ", "(rp:Rev.12.5)"), p("12.5:1"), ["G5088/abbott_smith"]),
  rec("W6-002", BR, cut("W6-002", BR, "the child's removal, ", "(rp:Rev.12.5)"), p("12.5:14"), ["G0726/abbott_smith"]),
  rec("W6-002", BR, cut("W6-002", BR, "the flight, ", "(rp:Rev.12.6)"), p("12.6:3"), ["G5343/abbott_smith"]),
  rec("W6-002", BR, cut("W6-002", BR, "The text's own time words", "(rp:Rev.12.6)"), p("12.6:19"), ["G2250/abbott_smith"]),
  rec("W6-002", SR, cut("W6-002", SR, "11:19 carries the verb of 12:1, ", "(rp:Rev.11.19)"), p("11.19:10", "12.1:3"), ["G3708/occ"]),
  rec("W6-002", DN, "Neither carries an ordinal in Rev_rp.txt", p("12.1:2", "12.3:2"), ["G3173/abbott_smith", "G0243/abbott_smith"]),
 ],
 "W6-003": [
  rec("W6-003", BR, cut("W6-003", BR, "in its own ground clause, ", "(rp:Rev.12.10)"), p("12.10:27", "12.10:28"), ["G3754/abbott_smith"]),
  rec("W6-003", BR, cut("W6-003", BR, "build_w6.py finds", "12:13"), p("12.9:1", "12.9:20", "12.10:28", "12.13:6"), ["G0906/occ"]),
  rec("W6-003", BR, cut("W6-003", BR, "its addressees change from heaven", "earth and sea"), p("12.12:2", "12.12:3", "12.12:9", "12.12:11", "12.12:14") + q("12.12:12", "12.12:15"), ["G3759/abbott_smith"], fid=a6),
  rec("W6-003", BR, "12:13 returns to narration with a narrative verb and the dragon as subject", p("12.13:2", "12.13:4"), [], fid=a7),
  rec("W6-003", BR, mid.strip(), p("12.7:18", "12.7:19", "12.8:2", "12.8:6") + q("12.8:6"), [], fid=a5),
  rec("W6-003", BR, "the failure to prevail", p("12.8:2"), ["G2480/tbesg"]),
  rec("W6-003", RF, "a narrative verb with the dragon as subject", p("12.13:2", "12.13:4"), [], fid=a8),
  rec("W6-003", RF, "RP's singular verb and pronoun", p("12.8:2", "12.8:6"), [], fid=a8),
  rec("W6-003", SR, "the ground clause of 12:10 takes up the verb of 12:9", p("12.9:1", "12.10:27", "12.10:28"), ["G0906/occ", "G3754/abbott_smith"]),
  rec("W6-003", DN, "RP has a 3sg verb and a 3sg pronoun (one subject)", p("12.8:2", "12.8:6"), [], fid=a9),
  rec("W6-003", DN, "SBLGNT has the 3pl pronoun (at a sign) but the 3sg verb (at a sign)", q("12.8:2", "12.8:6"), [], fid=a9),
 ],
 "W6-004": [
  rec("W6-004", BR, "the narration resumes with a narrative verb and the dragon as subject", p("12.13:2", "12.13:4"), [], fid=a10),
  rec("W6-004", BR, cut("W6-004", BR, "the pursuit, ", "(rp:Rev.12.13)"), p("12.13:10"), ["G1377/tbesg"]),
  rec("W6-004", BR, cut("W6-004", BR, "the text's time words ", "(rp:Rev.12.14)"), p("12.14:22"), ["G2540/abbott_smith"]),
  rec("W6-004", BR, cut("W6-004", BR, "The serpent of 12:14-12:15", "(rp:Rev.12.9)"), p("12.9:7", "12.14:31", "12.15:3"), ["G3789/abbott_smith", "G3789/occ"]),
  rec("W6-004", BR, "the dragon's anger and departure", p("12.17:1", "12.17:8"), ["G3710/abbott_smith", "G0565/abbott_smith"]),
  rec("W6-004", BR, "in the third person", q("12.18:1"), [], fid=a11),
  rec("W6-004", RF, "a narrative verb with the dragon as subject after the speech", p("12.13:2", "12.13:4"), [], fid=a12),
  rec("W6-004", SR, cut("W6-004", SR, "12:13 takes up the verb of 12:9", "(rp:Rev.12.13)"), p("12.9:1", "12.13:6"), ["G0906/occ"]),
  rec("W6-004", SR, "12:13 resumes narration with a narrative verb", p("12.13:2"), []),
 ],
 "W6-005": [
  rec("W6-005", BR, "RP prints the standing clause in the first person", p("13.1:1"), [], fid=a16),
  rec("W6-005", BR, "as sbl:Rev.12.18 in the third person", q("12.18:1"), [], fid=a16),
  rec("W6-005", BR, "the worshippers' question", p("13.4:1", "13.4:11", "13.4:20"), ["G4352/abbott_smith"]),
  rec("W6-005", BR, cut("W6-005", BR, "13:5 turns to what is given to the beast, ", "(rp:Rev.13.5)"), p("13.5:1", "13.5:2"), ["G1325/abbott_smith"]),
  rec("W6-005", BR, "the dragon and the beast of 13:2-13:4 stay the participants after it", p("13.2:25", "13.4:3"), ["G1404/occ"], "CONFLICTS", a15),
  rec("W6-005", RF, "stands at the head of the verse in the first person", p("13.1:1"), [], fid=a17),
  rec("W6-005", RF, "SBLGNT prints the clause in the third person", q("12.18:1"), [], fid=a17),
  rec("W6-005", SR, cut("W6-005", SR, "the dragon's gift in ", "(rp:Rev.13.2)"), p("13.2:22", "13.2:25", "13.2:28"), ["G1325/abbott_smith"]),
  rec("W6-005", SR, cut("W6-005", SR, "the war of ", "question of 13:4"), p("13.4:22", "13.5:12", "13.7:4"), ["G4171/occ", "G4170/occ"], fid=a18),
  rec("W6-005", SR, "13:5 opens a run of grants in a new grammatical frame", p("13.2:22", "13.5:1"), []),
 ],
 "W6-006": [
  rec("W6-006", BR, "the narration resumes with a passive and the beast as recipient", p("13.5:1", "13.5:2"), [], fid=a20),
  rec("W6-006", BR, cut("W6-006", BR, "build_w6.py counts", "13:5-13:7"), p("13.5:1", "13.5:9", "13.7:1", "13.7:12"), ["G1325/occ"]),
  rec("W6-006", BR, "13:8 adds the worship that answers them", p("13.8:1"), ["G4352/abbott_smith"]),
  rec("W6-006", BR, "with a plural relative after the dwellers", p("13.8:5", "13.8:9"), [], fid=a21),
  rec("W6-006", BR, "On RP's plural the relative takes up the worshippers as a group", p("13.8:5", "13.8:9"), []),
  rec("W6-006", BR, "on SBLGNT's singular it picks them out one by one", q("13.8:9", "13.8:14"), [], "UNAVAILABLE"),
  rec("W6-006", RF, "a narrative passive with the beast as recipient after the speech", p("13.5:1", "13.5:2"), [], fid=a25),
  rec("W6-006", RF, "a second grant", p("13.5:1", "13.5:9", "13.7:1"), ["G1325/occ"], "CONFLICTS", a24),
  rec("W6-006", RF, "RP's plural relative", p("13.8:9"), [], fid=a25),
  rec("W6-006", SR, cut("W6-006", SR, "answers the worshippers' question", "(rp:Rev.13.4)"), p("13.4:22", "13.5:12", "13.7:4"), ["G4171/occ", "G4170/occ"], fid=a26),
  rec("W6-006", SR, "13:7 opens a second grant", p("13.5:1", "13.5:9", "13.7:1"), ["G1325/occ"], "CONFLICTS", a23),
  rec("W6-006", SR, "the grant of 13:7 repeats the form of 13:5 for the same recipient", p("13.5:1", "13.5:2", "13.7:1", "13.7:2"), []),
  rec("W6-006", "literature_type_guess", "the saying on endurance", p("13.10:18"), ["G5281/abbott_smith"]),
  rec("W6-006", DN, cut("W6-006", DN, "The time words of 13:5 are ", "(rp:Rev.13.5)"), p("13.5:14"), ["G3376/abbott_smith"]),
  rec("W6-006", DN, "RP's relative pronoun after the dwellers is plural", p("13.8:9"), [], fid=a27),
  rec("W6-006", DN, "SBLGNT's singular relative and 3sg pronoun", q("13.8:9", "13.8:14"), [], fid=a27),
 ],
 "W6-007": [
  rec("W6-007", BR, cut("W6-007", BR, "The second beast works on behalf of", "(rp:Rev.13.12)"), p("13.12:4", "13.12:5", "13.12:8"), ["G1799/abbott_smith", "G1799/tbesg", "G1799/lsj"], "CONFLICTS", a28),
  rec("W6-007", BR, cut("W6-007", BR, "build_w6.py finds", "13:16 (MEASURED)"), p("13.12:7", "13.13:1", "13.16:1"), ["G4160/occ"]),
  rec("W6-007", BR, cut("W6-007", BR, "the count ends it, ", "(rp:Rev.13.18)"), p("13.18:21"), []),
  rec("W6-007", RF, cut("W6-007", RF, "RP's possessive, ", ", in Rev_rp.txt", False, 6), p("13.14:3"), ["G1699/abbott_smith"]),
  rec("W6-007", SR, "the marking of the ranks begins", p("13.16:23"), ["G5480/abbott_smith"]),
  rec("W6-007", SR, "the subject of 13:16 is the subject of 13:12-13:15", p("13.12:7", "13.15:2", "13.15:11", "13.15:13", "13.15:17", "13.16:1"), [], "CONFLICTS", a29),
  rec("W6-007", SR, cut("W6-007", SR, "the second beast acts in its presence, ", "(rp:Rev.13.12)"), p("13.12:7", "13.12:8", "13.12:9"), ["G1799/abbott_smith"]),
  rec("W6-007", DN, "the possessive absent from SBLGNT 13:14", p("13.14:3"), ["G1699/occ"]),
 ],
}
# ==== checks
quotes = json.load(open(W + r"\quotes.json", encoding="utf-8"))
pm = json.load(open(R + r"\pmarks_Rev.json", encoding="utf-8"))
def ids(*a): return ", ".join(a)
def spl(rid):
    x = [z for z in quotes if z[0] == rid]
    return f"{len(x)} Greek runs in the row ({sum(z[3] == 'rp' for z in x)} bound to rp:, {sum(z[3] == 'sbl' for z in x)} to sbl:), each an exact word-bounded substring of the verse it cites; 0 misses (s05_collate.py)"
SEC = {
 "W6-001": dict(
  span=((11, 15), (11, 19)),
  wit=f"Two quotations meet a sign. 11:19, the catalogue, is not contiguous in SBLGNT and the row prints {G('sbl', 11, 19, 28, 29)} with its signs; 11:14, quoted in the notes, has SBLGNT's other word order disclosed. At 11:15, 11:16 and 11:18 the quoted words stop short of the signs. SBLGNT's two other signs of 11:19 (before tokens 6 and 16) are not crossed by any quotation.",
  num="Span 11:15-11:19 on the WEB face at offset zero; no token at 12:18; no straddle of 11:14/11:15 or 11:19/12:1.",
  seam=f"Onset 11:14/11:15: the Greek bears the seam by {G('rp', 11, 15, 0, 4)}, formula and ordinal. On the near side 11:14 opens with the passing notice and ends {G('rp', 11, 14, 10, 11)}, which faces forward; the row says the notice ends the verse ({a1}, {a2}). Close 11:19/12:1: the near side ends {G('rp', 11, 19, 28, 30)}; the far side fronts a new nominative, {G('rp', 12, 1, 0, 2)}. Against the seam stands {G('rp', 11, 19, 10)}, a form the RP text has at 11:19, 12:1 and 12:3 only (MEASURED, whole book). The row argues both sides and leaves 11:19 open, as the strategy asks.",
  marks="pmarks_Rev.json: RP pilcrows at 11:15 and 11:19, both named with a conclusion each; none at 12:1, which this row does not mention and W6-002 does (T3B I01 asks only for starts). SBLGNT signs 11:15, 11:16, 11:18, 11:19: the row's list equals the file's. No mid-verse RP pilcrow in the span.",
  web="No entry of rev_web_departures.v1.json lies in 11:15-11:19. The WEB's earthquake at 11:19 agrees with SBLGNT's two extra words against RP; the row quotes both and rests no seam on it.",
  tier=f"EXTRACTED, MEASURED and INFERRED are used as rule 3 asks except where a syntactic label is stamped EXTRACTED ({a4}); the sweep of the sign verb reproduces at 11:19, 12:1 and 12:3.",
  lay=f"8 claims checked, all HOLD; the layer's lemma rows confirm the ordinal and the noun for earthquake (SBLGNT only). Findings {a3} and {a4} concern wording and tier, not the parse."),
 "W6-002": dict(
  span=((12, 1), (12, 6)),
  wit="No quotation of the row falls on or across a sign or is broken in SBLGNT; the row's own MEASURED statement that its quotations are clear reproduces. SBLGNT's other wordings at 12:2, 12:3, 12:5 and 12:6 stand outside every quotation.",
  num="Span 12:1-12:6 on the WEB face at offset zero; no token at 12:18; the parent seam 11:19/12:1 is the row's onset, so nothing straddles it.",
  seam=f"Onset 11:19/12:1: near side ends on the list, {G('rp', 11, 19, 28, 30)}; far side puts the subject before the verb, {G('rp', 12, 1, 0, 3)}, while 12:3 puts the verb first, {G('rp', 12, 3, 0, 3)}. The shared verb of 11:19 tells against, and the row names it. Close 12:6/12:7: the near side ends on the count of days; {G('rp', 12, 7, 0, 2)} brings a new verb and subject. The Greek bears the close.",
  marks="pmarks_Rev.json: no RP pilcrow at 12:1, stated and given no weight (rule 9); RP pilcrow at 12:7, named with its conclusion; no RP pilcrow inside 12:2-12:6. SBLGNT signs 12:2, 12:3, 12:5, 12:6: list equals the file's.",
  web="No entry of rev_web_departures.v1.json lies in 12:1-12:6; the row offers no WEB feature as Greek evidence.",
  tier="Quotations and mark readings EXTRACTED, the two sweeps MEASURED with build_w6.py named, the seam readings INFERRED; no grammatical label is stamped above INFERRED.",
  lay="9 claims checked, all HOLD. 'Set against the woman' is carried by position (the preposition of 12:4, 'before', REPORTED in Abbott-Smith) and by the purpose clause that follows; the preposition alone does not say hostility. No twin pair of the quoted words differs in parse."),
 "W6-003": dict(
  span=((12, 7), (12, 12)),
  wit=f"12:8 meets two signs and the row prints SBLGNT's wording with them. At 12:7, 12:9 and 12:10 the quoted words stop short of the signs. At 12:12 the claim about earth and sea rests on words at a sign that the row does not quote ({a6}).",
  num="Span 12:7-12:12 on the WEB face at offset zero; no token at 12:18; inside P21, no parent seam touched.",
  seam=f"Onset 12:6/12:7: {G('rp', 12, 7, 0, 5)} after the count of days; the Greek bears it. Close 12:12/12:13: the second-person address ends {G('rp', 12, 12, 24, 28)} and {G('rp', 12, 13, 0, 4)} is a third-person narrative verb; the Greek bears it, while {G('rp', 12, 13, 5, 6)} takes 12:9 up again and tells for the merge W6-004 weighs. Inside the row 12:9/12:10 is tied by the causal conjunction of 12:10.",
  marks="pmarks_Rev.json: RP pilcrows at 12:7 and 12:13, each named with its conclusion; none inside 12:8-12:12. SBLGNT signs 12:7, 12:8, 12:9, 12:10, 12:12: list equals the file's.",
  web=f"12:8 is in rev_web_departures.v1.json: the WEB has They and them against RP's singulars. The row quotes RP, discloses SBLGNT and the WEB's wording and argues from the Greek; the copied line carries no tier of its own ({a9}).",
  tier=f"Person, number and subject labels are stamped EXTRACTED at 12:8 and 12:13 ({a5}, {a7}, {a8}); the sweep of the verb of 12:9 reproduces at 12:9 (twice), 12:10 and 12:13.",
  lay="11 claims checked, all HOLD as readings; the findings named concern their tier. The layer gives the pronoun's case, number and gender and no person, so '3sg' and '3pl' hold for number only. The SBLGNT noun of 12:10 has an Abbott-Smith entry under K_AS_LEMMA_UNNUMBERED (lemma row G6051); the row cites no such entry."),
 "W6-004": dict(
  span=((12, 13), (12, 17)),
  wit="No quotation from the span meets a sign. The clause quoted from RP 13:1 differs from SBLGNT's, and the row prints sbl:Rev.12.18 with its sign. 12:13 is a difference verse without a sign, disclosed as a location; the differing word is not quoted.",
  num="Span 12:13-12:17 on the WEB face at offset zero; every 12:18 token is sbl:; the row ends at 12:17 and says that SBLGNT prints one more verse before 13:1 (rule 11, C5, C10). Its far-side rival token at sbl:Rev.12.18 is the one FXB F03 gives this row.",
  seam=f"Onset 12:12/12:13: see W6-003; the Greek bears it. Close 12:17/13:1: the near side ends {G('rp', 12, 17, 23, 27)}; on RP the next words change person, {G('rp', 13, 1, 0, 1)}, on SBLGNT they keep the third person, {G('sbl', 12, 18, 0, 1)}, so the two witnesses disagree on which side the clause leans. The row rests nothing on it and points to {G('rp', 13, 1, 7, 8)}, which both print.",
  marks="pmarks_Rev.json: RP pilcrow at 12:13, named with its conclusion; none inside 12:14-12:17; none at 13:1, stated in the notes with nothing concluded. SBLGNT sign 12:14 only: list equals the file's; no sign at 12:13, true but worded outside the T3B list (" + a14 + ").",
  web="No entry of rev_web_departures.v1.json lies in 12:13-12:17; at 13:1 the WEB has RP's first person, and the row says so of the numbering.",
  tier=f"'In the third person' and 'the dragon as subject' are stamped EXTRACTED ({a11}, {a10}, {a12}); the inventory denial is wider than the file allows ({a13}); the sweep of the words for the desert reproduces at 12:6 and 12:14.",
  lay="9 claims checked, all HOLD; the lemma row for the serpent has 12:9, 12:14 and 12:15 in its RP references, which carries the row's one-participant reading. Tier findings as listed in step 7."),
 "W6-005": dict(
  span=((13, 1), (13, 4)),
  wit=f"The clause of 13:1 and the question of 13:4 meet signs and SBLGNT's wording is printed for both. SBLGNT's sign at the end of 13:1 and its four at 13:3 are not crossed. The difference the close touches, {G('rp', 13, 5, 11, 13)} against {G('sbl', 13, 5, 11, 12)}, is not named ({a18}).",
  num=f"Span 13:1-13:4 on the WEB face at offset zero; RP quoted for the clause, sbl:Rev.12.18 disclosed, no web: or rp: token at 12:18, onset on the vision formula and the new participant (rule 11, C5 and C10 met). The side and pair of the sbl:Rev.12.18 rival token differ from FXB F03's wording ({a19}).",
  seam=f"Onset 12:17/13:1: {G('rp', 13, 1, 7, 13)} stands in both witnesses and bears the onset; in RP it is not at the head of the verse, and the row says what stands before it. Close 13:4/13:5: weak in the Greek and in places against it. {G('rp', 13, 5, 0, 2)} has only a pronoun, whose noun stands in 13:4, and RP's {G('rp', 13, 5, 12, 13)} takes up {G('rp', 13, 4, 22)}. The end of direct speech and the change from the active verb of 13:2 to the passive of 13:5 speak for it. Low confidence fits.",
  marks="pmarks_Rev.json: no RP pilcrow at 13:1 or at 13:5, both stated; nothing concluded from 13:1. None inside 13:2-13:4. SBLGNT signs 13:1, 13:3, 13:4 and the one at sbl:Rev.12.18: list equals the file's.",
  web="No entry of rev_web_departures.v1.json lies in 13:1-13:4; the WEB's 13:1 has RP's first person. The footnote at 13:1 is named and given no weight (rule 9).",
  tier=f"Both persons of the standing clause are stamped EXTRACTED in two fields ({a16}, {a17}); the rest follows rule 3.",
  lay=f"10 claims checked: 9 HOLD, 1 CONFLICTS (the dragon after 13:4, {a15}). At 13:2 the two editions parse the same pronoun differently inside the words the row quotes; the dragon's gift rests on the nominative of 13:2, where both agree, so the disagreement moves nothing here and goes to end_review."),
 "W6-006": dict(
  span=((13, 5), (13, 10)),
  wit=f"13:8, 13:4 and the number word of 13:5 meet signs and SBLGNT's wording is printed for each. 13:6 and 13:10 have signs outside every quotation. RP's extra word at 13:5 is not named ({a26}).",
  num="Span 13:5-13:10 on the WEB face at offset zero; no token at 12:18; the close is the parent seam 13:10/13:11 and nothing straddles it.",
  seam=f"Onset 13:4/13:5: for the seam, the end of direct speech and {G('rp', 13, 5, 0, 2)}; against it, the pronoun without its noun and RP's word for war ({a26}). Close 13:10/13:11: the near side ends with {G('rp', 13, 10, 15, 23)}, set without a connective; the far side opens {G('rp', 13, 11, 0, 4)}. The Greek bears the close.",
  marks="pmarks_Rev.json: RP pilcrow at 13:11, named with its conclusion; none at 13:5 (not stated here, stated in W6-005; T3B I01 asks only for starts) and none inside. SBLGNT signs 13:5, 13:6, 13:8, 13:10: list equals the file's.",
  web=f"13:8 is in rev_web_departures.v1.json: the WEB has the singular with SBLGNT against RP's plural. The row quotes RP, discloses both and argues from the Greek; the copied line carries no tier of its own ({a27}).",
  tier=f"Voice and number labels are stamped EXTRACTED ({a20}, {a21}, {a25}); the count of four grants reproduces, and two fields then misnumber the grant of 13:7 ({a23}, {a24}); 13:5-13:8 is called a string of grants though 13:8 has none ({a22}).",
  lay="16 claims checked: 13 HOLD, 2 CONFLICTS (the 'second' grant, twice), 1 UNAVAILABLE (that a singular relative picks the worshippers out one by one is the row's reading; the layer gives number only)."),
 "W6-007": dict(
  span=((13, 11), (13, 18)),
  wit="13:14 and 13:18 meet signs and SBLGNT's wording is printed for both; every other quotation is contiguous in SBLGNT and crosses no sign. 14:1 is quoted short of SBLGNT's first sign there.",
  num="Span 13:11-13:18 on the WEB face at offset zero; no token at 12:18; the parent seams 13:10/13:11 and 13:18/14:1 are the row's edges.",
  seam=f"Onset 13:10/13:11: {G('rp', 13, 11, 0, 4)}, the formula at the head of the verse with a new participant; the same words in SBLGNT. Close 13:18/14:1: the near side is set without a connective, {G('rp', 13, 18, 0, 3)}, and ends on the number; the far side is {G('rp', 14, 1, 0, 3)}. The Greek bears both. The rival 13:15/13:16 is declined on a subject that 13:15 does not supply ({a29}).",
  marks="pmarks_Rev.json: RP pilcrow at 13:11, named with its conclusion; none inside 13:12-13:18; none at 14:1, stated and given no weight. SBLGNT signs 13:12 to 13:18, seven verses: list equals the file's.",
  web="No entry of rev_web_departures.v1.json lies in 13:11-13:18 (13:14 is listed there as a false positive). The WEB's 'my own' at 13:14 agrees with RP's possessive, and the row says so; the footnote is named and given no weight.",
  tier="Quotations EXTRACTED; the two sweeps MEASURED with build_w6.py named, and both reproduce (the verb form at 13:12, 13:13, 13:16 in RP; the possessive absent from SBLGNT 13:14).",
  lay=f"8 claims checked: 6 HOLD, 2 CONFLICTS ('on behalf of', {a28}; the subject of 13:16, {a29}). At 13:11 the editions parse one adjective differently; no claim of the row rests on it, and it goes to end_review."),
}
checked = []
open(W + r"\items.jsonl", "w", encoding="utf-8", newline="\n").close()
order = list(SEC)
for n, rid in enumerate(order):
    d = SEC[rid]
    lo, hi = d["span"]
    c, v1, v2 = lo[0], lo[1], hi[1]
    signs = [f"{c}:{v}" for v in range(v1, v2 + 1) if f"Rev.{c}.{v}" in pm["sbl_variant_sites"]]
    listed = re.findall(r"\d+:\d+", " ".join(x.replace("SBLGNT signs ", "").replace("SBLGNT sign ", "") for x in rows[rid]["observed_substrate_signals"] if x.startswith("SBLGNT sign")))
    assert signs == listed, (rid, signs, listed)
    assert len(LR[rid]) == int(d["lay"].split()[0]), (rid, len(LR[rid]))
    vd = [x["verdict"] for x in LR[rid]]
    print(rid, "claims", len(vd), {k: vd.count(k) for k in set(vd)})
    entry = {"row_id": rid, "checks": [
        {"step": "1 splices", "result": spl(rid)},
        {"step": "2 witness differences", "result": f"Sign verses in the span: {', '.join(signs)}. " + d["wit"]},
        {"step": "3 numbering and the standing clause", "result": d["num"]},
        {"step": "4 the seam in Greek, from both sides", "result": d["seam"]},
        {"step": "5 marks in both directions", "result": d["marks"]},
        {"step": "6 the versional face", "result": d["web"]},
        {"step": "7 tiers on Greek claims", "result": d["tier"]},
        {"step": "8 layer re-check (F-03)", "result": d["lay"]}], "layer_recheck": LR[rid]}
    checked.append(entry)
    with open(W + r"\items.jsonl", "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"row": entry, "findings": [x for x in F if x["row_id"] == rid]}, ensure_ascii=False) + "\n")
    with open(W + r"\cursor.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"next": order[n + 1] if n + 1 < len(order) else "DONE", "saved": n + 1}) + "\n")

def pd(rid, t):
    tw = words[t]["twin"]["value"]
    return {"rule": "parse_disagreement", "row_id": rid, "tokens": [t, tw], "layer_rows": [t, tw],
            "what": f"The same form is parsed {words[t]['parse_code']['value']} ({words[t]['parse_decoded'].get('summary')}; {words[t]['parse_code']['src']}) and {words[tw]['parse_code']['value']} ({', '.join(words[tw]['parse_decoded']['value'].values())}; {words[tw]['parse_code']['src']}). The two editions disagree; neither is chosen."}
ER = [pd("W6-005", "rp:Rev.13.2:28"), pd("W6-005", "rp:Rev.13.2:32"), pd("W6-007", "rp:Rev.13.11:12")]
brief = open(R + r"\review\BRIEF_L2O_W6.md", encoding="utf-8").read()
tg = [m.split(" (§7; disposition")[0] for m in re.findall(r"^\*\*(.+?)\*\*", brief.split("VERBATIM BEGIN TARGETS")[1].split("VERBATIM END TARGETS")[0], re.M)]
assert len(tg) == 3, tg
TA = [
 {"target": tg[0], "rows": ["W6-001"], "follows_disposition": True, "evidence": [
   "W6-001 is the whole of P20, 11:15-11:19, as one row, and argues 11:19 from both sides: the catalogue seen from 11:18, the sign verb seen from 12:1, with the RP pilcrow at 11:19 disclosed as the mark for the rival 11:18/11:19",
   f"The woe notice at 11:14 does stand before the row, but at the head of its verse, not at its end: {G('rp', 11, 14, 0, 4)}, then {G('rp', 11, 14, 10, 11)} ({a1}, {a2}); the disposition is not touched by the correction"]},
 {"target": tg[1], "rows": ["W6-002", "W6-003", "W6-004", "W6-005", "W6-006", "W6-007"], "follows_disposition": True, "evidence": [
   "W6-004 ends at 12:17 and W6-005 opens at 13:1, both in this part, and each weighs the seam: RP's clause is quoted, sbl:Rev.12.18 disclosed with its sign, and the onset rests on the vision formula and the new participant; W6-005 states that it never rests on the clause",
   "The row holding 13:1 is at low, as expected; W6-004 is at medium_low with the rival named",
   f"The persons of the clause are right by the layer (word rows rp:Rev.13.1:1 and sbl:Rev.12.18:1, REPORTED) and stamped too high ({a11}, {a16}, {a17}); one rival token departs from FXB F03's wording ({a19})"]},
 {"target": tg[2], "rows": ["W6-001", "W6-003", "W6-004", "W6-005", "W6-006", "W6-007"], "follows_disposition": True, "evidence": [
   "s05_collate.py: 18 RP quotations in the part are not contiguous in SBLGNT, at 11:14, 11:19, 12:8, 13:1, 13:4, 13:5, 13:8, 13:14 and 13:18; SBLGNT's wording stands with its signs in the same row for every one of these verses",
   f"At 13:18 the row prints {G('rp', 13, 18, 21, 23)} and {G('sbl', 13, 18, 20, 22)}; no Nestle-Aland reading is stated anywhere in the part",
   f"Gaps that no quotation triggers but the argument touches: the words for earth and sea at 12:12 ({a6}) and RP's word for war at 13:5 ({a18}, {a26})"]}]
by = {k: sum(x["tier"] == k for x in F) for k in ("byte", "row", "tier", "wording")}
doc = {"attempt_id": "rev_review_l2o_w6_a1", "execution_id": "rev_review_l2o_w6_a1#e1", "book": "Rev", "lane": "L2O", "part": "W6", "model_ordered": "claude-opus-5-5",
 "rows_file": {"path": "Rev/writer_landed/W6/W6_rows.jsonl", "sha256": hashlib.sha256(open(R + r"\writer_landed\W6\W6_rows.jsonl", "rb").read()).hexdigest()},
 "rows_reviewed": order, "findings": F, "rows_checked": checked, "target_answers": TA,
 "tool_runs": [
  {"tool": "s01_pins.py", "args": "the PINNED INPUTS table of the brief", "rc": 0, "result": "26 pins hashed, 0 mismatches; rows copied to work"},
  {"tool": "run_validator_suite.py", "args": "work/W6_rows.copy.jsonl", "rc": 0, "result": "hard_status GREEN; dead_members 0; greek_normalize_dryrun ok=159 fixed=0 defects=0; triage flags 305 (universals 13, register 292, the latter file-name and tool-name mentions)"},
  {"tool": "check_tiling.py", "args": "work/W6_rows.copy.jsonl --range Rev.11.15-Rev.13.18", "rc": 0, "result": "GREEN; 40 of 40 verses, 7 decisions, 0 problems"},
  {"tool": "citation_sweep.py", "args": "work/W6_rows.copy.jsonl", "rc": 0, "result": "GREEN; 0 problems; zone_ref_warns 7, all at 13:1 or sbl:Rev.12.18"},
  {"tool": "check_marks.py", "args": "work/W6_rows.copy.jsonl", "rc": 0, "result": "GREEN; 0 flags, 0 warns"},
  {"tool": "_validate_writer_part_rev.py", "args": "work/W6_rows.copy.jsonl --part W6", "rc": 0, "result": "GREEN; 0 problems; 12 warnings, each a seam token read as a decimal number, hand-inspected and harmless"},
  {"tool": "s05_collate.py", "args": "the copied rows against Rev_rp.txt, Rev_sbl.txt and Rev_web_clean.txt through rev_lib", "rc": 0, "result": "143 Greek runs, 0 misses; 18 RP quotations not contiguous in SBLGNT, each disclosed in its row; 1 WEB quotation found; word-form sweeps of the writer's MEASURED claims reproduce"},
  {"tool": "s03_facts.py, s04_rulings.py, s08_more.py", "args": "pmarks, departures, device inventory, plan and the three rulings' writer keys", "rc": 0, "result": "marks, sign lists, device pairs and bindings printed for 11:13-14:2"},
  {"tool": "s06_layer_shape.py, s07_layer.py", "args": "W6_word_study.v1.jsonl", "rc": 0, "result": "2072 word rows and 261 lemma rows read; 3 twin pairs of identical form with a different case or gender; 1 Abbott-Smith entry under K_AS_LEMMA_UNNUMBERED, cited by no row"},
  {"tool": "s09_build.py", "args": "none", "rc": 0, "result": "this file; every correction's old text found exactly once or equal to the whole field"},
  {"tool": "s10_apply.py, then run_validator_suite.py, _validate_writer_part_rev.py --part W6 and check_tiling.py", "args": "a trial copy, work/W6_rows.corrected_trial.jsonl", "rc": 0, "result": "27 corrections apply together without collision; suite hard_status GREEN, normalizer ok=171 defects=0; part validator 0 problems; tiling GREEN"}],
 "greek_collation": {"strings_checked": 0, "all_found": True, "method": ""},
 "end_review": ER,
 "summary": {"defects": sum(x["kind"] == "DEFECT" for x in F), "concerns": sum(x["kind"] == "CONCERN" for x in F), "by_tier": by},
 "unresolved_uncertainty": [
  {"what": "Whether the standing clause closes the dragon narrative or opens the vision of 13:1", "why_it_matters": "The two witnesses disagree in person and numbering; the rows leave it open as the strategy orders, and nothing in this lens settles it."},
  {"what": "Whether the seam 13:4/13:5 should stand", "why_it_matters": "RP's Greek gives two ties across it that the rows do not name (the pronoun without its noun; the word for war, which SBLGNT lacks). A merge into 13:1-13:10 is the live rival; the seam is a row question this lane cannot decide."},
  {"what": "What stands behind SBLGNT's signs, and the Greek behind the WEB's plural verb at 12:8", "why_it_matters": "No apparatus and no third Greek witness is staged, so both are UNAVAILABLE; no finding rests on them."},
  {"what": "Whether the tier rule for grammatical labels is now met by REPORTED, since the layer is installed", "why_it_matters": "The corrections write INFERRED, as §8 rule 3 says; a later sweep may prefer REPORTED with the layer named. Twelve tier findings turn on this one rule and could be settled together."},
  {"what": "The writer brief's row schema is not pinned to this lane", "why_it_matters": "If it orders the departure lines copied with no tier word, the two findings on those lines fall."}],
 "e19_selfreport": "I ran no listing and no glob, no existence check and no recursive search; every path was opened by the exact name the brief gives, and nothing was written outside the lane's OUT directory.",
 "limit": "one lens; candidate-only, non-authorizing research review"}
# ==== collation of every Greek run in the deliverable
GC = r"\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05"
RUN = re.compile(f"[{GC}](?:[{GC}\\u0300-\\u036f\\u2019\\u02bc\\u00b7 ,;.\\u2014]*[{GC}\\u0300-\\u036f\\u2019\\u02bc])?")
HEB = re.compile("[\u0590-\u05ff]")
def strs(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for v in o.values(): yield from strs(v)
    elif isinstance(o, list):
        for v in o: yield from strs(v)
n = 0; miss = []; bound = 0
alltext = {f: list(wit[f].items()) for f in ("rp", "sbl")}
for s in strs(doc):
    assert not HEB.search(s)
    for m in RUN.finditer(s):
        n += 1; g = m.group(0)
        b = re.match(r"[,.;]?\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)", s[m.end():m.end() + 24])
        if b:
            bound += 1
            if g not in wit[b.group(1)][(int(b.group(2)), int(b.group(3)))]: miss.append((g, b.group(0)))
        elif not any(g in t for f in alltext for _, t in alltext[f]): miss.append((g, "unbound"))
doc["greek_collation"] = {"strings_checked": n, "all_found": not miss, "method": f"s09_build.py runs every Greek-script run of the finished deliverable back against Rev_rp.txt and Rev_sbl.txt as exact substrings; {bound} runs carry an rp: or sbl: ref beside them and are tested on that verse, the rest on any verse. Greek enters the file only by slicing a witness verse or a row field."}
print("greek runs", n, "bound", bound, "miss", miss[:10])
assert not miss
json.dump(doc, open(OUT + r"\lens_L2O_W6.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
b = open(OUT + r"\lens_L2O_W6.json", "rb").read()
assert b"\r" not in b
print("bytes", len(b), "sha256", hashlib.sha256(b).hexdigest())
print("summary", doc["summary"], "findings", len(F), "layer", sum(len(x) for x in LR.values()))
for x in F: print(x["id"], x["row_id"], x["kind"], x["tier"], x["field"], "null" if x["exact_correction"] is None else "corr")
