import sys
p = "build_w6.py"
s = open(p, encoding="utf-8").read()
NOAPP = "The staging holds SBLGNT's text without its apparatus, so what a sign records is UNAVAILABLE beyond the SBLGNT wording quoted here (UNAVAILABLE)."
R = [
 # core: bare Greek, quote log
 ('def Q(face, c, v, i, n): return "“%s” (%s:Rev.%d.%d)" % (G(face, c, v, i, n), face, c, v)',
  'def Q(face, c, v, i, n): return "%s (%s:Rev.%d.%d)" % (G(face, c, v, i, n), face, c, v)', 1),
 ('    assert s and s in t and len(t.split(" ")) >= i + n, (face, c, v, i, n)\n    return s',
  '    assert s and s in t and len(t.split(" ")) >= i + n, (face, c, v, i, n)\n    QLOG.append((face, c, v, s))\n    return s', 1),
 ('TRAIL = ",.;', 'QLOG, ROWQ = [], {}\nTRAIL = ",.;', 1),
 ('    assert s and s in t and "[fn]" not in s, (c, v, i, n)\n',
  '    assert s and s in t and "[fn]" not in s, (c, v, i, n)\n    QLOG.append(("web", c, v, s))\n', 1),
 ('rows = []\ndef add(', 'rows = []\nQLOG.clear()\ndef add(', 1),
 ('    n = len(rows) + 1\n', '    n = len(rows) + 1\n    ROWQ["W6-%03d" % n] = QLOG[:]\n    QLOG.clear()\n', 1),
 ('“{G(', '{G(', None), (')}”', ')}', None),
 # pilcrow agent wording
 (', which agrees with the onset (EXTRACTED).",', ' (EXTRACTED).", "From that mark I conclude that RP\'s paragraphing agrees with this onset (INFERRED).",', None),
 (', which agrees with the close (EXTRACTED).",', ' (EXTRACTED).", "From that mark I conclude that RP\'s paragraphing agrees with this close (INFERRED).",', None),
 ('"pmarks_Rev.json records an RP pilcrow at 11:19, which this row discloses as an interior mark and weighs as the strongest sign of a seam inside it (EXTRACTED)."',
  '"pmarks_Rev.json records an RP pilcrow at 11:19 (EXTRACTED).", "From that interior mark I conclude that RP\'s paragraphing offers a seam inside the row at 11:18/11:19, which this row weighs as its rival (INFERRED)."', 1),
 ('ends the transition parent P15 on the same family', 'ends the transition parent 8:1-8:5 on the same family', 1),
 ('f"Seen from 12:1, 11:19 shares its verb with the two sign verses that follow, since build_w6.py finds that verb at {lst(oph)} and at no other verse of 11:15-13:18 (MEASURED).",',
  '"Seen from 12:1, 11:19 shares its verb with the two sign verses that follow (INFERRED).", f"build_w6.py sweeps RP over 11:15-13:18 and finds that verb at {len(oph)} verses, {lst(oph)} (MEASURED).",', 1),
 ('records this seam in §5 as the rival for P21 and in §2 calls 11:19 a verse to be argued from both sides (EXTRACTED).',
  'records this seam in §5 as the rival for the parent that opens at 12:1, and in §2 asks that the transition verses be argued from both sides (EXTRACTED).', 1),
 ('"Declined because 11:19 ends on the catalogue and brings no new participant, while 12:1',
  '"Declined because 11:19 ends on the catalogue while 12:1', 1),
 ('"The series register in book_strategy_Rev.md records no notice that a third woe has passed, and where the third woe stands is left undecided here, as §8 rule 12 asks (EXTRACTED).",',
  '"The series register in book_strategy_Rev.md records no notice that a third woe has passed (EXTRACTED).", "Where the third woe stands is left undecided here, as §8 rule 12 of book_strategy_Rev.md asks (EXTRACTED).",', 1),
 ('"DOXOLOGY is a closing_candidate family whose formula stands off the head of 11:15, so it bars nothing at this onset (INFERRED).",',
  '"rev_device_inventory.json lists DOXOLOGY as a closing candidate, and its formula stands inside 11:15 after the head of the verse, so the onset holds (EXTRACTED).",', 1),
 ('"No apparatus is staged, so the content of each sign is UNAVAILABLE beyond the SBLGNT wording quoted in this row (UNAVAILABLE).",', '"%s",' % NOAPP, None),
 ('"No apparatus is staged, so the content of each sign is UNAVAILABLE, and every quotation in this row stands clear of the signs (UNAVAILABLE).",',
  '"%s", "build_w6.py checks the quotations of this row against the signs and finds them clear (MEASURED).",' % NOAPP, 1),
 ('"No apparatus is staged, so the content of each sign is UNAVAILABLE beyond the SBLGNT wording quoted at 12:8 (UNAVAILABLE).",', '"%s",' % NOAPP, 1),
 ('"No apparatus is staged, so the content of each sign is UNAVAILABLE (UNAVAILABLE).",', '"%s",' % NOAPP, 1),
 (', and build_w6.py finds that noun in SBLGNT 11:19 and nowhere in RP 11:19 (MEASURED).",\n     "That reading is disclosed as a witness difference and is never seam evidence (INFERRED).",',
  ', as Rev_web_clean.txt and Rev_sbl.txt print them (EXTRACTED).", "build_w6.py finds that noun absent from RP 11:19 (MEASURED).", "The row rests no seam on that reading (INFERRED).",', 1),
 ("the flight, {Q('rp',12,6,0,7)}, all in Rev_rp.txt", "the flight, {Q('rp',12,6,0,7)}, in Rev_rp.txt", 1),
 ('reaches its outcome only at', 'reaches its outcome at', 1),
 ('f"Series register (book_strategy_Rev.md §5): signs stand at 12:1 and 12:3, and the text gives them no ordinal, only {Q(\'rp\',12,1,1,2)} and then {Q(\'rp\',12,3,2,2)} (EXTRACTED).",',
  '"Series register (book_strategy_Rev.md §5): signs stand at 12:1 and 12:3 (EXTRACTED).", f"The text names them {Q(\'rp\',12,1,1,2)} and then {Q(\'rp\',12,3,2,2)}, as Rev_rp.txt prints them (EXTRACTED).", "Neither carries an ordinal in Rev_rp.txt (EXTRACTED).",', 1),
 (', and a change of addressee inside one speech ends nothing (INFERRED).",',
  ', in Rev_rp.txt (EXTRACTED).", "A change of addressee inside one speech ends no row here (INFERRED).",', 1),
 ('"On either number the failure to prevail stays inside the battle scene, so the reading moves no seam (INFERRED)."]',
  '"On either number the failure to prevail stays inside the battle scene (INFERRED).", "The reading moves no seam (INFERRED)."]', 1),
 ('lists woe notices at 8:13, 9:12 and 11:14, and the woe of 12:12 carries no ordinal (EXTRACTED).",',
  'lists woe notices at 8:13, 9:12 and 11:14 (EXTRACTED).", "The woe of 12:12 carries no ordinal in Rev_rp.txt (EXTRACTED).",', 1),
 ('"rev_device_inventory.json lists no hymn family in 12:10-12:12, so the row is typed sign_narrative and the speech stays with its scene (EXTRACTED).",',
  '"rev_device_inventory.json lists no hymn family in 12:10-12:12 (EXTRACTED).", "The speech therefore stays with its scene in a narrative row (INFERRED).",', 1),
 ('a row ending at 12:17 holds none of it, and whether the clause closes this narrative or opens the next vision is left to Fable (INFERRED)."]',
  'a row ending at 12:17 holds none of it (INFERRED).", "Whether the clause closes this narrative or opens the vision of 13:1 is left to Fable (INFERRED)."]', 1),
 ('leaves that question to Fable, since the next row\'s onset rests on the vision formula and the new participant, never on the clause (INFERRED).",',
  'leaves that question to Fable (INFERRED).", "The onset at 13:1 rests on the vision formula and the new participant (INFERRED).",', 1),
 ('"pmarks_Rev.json also lists 12:13 among the RP and SBLGNT differences without a sign, and no quotation in this row rests on that difference (EXTRACTED).",',
  '"pmarks_Rev.json lists 12:13 among the RP and SBLGNT differences (EXTRACTED).", "pmarks_Rev.json lists no SBLGNT sign at 12:13 (EXTRACTED).", "No quotation in this row rests on that difference (INFERRED).",', 1),
 ('"The onset rests on the vision formula and the new participant, never on the clause, and whether the clause closes the dragon narrative or opens this vision is left to Fable (INFERRED).",',
  '"The onset rests on the vision formula and the new participant (INFERRED).", "It never rests on the clause (INFERRED).", "Whether the clause closes the dragon narrative or opens this vision is left to Fable (INFERRED).",', 1),
 ('Forward merge to the end of P22: one row', 'Forward merge to the end of the parent: one row', 1),
 ('"Declined only at low confidence,', '"Declined at low confidence,', 1),
 ('forward merge to the end of P22 weighed', 'forward merge to the end of the parent weighed', 1),
 ('"The WEB prints a footnote at 13:1, and footnote sites are never evidence under §8 rule 9 of book_strategy_Rev.md (EXTRACTED).",',
  '"Rev_web_clean.txt prints a footnote at 13:1 (EXTRACTED).", "Under §8 rule 9 of book_strategy_Rev.md a footnote site is never evidence (EXTRACTED).",', 1),
 ('"rev_device_inventory.json lists KAI_EDOTHE as an evidence family, so it is texture here and never the onset\'s ground (EXTRACTED).",',
  '"rev_device_inventory.json lists KAI_EDOTHE as an evidence family (EXTRACTED).", "Here it is texture, and the onset rests on the end of the speech and the turn back to narration (INFERRED).",', 1),
 ('"On RP\'s plural the relative takes up the whole company of worshippers, on SBLGNT\'s singular it picks out each one, and either way 13:8 stays inside the worship of the beast, so the reading moves no seam (INFERRED).",',
  '"On RP\'s plural the relative takes up the worshippers as a group, and on SBLGNT\'s singular it picks them out one by one (INFERRED).", "On either reading 13:8 stays inside the worship of the beast (INFERRED).", "The reading moves no seam (INFERRED).",', 1),
 ('closing-side texture inside P22 (EXTRACTED)', 'closing-side texture inside this parent (EXTRACTED)', 1),
 ('backward merge into one row for P22 weighed', 'backward merge into one row for the whole parent weighed', 1),
 ('Backward merge into one row for all of P22, 13:1-13:10,', 'Backward merge into one row for the whole parent, 13:1-13:10,', 1),
 ('where the marking of every rank begins', 'where the marking of the ranks begins', 1),
 ('"The §5 against cell for P23 in book_strategy_Rev.md notes that the first beast continues as a participant, and this row records that the second beast acts in its presence throughout (EXTRACTED)."',
  '"The §5 against cell for the parent 13:11-13:18 in book_strategy_Rev.md notes that the first beast continues as a participant (EXTRACTED).", f"This row records that the second beast acts in its presence, {Q(\'rp\',13,12,7,3)} (INFERRED)."', 1),
 (', and build_w6.py finds the possessive in RP 13:14 and nowhere in SBLGNT 13:14 (MEASURED).",',
  ', as Rev_rp.txt and Rev_sbl.txt print them (EXTRACTED).", "build_w6.py finds the possessive absent from SBLGNT 13:14 (MEASURED).",', 1),
 ('"The WEB follows RP\'s possessive there and prints a footnote at 13:14, and the reading is disclosed only, never seam evidence (INFERRED).",',
  '"Rev_web_clean.txt follows RP\'s possessive there and prints a footnote at 13:14 (EXTRACTED).", "The row rests no seam on that reading (INFERRED).",', 1),
]
for a, b, n in R:
    k = s.count(a)
    if (n is None and k == 0) or (n is not None and k != n):
        sys.exit("FAIL count=%d for: %s" % (k, a[:70]))
    s = s.replace(a, b)
# own check: use the quote log
a = s[s.index("    quotes = []\n    for f in (\"boundary_rationale\""):s.index("    for face, c, v, q in quotes:\n        nq += 1")]
s = s.replace(a, "    quotes = ROWQ[did]\n")
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched", len(R))
