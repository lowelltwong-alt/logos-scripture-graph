#!/usr/bin/env python3
"""Join the nine reviewed part files of Romans into one file, with one book index. This is the source of the final rows.

Input: Rom/review/reviewed_book_composition.v1.json and the nine files it names, each at the digest it records. The plain
join must have the composition's joined_sha256. One field then changes, and nothing else: chunk_index_in_book restarts in every
part, and the close gate wants 1..N over the book. The whole-book ruling names this as an assembly step ("chunk_index_in_book
restarts in every part", "An assembly step, noted so the close does not ship a part index under a book name": ruling_BB_BOOK,
for_fable_end_review, BQ8). Every other key and value is proved byte-equal after a JSON round trip, and a row whose index does
not move keeps its line's bytes. No clock, no randomness, no listing. Non-authorizing.

usage (from anywhere): python -B gen_reviewed_book_joined.py --write | --check
WRITE SITES: Rom/close/reviewed_book_joined.v1.jsonl and Rom/close/reviewed_book_joined.v1.manifest.json (create-only).
"""
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
BK = Path(__file__).resolve().parents[1]
SP = BK.parent
COMPOSITION = ("Rom/review/reviewed_book_composition.v1.json", "9ce4dfd9803818685193c58d0691985fd951326b9c7d49d9c9b2433a8ad6d4fc")
RULING = ("Rom/review/landed/ruling_BB_BOOK.json", "11da512765594b4c5b582ae3571cb206637aa6885bcd953a49b938636ff5bd75")
OUT = "Rom/close/reviewed_book_joined.v1.jsonl"
MAN = "Rom/close/reviewed_book_joined.v1.manifest.json"
FIELD = "chunk_index_in_book"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def pinned(rel, pin):
    b = (SP / rel).read_bytes()
    if sha(b) != pin:
        raise SystemExit("REFUSED: %s is at %s, not its pin %s" % (rel, sha(b)[:12], pin[:12]))
    if b"\r" in b:
        raise SystemExit("REFUSED: CR byte in %s (E-73)" % rel)
    return b


def build():
    comp = json.loads(pinned(*COMPOSITION).decode("utf-8"))
    bb = json.loads(pinned(*RULING).decode("utf-8"))
    note = [x for x in bb["for_fable_end_review"] if x["question_id"] == "BQ8"]
    if len(note) != 1 or note[0]["what"] != "chunk_index_in_book restarts in every part.":
        raise SystemExit("REFUSED: the whole-book ruling no longer carries the BQ8 assembly note")
    plain, sources = b"", []
    for part, e in comp["parts"].items():
        b = pinned(e["path"], e["sha256"])
        if not b.endswith(b"\n") or b.count(b"\n") != e["rows"]:
            raise SystemExit("REFUSED: %s does not hold %d whole lines" % (e["path"], e["rows"]))
        plain += b
        sources.append({"part": part, "path": e["path"], "sha256": e["sha256"], "rows": e["rows"]})
    if sha(plain) != comp["joined_sha256"]:
        raise SystemExit("REFUSED: the plain join is not the composition's joined_sha256")
    out, changes = [], []
    for i, line in enumerate(plain.decode("utf-8").split("\n")[:-1], 1):
        row = json.loads(line)
        old = row[FIELD]
        if old != i:
            new = dict(row)
            new[FIELD] = i
            if list(new) != list(row) or [k for k in row if new[k] != row[k]] != [FIELD]:
                raise SystemExit("REFUSED: row %s would change in another field" % row["decision_id"])
            line = json.dumps(new, ensure_ascii=False)
            changes.append({"row_id": row["decision_id"], "field": FIELD, "old": old, "new": i})
        out.append(line)
    rows_b = ("\n".join(out) + "\n").encode("utf-8")
    man = {"schema": "rom_reviewed_book_joined.v1", "book": "Rom", "names": "sp_durable/" + OUT, "sha256": sha(rows_b), "rows": len(out),
           "composition": {"path": COMPOSITION[0], "sha256": COMPOSITION[1]}, "plain_join_sha256": sha(plain), "sources": sources,
           "change_rule": "chunk_index_in_book becomes the row's place in the book (1..%d); every other key and value is equal after a "
                          "JSON round trip, and an unmoved row keeps its bytes" % len(out),
           "authority": {"path": RULING[0], "sha256": RULING[1], "where": "for_fable_end_review, question_id BQ8",
                         "words": note[0]["why"], "tier": "TRANSCRIBED"},
           "changes": changes, "changed_rows": len(changes), "unmoved_rows": len(out) - len(changes)}
    return rows_b, (json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8")


def main():
    if sys.argv[1:] not in (["--write"], ["--check"]):
        raise SystemExit("usage: --write | --check")
    plan = list(zip((OUT, MAN), build()))
    have = []
    for rel, b in plan:
        try:
            have.append((SP / rel).read_bytes())
        except FileNotFoundError:
            have.append(None)
    if sys.argv[1] == "--check":
        same = all(h == b for h, (_, b) in zip(have, plan))
        print("MATCH" if same else "MISMATCH")
        return 0 if same else 1
    for h, (rel, b) in zip(have, plan):
        if h is not None and h != b:
            raise SystemExit("REFUSED: %s exists with other bytes" % rel)
    for h, (rel, b) in zip(have, plan):
        if h is None:
            with open(SP / rel, "xb") as fh:
                fh.write(b)
    print(json.dumps({rel: sha(b) for rel, b in plan}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
