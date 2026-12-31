W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7\work"
p = W + r"\b1_findings.py"; s = open(p, encoding="utf-8", newline="").read()
def sub(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
K = '"as pmarks_Rev.json records (EXTRACTED). Beyond the row, pmarks_Rev.json has an RP pilcrow at %s (EXTRACTED).")'
sub(K % "14:17", '"on the record of pmarks_Rev.json (EXTRACTED). Beyond the row, pmarks_Rev.json has an RP pilcrow at 14:17 (EXTRACTED).")')
sub(K % "15:5", '"as pmarks_Rev.json shows (EXTRACTED). Beyond the row, pmarks_Rev.json has an RP pilcrow at 15:5 (EXTRACTED).")')
sub(K % "16:3", '"on the record of pmarks_Rev.json (EXTRACTED). Beyond the row, pmarks_Rev.json has an RP pilcrow at 16:3 (EXTRACTED).")')
sub(K % "16:10", '"as pmarks_Rev.json shows (EXTRACTED). Beyond the row, pmarks_Rev.json has an RP pilcrow at 16:10 (EXTRACTED).")')
sub('"as pmarks_Rev.json records (EXTRACTED). There is no RP pilcrow at 17:1")', '"as pmarks_Rev.json gives it (EXTRACTED). There is no RP pilcrow at 17:1")')
sub("(sbl:Rev.14.3) at 14:3 (EXTRACTED). For 14:4", "(sbl:Rev.14.3) at 14:3, per Rev_sbl.txt (EXTRACTED). For 14:4")
sub("another order than RP's (EXTRACTED).", "another order than RP's, per Rev_sbl.txt (EXTRACTED).")
sub("for the RP verb form quoted here (EXTRACTED).", "for the RP verb form quoted here, per Rev_sbl.txt (EXTRACTED).")
sub("(web:Rev.16.16) (EXTRACTED). RP states", "(web:Rev.16.16), per Rev_web_clean.txt (EXTRACTED). RP states")
sub("which SBLGNT prints as RP does (EXTRACTED).", "which SBLGNT prints as RP does, per Rev_sbl.txt (EXTRACTED).")
open(p, "w", encoding="utf-8", newline="\n").write(s); print("patched")
