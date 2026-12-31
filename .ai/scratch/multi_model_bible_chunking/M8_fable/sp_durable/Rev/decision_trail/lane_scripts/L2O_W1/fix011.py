p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W1\work\rows_b.py"
t = open(p, encoding="utf-8").read()
i = t.index('   f"RP\'s adverb {EK} (rp:Rev.1.12), a word SBLGNT'); j = t.index("\n", i)
new = '''   f"RP's {S('rp','1.12',0,2)} (rp:Rev.1.12), where SBLGNT prints {S('sbl','1.12',0,1)} (sbl:Rev.1.12) per Rev_sbl.txt (EXTRACTED), has an adverb of place that looks back, and the voice of 1:10 stays the object of the verb at 1:12"),'''
t = t[:i] + new + t[j:]
open(p, "w", encoding="utf-8", newline="\n").write(t)
