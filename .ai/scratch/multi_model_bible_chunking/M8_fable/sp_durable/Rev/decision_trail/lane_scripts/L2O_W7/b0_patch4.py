W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7\work"
p = W + r"\b1_findings.py"; s = open(p, encoding="utf-8", newline="").read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
sub("""ends {G('rp','14.13',31,33)}; {G('rp','14.13',17,20)} opens the reply""", """ends {G('rp','14.13',31,33)}, and the words {G('rp','14.13',17,20)} open the reply""")
sub("""ends {G('rp','16.7',11,16)}; {G('rp','16.7',5,10)} opens the reply""", """ends {G('rp','16.7',11,16)}, and the words {G('rp','16.7',5,10)} open the reply""")
open(p, "w", encoding="utf-8", newline="\n").write(s); print("patched")
