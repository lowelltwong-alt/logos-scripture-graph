"""Witness checks for the b7 row fixes (each new wording's facts, measured on Matthew's own witness files). Prints PASS/FAIL per check; exit 1 on any FAIL.
usage: witness_b7.py MATT_DIR"""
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
ck("053 RP 9:34 does not name Jesus", "Ἰησ" not in RP[(9, 34)])
ck("065 RP 11:16 has no verb of speaking (λεγ/λέγ/εἶπ/εἰπ/ἔφη/λαλ)", not re.search(r"λεγ|λεξ|ειπ|εφη|λαλ", fold(RP[(11, 16)])))
ck("093 WEB paragraph begins at 14:14 and none at 14:15", (14, 14) in WP and (14, 15) not in WP)
ck("093 WEB paragraph begins at 14:16 (mark after 14:15)", (14, 16) in WP)
f = fold("ὡμοιώθη ἡ βασιλεία τῶν οὐρανῶν"); hits = sorted(v for v, t in RP.items() if f in fold(t))
ck("120/121 RP verses with 'ὡμοιώθη ἡ βασιλεία τῶν οὐρανῶν' are 13:24, 18:23, 22:2: %s" % hits, hits == [(13, 24), (18, 23), (22, 2)])
ck("120/121 'Διὰ τοῦτο ὡμοιώθη' only at 18:23", sorted(v for v, t in RP.items() if fold("διὰ τοῦτο ὡμοιώθη") in fold(t)) == [(18, 23)])
ck("121 RP 22:2 goes on ἀνθρώπῳ βασιλεῖ, as 18:23 does", "ἀνθρώπῳ βασιλεῖ" in RP[(22, 2)] and "ἀνθρώπῳ βασιλεῖ" in RP[(18, 23)])
ck("150 RP 23:13 has τῶν χηρῶν; SBLGNT 23:13 has τῶν οὐρανῶν and κλείετε; RP 23:14 has κλείετε", "τῶν χηρῶν" in RP[(23, 13)] and "τῶν οὐρανῶν" in SB[(23, 13)] and "κλείετε" in SB[(23, 13)] and "κλείετε" in RP[(23, 14)])
ck("150 SBLGNT has no 23:14", (23, 14) not in SB)
ck("161 RP 5:18 has ἰῶτα ἓν ἢ μία κεραία and no λόγ-", "ἰῶτα ἓν ἢ μία κεραία" in RP[(5, 18)] and "λόγ" not in RP[(5, 18)])
ck("181 WEB paragraphs begin at 26:36, 26:39, 26:40 within 26:36-26:41, and at 26:42", sorted(v for v in WP if v[0] == 26 and 36 <= v[1] <= 42) == [(26, 36), (26, 39), (26, 40), (26, 42)])
ck("181 RP 26:42 has Πάλιν ἐκ δευτέρου", "Πάλιν ἐκ δευτέρου" in RP[(26, 42)])
ck("098/099 RP 15:12 Τότε προσελθόντες οἱ μαθηταὶ; no ἰδία/ἰδίαν in 15:12", "προσελθόντες οἱ μαθηταὶ" in RP[(15, 12)] and not re.search(r"ιδια", fold(RP[(15, 12)])))
sys.exit(1 if bad else 0)
