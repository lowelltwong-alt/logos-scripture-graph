"""K1C probe (read-only): (a) K1 claim ids by toolkit line; (b) readiness-record paths about connections/lenses;
(c) spelled numerals in TOOLKIT.md with short context."""
import json, os, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
K = os.path.join(SP, "Acts", "toolkit_review", "k1_e1")
TK = open(os.path.join(SP, "Acts", "tools", "TOOLKIT.md"), encoding="utf-8").read().split("\n")
cl = json.load(open(os.path.join(K, "k1_measured.json"), encoding="utf-8"))["claims"]
sj = json.load(open(os.path.join(K, "k1_strategy.json"), encoding="utf-8"))
cl += sj["claims"]
byl = {}
for c in cl:
    byl.setdefault(c["line"], []).append(c["id"])
print("K1 claims", len(cl), "| lines:", "; ".join("L%s:%s" % (k, ",".join(v)) for k, v in sorted(byl.items())))
print("K1 provenance_measures keys:", list(sj.get("provenance_measures", {}).keys()))
R = json.load(open(os.path.join(SP, "Acts", "acts_start_readiness.v1.json"), encoding="utf-8"))
print("READINESS top keys:", list(R.keys()) if isinstance(R, dict) else type(R).__name__)
def walk(o, path):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, path + [str(k)])
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk(v, path + [str(i)])
    else:
        yield path, o
n = 0
for path, v in walk(R, []):
    ps = "/".join(path)
    if re.search(r"(?i)connect|lens|score|cross", ps) or (isinstance(v, str) and re.search(r"(?i)connection", v)):
        n += 1
        if n <= 30:
            print("R:", ps, "=", json.dumps(v, ensure_ascii=False)[:160])
print("readiness hits", n)
W = r"\b(zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|hundred|thousand|twice|thrice|double|triple|single)\b"
m_all = []
for i, s in enumerate(TK, 1):
    for m in re.finditer(W, s, re.I):
        m_all.append((i, m.group(0), s[max(0, m.start() - 38):m.end() + 30].replace("|", "/")))
print("SPELLED", len(m_all))
for i, w, c in m_all:
    print("L%d %s :: %s" % (i, w, c))
