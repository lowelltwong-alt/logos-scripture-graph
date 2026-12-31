p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W4\work\gen_w4_rows.py"
s = open(p, encoding="utf-8").read()
EXTRA = '''EXTRA = {
    2: ["web:Rev.6.1-Rev.6.8 [ANCHOR] the rival grouping of the four horsemen argued against here, from book_strategy_Rev.md (EXTRACTED)"],
    3: ["web:Rev.6.1-Rev.6.8 [ANCHOR] the four-horsemen grouping this row sets aside (INFERRED)"],
    5: ["rp:Rev.6.10 [QUOTE] the souls cry out and ask how long, in Rev_rp.txt (EXTRACTED)"],
    6: ["sbl:Rev.6.13 [ANCHOR] an SBL sign verse inside the span, per pmarks_Rev.json (EXTRACTED)",
        "rp:Rev.6.14 [QUOTE] the departure verse with its plural verb and pronoun, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.6.15 [QUOTE] a new subject at the head of the verse with no formula, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.6.16 [QUOTE] the speech of the kings is introduced, in Rev_rp.txt (EXTRACTED)"],
    7: ["rp:Rev.7.2 [ANCHOR] a vision formula that stays row-internal under limit (a) of book_strategy_Rev.md (EXTRACTED)",
        "rp:Rev.7.3 [QUOTE] the command to wait for the sealing, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.4 [QUOTE] the count of the sealed is heard, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.5 [ANCHOR] the tribe list starts here, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.6 [ANCHOR] a verse of three tribe items, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.7 [ANCHOR] three more tribe items, in Rev_rp.txt (EXTRACTED)"],
    8: ["rp:Rev.7.10 [QUOTE] the multitude's loud cry, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.11 [QUOTE] the angels enter as a new subject, in Rev_rp.txt (EXTRACTED)"],
    9: ["rp:Rev.7.14 [QUOTE] the seer replies and the elder speaks again, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.15 [QUOTE] a link back to the elder's words before it, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.16 [QUOTE] verbs I read as future, cited for the rival (INFERRED)"],
    11: ["rp:Rev.8.3 [QUOTE] another angel comes to the altar, in Rev_rp.txt (EXTRACTED)",
         "rp:Rev.8.4 [QUOTE] the setting phrase of 8:2 returns, in Rev_rp.txt (EXTRACTED)"],
}


def row(n, span, parent'''
a = "def row(n, span, parent"
assert s.count(a) == 1
s = s.replace(a, EXTRA)
a = '"span": span, "boundary_rationale": " ".join(rat), "boundary_evidence_refs": refs,'
assert s.count(a) == 1
s = s.replace(a, '"span": span, "boundary_rationale": " ".join(rat), "boundary_evidence_refs": refs + EXTRA.get(n, []),')
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
