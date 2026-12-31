from pathlib import Path
p = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_w\lane_W9\work\build_w9.py")
t = p.read_text(encoding="utf-8")
R = [
 ("(TRAVEL family verse list holds 15:22, EXTRACTED; the grammatical reading is INFERRED)",
  "(TRAVEL family verse list holds 15:22) (EXTRACTED), the grammatical reading being mine (INFERRED)"),
 ("(NYNI_DE verse list, EXTRACTED; the turn is INFERRED)", "(NYNI_DE verse list) (EXTRACTED), the turn being my reading (INFERRED)"),
 ("(EXTRACTED bytes; E-23)", "(EXTRACTED)"),
 ("(EXTRACTED verse lists; INFERRED that the verse holds nothing else)",
  "(EXTRACTED from the verse lists), and on my reading nothing else stands in the verse (INFERRED)"),
 ("(EXTRACTED verse lists; INFERRED that nothing else stands in it)",
  "(EXTRACTED from the verse lists), and on my reading nothing else stands in it (INFERRED)"),
 ("(greeting_aspazomai formula hit, EXTRACTED; the voice change is INFERRED)",
  "(greeting_aspazomai formula hit) (EXTRACTED), a change of voice on my reading (INFERRED)"),
 ("(INFERRED from the RP bytes; the reciprocal phrase is EXTRACTED as the inventory's philema_hagion formula at \"\n    \"16:16)",
  "(INFERRED from the RP bytes), the reciprocal phrase being the inventory's philema_hagion formula at 16:16 \"\n    \"(EXTRACTED)"),
 ("(REPORTED as \"\n    \"a divided reading in strategy section 8 rule 7; no reception source is staged, so the attribution to particular \"\n    \"traditions is UNAVAILABLE here)",
  "(REPORTED as \"\n    \"a divided reading in strategy section 8 rule 7), and because no reception source is staged the attribution to \"\n    \"particular traditions is not available here (UNAVAILABLE)"),
 ("(REPORTED as a divided reading in strategy \"\n    \"sections 7 and 8; the attribution to particular traditions is UNAVAILABLE here, since no reception source is \"\n    \"staged)",
  "(REPORTED as a divided reading in strategy \"\n    \"sections 7 and 8), and because no reception source is staged the attribution to particular traditions is not \"\n    \"available here (UNAVAILABLE)"),
 # mark disclosures: tier every clause
 ("an RP pilcrow at 15:22 (front seam) and at 15:30 (the verse \"\n    \"after the row); no interior pilcrow.",
  "an RP pilcrow at 15:22, the front seam (EXTRACTED), and at 15:30, the verse \"\n    \"after the row (EXTRACTED), with no interior pilcrow (EXTRACTED)."),
 ("(EXTRACTED); neither mark type drives or corroborates the seam (strategy section 8 rule 3). ",
  "(EXTRACTED), and neither mark type drives or corroborates the seam, per strategy section 8 rule 3 (EXTRACTED). "),
 ("an RP pilcrow at 15:30 (front seam); no interior pilcrow and \"\n    \"none at 16:1. The WEB extract starts paragraphs at 15:30 and 16:1 (EXTRACTED); no mark drives the seam. ",
  "an RP pilcrow at 15:30, the front seam (EXTRACTED), with no interior pilcrow and \"\n    \"none at 16:1 (EXTRACTED). The WEB extract starts paragraphs at 15:30 and 16:1 (EXTRACTED), and no mark drives the seam (INFERRED). "),
 ("no RP pilcrow at 16:1 and none inside; an RP pilcrow at 16:3 \"\n    \"(the verse after the row). The WEB extract starts a paragraph at 16:1 and at 16:3, and carries a footnote mark \"\n    \"at 16:1 (EXTRACTED); neither drives the seam. ",
  "no RP pilcrow at 16:1 and none inside, and an RP pilcrow at 16:3, \"\n    \"the verse after the row (EXTRACTED). The WEB extract starts a paragraph at 16:1 and at 16:3, and carries a footnote mark \"\n    \"at 16:1 (EXTRACTED), and neither drives the seam (INFERRED). "),
 ("an RP pilcrow at 16:3 (front seam); no interior RP pilcrow and \"\n    \"none at 16:16. The WEB extract starts a paragraph at 16:3 only in this span and carries a footnote mark at \"\n    \"16:14 (EXTRACTED); neither drives a seam. ",
  "an RP pilcrow at 16:3, the front seam, with no interior RP pilcrow and \"\n    \"none at 16:16 (EXTRACTED). The WEB extract starts a paragraph at 16:3 only in this span and carries a footnote mark at \"\n    \"16:14 (EXTRACTED), and neither drives a seam (INFERRED). "),
 ("no RP pilcrow at 16:16; an RP pilcrow at 16:17 (the verse \"\n    \"after the row). The WEB extract starts a paragraph at 16:17 (EXTRACTED); neither drives a seam. ",
  "no RP pilcrow at 16:16, and an RP pilcrow at 16:17, the verse \"\n    \"after the row (EXTRACTED). The WEB extract starts a paragraph at 16:17 (EXTRACTED), and neither drives a seam (INFERRED). "),
 ("(EXTRACTED); no mark drives \"\n    \"a seam and the 16:20 grace clause stays in this row. ",
  "(EXTRACTED), and no mark drives \"\n    \"a seam, so the 16:20 grace clause stays in this row (INFERRED). "),
 ("an RP pilcrow at 16:21 (front seam); no interior pilcrow; \"\n    \"nothing follows 16:24 in RP or SBLGNT. The WEB extract starts a paragraph at 16:21 (EXTRACTED); it drives \"\n    \"nothing. ",
  "an RP pilcrow at 16:21, the front seam, with no interior pilcrow (EXTRACTED), \"\n    \"and nothing follows 16:24 in RP or SBLGNT (EXTRACTED). The WEB extract starts a paragraph at 16:21 (EXTRACTED), and it drives \"\n    \"nothing (INFERRED). "),
 # Greek quotes ending in a period split a clause: put the tier before the quote
 ("Close, near side: 15:33 is the peace benediction with amen, %s (PEACE_BENEDICTION \"\n    \"and DOXOLOGY_AMEN verse lists hold 15:33, EXTRACTED).",
  "Close, near side: 15:33 is the peace benediction with amen (EXTRACTED), %s (PEACE_BENEDICTION \"\n    \"and DOXOLOGY_AMEN verse lists hold 15:33, EXTRACTED)."),
 ("Close, near side: 16:24 is the grace benediction with amen, %s (GRACE_BENEDICTION and \"\n    \"DOXOLOGY_AMEN verse lists hold 16:24, EXTRACTED).",
  "Close, near side: 16:24 is the grace benediction with amen (EXTRACTED), %s (GRACE_BENEDICTION and \"\n    \"DOXOLOGY_AMEN verse lists hold 16:24, EXTRACTED)."),
 ("SBLGNT prints 16:24 inside a critical-sign span with a further sign before its amen, %s,",
  "SBLGNT prints 16:24 inside a critical-sign span with a further sign before its amen (EXTRACTED), %s,"),
 ("The WEB extract \"\n    \"carries an empty verse marker with a footnote after 16:24; it is not a verse",
  "The WEB extract \"\n    \"carries an empty verse marker with a footnote after 16:24, and it is not a verse"),
 ("The closing doxology is rowed at P32 on the RP and WEB placement; its \"\n    \"other placements",
  "The closing doxology is rowed at P32 on the RP and WEB placement (EXTRACTED), and its \"\n    \"other placements"),
 ("Parallels with travel narratives elsewhere are metadata only (strategy section 7; UNAVAILABLE here).",
  "Parallels with travel narratives elsewhere are metadata only, per strategy section 7 (EXTRACTED), and none is staged (UNAVAILABLE)."),
 ("RP repeats the purpose conjunction; SBLGNT does not", "RP repeats the purpose conjunction and SBLGNT does not"),
 ("RP prints the personal name in the title; SBLGNT does not", "RP prints the personal name in the title and SBLGNT does not"),
 ("\"which SBLGNT lacks; SBLGNT goes straight on", "\"which SBLGNT lacks, and SBLGNT goes straight on"),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        print("MISS", n, a[:70].replace("\n", " "))
    t = t.replace(a, b)
p.write_text(t, encoding="utf-8", newline="\n")
print("done")
