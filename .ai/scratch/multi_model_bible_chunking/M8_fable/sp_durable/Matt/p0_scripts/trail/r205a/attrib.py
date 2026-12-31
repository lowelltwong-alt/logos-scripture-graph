"""R205 A attribution check. A copy proves a worker wrote the words; this asks whether some place holding them belongs to the decision whose entry quotes them.
For every copy in the cover (pieces >= copy_min taken from the pool), every pool string holding the copied text is found, and each such place gets the decisions it belongs
to: ids (M8-Matt-nnn) in its path, in the short fields, short lists and keys of every object above it; story files' 3-digit keys; confirm E files' passages by verse range
against the final (b8) spans. Class of a copy = best over its places: SAME (the quoting decision), NEIGHBOR (decision +-1, the entries' 'row before/after it' wording),
RANGE (between the place's lowest and highest ids), OTHER, NOCTX (no place has any decision). Also: every 'confirm/Cn/Xnn.json, c:v' pointer in a value is checked for the verse
lying in that file's passages (E) or edges/rows (A).  usage (from SP): attrib.py JUDGE.json COVER.json OUT.json (create-only)"""
import collections, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as CM  # noqa: E402
J, C = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:3]); OUT = sys.argv[3]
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
    if "from" in d and "to" in d and isinstance(d["from"], str) and re.fullmatch(r"\d+:\d+", d["from"]) and re.fullmatch(r"\d+:\d+", str(d["to"])): s |= by_range(d["from"], d["to"])
    return s
S = []
def walk(v, at, f, ctx, story):
    if isinstance(v, str):
        if len(v) >= 40: S.append((f, at, frozenset(ctx | {int(m) for m in ID.findall(at)}), v))
    elif isinstance(v, dict):
        c2 = ctx | own(v)
        for k, x in v.items(): walk(x, f"{at}/{k}", f, c2 | ({int(k)} if story and re.fullmatch(r"\d{3}", k) else set()), story)
    elif isinstance(v, list): [walk(x, f"{at}/{i}", f, ctx, story) for i, x in enumerate(v)]
for f in C["pool_files"]:
    t = Path(f).read_text(encoding="utf-8"); st = "/stories/" in f
    if f.endswith(".jsonl"): [walk(json.loads(l), f"line{i + 1}", f, set(), st) for i, l in enumerate(t.splitlines()) if l.strip()]
    else: walk(json.loads(t), "", f, set(), st)
fz = {v["path"]: v["frozen"] for v in J["values"]}; rows, K = [], collections.Counter()
for v in C["values"]:
    m = re.match(r"M8-Matt-(\d{3})/", v["path"]); u = int(m.group(1)) if m else None; val = now.get(v["path"])
    for x in [x for x in v.get("cover", []) if x[0] == "copy"]:
        txt = val[x[1]:x[1] + x[2]]; pl = [(f, at, c) for f, at, c, s in S if txt in s]
        if u is None: cl = "NOT_ONE_DECISION"
        elif any(u in c for f, at, c in pl): cl = "SAME"
        elif any({u - 1, u + 1} & c for f, at, c in pl): cl = "NEIGHBOR"
        elif any(c and min(c) < u < max(c) for f, at, c in pl): cl = "RANGE"
        elif any(c for f, at, c in pl): cl = "OTHER"
        else: cl = "NOCTX"
        K[(cl, fz.get(v["path"]))] += 1
        rows.append({"path": v["path"], "frozen": fz.get(v["path"]), "class": cl, "from_char": x[1], "chars": x[2], "text_start": txt[:80],
                     "places": [{"file": f, "place": at, "decisions": sorted(c)[:8]} for f, at, c in pl[:6]], "places_total": len(pl)})
PT = re.compile(r"Matt/review/r1/confirm/(C\d+/[AE]\d+)\.json, (\d+:\d+)"); ptr = []
for p, val in now.items():
    if not isinstance(val, str): continue
    for m in PT.finditer(val):
        d = json.loads(Path("Matt/review/r1/confirm/%s.json" % m.group(1)).read_text(encoding="utf-8")); w = vo(m.group(2)); ok = False
        for g in d.get("passages", []): ok |= vo(g["from"]) <= w <= vo(g["to"])
        if not d.get("passages"): ok = m.group(2) in json.dumps(d, ensure_ascii=False)
        ptr.append({"path": p, "pointer": m.group(0), "verse_in_file": ok})
rep = {"schema": "m8_r205a_attribution.v1", "made_by": "attrib.py", "judge": {"path": sys.argv[1], "sha256": hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()},
       "cover": {"path": sys.argv[2], "sha256": hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()}, "record_now": hashlib.sha256(Path("Matt/disputes.json").read_bytes()).hexdigest(),
       "counts": {"%s|%s" % k: n for k, n in sorted(K.items(), key=str)}, "copies": rows, "confirm_pointers": ptr}
Path(OUT).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
print(rep["counts"]); print("pointers", len(ptr), "verse not in file:", [q for q in ptr if not q["verse_in_file"]][:8])
for r in rows:
    if r["class"] in ("OTHER", "NOCTX"): print(r["class"], "F" if r["frozen"] else "-", r["path"], r["chars"], repr(r["text_start"][:50]), [(q["file"].rsplit("/", 1)[-1], q["place"][:30], q["decisions"][:3]) for q in r["places"][:2]])
