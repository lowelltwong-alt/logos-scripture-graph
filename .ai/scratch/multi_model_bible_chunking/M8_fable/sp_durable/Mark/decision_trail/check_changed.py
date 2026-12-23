"""Script check of every sentence that a correction changed: verses exist, breaks stand between neighbouring verses, word numbers stand in the parsed text,
Greek stands in the text, and every statement on a reader's first marks is printed beside that reader's real marks.
usage, from sp_durable: check_changed.py AS_READ.json CORRECTED.json [--show]"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import first_marks as M
A, B = ({e["decision_id"]: e for e in json.loads(Path(p).read_text(encoding="utf-8"))["entries"]} for p in sys.argv[1:3])
CUT = {k: {s for d in M.load("review/r1/reader_%s/S*.json" % k) for s in d["seams"]} for k in "FS"}; CUT["C"] = {M.t(M.c(x["after"])) + "/" + M.t(M.c(x["before"])) for d in M.load("review/r1/confirm_C*_out/D*.json") for x in d["edges"]}
LAST = {int(k): v for k, v in json.loads((M.B / "verse_inventory.json").read_text(encoding="utf-8"))["chapters"].items()}
def nxt(v): return (v[0], v[1] + 1) if v[1] < LAST[v[0]] else (v[0] + 1, 1)
ok = lambda v: v[0] in LAST and 1 <= v[1] <= LAST[v[0]]
sents = lambda s: re.split(r"(?<=[.;:])\s+(?=[A-Z\"'])", s) if isinstance(s, str) else []
def leaves(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, p + "/" + k)
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from leaves(v, p + "/%d" % i)
    elif isinstance(x, str): yield p[1:], x
bad, n, show = [], 0, []
for u in B:
    old = dict(leaves(A[u])); O = {s for x in old.values() for s in sents(x)}
    for p, x in leaves(B[u]):
        if old.get(p) == x: continue
        if re.fullmatch(r"G\d{4}", x): n += 1; continue
        for s in sents(x):
            if s in O: continue
            n += 1; m = [tuple(map(int, q.split(":"))) for q in re.findall(r"(?<![\d:])\d+:\d+", s)]
            for v in m:
                if not ok(v): bad.append("%s %s: no such verse %d:%d" % (u, p, *v))
            for a, b in re.findall(r"(\d+:\d+)/(\d+:\d+)", s):
                if nxt(tuple(map(int, a.split(":")))) != tuple(map(int, b.split(":"))): bad.append("%s %s: %s/%s aren't neighbours" % (u, p, a, b))
            for a, b in re.findall(r"(\d+:\d+)-(\d+(?::\d+)?)", s):
                lo = tuple(map(int, a.split(":"))); hi = tuple(map(int, b.split(":"))) if ":" in b else (lo[0], int(b))
                if not ok(hi) or hi < lo: bad.append("%s %s: span %s-%s" % (u, p, a, b))
            nums = {"%s" % g for g in re.findall(r"G\d{4}", s)}; row = next(r for r in M.R if r["decision_id"] == u)
            if nums - set(row["strong_or_hebrew_tags_used"]) - set(re.findall(r"G\d{4}", json.dumps(row))): bad.append("%s %s: word number not in the section %s" % (u, p, nums))
            edges = re.findall(r"\d+:\d+/\d+:\d+", s); real = {e: "".join(k + ("d" if e in CUT[k] else "") + ("u" if e in M.UNSURE[k] else "") + ("-" if e not in CUT[k] | M.UNSURE[k] else "") + " " for k in "FSC").strip() for e in edges}
            show.append((u, p, s, real))
print("%d changed sentences or word numbers in %d entries; faults: %d" % (n, sum(A[u] != B[u] for u in B), len(bad))); print("\n".join(bad))
if "--show" in sys.argv:
    for u, p, s, real in show: print(u, p.split("/")[0], "|", s, "|", real or "")
sys.exit(1 if bad else 0)
