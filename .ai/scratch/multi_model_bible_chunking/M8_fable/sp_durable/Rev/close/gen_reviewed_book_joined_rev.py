#!/usr/bin/env python3
"""Join Revelation's ten accepted part files into one reviewed book, with the late corrections of the whole-book rulings applied once.

Inputs, each at its digest: Rev/review/accepted/W1..W10_rows.jsonl (never changed) and Rev/close/reviewed_book_changes.v1.json, which
holds for every changed field its value before (as a digest), its value after, and the rulings it comes from. Three things are proved
for every row: only fields named in the change file differ; no field outside PROSE differs (span, unit type, parent, confidence and ids
cannot move here); a row with no change keeps every other byte of its line. chunk_index_in_book, which restarts in every part, becomes
the row's place in the book, 1..95, because the close gate wants it so (as in Romans). No clock, no listing. Non-authorizing.

usage: python -B gen_reviewed_book_joined_rev.py [--sp DIR] --write | --check
WRITE SITES: Rev/close/reviewed_book_joined.v1.jsonl and Rev/close/reviewed_book_joined.v1.manifest.json (create-only)."""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
SP = Path(sys.argv[sys.argv.index("--sp") + 1]) if "--sp" in sys.argv else Path(__file__).resolve().parents[2]
CHG, OUT, MAN = "Rev/close/reviewed_book_changes.v1.json", "Rev/close/reviewed_book_joined.v1.jsonl", "Rev/close/reviewed_book_joined.v1.manifest.json"
PROSE = {"boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative", "device_notes", "literature_type_guess"}
sha = lambda b: hashlib.sha256(b).hexdigest(); val = lambda v: sha(json.dumps(v, ensure_ascii=False).encode("utf-8"))
def die(m): raise SystemExit("REFUSED: " + m)
def build():
    cb = (SP / CHG).read_bytes(); C = json.loads(cb.decode("utf-8")); by = {}; src, plain, out, moved, n = [], b"", [], 0, 0
    if C["schema"] != "m8.reviewed_book_changes.v1" or C["book"] != "Rev" or b"\r" in cb: die("not the change file of Revelation")
    for c in C["changes"]:
        if c["field"] not in PROSE: die("%s may not change here: %s" % (c["field"], c["row_id"]))
        if by.setdefault(c["row_id"], {}).setdefault(c["field"], c) is not c: die("a field is changed twice: %s %s" % (c["row_id"], c["field"]))
    for k, e in C["accepted"].items():
        b = (SP / e["path"]).read_bytes()
        if sha(b) != e["sha256"] or b"\r" in b or not b.endswith(b"\n") or b.count(b"\n") != e["rows"]: die("%s is not the accepted part at its digest" % e["path"])
        plain += b; src.append(dict(e, part=k))
    if sha(plain) != C["accepted_joined_sha256"]: die("the plain join is not the accepted book")
    for i, line in enumerate(plain.decode("utf-8").split("\n")[:-1], 1):
        r = json.loads(line); w = by.pop(r["decision_id"], {}); keys = list(r)
        if json.dumps(r, ensure_ascii=False) != line: die("row %s does not keep its bytes in a round trip" % r["decision_id"])
        for f, c in w.items():
            if val(r[f]) != c["old_value_sha256"]: die("%s %s is not the value the change starts from" % (r["decision_id"], f))
            if type(r[f]) is not type(c["new_value"]) or c["new_value"] == r[f]: die("%s %s: no change, or another kind of value" % (r["decision_id"], f))
            r[f] = c["new_value"]; n += 1
        moved += r["chunk_index_in_book"] != i; r["chunk_index_in_book"] = i
        if list(r) != keys: die("keys moved in " + r["decision_id"])
        out.append(json.dumps(r, ensure_ascii=False))
    if by: die("changes for rows that are not in the book: %s" % sorted(by))
    b = ("\n".join(out) + "\n").encode("utf-8")
    if len(out) != 95: die("%d rows" % len(out))
    m = {"schema": "rev_reviewed_book_joined.v1", "book": "Rev", "names": "sp_durable/" + OUT, "sha256": sha(b), "rows": len(out), "changes": {"path": CHG, "sha256": sha(cb), "fields": n, "rows": len({c["row_id"] for c in C["changes"]})}, "plain_join_sha256": sha(plain), "sources": src,
         "change_rule": "fields named in the change file take their new value; chunk_index_in_book becomes the row's place in the book (1..95); every other key and value is equal after a JSON round trip", "index_moved_in_rows": moved}
    return b, (json.dumps(m, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if __name__ == "__main__":
    mode = [a for a in sys.argv[1:] if a in ("--write", "--check")]
    if len(mode) != 1: die("usage: [--sp DIR] --write | --check")
    plan = list(zip((OUT, MAN), build())); have = [(SP / p).read_bytes() if (SP / p).is_file() else None for p, _ in plan]
    if mode == ["--check"]: ok = all(h == b for h, (_, b) in zip(have, plan)); print("MATCH" if ok else "MISMATCH"); raise SystemExit(0 if ok else 1)
    if any(h is not None and h != b for h, (_, b) in zip(have, plan)): die("an output exists with other bytes")
    for h, (p, b) in zip(have, plan):
        if h is None:
            with open(SP / p, "xb") as fh: fh.write(b)
    print(json.dumps({p: sha(b) for p, b in plan}))
