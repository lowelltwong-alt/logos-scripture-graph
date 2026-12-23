import collections, sys
src = open(sys.argv[1] + "/editions.py", encoding="utf-8").read().split("R = [json")[0]; exec(src)
for a in sys.argv[2:]:
    v = cv(a); A, Z = T["rp"].get(v, "").split(), T["sbl"].get(v, "").split(); x, y = collections.Counter(A), collections.Counter(Z)
    print(a, "RP only:", " ".join((x - y).elements()) or "-", "| SBL only:", " ".join((y - x).elements()) or "-", "| same order" if [w for w in A if w in y] == [w for w in Z if w in x] else "| ORDER differs", "" if v in W["sbl"] else "NOT IN SBLGNT")
