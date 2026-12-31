"""Copy the coordinator's words for the confirm record out of the rulings file; nothing is typed. usage: mk_allow_acts.py RULINGS.md OUT.json"""
import json, re, sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8"); out = []
for r, starts in (("R285", ("- **Yes** to counting", "- **1.**")), ("R288", ("- **1.**", "- **5.**"))):
    s = re.search(rf"^## {r} .*?(?=^## |\Z)", t, re.S | re.M)[0].splitlines()
    for b in starts:
        hit = [x for x in s if x.startswith(b)]
        if len(hit) != 1: sys.exit(f"REFUSED: {r} {b!r} found {len(hit)} times")
        out.append({"ruling": r, "words": hit[0][2:].strip()})
with open(sys.argv[2], "x", encoding="utf-8", newline="\n") as f: f.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(json.dumps(out, ensure_ascii=False, indent=1))
