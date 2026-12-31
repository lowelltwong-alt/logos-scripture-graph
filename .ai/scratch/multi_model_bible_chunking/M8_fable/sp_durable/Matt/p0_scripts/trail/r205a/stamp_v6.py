"""Stamp gaps.v6.py's docstring and schema (in place on my own unrun draft copy, made by cp from v5b and three Edits). usage: stamp_v6.py FILE"""
import sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_text(encoding="utf-8")
assert t.count('"schema": "m8_r205a_judge.v3"') == 1; t = t.replace('"schema": "m8_r205a_judge.v3"', '"schema": "m8_r205a_judge.v4"')
t = '"""v6 (cp of v5b + edits): data tokens touching a gap edge are checked whole as they stand in the value; a source citation gone from a story sentence is recomputed from the story file\'s codes. ' + t[3:]
p.write_text(t, encoding="utf-8", newline="\n"); print("ok")
