p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W4\work\gen_w4_rows.py"
s = open(p, encoding="utf-8").read()
R = [
    ('"SBLGNT prints a sign at 7:9, the sign verse of this span in pmarks_Rev.json, and no SBL sign at 7:10, 7:11 or 7:12 (EXTRACTED).",',
     '"SBLGNT prints a sign at 7:9, the sign verse of this span in pmarks_Rev.json (EXTRACTED).",\n     "There is no SBL sign at 7:10, 7:11 or 7:12 in pmarks_Rev.json (EXTRACTED).",', 1),
    ('"SBLGNT sign verses in this span, after pmarks_Rev.json: 7:14, 7:15, 7:16 and 7:17, with no SBL sign at 7:13 (EXTRACTED).",',
     '"SBLGNT sign verses in this span, after pmarks_Rev.json: 7:14, 7:15, 7:16 and 7:17 (EXTRACTED).",\n     "No SBL sign stands at 7:13 in pmarks_Rev.json (EXTRACTED).",', 1),
    ('"SBLGNT sign verse here, per pmarks_Rev.json: 8:3, with no SBL sign at 8:2, 8:4 or 8:5 (EXTRACTED).",',
     '"SBLGNT sign verse here, per pmarks_Rev.json: 8:3 (EXTRACTED).",\n     "pmarks_Rev.json lists no SBL sign at 8:2, 8:4 or 8:5 (EXTRACTED).",', 1),
    ('''["Rival: 8:1-8:2 as one row, following the RP layout with no pilcrow at 8:2 and one at 8:3, so that the trumpets given at 8:2, %s, stand in the seventh seal's row, per pmarks_Rev.json (EXTRACTED)." % g(8, 2, 10, 5),''',
     '''["Rival: 8:1-8:2 as one row, following the RP layout, so that the trumpets given at 8:2, %s, stand in the seventh seal's row (INFERRED)." % g(8, 2, 10, 5),
     "No RP pilcrow stands at 8:2 in that layout, by pmarks_Rev.json (EXTRACTED).",
     "RP pilcrow at 8:3 in pmarks_Rev.json, where the RP layout breaks next (EXTRACTED).",''', 1),
    ('LEADS = ["There is no RP pilcrow at ", "No RP pilcrow stands at ", "I find no RP pilcrow at ", "The RP layout has no pilcrow at "]',
     'LEADS = ["There is no RP pilcrow at ", "No RP pilcrow stands at ", "I find no RP pilcrow at "]', 1),
    ("out += LEADS[(n + k) % 4] + p", "out += LEADS[(n + k) % 3] + p", 1),
]
for a, b, n in R:
    c = s.count(a)
    assert c == n, (a[:60], c)
    s = s.replace(a, b)
a = "the verse after this row, in pmarks_Rev.json (EXTRACTED)"
c = s.count(a)
assert c >= 1
s = s.replace(a, "the verse after this row, as pmarks_Rev.json records (EXTRACTED)")
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched", len(R), "after-row", c)
