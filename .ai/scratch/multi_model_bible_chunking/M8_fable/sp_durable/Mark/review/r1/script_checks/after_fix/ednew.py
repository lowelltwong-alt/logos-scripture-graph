import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); a = json.load(open("Mark/review/r1/script_checks/edition_statements.json", encoding="utf-8")); b = json.load(open(sys.argv[1], encoding="utf-8")); print(list(b[0])); T = lambda o: [v for v in o.values() if isinstance(v, str)]
key = lambda o: max(T(o), key=len); old = {key(o) for o in a}; n = 0
z = lambda s: re.sub(r"\s*\((INFERRED|EXTRACTED|MEASURED|REPORTED|ASSUMED)[^)]*\)", "", s)
for o in b:
    if key(o) in old: continue
    n += 1; print(o.get("row"), [v for v in T(o) if v != key(o)][1:4], "|", z(key(o))[:int(sys.argv[2])])
print(n, "new of", len(b), len(a))
