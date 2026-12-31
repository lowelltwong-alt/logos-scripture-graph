"""Witness checks for the b9 row fix (row 093: where the crossing of the sea ends). Made from witness_b8.py lines 3-18 (its reading of the witness files and its check function) plus the checks below. Prints PASS/FAIL per check; exit 1 on any FAIL.
usage: witness_b9.py MATT_DIR"""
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
ck("093 WEB 14:22 opens it: he makes the disciples get into the boat and go ahead to the other side", "get into the boat" in WEB[(14, 22)] and "to the other side" in WEB[(14, 22)])
ck("093 RP 14:22 εἰς τὸ πλοῖον ... εἰς τὸ πέραν", "εἰς τὸ πλοῖον" in RP[(14, 22)] and "εἰς τὸ πέραν" in RP[(14, 22)])
ck("093 RP 14:33 they are still in the boat: οἱ δὲ ἐν τῷ πλοίῳ", "οἱ δὲ ἐν τῷ πλοίῳ" in RP[(14, 33)])
bare = lambda s: re.sub("[⸀-⸅]", "", s)  # noqa: E731  (SBLGNT's critical signs: one stands before πλοίῳ at 14:33)
ck("093 SBLGNT 14:33 they are still in the boat: οἱ δὲ ἐν τῷ πλοίῳ, its critical sign taken out", "οἱ δὲ ἐν τῷ πλοίῳ" in bare(SB[(14, 33)]))
ck("093 RP 14:34 the crossing is finished: Καὶ διαπεράσαντες ἦλθον", "Καὶ διαπεράσαντες ἦλθον" in RP[(14, 34)])
ck("093 SBLGNT 14:34 the crossing is finished: διαπεράσαντες ἦλθον", "διαπεράσαντες ἦλθον" in SB[(14, 34)])
ck("093 WEB 14:34 When they had crossed over, they came to the land of Gennesaret", "When they had crossed over, they came to the land of Gennesaret" in WEB[(14, 34)])
st = "διαπερασ"; ck("093 no form of the crossing verb in RP or SBLGNT 14:22-14:33", not any(st in fold(T.get((14, v), "")) for T in (RP, SB) for v in range(22, 34)))
print("BAD", bad); sys.exit(1 if bad else 0)
