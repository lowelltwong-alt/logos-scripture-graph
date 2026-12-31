import json
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W3\work"
rows = [json.loads(l) for l in open(OUT + r"\W3_rows.jsonl", encoding="utf-8").read().splitlines() if l.strip()]
R = {r["decision_id"]: r for r in rows}
BR, SRA, DN, REFS = "boundary_rationale", "strongest_rejected_alternative", "device_notes", "boundary_evidence_refs"
spec = [
 ("s01", "W3-001", "span", None, None),
 ("s02", "W3-002", "span", None, None),
 ("s03", "W3-001", DN, "its words, ", "(INFERRED)."),
 ("s04", "W3-001", BR, "Close, far side (4:9):", "from Rev_rp.txt"),
 ("s05", "W3-001", REFS, 4, None),
 ("s06", "W3-001", REFS, 7, None),
 ("s07", "W3-001", REFS, 9, None),
 ("s08", "W3-001", SRA, "Against it: the speech of 4:8 ends there", "from Rev_rp.txt."),
 ("s09", "W3-001", SRA, "A second rival, 4:1 as a row alone, is rejected because", "(INFERRED)"),
 ("s10", "W3-001", SRA, "Such a row would hold the whole of chapter 4", "(INFERRED)."),
 ("s11", "W3-002", BR, "Onset, near side (4:9):", "from Rev_rp.txt."),
 ("s12", "W3-002", BR, "Close, far side (5:1):", "Rev_rp.txt."),
 ("s13", "W3-002", BR, "Under §6 of book_strategy_Rev.md a hymn", "(EXTRACTED)."),
 ("s14", "W3-002", SRA, "and §6 of book_strategy_Rev.md lets", "(EXTRACTED)."),
 ("s15", "W3-002", SRA, "which a row never does under book_strategy_Rev.md §5 (EXTRACTED)", ""),
 ("s16", "W3-002", BR, "so a new speech begins with its introduction at 4:9 (INFERRED)", ""),
 ("s17", "W3-003", REFS, 7, None),
 ("s18", "W3-003", REFS, 8, None),
 ("s19", "W3-003", REFS, 11, None),
 ("s20", "W3-003", DN, "RP has a 3pl object pronoun", "argue from the third person."),
 ("s21", "W3-004", BR, "The elders then act with narrative verbs,", "Rev_sbl.txt."),
 ("s22", "W3-004", REFS, 7, None),
 ("s23", "W3-004", SRA, "Such a row would hold the whole of chapter 5", "(INFERRED)."),
 ("s24", "W3-004", SRA, "Against it: 5:11 carries two families", "(EXTRACTED)."),
 ("s25", "W3-001", SRA, "a reading of tense, since no morphology layer is staged (INFERRED).", ""),
 ("s26", "W3-001", DN, "SBLGNT prints no sign in that verse", ""),
 ("s27", "W3-001", BR, "the voice is one heard before,", ""),
 ("s28", "W3-004", SRA, "name the Lamb who took the scroll before them", ""),
 ("s29", "W3-003", DN, "since the Lamb speaks no words in 5:6-5:10", ""),
]
out = []
for tag, rid, field, a, b in spec:
    v = R[rid][field]
    if a is None:
        t = v
    elif isinstance(a, int):
        t = v[a]
    else:
        i = v.index(a)
        j = v.index(b, i + len(a)) + len(b) if b else i + len(a)
        t = v[i:j]
    out.append({"tag": tag, "row_id": rid, "field": field, "text": t})
    print(tag, rid, field, len(t), ascii(t[:38]), "...", ascii(t[-30:]))
with open(OUT + r"\spans.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(out, f, ensure_ascii=False, indent=0)
