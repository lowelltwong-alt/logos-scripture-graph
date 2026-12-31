"""reproject_r5.py from reproject_r4.py: lanes named in NO_RATE=K69,... still count in the measured total but not in the rates or the refused-share mean
(K69 is a one-decision re-read, not a plan-v3 share; its rate per char is far above any share's). usage: mk_reproject_r5.py R4 OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
old = 'v2 = [k for k in meas if "status" not in S[k]]'
new = 'NR = set(__import__("os").environ.get("NO_RATE", "").split(",")) - {""}; v2 = [k for k in meas if "status" not in S[k] and k not in NR]'
assert t.count(old) == 1; Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write('"""r5: NO_RATE env (mk_reproject_r5.py)."""\n' + t.replace(old, new)); print("ok")
