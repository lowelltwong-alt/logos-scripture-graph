import json, re, sys, difflib
sys.stdout.reconfigure(encoding="utf-8"); z = lambda s: re.sub(r"\s*\((INFERRED|EXTRACTED|MEASURED|REPORTED|ASSUMED)[^)]*\)", "", s); T = lambda v: v if isinstance(v, str) else "\n".join(map(str, v)) if isinstance(v, list) else str(v)
B = {r["decision_id"]: r for r in map(json.loads, open("Mark/review/r1/reviewed_rows.jsonl", encoding="utf-8"))}; A = [json.loads(l) for l in open("Mark/review/r1/fix_out/rows_fixed.jsonl", encoding="utf-8")]
sp = lambda s: re.split(r"(?<=[.;:?!])\s+(?=[A-Z0-9])", s); tot = 0
for r in A:
    b = B.get(r["decision_id"])
    if not b or r["decision_id"] in ("W8-001", "W9-007"): continue
    for f in r:
        if f in ("chunk_index_in_book",) or r[f] == b[f]: continue
        x, y = sp(T(b[f])), sp(T(r[f])); out = [s for s in x if s not in y]; new = [s for s in y if s not in x]
        if f == "greek_lexical_evidence" or not (isinstance(r[f], (str, list))) or "lexical" in f or "word" in f: print("*", r["decision_id"], f, "changed", len(T(r[f])) - len(T(b[f]))); continue
        tot += 1; print("#", r["decision_id"], f[:22]); [print("  -", z(s)[:int(sys.argv[1])]) for s in out]; [print("  +", s[:int(sys.argv[2])]) for s in new]
print(tot)
