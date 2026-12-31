"""sample.v4.py from sample.v3.py: the decision number was sliced wrongly (path[5:8] of 'M8-Matt-184' is 'tt-'); take it by pattern. usage: mk_sample_v4.py V3.py OUT.py (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
a = 'u = v["path"][5:8] if v["path"].startswith("M8-") else None'
assert t.count(a) == 1; t = t.replace(a, 'u = (re.match(r"M8-Matt-(\\d{3})", v["path"]) or [None, None])[1]')
t = t.replace('"schema": "m8_r205a_sample.v2"', '"schema": "m8_r205a_sample.v3"'); t = '"""v4 (mk_sample_v4.py): decision number by pattern. ' + t[3:]
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
