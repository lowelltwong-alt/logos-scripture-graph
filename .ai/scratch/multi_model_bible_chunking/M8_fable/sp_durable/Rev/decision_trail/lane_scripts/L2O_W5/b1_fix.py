"""Replace finding 1's block in b1_findings.py: the part validator requires the departure line verbatim, so the remedy keeps it."""
p = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W5/work/b1_findings.py"
s = open(p, encoding="utf-8").read()
a = s.index("# 1\n"); b = s.index("# 2\n")
block = '''# 1
old = cut("W5-001", "device_notes", "RP and SBLGNT have a 3sg passive verb", "The referent is unchanged.")
add(1, "W5-001", "device_notes", "CONCERN", "tier",
    ["Rev_rp.txt Rev.8.7 has %s and Rev_sbl.txt Rev.8.7 has the same word; the row quotes neither" % g("rp", "8.7", 13),
     "rev_web_departures.v1.json departure_list entry Rev.8.7, disclosure_line: the two sentences are that line word for word, with no tier word and no source named in this field (work/s08_checks.py finds no other tier-less sentence in the part outside the attribution lines)",
     "Rev_web_clean.txt Rev.8.7: \\u201cthey were thrown to the earth\\u201d; the line gives the WEB words in straight single quotes with no web: token",
     "book_strategy_Rev.md section 8 rule 3: every witness reading carries its tier word. Mitigation: the refs entry for web:Rev.8.7 names the file with EXTRACTED, and _validate_writer_part_rev.py demands the line verbatim, so the remedy keeps the line and adds its source, tier and bytes"],
    old,
    old + " That line is copied from rev_web_departures.v1.json for 8:7, where RP has %s and the WEB \\u201cthey were thrown\\u201d (web:Rev.8.7) (EXTRACTED)." % rp("8.7", 13))
'''
s = s[:a] + block + s[b:]
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
