import os, sys
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_final.py")
s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit("patch anchor count %d for %r" % (s.count(a), a[:50]))
    s = s.replace(a, b)
rep('TOKEN = " (rp:Rev.1.1) "\n', 'CNT = [0]\ndef TOK():\n    CNT[0] += 1; n = CNT[0]; w = ""\n    while n: w = chr(97 + n % 26) + w; n //= 26\n    return " zq" + w + "x "\ndef sub(v, lits):\n    for lit in lits:\n        parts = v.split(lit); v = parts[0]\n        for q in parts[1:]: v += TOK() + q\n    return v\n')
rep('            for lit in G["exempt_literals"] + G["file_names"]: v = v.replace(lit, TOKEN)\n', '            v = sub(v, G["exempt_literals"] + G["file_names"])\n')
rep('            for lit in G["file_names"]: v = v.replace(lit, TOKEN)\n', '            v = sub(v, G["file_names"])\n')
rep("replaced by a reference token", "each replaced by a filler word used once, so that no run can cross it", 2)
rep('print("greek", deliv', 'def grams(n): return {g["gram"] for g in (reps[n][0].get("ngram7") or {}).get("offending_7grams", [])}\nprint("runs in patched not in base:", sorted(grams("t_patched.jsonl") - grams("t_base.jsonl")), "| in base not in patched:", sorted(grams("t_base.jsonl") - grams("t_patched.jsonl")))\nprint("runs left with names as breaks (base):", len(grams("t_names_base.jsonl")), "| left after exemptions:", sorted(grams("t_exempt.jsonl")))\nfor k in changed_members:\n    a, b = reps["t_base.jsonl"][0].get(k), reps["t_patched.jsonl"][0].get(k)\n    if isinstance(a, dict) and isinstance(b, dict):\n        print("  ", k, {x: (len(a[x]) if isinstance(a[x], list) else a[x], len(b.get(x)) if isinstance(b.get(x), list) else b.get(x)) for x in a if json.dumps(a[x], sort_keys=True) != json.dumps(b.get(x), sort_keys=True) and not isinstance(a[x], dict)})\nprint("greek", deliv')
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched build_final.py")
