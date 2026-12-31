"""Crosswalk between two numberings of the Acts rows, made from the verses (parent's rulings of 2026-12-15 and 2026-12-21: keep
one whenever a passage is merged, split or renumbered). For each old row, every new row that shares a verse with it.
relation: same (same verses, same number) | renumbered (same verses) | merged (the old row lies whole inside a larger new
row) | split (the old row is cut, and each piece is whole inside it) | moved_edge (anything else).
Refuses unless both files tile the same verses, so nothing can drop out. Create-only.
usage: crosswalk_acts.py OLD.jsonl NEW.jsonl OUT.json --step "what was done between them"  |  --selftest"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
BK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BK / "tools"))
import acts_lib as A  # noqa: E402
ORDER = sorted(A.WEB_VERSES); IDX = {v: i for i, v in enumerate(ORDER)}


def load(rows, name):
    out, seen, at = [], set(), None
    for r in rows:
        a, b = (tuple(map(int, x.split(".")[1:])) for x in r["span"].split("-"))
        if a not in IDX or b not in IDX or IDX[b] < IDX[a]: sys.exit("REFUSED: %s: bad span %s" % (name, r["span"]))
        if at is not None and IDX[a] != at + 1: sys.exit("REFUSED: %s: %s leaves a gap or overlaps" % (name, r["decision_id"]))
        if r["decision_id"] in seen: sys.exit("REFUSED: %s: %s stands twice" % (name, r["decision_id"]))
        seen.add(r["decision_id"]); at = IDX[b]; out.append((r["decision_id"], r["span"], IDX[a], IDX[b]))
    if not out: sys.exit("REFUSED: %s holds no rows" % name)
    return out


def walk(old, new):
    old, new = load(old, "OLD"), load(new, "NEW")
    if (old[0][2], old[-1][3]) != (new[0][2], new[-1][3]): sys.exit("REFUSED: the two files cover different verses")
    rows = []
    for d, sp, a, b in old:
        hit = [n for n in new if n[2] <= b and n[3] >= a]
        if len(hit) == 1: rel = ("same" if hit[0][0] == d else "renumbered") if (hit[0][2], hit[0][3]) == (a, b) else "merged"
        else: rel = "split" if all(a <= n[2] and n[3] <= b for n in hit) else "moved_edge"
        rows.append({"old_id": d, "old_span": sp, "relation": rel, "new": [{"id": n[0], "span": n[1], "verses_shared": min(b, n[3]) - max(a, n[2]) + 1} for n in hit]})
    return rows


def main():
    if "--selftest" in sys.argv:
        r = lambda d, s: {"decision_id": d, "span": s}  # noqa: E731
        o = [r("a", "Acts.1.1-Acts.1.5"), r("b", "Acts.1.6-Acts.1.8"), r("c", "Acts.1.9-Acts.1.11"), r("d", "Acts.1.12-Acts.1.14"), r("e", "Acts.1.15-Acts.1.20"), r("f", "Acts.1.21-Acts.1.26"), r("g", "Acts.2.1-Acts.2.4")]
        n = [r("a", "Acts.1.1-Acts.1.5"), r("2", "Acts.1.6-Acts.1.11"), r("3", "Acts.1.12-Acts.1.12"), r("4", "Acts.1.13-Acts.1.14"), r("5", "Acts.1.15-Acts.1.22"), r("6", "Acts.1.23-Acts.1.26"), r("7", "Acts.2.1-Acts.2.4")]
        got = [x["relation"] for x in walk(o, n)]; want = ["same", "merged", "merged", "split", "merged", "moved_edge", "renumbered"]
        ok = got == want
        for bad in (n[:-1], n[1:], n[:2] + n[3:]):
            try: walk(o, bad); ok = False
            except SystemExit as e: ok &= str(e).startswith("REFUSED")
        print("selftest", "PASS" if ok else "FAIL", got); return not ok
    if len(sys.argv) != 6 or sys.argv[4] != "--step": sys.exit(__doc__)
    bs = [Path(x).read_bytes() for x in sys.argv[1:3]]
    if any(b"\r" in b for b in bs): sys.exit("REFUSED: CR bytes")
    rows = walk(*([json.loads(x) for x in b.decode("utf-8").splitlines() if x.strip()] for b in bs))
    cnt = {}
    for x in rows: cnt[x["relation"]] = cnt.get(x["relation"], 0) + 1
    doc = {"schema": "acts_unit_crosswalk.v1", "step": sys.argv[5], "old": {"file": sys.argv[1], "sha256": hashlib.sha256(bs[0]).hexdigest()},
           "new": {"file": sys.argv[2], "sha256": hashlib.sha256(bs[1]).hexdigest()}, "counts": cnt, "rows": rows}
    with open(sys.argv[3], "xb") as f: f.write((json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(json.dumps({"old_rows": len(rows), "counts": cnt})); return 0


if __name__ == "__main__":
    sys.exit(main())
