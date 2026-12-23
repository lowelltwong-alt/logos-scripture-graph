"""Test each statement about where or how often a word stands against the word data of both editions.
usage: test.py WORDS_DIR ROWS CAND.json OUT.json"""
import collections, glob, json, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
sk = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower().replace("ς", "σ")) if c.isalpha() and c != "ʼ")  # noqa: E731
cv = lambda r: tuple(int(x) for x in r.replace(".", ":").split(":")[-2:])  # noqa: E731
D = {"rp": {}, "sbl": {}}; seen = set(); KEYS = collections.defaultdict(set)
for f in sorted(glob.glob(sys.argv[1] + "/P*_words.jsonl")):
    L = open(f, encoding="utf-8").read().split("\n"); h = json.loads(L[0])
    for x in L[1:1 + h["counts"]["words"]]:
        r = json.loads(x)
        if r["id"] in seen: continue
        seen.add(r["id"]); v = cv(r["ref"]); g = r.get("lexeme_keys") or r.get("contested_keys") or (r.get("strongs") or {}).get("value") or []
        D[r["witness"]].setdefault(v, []).append((r["index"], sk(r["token"]), tuple(g)))
for w in D:
    for v in D[w]: D[w][v] = [(t, g) for _, t, g in sorted(D[w][v])]
VS = sorted(set(D["rp"]) | set(D["sbl"])); occ = {w: collections.defaultdict(list) for w in D}
for w in D:
    for v in sorted(D[w]):
        for t, g in D[w][v]:
            for k in g: occ[w][k].append(v)
SPAN = {}
for x in open(sys.argv[2], encoding="utf-8"):
    if x.strip(): r = json.loads(x); a = [cv(p) for p in r["span"].split("-")]; SPAN[r["decision_id"]] = [v for v in VS if a[0] <= v <= a[-1]]
NUM = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen".split())}; NUM.update(once=1, twice=2, thrice=3)
GK = r"[Ͱ-Ͽἀ-῿]"
def refs(q):
    S, R = [], []
    for m in re.finditer(r"(?<![\d.])(\d{1,2})[:.](\d{1,3})(?:-(?:(\d{1,2})[:.])?(\d{1,3}))?(?![\d])", q):
        a = (int(m[1]), int(m[2]))
        if m[4]: b = (int(m[3] or m[1]), int(m[4])); R.append([v for v in VS if a <= v <= b])
        else: S.append(a)
    return S, R
def phrase(w, q):
    p = [sk(x) for x in q.split() if sk(x)]; out = []
    flat = [(v, t) for v in sorted(D[w]) for t, _ in D[w][v]]; tt = [t for _, t in flat]
    for i in range(len(tt) - len(p) + 1):
        if tt[i:i + len(p)] == p: out.append(flat[i][0])
    return out
C = json.load(open(sys.argv[3], encoding="utf-8")); n = collections.Counter(); fmt = lambda V: " ".join("%d:%d%s" % (*v, "x%d" % c if c > 1 else "") for v, c in sorted(collections.Counter(V).items())[:26])  # noqa: E731
for o in C:
    q = re.sub(r"\((?:MEASURED|EXTRACTED|INFERRED|REPORTED)[^)]*\)", "", o["s"]); k = o["k"]
    if k in ("signs (done)", "paragraphs, footnotes", "cue family"): continue
    single, rng = refs(q); G = sorted(set(re.findall(r"\bG\d{4}\b", q))); how = "number"; words = []
    gq = [x.strip(" ,.;·") for x in re.findall(r"(?:" + GK + r"|[⸀⸁⸂⸃])(?:[^A-Za-z\"“”()\[\]]*(?:" + GK + r"|[⸀⸁⸂⸃’ʼ]))?", q)]; gq = [x for x in gq if sk(x)]
    if G: words = [("G", g) for g in G]
    elif gq: words = [("P", x) for x in dict.fromkeys(gq)]; how = "Greek quoted"
    else:
        how = "worked out"; need = [v for v in single]
        if len(need) >= 1:
            c = None
            for v in need:
                s = {g for w in D for _, gs in D[w].get(v, []) for g in gs}; c = s if c is None else c & s
            sp = {g for w in D for v in SPAN[o["row"]] for _, gs in D[w].get(v, []) for g in gs}
            words = [("G", g) for g in sorted(c or []) if len(occ["rp"][g]) <= 45 and (g in sp or len(need) > 1)]
    L = []
    for t, x in words:
        a, b = (occ["rp"][x], occ["sbl"][x]) if t == "G" else (phrase("rp", x), phrase("sbl", x)); L.append((x, a, b))
    f = []; held = {v for _, a, b in L for v in a + b}
    if how != "worked out":
        miss = [v for v in single if v not in held]
        if miss: f.append("cited but not holding it: " + fmt(miss))
    elif len(single) > 1 and not words: f.append("no shared word found")
    cnt = [(m[0], NUM.get(m[1].lower(), int(m[1]) if m[1].isdigit() else None)) for m in re.finditer(r"\b(\d+|%s)\b(?= (?:\w+ ){0,3}(?:times|places|verses|occurrences|uses|hits|instances|tokens)\b)" % "|".join(NUM), q, re.I)] + [(m[0], NUM[m[1].lower()]) for m in re.finditer(r"\b(once|twice|thrice)\b", q, re.I)]
    scopes = [None, SPAN[o["row"]]] + rng
    for txt, m in cnt:
        ok = any(m in (sum(v in s if s else True for v in V), len({v for v in V if not s or v in s})) for _, a, b in L for V in (a, b) for s in scopes) or m in (len(set(single)), len(single))
        if not ok: f.append("count %s not found" % txt)
    if re.search(r"(?i)\b(only|alone|nowhere|no other|sole)\b", q) and L:
        ok = any(set(V) <= set(single) | set(SPAN[o["row"]]) | {v for s in rng for v in s} for _, a, b in L for V in (a, b) if V)
        if not ok: f.append("said to be only here, stands elsewhere")
    o["how"], o["flags"], o["words"] = how, f, [(x, len(a), fmt(a), len(b), fmt(b)) for x, a, b in L]; n[(k, how, "FLAG" if f else "ok")] += 1
json.dump(C, open(sys.argv[4], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for z, c in sorted(n.items()): print(c, z)
