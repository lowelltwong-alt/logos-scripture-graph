"""Anchored replacements on gen_w2_rows.py: each (old, new, expected count) must match exactly or nothing is written."""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
p = Path(__file__).resolve().parent / "gen_w2_rows.py"
t = p.read_text(encoding="utf-8")
PAIRS = [
    ("WEB paragraphing, footnote sites and quotation marks are never evidence for these seams",
     "WEB paragraphing, footnote sites and quotation marks are not weighed at these seams", 1),
    ('"WEB carries no words-of-Jesus markup, 0 wj markers counted in Rev_web_clean.txt (MEASURED) by dump3.py."',
     '"A words-of-Jesus layer was considered: dump3.py counted 0 wj markers in Rev_web_clean.txt (MEASURED)."', 1),
    ("at a chapter's first verse, its cause being (UNAVAILABLE)", "at a chapter's opening verse, its cause being (UNAVAILABLE)", 3),
    ('"The strongest rival', '"The chief rival', 7),
    ("leaving a three-verse tail with no opening formula (INFERRED)", "leaving a three-verse tail cut off from its commission (INFERRED)", 1),
    ("so a split would leave a three-verse tail with no opening formula (INFERRED)", "so a split would leave a three-verse tail cut off from its commission (INFERRED)", 1),
    ("lets the two longest proclamations take up to three rows", "lets this proclamation and the one opening at 3:14 take up to three rows", 1),
    ("one row for all twelve verses", "one row for the twelve verses", 1),
    ("keeps all twelve verses as one row", "keeps the twelve verses as one row", 1),
    ("in letter form (first part)", "in letter form (opening part)", 1),
    ("in letter form (second part)", "in letter form (closing part)", 1),
    ("This first verse belongs to no onset family of the inventory, so", "The row's opening verse belongs to no onset family, so", 1),
    ("because each interior turn stays inside one argument", "because the interior turns stay inside one argument", 1),
    ("and the strategy lists 1:20/2:1 as a low-confidence region", "and 1:20/2:1 is listed as a low-confidence region", 1),
    ('"The strategy records no narrative verb between the start of the speech at 1:17 and 4:1, %s."',
     '"No narrative verb stands between the start of the speech at 1:17 and 4:1, %s."', 1),
    ('"No inventory family stands at the head of 2:10, %s."', '"No device family stands at the head of 2:10, %s."', 1),
]
for old, new, n in PAIRS:
    c = t.count(old)
    if c != n:
        raise SystemExit("anchor count %d != %d: %r" % (c, n, old[:60]))
    t = t.replace(old, new)
p.write_text(t, encoding="utf-8", newline="\n")
print("patched", len(PAIRS))
