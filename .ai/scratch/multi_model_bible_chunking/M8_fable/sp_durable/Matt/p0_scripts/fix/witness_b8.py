"""Witness checks for the b8 row fix (row 181: the named place). Made from witness_b7.py lines 3-18 (its reading of the witness files and its check function) plus the four checks below. Prints PASS/FAIL per check; exit 1 on any FAIL.
usage: witness_b8.v2.py MATT_DIR"""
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
ck("053 RP 9:35 names Jesus: Καὶ περιῆγεν ὁ Ἰησοῦς", "Καὶ περιῆγεν ὁ Ἰησοῦς" in RP[(9, 35)])
ck("181 RP 26:36 calls it a place: χωρίον λεγόμενον Γεθσημανῆ", "χωρίον λεγόμενον Γεθσημανῆ" in RP[(26, 36)])
ck("181 WEB 26:36: a place called Gethsemane", "a place called Gethsemane" in WEB[(26, 36)])
ck("181 no 'garden' in WEB 26:36-26:46", not any("garden" in WEB[(26, v)].lower() for v in range(36, 47)))
ck("181 RP 26:36-26:46 has no κῆπος", not any("κηπ" in fold(RP[(26, v)]) for v in range(36, 47)))
print("BAD", bad); sys.exit(1 if bad else 0)
