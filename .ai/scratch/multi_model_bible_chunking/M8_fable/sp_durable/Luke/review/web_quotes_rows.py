"""Every WEB quotation in the named rows, against Luke_web_clean.txt read verse by verse on LF bytes: the exact text at the cited verse, and, apart from that, the text with spaces and curly single quotes evened. Also lists every web: reference that carries no quotation, and every curly quotation near a web: reference that neither form caught.
usage, from SP: web_quotes_rows.py ROWS OUT ID [ID ...]"""
import hashlib, json, re, sys
from pathlib import Path
b = Path("Luke/Luke_web_clean.txt").read_bytes(); assert b.count(b"\r") == 0, "the WEB file has CR bytes"; W, ch, vs = {}, None, None
for l in b.decode("utf-8").split("\n"):
    m, n = re.match(r"===== LUKE (\d+) =====", l), re.match(r"\[v\] (\d+) ?(.*)", l)
    if m: ch, vs = int(m[1]), None
    elif n: vs = int(n[1]); W[ch, vs] = n[2].strip()
    elif vs and l.strip() and l.strip() != "\u00b6": W[ch, vs] = (W[ch, vs] + " " + re.sub(r"^\s*\|\S+\s*", "", l).strip()).strip()
assert len(W) in (1150, 1151), len(W)
R = {r["decision_id"]: r for r in map(json.loads, filter(str.strip, Path(sys.argv[1]).read_text(encoding="utf-8").split("\n")))}; ev = lambda s: re.sub(r"\s+", " ", s.translate({0x2018: 39, 0x2019: 39})).strip(); o, refs, loose = [], [], []  # noqa: E731
for ID in sys.argv[3:]:
    for f, v in R[ID].items():
        s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False); got = []
        for m in re.finditer(r"“([^”]+)” \(WEB\) \[web:Luke\.(\d+)\.(\d+)\]", s): got.append((m.start(), m.end(), m[1], m[2], m[3]))
        for m in re.finditer(r"web:Luke\.(\d+)\.(\d+) “([^”]+)”", s): got.append((m.start(), m.end(), m[3], m[1], m[2]))
        for a, z, q, c, w in got: t = W[int(c), int(w)]; o.append({"decision_id": ID, "field": f, "at": "%s:%s" % (c, w), "quotation": q, "exact": q in t, "evened": ev(q) in ev(t), "verse_text": t})
        for m in re.finditer(r"web:Luke\.[\d.]+(?:-Luke\.[\d.]+)?", s):
            if not any(a <= m.start() < z for a, z, *_ in got): refs.append({"decision_id": ID, "field": f, "ref": m[0], "context": s[m.start(): m.start() + 90]})
        for m in re.finditer(r"“([^”]+)”", s):
            if not any(a <= m.start() < z for a, z, *_ in got) and "web:" in s[max(0, m.start() - 60): m.end() + 60]: loose.append({"decision_id": ID, "field": f, "quotation": m[1], "context": s[max(0, m.start() - 60): m.end() + 30]})
res = {"schema": "m8_luke_web_quotes_rows.v1", "rows_sha256": hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest(), "web_file_sha256": hashlib.sha256(b).hexdigest(), "rows": sys.argv[3:], "quotations": o, "references_without_quotation": refs, "quotations_near_a_reference_not_caught": loose, "all_exact": all(x["exact"] for x in o)}
Path(sys.argv[2]).open("xb").write((json.dumps(res, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(len(o), "quotations:", sum(x["exact"] for x in o), "exact,", sum(x["evened"] for x in o), "evened |", len(refs), "references without quotation |", len(loose), "near a reference not caught")
for x in o: print(" ", x["decision_id"][-3:], x["at"], "exact" if x["exact"] else ("EVENED ONLY" if x["evened"] else "NOT FOUND"), "|", x["quotation"][:60])
for x in loose: print("  NOT CAUGHT", x["decision_id"][-3:], "|", x["context"][:150])
