W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7\work"
p = W + r"\b2_rows.py"; s = open(p, encoding="utf-8", newline="").read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
sub("{G('rp','16.21',22,29)}", "{G('rp','16.21',23,29)}")
sub("range(22, 30)", "range(23, 30)")
sub("16:8 resumes with {G('rp','16.8',0,2)}", "16:8 resumes with {G('rp','16.8',0,4)}")
open(p, "w", encoding="utf-8", newline="\n").write(s); print("patched")
