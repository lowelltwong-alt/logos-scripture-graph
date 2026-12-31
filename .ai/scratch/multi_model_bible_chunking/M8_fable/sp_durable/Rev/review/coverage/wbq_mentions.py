"""mentions.py: every statement (leaf text) in Revelation's landed reviews, rulings and make-up files that names a given boundary or verse, with its file and place; copies removed. Used by mk_wbq.py."""
import json, os, re
from pathlib import Path
B = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review")
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, p + "/%d" % i)
    elif isinstance(o, str): yield p, o
def files(parts):
    for sub, pat in (("landed", r"(lens|ruling|deliverable)?.*W(%s)\.json$" % "|".join(map(str, parts))), ("coverage", r"(ruling|comparison|notes)_.*\.json$")):
        for f in sorted(os.listdir(B / sub)):
            if re.match(pat, f): yield sub + "/" + f
def mentions(rx, parts, skip=()):
    seen, out = set(), []
    for f in files(parts):
        if any(x in f for x in skip): continue
        for p, s in walk(json.loads((B / f).read_text(encoding="utf-8"))):
            if re.search(rx, s) and len(s) > 60:
                k = re.sub(r"\W+", "", s)[:160]
                if k not in seen: seen.add(k); out.append((f, p, s))
    return out
if __name__ == "__main__":
    for q, rx, parts in (("15:1/15:2", r"15:1/15:2", [7]), ("4:8/4:9", r"4:8/4:9|5:10/5:11", [3]), ("12:17/13:1", r"12:17/13:1", [6]), ("11:18/11:19", r"11:18/11:19", [6]), ("7:8/7:9", r"7:8/7:9", [4]), ("8:1/8:2", r"8:1/8:2", [4, 5]), ("8:5/8:6", r"8:5/8:6", [4, 5]), ("18:21", r"narrated act|unit type|unit_type", [8]), ("6:4|12:3 spelling", r"(?:6:4|12:3)\b.{0,160}spell|spell.{0,160}(?:6:4|12:3)\b", [4, 6])):
        m = mentions(rx, parts); print(q, len(m), "statements", sum(len(x[2]) for x in m), "characters")
