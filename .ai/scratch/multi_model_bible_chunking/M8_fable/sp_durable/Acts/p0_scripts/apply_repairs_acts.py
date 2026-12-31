"""Apply reworded sentences to the joined rows of Acts, and nothing else.
Each repair names a pack entry (n) and gives the new sentence. It is refused unless: every pack entry has exactly one repair; "old" is the
pack's sentence byte for byte and stands once in the named field; the new sentence differs, is one line, keeps every verse the old one names,
keeps the old tier marks (or gives "tier_why"), adds no Greek run that is not in the old one or in the two Greek texts at a verse it names,
and is not longer than twice the old one plus 120 characters. "new" may be empty (the sentence is dropped) only with "drop_why".
Then the rows are written with only those sentences changed, and every other field of every row is compared with the original.
usage: apply_repairs_acts.py --sp SP --rows ROWS.jsonl --pack PACK.jsonl --repairs REPAIRS.jsonl --out OUT.jsonl"""
import argparse, collections, hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser(); [ap.add_argument(x, required=True) for x in ("--sp", "--rows", "--pack", "--repairs", "--out")]; a = ap.parse_args()
raw = Path(a.rows).read_bytes().decode("utf-8"); lines = raw.splitlines(); rows = [json.loads(l) for l in lines]; at = {r["decision_id"]: i for i, r in enumerate(rows)}
pack = {e["n"]: e for e in map(json.loads, Path(a.pack).read_text(encoding="utf-8").splitlines())}; reps = [json.loads(l) for l in Path(a.repairs).read_text(encoding="utf-8").splitlines() if l.strip()]
T = {w: dict(l.split("\t", 1) for l in (Path(a.sp) / ("Acts/Acts_%s.txt" % w)).read_text(encoding="utf-8").splitlines() if "\t" in l) for w in ("rp", "sbl")}
V = r"(?<![\d:.])(\d{1,2})[:.](\d{1,3})(?!\d)"; vs = lambda s: set(re.findall(V, s)); tiers = lambda s: collections.Counter(re.findall(r"\[([A-Z]+)", s)); bad = []
got = collections.Counter(r.get("n") for r in reps)
bad += ["entry %s has %d repairs" % (n, got[n]) for n in pack if got[n] != 1] + ["no pack entry %s" % n for n in got if n not in pack]
new = [json.loads(l) for l in lines]
for r in reps:
    e = pack.get(r.get("n"))
    if not e: continue
    n, o, w = e["n"], r.get("old"), r.get("new"); say = lambda m: bad.append("entry %s (%s): %s" % (n, e["row"], m))
    if o != e["sentence"]: say("old is not the pack's sentence"); continue
    if not isinstance(w, str) or "\n" in w or w == o: say("new is missing, has a line break, or is the same"); continue
    if not w and not r.get("drop_why"): say("dropped without drop_why"); continue
    if w:
        if vs(o) - vs(w): say("loses the verses %s" % sorted("%s:%s" % v for v in vs(o) - vs(w)))
        if tiers(o) != tiers(w) and not r.get("tier_why"): say("tier marks changed without tier_why")
        if not re.search(r"\[[A-Z]+\]", w) and re.search(r"\[[A-Z]+\]", o): say("has no tier mark")
        for g in re.findall(r"«([^»]*)»", w):
            if g not in o and not any(g in T[x].get("Acts.%s.%s" % v, "") for x in T for v in vs(w)): say("Greek not in the old sentence nor in a verse it names: %s" % g[:40])
        if re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", re.sub(r"«[^»]*»", "", w)) and not re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", re.sub(r"«[^»]*»", "", o)): say("Greek outside quotation marks")
        if len(w) > 2 * len(o) + 120: say("too long")
    row = new[at[e["row"]]]; cell = row[e["field"]] if e["index"] is None else row[e["field"]][e["index"]]
    if cell.count(o) != 1: say("the sentence stands %d times in its field" % cell.count(o)); continue
    cell = cell.replace(o, w) if w else re.sub(r"  +", " ", cell.replace(o, "")).strip()
    if e["index"] is None: row[e["field"]] = cell
    else: row[e["field"]][e["index"]] = cell
if bad: print("REFUSED"); print("\n".join(bad)); sys.exit(1)
touched = {(e["row"], e["field"]) for e in pack.values()}; other = [(o["decision_id"], k) for o, m in zip(rows, new) for k in set(o) | set(m) if o.get(k) != m.get(k) and (o["decision_id"], k) not in touched]
if other or [list(r) for r in rows] != [list(r) for r in new]: print("REFUSED: other fields changed: %s" % other[:5]); sys.exit(1)
F = [lambda o: json.dumps(o, ensure_ascii=False), lambda o: json.dumps(o, ensure_ascii=True), lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))]
out = []
for l, o, m in zip(lines, rows, new):
    f = next((f for f in F if f(o) == l), None)
    if f is None: print("REFUSED: a row is in no known form"); sys.exit(1)
    out.append(l if o == m else f(m))
data = ("\n".join(out) + "\n").encode("utf-8"); Path(a.out).write_bytes(data)
print(json.dumps({"verdict": "APPLIED", "repairs": len(reps), "dropped": sum(not r["new"] for r in reps), "rows_changed": sum(x != y for x, y in zip(lines, out)), "rows": len(out), "rows_before_sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(), "rows_after_sha256": hashlib.sha256(data).hexdigest(), "other_fields_changed": 0}))
