p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3\work\build_w3.py"
s = open(p, encoding="utf-8").read()
E = [
 ("to {R('4.8',32,39)}, the last words of the verse (EXTRACTED)", "to {R('4.8',32,39)} at the end of the verse (EXTRACTED)"),
 ("They stand as far as {R('4.11',23,30)}, the last words of the verse (EXTRACTED)", "They stand as far as {R('4.11',23,30)} at the end of the verse (EXTRACTED)"),
 ("One stands in 4:10, as the last word of the verse, in both witnesses", "One stands in 4:10, at the end of the verse, in both witnesses"),
 ("{S('4.1',31,32)}, the last words of its 4:1, and it opens", "{S('4.1',31,32)} at the end of its 4:1, and it opens"),
 ("is rejected because the temporal clause {R('4.9',0,2)} has its main verbs in 4:10, so 4:9 and 4:10 are one sentence (INFERRED).", "is rejected because the temporal clause that {R('4.9',1,1)} opens, a word both witnesses print, has its main verbs in 4:10, so 4:9 and 4:10 are one sentence (INFERRED)."),
]
for a, b in E:
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("edits", len(E))
