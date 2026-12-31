"""judge_v10.py from judge_v9.py: values already proven by route (b) in the v7 judge (PROVEN_RECOMPUTED: record digests, rows digest, item numbers, flags, removed citations;
PROVEN_EMPTY) keep that verdict; v8/v9 wrongly re-judged the string digests as text. usage: mk_judge_v10.py V9.py OUT.py (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
a = '    if c.get("kind") != "str": out.append(v); V[v["verdict"]] += 1; continue'
assert t.count(a) == 1; t = t.replace(a, '    if c.get("kind") != "str" or v["verdict"] in ("PROVEN_RECOMPUTED", "PROVEN_EMPTY"): out.append(v); V[v["verdict"]] += 1; continue')
t = t.replace('"schema": "m8_r205a_judge.v7", "rule": "judge_v9.py"', '"schema": "m8_r205a_judge.v8", "rule": "judge_v10.py"')
t = '"""v10 (mk_judge_v10.py): route (b) verdicts kept. ' + t[3:]
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
