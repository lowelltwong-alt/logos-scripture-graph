"""Witness checks for the b10 row fix (row 150: two references beside two quoted Greek words). Made from witness_b9.py lines 3-18 (its reading of the witness files and its check function) plus the checks below. Prints PASS/FAIL per check; exit 1 on any FAIL.
usage: witness_b10.py MATT_DIR"""
import re, sys, unicodedata
from pathlib import Path
M = Path(sys.argv[1])
def tsv(n): return {tuple(map(int, a.split(".")[1:])): b for a, b in (l.split("\t", 1) for l in (M / n).read_text(encoding="utf-8").splitlines() if "\t" in l)}
RP, SB = tsv("Matt_rp.txt"), tsv("Matt_sbl.txt"); ch = 0; par = False; WP = set(); WEB = {}
for l in (M / "Matt_web_clean.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"===== MATTHEW (\d+) =====", l)
    if m: ch = int(m[1]); continue
    if l.strip() == "¶": par = True; continue
    m = re.match(r"\[v\] (\d+) (.*)", l)
    if m: v = (ch, int(m[1])); WEB[v] = m[2]; (WP.add(v) if par else None); par = False
fold = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c))  # noqa: E731
bad = 0
def ck(name, ok):
    global bad; bad += not ok; print("PASS" if ok else "FAIL", name)
bare = lambda s: re.sub("[⸀-⸅]", "", s)  # noqa: E731  (SBLGNT's critical signs)
ck("150 RP 23:13 holds τῶν χηρῶν, once", RP[(23, 13)].count("τῶν χηρῶν") == 1)
ck("150 SBLGNT 23:13 holds τῶν οὐρανῶν, once, its critical signs taken out", bare(SB[(23, 13)]).count("τῶν οὐρανῶν") == 1)
ck("150 SBLGNT 23:13 holds it as its bytes stand", "τῶν οὐρανῶν" in SB[(23, 13)])
ck("150 the two are not swapped: RP 23:13 has no οὐρανῶν and SBLGNT 23:13 has no χηρῶν", "ουρανων" not in fold(RP[(23, 13)]) and "χηρων" not in fold(SB[(23, 13)]))
ck("150 RP 23:14 holds the words SBLGNT prints at 23:13: κλείετε τὴν βασιλείαν τῶν οὐρανῶν", "κλείετε τὴν βασιλείαν τῶν οὐρανῶν" in RP[(23, 14)] and "κλείετε τὴν βασιλείαν τῶν οὐρανῶν" in bare(SB[(23, 13)]))
ck("150 SBLGNT has no 23:14", not SB.get((23, 14), "").strip())
print("BAD", bad); sys.exit(1 if bad else 0)
