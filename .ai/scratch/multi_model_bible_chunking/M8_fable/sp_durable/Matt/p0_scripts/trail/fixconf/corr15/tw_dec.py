"""A decision's third-writing record (b-files are dicts keyed by decision): keys and each field (cut W). usage: tw_dec.py TWDIR DEC W"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); w = int(sys.argv[3])
for f in sorted(Path(sys.argv[1]).glob("b0[0-9].json")):
    D = json.load(open(f, encoding="utf-8"))
    if sys.argv[2] in D:
        print(f.name, list(D[sys.argv[2]].keys()))
        for k, v in D[sys.argv[2]].items(): print(" ", k, "|", json.dumps(v, ensure_ascii=False)[:w])
