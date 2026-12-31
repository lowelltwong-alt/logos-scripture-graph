p = "gen_w8.py"; s = open(p, encoding="utf-8").read()
add = r'''
# mirrored refs entries: every in-window verse the prose argues or quotes gets a role-tokened entry (refs_mirror)
EXTRA = {
    1: ["web:Rev.17.2 [ANCHOR] the second verse of the invitation, which the main rival splits away (INFERRED)",
        "rp:Rev.17.4 [ANCHOR] the woman's attire, inside the one showing that the harlot stem binds per m_w8.py (MEASURED)",
        "rp:Rev.17.5 [ANCHOR] the name written on the woman, still inside the same showing (INFERRED)"],
    2: [f"rp:Rev.17.8 [QUOTE] {g(17, 8, 0, 4)} begins the account of what was seen (INFERRED)",
        f"rp:Rev.17.9 [QUOTE] {g(17, 9, 0, 6)} a call for insight inside the row (INFERRED)",
        "rp:Rev.17.12 [ANCHOR] the relative clause of seeing recurs here per m_w8.py (MEASURED)",
        f"rp:Rev.17.10 [DISCLOSURE-note] RP opens the verse with {g(17, 10, 0, 4)} where SBLGNT ends its preceding verse, per Rev_sbl.txt (EXTRACTED)",
        "sbl:Rev.17.11 [DISCLOSURE-note] SBLGNT prints a sign in this verse per pmarks_Rev.json (EXTRACTED)",
        "sbl:Rev.17.13 [DISCLOSURE-note] a sign verse on the SBLGNT face per pmarks_Rev.json (EXTRACTED)"],
    3: [f"rp:Rev.17.16 [QUOTE] {g(17, 16, 0, 9)} returns to the horns and the beast (INFERRED)",
        "rp:Rev.17.14 [ANCHOR] the verse before the row, where the account of the horns ends (INFERRED)",
        "rp:Rev.17.7-Rev.17.14 [ANCHOR] the explanation that the main rival joins to this row (INFERRED)",
        f"sbl:Rev.17.17 [DISCLOSURE-note] SBLGNT reads {g(17, 17, 23, 29, 'sbl')} per Rev_sbl.txt (EXTRACTED)"],
    4: [f"rp:Rev.18.2 [QUOTE] {g(18, 2, 0, 9)} the descending angel's cry (INFERRED)"],
    5: [f"rp:Rev.18.6 [QUOTE] {g(18, 6, 0, 6)} the turn to new addressees (INFERRED)",
        f"rp:Rev.18.7 [QUOTE] {g(18, 7, 11, 20)} the city's boast as the voice quotes it (INFERRED)",
        "rp:Rev.18.5 [ANCHOR] where the narrower rival would end its first row (INFERRED)"],
    7: [f"rp:Rev.18.14 [QUOTE] {g(18, 14, 8, 11)} the turn to the city in the second person (INFERRED)",
        f"rp:Rev.18.15 [QUOTE] {g(18, 15, 7, 10)} the traders keep their distance (INFERRED)",
        "web:Rev.18.12-Rev.18.13 [ANCHOR] the list of goods inside the lament (INFERRED)",
        "sbl:Rev.18.12 [DISCLOSURE-note] SBLGNT prints a sign in this verse per pmarks_Rev.json (EXTRACTED)",
        "sbl:Rev.18.13 [DISCLOSURE-note] a sign verse on the SBLGNT face per pmarks_Rev.json (EXTRACTED)"],
    8: [f"rp:Rev.18.18 [QUOTE] {g(18, 18, 9, 15)} the seafarers' question (INFERRED)",
        f"rp:Rev.18.19 [QUOTE] {g(18, 19, 14, 20)} the third refrain, WOE in rev_device_inventory.json (EXTRACTED)"],
    9: [f"rp:Rev.18.22 [QUOTE] {g(18, 22, 9, 15)} the repeated negated future (INFERRED)",
        "rp:Rev.18.23 [ANCHOR] the earlier of the two possible endings of the saying (INFERRED)"],
    10: [f"rp:Rev.19.2 [QUOTE] {g(19, 2, 7, 13)} the ground of the acclamation (INFERRED)",
         f"rp:Rev.19.3 [QUOTE] {g(19, 3, 0, 4)} the second cry, ALLELUIA in rev_device_inventory.json (EXTRACTED)"],
    11: [f"rp:Rev.19.6 [QUOTE] {g(19, 6, 0, 6)} the answering hearing, AUDITION in rev_device_inventory.json (EXTRACTED)",
         f"rp:Rev.19.7 [QUOTE] {g(19, 7, 8, 14)} the ground of the hymn (INFERRED)"],
}
for k_, v_ in EXTRA.items():
    rows[k_ - 1]["boundary_evidence_refs"].extend(v_)

assert len(rows) == 12'''
assert s.count("\nassert len(rows) == 12") == 1
s = s.replace("\nassert len(rows) == 12", add, 1)
open(p, "w", encoding="utf-8", newline="\n").write(s); print("ok")
