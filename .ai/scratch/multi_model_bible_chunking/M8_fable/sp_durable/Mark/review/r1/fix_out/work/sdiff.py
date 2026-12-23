import json, re, difflib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Mark" + "\\"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\fix" + "\\"
load = lambda p: [json.loads(x) for x in open(p, encoding="utf-8", newline="").read().split("\n") if x]
b = {r["decision_id"]: r for r in load(SP + r"review\r1\reviewed_rows.jsonl")}
for r in load(OUT + "rows_fixed.jsonl"):
    k = r["decision_id"]
    if k in ("W8-001", "W9-007", "W9-014"): continue
    for f in r:
        if f == "chunk_index_in_book" or r[f] == b[k][f]: continue
        if f == "strong_or_hebrew_tags_used": continue
        x, y = b[k][f], r[f]
        if isinstance(x, str): x, y = [re.split(r"(?<=\)\.) ", s) for s in (x, y)]
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if op != "equal": print("%s %s\n  > %s" % (k, f, " ".join(y[max(0, j1 - 0):j2 + 1])))
