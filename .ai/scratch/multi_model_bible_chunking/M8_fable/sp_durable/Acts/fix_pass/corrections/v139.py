import sys, unicodedata; sys.path.insert(0, "Acts/tools"); import acts_lib
W = acts_lib.load_witnesses(); st = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c))
keys = {k: {tuple(int(n) for n in __import__("re").findall(r"\d+", str(q))[-2:]): q for q in W[k]} for k in ("rp", "sbl")}; print(str(next(iter(W["rp"]))))
for v in range(9, 19):
    hit = {k: [w for w in st(W[k][keys[k][(26, v)]]).split() if "διωκ" in w or "διωξ" in w or "διωχ" in w] for k in ("rp", "sbl")}
    if any(hit.values()): print(v, hit)
