import json, re, sys
D = json.load(open(sys.argv[1], encoding="utf-8")); kind, a, b = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
cl = lambda s: re.sub(r"\s*\((?:EXTRACTED|MEASURED|REPORTED|INFERRED|ASSUMED|RP|WEB|SBLGNT)\)|\b(?:rp|web|sbl):Luke\.", "", s)
X = [o for o in D if {"g": bool(o["g"]) and not o["greek"], "gk": bool(o["greek"]), "n": not o["g"] and not o["greek"]}[kind]]
f = lambda L: "%d[%s]" % (len(L), " ".join(L) if len(L) <= 9 else " ".join(L[:9]) + " .."); print(len(X))
for i, o in enumerate(X[a:b], a):
    print("%d) %s %s %s: %s" % (i, o["id"], o["span"].replace(".", ":").replace("-", "–"), o["field"][:6], cl(o["s"])[:420]))
    for g, v in o["g"].items(): print("    ", g, "RP", f(v["rp"]), "SBL", f(v["sbl"]) if v["sbl"] != v["rp"] else "=")
    for g, v in o["greek"].items():
        if v: print("    ", g[:50], "| form RP", f(v["rp"]["form"]), "SBL", f(v["sbl"]["form"]), "| any form RP", f(v["rp"]["any_form"]), "SBL", f(v["sbl"]["any_form"]) if v["sbl"]["any_form"] != v["rp"]["any_form"] else "=")
