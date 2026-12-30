"""The packet of the one reader after the second fix round: every row that round changed, whole, with its old sentence, its new sentence and the SBLGNT text of its verses;
then every neighbour of a changed row that no confirm sitting judged, whole, with the same text. usage, from SP: mk_sign_packet.py BEFORE AFTER SWAPS.json FIRST_TODO.json CLOSER_NEEDS.json OUT_DIR"""
import hashlib, json, re, sys
from pathlib import Path
load = lambda p: [json.loads(l) for l in Path(p).read_text(encoding="utf-8").split("\n") if l.strip()]; sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
bef, aft, swaps, first, needs, out = sys.argv[1:7]; B, A = ({r["decision_id"]: r for r in load(p)} for p in (bef, aft)); order = list(A); W = json.loads(Path(swaps).read_text(encoding="utf-8"))
done = set(json.loads(Path(first).read_text(encoding="utf-8"))["judge_rows"]); need = json.loads(Path(needs).read_text(encoding="utf-8"))["closer_needs"]
ch = [k for k in order if A[k] != B[k]]; near = [k for k in need if k not in done and k not in ch]; by = {}
assert set(need) <= done | set(ch) | set(near); assert all({f for f in A[k] if A[k][f] != B[k][f]} == {"device_notes"} for k in ch)
for d, a, b in W: by.setdefault("M8-Luke-" + d, []).append((a, b))
assert set(by) == set(ch); T = []
for l in Path("Luke/Luke_sbl.txt").read_text(encoding="utf-8").split("\n"):
    m = re.match(r"Luke\.(\d+)\.(\d+)\t(.*)", l)
    if m: T.append((int(m[1]), int(m[2]), m[3].strip()))
def sent(t, p):
    """the whole sentence of t that holds p"""
    i = t.index(p); s = max([0] + [m.end() for m in re.finditer(r"(?<=[.])\s+(?=[A-Z])", t) if m.end() <= i]); e = min([len(t)] + [m.start() for m in re.finditer(r"(?<=[.])\s+(?=[A-Z])", t) if m.start() >= i + len(p)]); return t[s:e]
def block(k):
    r = A[k]; x, y = (tuple(map(int, q.split(".")[-2:])) for q in (r["span"].split("-") * 2)[:2]); o = ["### %s  %s  %s" % (k, r["span"].replace("Luke.", "").replace(".", ":"), "CHANGED" if k in by else "neighbour, not changed"), ""]
    if k in by:
        O = list(dict.fromkeys(sent(B[k]["device_notes"], a) for a, _ in by[k])); N = list(dict.fromkeys(sent(A[k]["device_notes"], b) for _, b in by[k]))
        assert all(s in B[k]["device_notes"] for s in O) and all(s in A[k]["device_notes"] for s in N); o += ["**OLD sentence**: " + " // ".join(O), "", "**NEW sentence**: " + " // ".join(N), ""]; at[k] = sorted({q for _, b in by[k] for q in re.findall(r"\d+:\d+", b)} | {q for s in N for q in re.findall(r"\b\d+:\d+\b", s)}, key=lambda q: tuple(map(int, q.split(":"))))
    o += ["**SBLGNT, its verses**"] + ["%d:%d %s" % v for v in T if x <= v[:2] <= y] + ["", "**The whole row as it stands now**"]
    return "\n".join(o + ["- %s: %s" % (f, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)) for f, v in r.items() if f not in ("decision_id", "book", "model_id", "chunk_index", "sequence_index")] + ["", ""])
at = {}; blocks = {k: block(k) for k in ch + near}; G, size = [[]], 0
for k in ch + near:
    n = len(blocks[k].encode("utf-8"))
    if G[-1] and size + n > 45000: G.append([]); size = 0
    G[-1].append(k); size += n
O = Path(out); O.mkdir(parents=True, exist_ok=True); files, parts = {}, []
for i, g in enumerate(G, 1):
    f = "S%02d.md" % i; b = ("# Part %d of %d\n\n" % (i, len(G)) + "".join(blocks[k] for k in g)).encode("utf-8")
    with open(O / f, "xb") as h: h.write(b)
    files[f] = sha(b); parts.append({"part": i, "file": f, "rows": g})
t = {"schema": "m8_luke_sign_todo.v1", "book": "Luke", "rows_sha256": sha(Path(aft).read_bytes()), "rows_before_sha256": sha(Path(bef).read_bytes()), "changed": ch, "neighbours": near, "verses": at, "parts": parts, "files": files}
with open(O / "todo_signs.json", "xb") as h: h.write((json.dumps(t, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
half = (len(parts) + 1) // 2
for k, g in ((1, parts[:half]), (2, parts[half:])):
    ids = {x for p in g for x in p["rows"]}; u = t | {"sitting": k, "changed": [x for x in ch if x in ids], "neighbours": [x for x in near if x in ids], "verses": {x: v for x, v in at.items() if x in ids}, "parts": g, "files": {p["file"]: files[p["file"]] for p in g}}
    with open(O / ("todo_S%d.json" % k), "xb") as h: h.write((json.dumps(u, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(len(ch), "changed,", len(near), "neighbours,", len(G), "parts,", sum(len(v) for v in at.values()), "verses to answer; bytes", [(O / f).stat().st_size for f in files])
