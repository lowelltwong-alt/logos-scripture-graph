import json, re
P = json.load(open("packets.json", encoding="utf-8"))
g = lambda t: re.sub(r"\s*\((?:EXTRACTED|MEASURED|REPORTED|INFERRED|ASSUMED)[^)]*\)", "", str(t))
print("5:11 RULING", g(P["W3-003"]["rulings"][0]["reason"])[600:]); 
for u, a, b in (("W3-002", 400, 1500), ("W4-011", 500, 1500), ("W6-003", 0, 700), ("W4-009", 500, 1100)): print("\n" + u, g(P[u]["row"]["boundary_rationale"])[a:b])
for u in ("W4-011", "W4-010", "W3-002", "W7-015"): print("\nALT " + u, g(P[u]["row"]["strongest_rejected_alternative"])[250:900])
for u in ("W7-002", "W8-012", "W8-010"):
    for s in P[u]["seams"][:1]: print("\nSEAM", u, s["at"], {k: g(v)[:420] for k, v in s.items() if k.startswith("case")})
