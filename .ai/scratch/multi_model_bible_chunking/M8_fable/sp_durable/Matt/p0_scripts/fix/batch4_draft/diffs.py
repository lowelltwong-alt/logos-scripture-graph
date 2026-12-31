import json, re, sys, unicodedata as U
B = sys.argv[1]; R = {json.loads(l)["decision_id"][-3:]: json.loads(l) for l in open(sys.argv[2], encoding="utf-8")}
def rd(n): return {tuple(map(int, l.split("\t")[0].split(".")[1:])): l.rstrip("\n").split("\t", 1)[1] for l in open(B + "/" + n, encoding="utf-8") if l.startswith("Matt.") and "\t" in l}
rp, sb = rd("Matt_rp.txt"), rd("Matt_sbl.txt"); w = lambda t: [U.normalize("NFC", x).lower() for x in re.sub(r"[^\w\s]", " ", re.sub("[ʼ’']", "", t)).split()]
def df(v):
    a, b = w(rp.get(v, "")), w(sb.get(v, "")); import difflib; return [(" ".join(a[i:j]), " ".join(b[k:l])) for o, i, j, k, l in difflib.SequenceMatcher(None, a, b, False).get_opcodes() if o != "equal"]
for v in ((26, 17), (26, 66), (26, 67), (27, 6)): print(v, df(v))
S = lambda a, b: [(c, x) for c, x in sorted(rp) if a <= (c, x) <= b]
for k in sorted(R):
    for f, v in R[k].items():
        t = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
        for m in re.finditer(r"(?:wording |text )?(?:differs|differ) from RP at ((?:\d+:\d+(?:, | and )?)+)", t):
            got = {tuple(map(int, x.split(":"))) for x in re.findall(r"\d+:\d+", m.group(1))}; p = [tuple(map(int, x)) for x in re.findall(r"Matt\.(\d+)\.(\d+)", R[k]["span"])]; real = {x for x in S(p[0], p[-1]) if df(x)}
            print(k, f, "ok" if got == real else ("said not real", sorted(got - real), "real not said", [(x, df(x)) for x in sorted(real - got)]))
