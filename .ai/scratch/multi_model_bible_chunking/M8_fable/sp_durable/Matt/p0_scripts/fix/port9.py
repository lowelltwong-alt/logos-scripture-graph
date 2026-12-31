"""Ninth step: the packet's index names the rows' edges, so the brief forbids opening it. usage: port9.py KIT_DIR"""
import sys
from pathlib import Path
p = Path(sys.argv[1]) / "build_fix_confirm_launch.py"; t = p.read_text(encoding="utf-8")
a = '(a.packet + "/" + todo, "for assemble_confirm.py", "the rows and items to answer")'
if t.count(a) != 1: raise SystemExit("REFUSED")
p.write_bytes(t.replace(a, '(a.packet + "/" + todo, "for the two tools; NEVER open it, it names the edges of our rows", "the index of the packet")').encode("utf-8")); print("ok")
