"""Build Mark's one FIX_LIST.json. Every "wrong" sentence is copied from the reviewed rows by script (an anchor must match exactly one
sentence), so nothing is retyped. Boundary items come from a JSON file written after the Fable ruling. Neutral wording: the confirm
reader sees wrong, evidence and should_stand.
usage: gen_fix_list.py ROWS SHORTENED_LISTS.json REVIEW.json BOUNDARY_ITEMS.json|NONE OUT.json"""
import hashlib, json, re, sys
rows_p, short_p, rev_p, bnd_p, out = sys.argv[1:6]
raw = open(rows_p, "rb").read(); R = {r["decision_id"]: r for r in (json.loads(x) for x in raw.decode("utf-8").split("\n") if x)}; items = []


def leaves(v, p):
    if isinstance(v, str): yield p, v
    elif isinstance(v, list):
        for i, x in enumerate(v): yield from leaves(x, "%s[%d]" % (p, i))


def sent(d, anchor):
    """(field, sentence) of the one sentence in row d that holds the anchor."""
    hit = [(p, q) for k, v in R[d].items() if k not in ("strong_or_hebrew_tags_used", "span", "decision_id") for p, s in leaves(v, k) for q in re.split(r"(?<=[.;])\s+(?=[A-ZΑ-Ω\"0-9])", s) if anchor in q]
    if len(hit) != 1: sys.exit("REFUSED: %s: %r is in %d sentences" % (d, anchor, len(hit)))
    return hit[0]


def add(finding, d, anchors, evidence, should, kind="fact", source="orchestrator"):
    A = [anchors] if isinstance(anchors, str) else anchors; H = [sent(d, a) for a in A]
    items.append({"n": 0, "rows": [d], "kind": kind, "finding": finding, "fields": sorted({re.sub(r"\[\d+\]$", "", p) for p, _ in H}), "wrong": " / ".join("%s: \"%s\"" % h for h in H), "evidence": evidence, "should_stand": should, "source": source})


# asked for by a reader
add("reader", "W10-004", "SBLGNT has the guest room as", "Both editions print the article and the noun at 14:14. RP: Ποῦ ἐστιν τὸ κατάλυμα. SBLGNT: Ποῦ ἐστιν τὸ κατάλυμά ⸀μου. The difference is the pronoun after the noun.", "Say that SBLGNT has the pronoun μου after the noun and RP does not, with both words quoted from their editions. No edge rests on it.", source="review")
add("editions", "W10-005", "SBLGNT \"τῶν δώδεκα, ὁ\"", "The two quotations do not show how the editions differ at 14:20. RP: Εἷς ἐκ τῶν δώδεκα. SBLGNT: ⸀Εἷς τῶν δώδεκα. The difference is the preposition ἐκ, which RP has and SBLGNT lacks.", "Quote the same stretch from each edition and name the difference: RP has \"Εἷς ἐκ τῶν δώδεκα\" (rp:Mark.14.20) and SBLGNT \"⸀Εἷς τῶν δώδεκα\" (sbl:Mark.14.20), without the preposition; no edge rests on it.")
add("reader note", "W1-005", "stands also at 9:31, 10:33 and 14:41", "The verb stands in many more verses of Mark than these three, for example 3:19, 14:10 and 15:1, in both editions.", "Say that the three places are examples: \"among other places at 9:31, 10:33 and 14:41\".")
add("reader note", "W3-008", "The evening notice", "1:32 has the same notice with δέ between its two words, Ὀψίας δὲ γενομένης, in both editions.", "Name 1:32 beside the four places, as the same notice with δέ inside it. Keep the point about 6:47.")
add("reader note", "W5-005", "its stem stands in 17 RP", "The 17 RP and 16 SBLGNT verses are a count of the stem. They take in the small boat of 3:9, and in RP the small boats of 4:36.", "Say that the count is of the stem and takes in the word for a small boat at 3:9 (and at 4:36 in RP).")
add("reader note", "W1-006", "again at 8:34", "The word for after (G3694) also stands at 8:33, in both editions.", "Name 8:33 and 8:34 both, or say \"among other places\".")
for d, a, g, v in (("W11-007", "of 15:46 returns at 16:1", "the buying verb (G0059)", "for example 6:36 and 11:15"), ("W11-010", "stands in RP at 16:10 and at 16:13", "the telling verb (G0518)", "at 6:30"), ("W11-010", "which RP has at 16:12 and at 16:14", "the verb of being revealed (G5319)", "at 4:22")):
    add("reader note", d, a, "In Mark %s stands earlier too, %s. The two places named are those of this stretch only." % (g, v), "Say \"in this stretch\" (15:42 to 16:20), so that the sentence does not read as a count for the whole book.")
# the orchestrator's own checks
add("source", "W3-002", "is traced to Isaiah (REPORTED)", "The sentence names no source for its REPORTED tier.", "Give the tier the claim really has: background knowledge with no staged source, so ASSUMED. Leave the other two statements as they are.")
for d, L in (("W5-003", ["usage of G5526 at the earlier feeding", "usage of G5526 in the talk with the woman"]), ("W5-005", ["usage of G4920 with the loaves"]), ("W5-006", ["a like form of petition"]), ("W5-008", ["rp:Mark.9.11 (usage of G1163", "rp:Mark.13.10 (usage of G1163"])):
    add("source", d, L, "The tier word stands alone. The usage was read from the project's parsed text.", "Name the source beside the tier word, in the form this row already uses elsewhere.", kind="form")
for d, a in (("W2-008", "crowd word at 3:20 and 3:32"), ("W2-010", "crowd word at 3:20 and 3:32"), ("W8-003", "intercalation, fig-tree noun"), ("W8-005", "intercalation, fig-tree noun"), ("W8-006", "authority phrase at")):
    add("source", d, a, "The tier word stands alone. The count was made on the project's parsed text.", "Name the source beside the tier word, in the form this row or its neighbours already use.", kind="form")
add("editions", "W7-010", "(rp:Mark.11.1) marks the approach", "SBLGNT spells the city's name differently in this verse: εἰς Ἱεροσόλυμα, where RP has εἰς Ἱερουσαλήμ.", "Keep the RP quotation and add SBLGNT's spelling.")
for d, L in (("W2-003", ["The verb for fasting stands at"]), ("W2-005", ["The noun for their counsel stands", "The Herodians stand at"]), ("W2-006", ["The noun for this multitude stands"]), ("W3-002", ["The word for mystery, G3466"]), ("W3-006", ["The verb of likening, G3666"]), ("W3-007", ["The verb of explaining, G1956"]), ("W3-011", ["the verb of gathering, G4863"]), ("W3-012", ["The pressing of the crowd, G4918"]), ("W9-002", ["has the verb again at 13:5 and 13:6"]), ("W10-014", ["The cock is named at"]), ("W2-001", ["The verb of entering stands at"]), ("W2-002", ["The verb of following stands twice"])):
    add("editions", d, L, "The sentence does not say which edition it speaks of. Counted again, it holds in RP and in SBLGNT alike.", "Say that it holds in both editions. The figures do not change.", kind="form")
add("form", "W6-008", "1CO.8.13", "A data file's book code stands in the prose.", "Write 1 Corinthians 8:13.", kind="form")
add("form", "W9-008", "1TH.5.3", "A data file's book code stands in the prose.", "Write 1 Thessalonians 5:3.", kind="form")
add("form", "W6-005", "continuation of teaching on the road", "The word \"continuation\" does not say what the text shows. At 9:31 the narrator gives the teaching of the road journey named in 9:30, and the row begins at 9:30.", "Say what stands there: the speech frame at 9:31, inside the road journey that begins at 9:30.", kind="form")
add("wording", "W3-010", "cast and scene turn together", "The place does not change at 5:14. The herdsmen become the subject and flee to the town, and the people come to Jesus at 5:15.", "Say what changes at 5:14: the subject turns to the herdsmen, and the action leaves the shore for the town and the fields. Do not say that the scene turns.")
# from the check of every statement that a word or phrase stands at certain verses (script_checks/occurrence)
add("wording", "W3-008", "it is a scene-setting phrase in Mark's usage", "The list of verses is right for the two words side by side, but the same notice also opens 1:32, Ὀψίας δὲ γενομένης, with a connective between the words, in RP and in SBLGNT. A reader who looks up the notice will find that verse missing.", "Name 1:32 too: the notice stands at 1:32, 4:35, 6:47, 14:17 and 15:42 in both editions, at 1:32 with the connective between its two words.")
add("wording", "W9-011", "The phrase for those days stands in both texts", "The list is right for the whole Greek phrase ἐν ἐκείναις ταῖς ἡμέραις. But 13:19 has the words for those days as well, αἱ ἡμέραι ἐκεῖναι, as the subject of its sentence, and the WEB has \"in those days\" there. The sentence does not say which wording it lists.", "Quote the phrase it lists, ἐν ἐκείναις ταῖς ἡμέραις (rp:Mark.13.24), and say that 13:19 names those days in another form, as the subject of the sentence. The verses listed do not change.")
# R40, applied by R41: cut the attribution, keep the question, name no church, teacher or tradition
R40 = "The sentence says what churches, traditions, teachers or interpreters hold, and no saved, named source stands behind it."; NO = " Name no church, teacher, tradition or school. No reading is adopted, and no edge rests on it."
add("R40", "W4-001", "How the brothers and sisters of 6:3", R40, "Say that 6:3 is read in divided ways (REPORTED: the strategy): whether brothers and sisters means children of Mary or wider kin. The verse names them and does not say more." + NO)
add("R40", "W2-009", "a line associated with Augustine", R40, "Say that 3:28-30 is read in divided ways (REPORTED: the strategy): whether the warning means the one charge that 3:30 reports, or a settled refusal of which that charge is an instance. 3:30 gives the charge as the reason for the saying." + NO)
add("R40", "W2-004", "a long harmonizing tradition", R40, "Say that 2:26 is read in divided ways (REPORTED: the strategy): whether ἐπὶ with the priest's name gives the time of the act or the part of the account that is about him. Mark has ἐπὶ in the second sense at 12:26, of the bush." + NO)
add("R40", "W7-001", ["Traditions differ on what 10:2-12", "Roman Catholic, Eastern Orthodox and Protestant"], R40, "One sentence: what 10:2-12 rules about divorce and remarriage is read in divided ways (REPORTED: the strategy)." + NO)
add("R40", "W7-002", "how traditions apply it is divided", R40, "Say that the teaching of 10:2-12, shared with 10:1-9, is read in divided ways (REPORTED: the strategy), and that the split at 10:10 takes no side." + NO)
add("R40", "W7-009", ["is read in divided ways across traditions", "Some read the ransom as a price"], R40, "Say that 10:45 is read in divided ways (REPORTED: the strategy): whether the ransom is a price given in the place of many, a deliverance won for them, or chiefly the pattern of service that 10:43-44 asks for. Do not say who holds which." + NO)
add("R40", "W9-012", "Which generation 13:30 means", R40, "Say that the verse itself does not settle which generation it means or what its \"these things\" are (INFERRED). Keep the statement that nothing here decides it and no edge depends on it. Say nothing about interpreters." + NO)
add("R40", "W9-013", "readers in the Chalcedonian tradition", R40, "Say that how the words on the Son's not knowing are to be taken is a divided question (REPORTED: the strategy). Give no list of answers." + NO)
add("R40", "W10-006", ["are understood differently across Christian traditions", "Roman Catholic, Orthodox, Lutheran and Reformed"], R40, "One sentence: the words over the bread and the cup, 14:22-24, are read in divided ways (REPORTED: the strategy)." + NO)
add("R40", "W11-004", "How the third hour of 15:25 stands", R40, "Say that how the third hour of 15:25 stands to the hours in other accounts is left open here (REPORTED: the strategy)." + NO)
add("R40", "W11-009", "Different traditions judge the passage's standing", R40, "Say that the passage's standing is judged in divided ways and that no judgement is made here (REPORTED: the strategy)." + NO)
add("R40", "W11-011", "are read in divided ways by different traditions", R40, "Say that 16:16 and 16:18 are read in divided ways and that no reading is chosen here (REPORTED: the strategy)." + NO)
# the 19 word lists
S = json.load(open(short_p, encoding="utf-8")); L = next(v for v in S.values() if isinstance(v, list) and v and "restore" in v[0]) if isinstance(S, dict) else S
for x in L:
    d = x.get("row") or x.get("decision_id"); now = R[d]["strong_or_hebrew_tags_used"]
    if now != x["now"]: sys.exit("REFUSED: %s: the list is not the one recorded as now" % d)
    items.append({"n": 0, "rows": [d], "kind": "form", "finding": "word list", "fields": ["strong_or_hebrew_tags_used"], "wrong": "strong_or_hebrew_tags_used holds %d numbers: %s" % (len(now), ", ".join(now)), "evidence": "The words with these further numbers stand in the row's verses, or in a neighbouring verse that the row's text names: %s." % ", ".join(x["cut"]), "should_stand": "The list, in this order: %s" % ", ".join(x["restore"]), "source": "orchestrator"})
if bnd_p != "NONE": items = json.load(open(bnd_p, encoding="utf-8")) + items
for i, it in enumerate(items, 1): it["n"] = i
rev = json.load(open(rev_p, encoding="utf-8")); owed = [x["decision_id"] for x in rev["rows"] if x["verdict"] == "change"]; got = {d for it in items if it["source"] == "review" for d in it["rows"]}; miss = [d for d in owed if d not in got]
if miss and bnd_p != "NONE": sys.exit("REFUSED: a reader's change is on no item: %s" % miss)
b = (json.dumps({"book": "Mark", "rows_sha256": hashlib.sha256(raw).hexdigest(), "items": items}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); open(out, "wb").write(b)
import collections; print(json.dumps({"items": len(items), "rows": len({d for i in items for d in i["rows"]}), "by_finding": collections.Counter(i.get("finding", i["kind"]) for i in items), "still_owed": miss, "sha256": hashlib.sha256(b).hexdigest()}))
