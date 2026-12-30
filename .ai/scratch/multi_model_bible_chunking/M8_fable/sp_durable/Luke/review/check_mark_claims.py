"""Test what the rows say about paragraph marks against pmarks_Luke.json. usage: check_mark_claims.py LUKE ROWS [FROM TO]
A clause that names RP pilcrows, or WEB paragraphs, and verses is tested verse by verse: the mark must stand there (at the start or inside).
A clause with a word of absence (no, without, lacks, neither, not) is printed for reading instead, with what the data say."""
import json, re, sys
from pathlib import Path
L = Path(sys.argv[1]); pm = json.loads((L / "pmarks_Luke.json").read_text(encoding="utf-8")); g = lambda k: {x[5:].replace(".", ":") for x in pm[k]}
RP, WEB = g("rp_paragraph_starts") | g("rp_paragraph_midverse"), g("web_paragraph_starts") | g("web_paragraph_midverse"); lo, hi = (int(x) for x in sys.argv[3:5]) if len(sys.argv) > 4 else (1, 999); ok = 0; bad, read = [], []
for l in open(sys.argv[2], encoding="utf-8"):
    r = json.loads(l); i = int(r["decision_id"][-3:])
    if not lo <= i <= hi: continue
    for f, v in r.items():
        for s in [z for q in (v if isinstance(v, list) else [v]) for z in re.split(r"(?<=[.)])\s+(?=[A-Z])", str(q))]:
            if not re.search(r"pilcrow|paragraph", s): continue
            for c in re.split(r";|, (?=while|where|but|and (?:RP|WEB|the)\b)|(?<=\d) and (?=RP|WEB)|\bwhere\b|\bwhile\b|\bbut\b", s):
                w = "RP" if re.search(r"pilcrow|\bRP\b", c) and not re.search(r"WEB|paragraph", c) else "WEB" if re.search(r"WEB|paragraph", c) and not re.search(r"pilcrow|\bRP\b", c) else None; vs = re.findall(r"(?<![\d:/])\d{1,2}:\d{1,2}(?![\d/-])", c)
                if not vs or not re.search(r"pilcrow|paragraph|break|print|block", c): continue
                have = {x: ("RP " if x in RP else "") + ("WEB" if x in WEB else "") for x in vs}
                if w is None or re.search(r"\b(no|not|none|without|lacks?|neither|nor|nothing|only|next|until)\b", c): read.append((i, c.strip()[:230], have)); continue
                for x in vs:
                    if x in (RP if w == "RP" else WEB): ok += 1
                    else: bad.append((i, w, x, c.strip()[:230]))
print("marks that stand where the row says:", ok, "| to look at:", len(bad), "| to read:", len(read))
for b in bad: print("LOOK", *b, sep=" | ")
if "--read" in sys.argv:
    for b in read: print("READ", *b, sep=" | ")
