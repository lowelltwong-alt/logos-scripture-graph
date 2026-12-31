import json, re, sys
L = lambda p: {json.loads(l)["decision_id"][-3:]: json.loads(l) for l in open(p, encoding="utf-8") if l.strip()}
A, B = L("Luke/review/r1/reviewed_rows.jsonl"), L(sys.argv[1]); want = sys.argv[2].split(",")
def S(v): return [q for s in ([v] if isinstance(v, str) else [str(x) for x in v] if isinstance(v, list) else [str(v)]) for q in re.split(r"(?<=[.;])\s+(?=[A-ZΑ-Ω\"0-9])", s)]
for i in want:
    for k in B[i]:
        if A.get(i, {}).get(k) == B[i][k] or k in ("chunk_index_in_book", "wj_or_red_letter_considered"): continue
        a, b = S(A.get(i, {}).get(k, "")), S(B[i][k]); print(i, k[:22]); [print("   -", x[:300]) for x in a if x not in b]; [print("   +", x[:420]) for x in b if x not in a]
