"""Mean characters per item of a packet folder: total chars of all sitting parts / items. usage: mean_item.py PACKET_DIR"""
import json, sys
from pathlib import Path
p = Path(sys.argv[1]); I = json.load(open(p / "items.json", encoding="utf-8")); n = len(I["items"] if isinstance(I, dict) else I)
c = sum(len(f.read_text(encoding="utf-8")) for f in p.glob("sitting_*_part_*.md")); print(c, n, c // n)
