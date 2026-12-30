import glob, json
for r in "FS":
    C, U = {}, {}
    for f in sorted(glob.glob("Mark/review/r1/reader_%s/S*.json" % r)):
        d = json.load(open(f, encoding="utf-8")); n = f[-7:-5]
        for s in d["seams"]: C.setdefault(s, []).append(n)
        for s in d["unsure"]: U.setdefault(s, []).append(n)
    print(r, "cut and also unsure:", [s for s in U if s in C]); print(r, "unsure only:", [s for s in U if s not in C])
