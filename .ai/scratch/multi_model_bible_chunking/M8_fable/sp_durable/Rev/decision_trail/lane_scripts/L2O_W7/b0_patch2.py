W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7\work"
p = W + r"\b2_rows.py"; s = open(p, encoding="utf-8", newline="").read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
sub('''{G('rp','15.4',20,24)}, the last of three clauses in the second person;''', '''{G('rp','15.4',23,27)}, the last of its three causal clauses, still in second-person address;''')
sub("so the two rivals inside the row have no Greek signal of their own weight.", "so the rival at 14:2 has only a hearing verb whose song 14:3 gives to the same company, and the rival at 14:4 has no new subject.")
sub('WT = ["001b", "002a", "002b", "003b", "008c"]', 'WT = ["001b", "002a", "002b", "008c"]')
sub('''if d == "W7-015" else "") + "; RP quotations''', '''if d == "W7-015" else "") + (f"; the 14:16 note compares SBLGNT with RP words the row never quotes (finding {ID['003b']})" if d == "W7-003" else "") + "; RP quotations''')
open(p, "w", encoding="utf-8", newline="\n").write(s); print("patched")
