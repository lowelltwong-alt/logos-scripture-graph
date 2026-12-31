import re
p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W7\work\s05_build.py"
s = open(p, encoding="utf-8").read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (a[:50], s.count(a)); s = s.replace(a, b)
sub("parse_code V-AAM-2S-plural form (V-AAM-2P, REPORTED, A:REV.csv)", "parse_code V-AAM-2P (REPORTED, A:REV.csv)")
sub('c4 = "Onset Rev.%d.%d, RP: %s (SBLGNT: %s). Close of the unit before, Rev.%d.%d, RP: %s. Row close Rev.%d.%d, RP: %s; next verse Rev.%d.%d opens %s. The Greek %s." % (',
    'c4 = "Onset Rev.%d.%d, RP head: %s | SBLGNT head: %s | close of the unit before, Rev.%d.%d, RP tail: %s | row close Rev.%d.%d, RP tail: %s | next verse Rev.%d.%d, RP head: %s | Judgment, the Greek %s." % (')
sub("but its source phrase repeats the sanctuary noun of the closing clause of 15:8, so the Greek ties the verses as much as it parts them (the seam is graded C)",
    "but its source phrase repeats the sanctuary noun of 15:8 (lexeme G3485 in rp word rows of both Rev.15.8 and Rev.16.1, REPORTED: %s), so the Greek ties the verses as much as it parts them (the seam is graded C)")
sub('add(b) + (head(RP, nxt(b), 4), SEAM[rid]))', 'add(b) + (head(RP, nxt(b), 4), (SEAM[rid] % G3485) if "%s" in SEAM[rid] else SEAM[rid]))') if False else None
sub("+ nxt(b) + (head(RP, nxt(b), 4), SEAM[rid]))", "+ nxt(b) + (head(RP, nxt(b), 4), (SEAM[rid] % G3485) if \"%s\" in SEAM[rid] else SEAM[rid]))")
sub("rows_checked = []\n", "rows_checked = []\nG3485 = {}\nfor _l in open(SP + r\"\\Rev\\review\\extracts\\W7_word_study.v1.jsonl\", encoding=\"utf-8\"):\n    if '\"G3485\"' in _l and '\"witness\": \"rp\"' in _l:\n        _o = json.loads(_l)\n        if _o.get(\"ref\") in (\"Rev.15.8\", \"Rev.16.1\") and \"G3485\" in (_o.get(\"lexeme_keys\") or []): G3485.setdefault(_o[\"ref\"], []).append(_o[\"id\"])\nassert set(G3485) == {\"Rev.15.8\", \"Rev.16.1\"}, G3485\nG3485 = \", \".join(i for v in sorted(G3485) for i in G3485[v])\n")
sub('print(json.dumps(rows_checked[7]["checks"], ensure_ascii=False, indent=0)[:2600])',
    'print(rows_checked[7]["checks"][3]["result"]); print(FE["evidence"][0]); print(FI["evidence"][0][-120:]); print(WKF["W7-005"]["evidence"][1]); print(WKF["W7-004"]["evidence"][1]); print(SRC["W7-004"]["exact_correction"]["new"]); print(FA["exact_correction"]["new"][-200:]); print(T[2]["evidence"][0])')
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
