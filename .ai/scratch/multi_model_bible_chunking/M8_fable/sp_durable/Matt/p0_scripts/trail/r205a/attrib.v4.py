"""v4 (mk_attrib_v4.py): assembled template labels, sibling-field ties, edge-space strip. v3 (mk_attrib_v3.py): NEIGHBOR by span adjacency; VERSE_TIE by cited verses (the generator's line-104 rule). v2 (mk_attrib_v2.py): spans, edges, PATH, TEMPLATE_TEXT, multi-file pointers. usage (from SP): attrib.v2.py JUDGE.json COVER.json OUT.json LITERALS.json. R205 A attribution check. A copy proves a worker wrote the words; this asks whether some place holding them belongs to the decision whose entry quotes them.
For every copy in the cover (pieces >= copy_min taken from the pool), every pool string holding the copied text is found, and each such place gets the decisions it belongs
to: ids (M8-Matt-nnn) in its path, in the short fields, short lists and keys of every object above it; story files' 3-digit keys; confirm E files' passages by verse range
against the final (b8) spans. Class of a copy = best over its places: SAME (the quoting decision), NEIGHBOR (decision +-1, the entries' 'row before/after it' wording),
RANGE (between the place's lowest and highest ids), OTHER, NOCTX (no place has any decision). Also: every 'confirm/Cn/Xnn.json, c:v' pointer in a value is checked for the verse
lying in that file's passages (E) or edges/rows (A).  usage (from SP): attrib.py JUDGE.json COVER.json OUT.json (create-only)"""
import collections, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as CM  # noqa: E402
J, C = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:3]); OUT = sys.argv[3]  # argv[4]: literals file
now = CM.leaves(json.loads(Path("Matt/disputes.json").read_text(encoding="utf-8")))[0]
ORDER = {l.split("\t")[0]: i for i, l in enumerate(Path("Matt/Matt_rp.txt").read_text(encoding="utf-8").splitlines()) if l.startswith("Matt.")}
SPAN = {}
for l in Path("Matt/review/r1/rows_fixed.b8.jsonl").read_text(encoding="utf-8").splitlines():
    if l.strip(): d = json.loads(l); a, _, b = d["span"].partition("-"); SPAN[int(d["decision_id"][-3:])] = (ORDER[a], ORDER[b or a])
vo = lambda cv: ORDER.get("Matt.%s.%s" % tuple(cv.split(":")))
def by_range(f, t):
    a, b = vo(f), vo(t)
    return set() if a is None or b is None else {u for u, (x, y) in SPAN.items() if x <= b and a <= y}
ID = re.compile(r"M8-Matt-(\d{3})")
def own(d):
    s = set()
    for k, x in d.items():
        s |= {int(m) for m in ID.findall(k)}
        if isinstance(x, str) and len(x) < 60: s |= {int(m) for m in ID.findall(x)}
        elif isinstance(x, list) and all(isinstance(y, str) and len(y) < 60 for y in x): s |= {int(m) for y in x for m in ID.findall(y)}
    for k, x in d.items():
        for sp in ([x] if isinstance(x, str) else x if isinstance(x, list) and all(isinstance(y, str) for y in x) else []):
            m = re.fullmatch(r"Matt\.(\d+)\.(\d+)-Matt\.(\d+)\.(\d+)", sp)
            if m: s |= by_range("%s:%s" % m.group(1, 2), "%s:%s" % m.group(3, 4))
        if k in ("at", "ref") and isinstance(x, str) and re.fullmatch(r"\d+:\d+", x) and vo(x) is not None:
            w = vo(x); s |= {u for u, (a, b) in SPAN.items() if a <= w <= b or b == w - 1}
    for x in d.values():
        if isinstance(x, str):
            for g in re.findall(r"\b(?:passage|row|entry|decision)s? ((?:\d{3}(?:\s*(?:/|,|and|&)\s*)?)+)", x): s |= {int(n) for n in re.findall(r"\d{3}", g)}
    if "from" in d and "to" in d and isinstance(d["from"], str) and re.fullmatch(r"\d+:\d+", d["from"]) and re.fullmatch(r"\d+:\d+", str(d["to"])): s |= by_range(d["from"], d["to"])
    return s
S = []
VR = lambda v: {w for w in (vo("%s:%s" % x) for x in re.findall(r"(?<![\d:.])(\d{1,2})[:.](\d{1,3})(?![\d])", v)) if w is not None}
def walk(v, at, f, ctx, story, ovs=frozenset()):
    if isinstance(v, str):
        if len(v) >= 40: S.append((f, at, frozenset(ctx | {int(m) for m in ID.findall(at)}), v, frozenset(ovs | VR(v))))
    elif isinstance(v, dict):
        c2 = ctx | own(v); o2 = ovs | {w for x in v.values() if isinstance(x, str) for w in VR(x)}
        for k, x in v.items(): walk(x, f"{at}/{k}", f, c2 | ({int(k)} if story and re.fullmatch(r"\d{3}", k) else set()), story, frozenset(o2))
    elif isinstance(v, list): [walk(x, f"{at}/{i}", f, ctx, story, ovs) for i, x in enumerate(v)]
for f in C["pool_files"]:
    t = Path(f).read_text(encoding="utf-8"); st = "/stories/" in f
    if f.endswith(".jsonl"): [walk(json.loads(l), f"line{i + 1}", f, set(), st) for i, l in enumerate(t.splitlines()) if l.strip()]
    else: walk(json.loads(t), "", f, set(), st)
L0 = json.loads(Path(sys.argv[4]).read_text(encoding="utf-8")); LIT = L0 if isinstance(L0, list) else next(x for x in L0.values() if isinstance(x, list))
LIT = [x if isinstance(x, str) else x.get("text", "") for x in LIT]
LJ = "\x00" + "\x00".join(LIT + ["first", "second", "third", "fourth", "the first", "the second", "the third"]) + "\x00"
def lit_cover(x):
    i = 0
    while i < len(x):
        n = 0
        for L in range(len(x) - i, 2, -1):
            if x[i:i + L] in LJ: n = L; break
        if not n:
            if x[i] in " ,.;:()[]'\"-": n = 1
            else: return False
        i += n
    return True
fz = {v["path"]: v["frozen"] for v in J["values"]}; rows, K = [], collections.Counter()
for v in C["values"]:
    m = re.match(r"M8-Matt-(\d{3})/", v["path"]); u = int(m.group(1)) if m else None; val = now.get(v["path"])
    for x in [x for x in v.get("cover", []) if x[0] == "copy"]:
        txt = val[x[1]:x[1] + x[2]]; pl5 = [(f, at, c, vs) for f, at, c, s, vs in S if txt in s or (txt.strip() != txt and len(txt.strip()) >= 30 and txt.strip() in s)]; pl = [(f, at, c) for f, at, c, vs in pl5]
        adj = (lambda a, b: {w for w, (p, q) in SPAN.items() if q == a - 1 or p == b + 1})(*SPAN[u]) if u in SPAN else set()
        if re.fullmatch(r"[\w./-]+", txt) and "/" in txt: cl = "PATH" if any(Path(r).exists() or any(Path(r).parent.glob(Path(r).name + "*")) for r in (txt, "Matt/" + txt, "Matt/" + txt.split("Matt/", 1)[-1])) else "PATH_MISSING"
        elif any(txt in s for s in LIT) or lit_cover(txt): cl = "TEMPLATE_TEXT"
        elif u is None: cl = "NOT_ONE_DECISION"
        elif any(u in c for f, at, c in pl): cl = "SAME"
        elif any(adj & c for f, at, c in pl): cl = "NEIGHBOR"
        elif u in SPAN and any(SPAN[u][0] - 1 <= w <= SPAN[u][1] + 1 for f, at, c, vs in pl5 for w in vs): cl = "VERSE_TIE"
        elif any(c and min(c) < u < max(c) for f, at, c in pl): cl = "RANGE"
        elif any(c for f, at, c in pl): cl = "OTHER"
        else: cl = "NOCTX"
        K[(cl, fz.get(v["path"]))] += 1
        rows.append({"path": v["path"], "frozen": fz.get(v["path"]), "class": cl, "from_char": x[1], "chars": x[2], "text_start": txt[:80],
                     "places": [{"file": f, "place": at, "decisions": sorted(c)[:8]} for f, at, c in pl[:6]], "places_total": len(pl)})
PT = re.compile(r"((?:Matt/review/r1/confirm/C\d+/[AE]\d+\.json(?:, | and )?)+)((?:,? ?\d+:\d+)+)"); ptr = []
for p, val in now.items():
    if not isinstance(val, str): continue
    for m in PT.finditer(val):
        fs = re.findall(r"Matt/review/r1/confirm/C\d+/[AE]\d+\.json", m.group(1)); ds = [json.loads(Path(f).read_text(encoding="utf-8")) for f in fs]
        bad = []
        for cv in re.findall(r"\d+:\d+", m.group(2)):
            w = vo(cv); ok = any(vo(g["from"]) - 1 <= w <= vo(g["to"]) + 1 for d in ds for g in d.get("passages", [])) or any(not d.get("passages") and cv in json.dumps(d, ensure_ascii=False) for d in ds)
            if not ok: bad.append(cv)
        ptr.append({"path": p, "pointer": m.group(0), "files": fs, "verses_not_in_files": bad, "verse_in_file": not bad})
rep = {"schema": "m8_r205a_attribution.v4", "made_by": "attrib.v4.py", "literals": {"path": sys.argv[4], "sha256": hashlib.sha256(Path(sys.argv[4]).read_bytes()).hexdigest()}, "judge": {"path": sys.argv[1], "sha256": hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()},
       "cover": {"path": sys.argv[2], "sha256": hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()}, "record_now": hashlib.sha256(Path("Matt/disputes.json").read_bytes()).hexdigest(),
       "counts": {"%s|%s" % k: n for k, n in sorted(K.items(), key=str)}, "copies": rows, "confirm_pointers": ptr}
Path(OUT).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
print(rep["counts"]); print("pointers", len(ptr), "verse not in file:", [q for q in ptr if not q["verse_in_file"]][:8])
for r in rows:
    if r["class"] in ("OTHER", "NOCTX"): print(r["class"], "F" if r["frozen"] else "-", r["path"], r["chars"], repr(r["text_start"][:50]), [(q["file"].rsplit("/", 1)[-1], q["place"][:30], q["decisions"][:3]) for q in r["places"][:2]])
