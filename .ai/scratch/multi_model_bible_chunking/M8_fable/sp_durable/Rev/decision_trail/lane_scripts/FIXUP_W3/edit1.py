p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3\work\build_w3.py"
s = open(p, encoding="utf-8").read()
E = [
 ("The adverb {R('4.2',1,1)} stands there in both witnesses, in SBLGNT with a sign,", "The word {R('4.2',1,1)} stands there in both witnesses, in SBLGNT with a sign,"),
 ('"That adverb binds 4:2 to the summons of 4:1 (INFERRED).",', '"As an adverb it binds 4:2 to the summons of 4:1 (INFERRED).",'),
 ('"No legein form stands in 4:9, and one stands in 4:10, in both witnesses (MEASURED) by measure_w3.py on Rev_rp.txt and Rev_sbl.txt.",', '"No legein form stands in 4:9 in either witness (MEASURED) by measure_w3.py on Rev_rp.txt and Rev_sbl.txt.",\n "One stands in 4:10, as the last word of the verse, in both witnesses (MEASURED) by measure_w3.py on the same files.",'),
 ("the creatures speak and the elders answer them (INFERRED)", "the creatures speak and the elders respond (INFERRED)"),
 ("so 4:9 takes up the act of 4:8, and the elders belong to the same scene since 4:4, {R('4.4',12,14)} (INFERRED).", "so 4:9 takes up the act of 4:8, and the elders of 4:10 are already in the scene at 4:4 (INFERRED)."),
 ("none of the 12 onset families {FAM12} has a pair", "none of these 12 onset families, {FAM12}, has a pair"),
 ("never decides under {BS} §2 ruling 5 (EXTRACTED).", "never decides under {BS} §2 ruling 5 (INFERRED)."),
 (", while SBLGNT prints a full stop after {S('4.1',28,30)}, prints none after {S('4.1',31,32)}, and opens 4:2 at {S('4.2',0,1)} (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt.\",",
  ", and SBLGNT prints a full stop after {S('4.1',28,30)} (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt.\",\n f\"SBLGNT prints no stop after {S('4.1',31,32)}, the last words of its 4:1, and it opens 4:2 at {S('4.2',0,1)} without the conjunction of RP (EXTRACTED) from Rev_sbl.txt and Rev_rp.txt.\","),
 ("and TOOLKIT.md has cap_sweep.py treat such a span as a whole-chapter fallback unit capped below medium, with the Fable flag set (EXTRACTED).", "and a row on a whole chapter is capped below medium: TOOLKIT.md says that cap_sweep.py asks it for a confidence of medium_low or low, the Fable flag and this disclosure (EXTRACTED)."),
 ("gives its verb of taking no object in this verse, and the scroll as what is taken is read from 5:8 (INFERRED), per Rev_rp.txt.", "prints no object for its verb of taking, and the scroll, as what is taken, is read from 5:8 (INFERRED), per Rev_rp.txt."),
 ("Those two sentences are the disclosure line for 5:10 of rev_web_departures.v1.json, as to the words of that file (EXTRACTED).", "Those two sentences are the disclosure line that rev_web_departures.v1.json gives for 5:10, as to the words of that file (EXTRACTED)."),
 ("Of the elders the same verse has RP {R('5.14',7,12)}", "The same verse goes on with the elders, RP {R('5.14',7,12)}"),
 ("and it claims to be no hymn row (INFERRED).", "and it is typed throne_scene and not hymn (INFERRED)."),
 ('f"That limit does not name 5:11 (EXTRACTED) in {BS}.",', 'f"That limit does not name 5:11 (EXTRACTED) in {BS}.",\n "It gives its verses as examples, so its silence on 5:11 settles nothing by itself (INFERRED).",'),
]
for a, b in E:
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("edits", len(E))
