"""attrib.v2.py from attrib.py. v1 left places with no decision id in them unplaced and misread pointers naming two files. v2:
 - a place also belongs to the decisions whose final span overlaps any span-shaped field of an object above it ('span', RULING 'division' lists), and to the decision that
   holds, or ends just before, a verse in an 'at' or 'ref' field (an edge);
 - a copy that is wholly a file path is class PATH (the path is checked to exist), and one that stands inside a template literal of the generator or checks is TEMPLATE_TEXT;
 - a pointer 'confirm/Cn/Xnn.json[ and ...], c:v[, c:v...]' is checked verse by verse against the passages of all the files it names, allowing one verse either side (an edge).
usage: mk_attrib_v2.py V1.py OUT.py (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(a, b):
    global t; assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
rep('''    if "from" in d and "to" in d''', '''    for k, x in d.items():
        for sp in ([x] if isinstance(x, str) else x if isinstance(x, list) and all(isinstance(y, str) for y in x) else []):
            m = re.fullmatch(r"Matt\\.(\\d+)\\.(\\d+)-Matt\\.(\\d+)\\.(\\d+)", sp)
            if m: s |= by_range("%s:%s" % m.group(1, 2), "%s:%s" % m.group(3, 4))
        if k in ("at", "ref") and isinstance(x, str) and re.fullmatch(r"\\d+:\\d+", x) and vo(x) is not None:
            w = vo(x); s |= {u for u, (a, b) in SPAN.items() if a <= w <= b or b == w - 1}
    if "from" in d and "to" in d''')
rep('''        if u is None: cl = "NOT_ONE_DECISION"''', '''        if re.fullmatch(r"[\\w./-]+", txt) and "/" in txt: cl = "PATH" if any(Path(r).exists() or any(Path(r).parent.glob(Path(r).name + "*")) for r in (txt, "Matt/" + txt, "Matt/" + txt.split("Matt/", 1)[-1])) else "PATH_MISSING"
        elif any(txt in s for s in LIT): cl = "TEMPLATE_TEXT"
        elif u is None: cl = "NOT_ONE_DECISION"''')
rep('''fz = {v["path"]''', '''L0 = json.loads(Path(sys.argv[4]).read_text(encoding="utf-8")); LIT = L0 if isinstance(L0, list) else next(x for x in L0.values() if isinstance(x, list))
LIT = [x if isinstance(x, str) else x.get("text", "") for x in LIT]
fz = {v["path"]''')
rep('''PT = re.compile(r"Matt/review/r1/confirm/(C\\d+/[AE]\\d+)\\.json, (\\d+:\\d+)"); ptr = []''', '''PT = re.compile(r"((?:Matt/review/r1/confirm/C\\d+/[AE]\\d+\\.json(?:, | and )?)+)((?:,? ?\\d+:\\d+)+)"); ptr = []''')
rep('''        d = json.loads(Path("Matt/review/r1/confirm/%s.json" % m.group(1)).read_text(encoding="utf-8")); w = vo(m.group(2)); ok = False
        for g in d.get("passages", []): ok |= vo(g["from"]) <= w <= vo(g["to"])
        if not d.get("passages"): ok = m.group(2) in json.dumps(d, ensure_ascii=False)
        ptr.append({"path": p, "pointer": m.group(0), "verse_in_file": ok})''', '''        fs = re.findall(r"Matt/review/r1/confirm/C\\d+/[AE]\\d+\\.json", m.group(1)); ds = [json.loads(Path(f).read_text(encoding="utf-8")) for f in fs]
        bad = []
        for cv in re.findall(r"\\d+:\\d+", m.group(2)):
            w = vo(cv); ok = any(vo(g["from"]) - 1 <= w <= vo(g["to"]) + 1 for d in ds for g in d.get("passages", [])) or any(not d.get("passages") and cv in json.dumps(d, ensure_ascii=False) for d in ds)
            if not ok: bad.append(cv)
        ptr.append({"path": p, "pointer": m.group(0), "files": fs, "verses_not_in_files": bad, "verse_in_file": not bad})''')
rep('"schema": "m8_r205a_attribution.v1", "made_by": "attrib.py"', '"schema": "m8_r205a_attribution.v2", "made_by": "attrib.v2.py", "literals": {"path": sys.argv[4], "sha256": hashlib.sha256(Path(sys.argv[4]).read_bytes()).hexdigest()}')
rep('J, C = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:3]); OUT = sys.argv[3]', 'J, C = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:3]); OUT = sys.argv[3]  # argv[4]: literals file')
t = '"""v2 (mk_attrib_v2.py): spans, edges, PATH, TEMPLATE_TEXT, multi-file pointers. usage (from SP): attrib.v2.py JUDGE.json COVER.json OUT.json LITERALS.json. ' + t[3:]
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
