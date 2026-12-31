p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5\work\build.py"
t = open(p, encoding="utf-8").read()
for a, b in [
    ('S("rp", "9.20", 12, 13), S("sbl", "9.20", 12, 13)', 'S("rp", "9.20", 13, 14), S("sbl", "9.20", 13, 14)'),
    ('words 12-13 of Rev.9.20', 'words 13-14 (counted from 1) of Rev.9.20'),
    ('S("rp", "11.7", 13, 13)', 'S("rp", "11.7", 14, 14)'),
    ('S("rp", "11.11", 12, 12)', 'S("rp", "11.11", 13, 13)'),
    ('11:4 words 1-2, 11:7 word 13 and 11:11 word 12 equal', '11:4 words 1-2, 11:7 word 14 and 11:11 word 13 (counted from 1) equal'),
    ('S("rp", "11.9", 14, 16), S("sbl", "11.9", 14, 17)', 'S("rp", "11.9", 15, 17), S("sbl", "11.9", 15, 18)'),
    ('11:9 words 14-16 and Rev_sbl.txt 11:9 words 14-17 (sign kept)', '11:9 words 15-17 and Rev_sbl.txt 11:9 words 15-18 (counted from 1, sign kept)'),
    ('w1112 = [l for l in webtxt.split("\\n") if re.search(r"11[:.]12\\b", l[:20])]',
     'w1112 = re.findall(r"(?m)^\\[v\\] 12 (.*)$", re.split(r"(?m)^===== REVELATION \\d+ =====$", webtxt)[11])\nassert len(w1112) == 1 and "I heard" in w1112[0]'),
    ('Rev_web_clean.txt 11:12 begins " + repr(w1112[0][:40] if w1112 else "NOT FOUND BY REF")', 'Rev_web_clean.txt 11:12 begins " + repr(w1112[0][:40])'),
]:
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(t)
print("patched")
