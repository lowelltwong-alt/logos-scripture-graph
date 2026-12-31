#!/usr/bin/env python3
"""Row-id crosswalk of Revelation: part id, writer id, place in the book, delivered id, and every in-row text that names a row or a part.
It changes no row. The text was accepted by rulings; this table lets a reader resolve it. Refuses a reference to a row that does not exist.
usage: python -B gen_row_id_crosswalk.py --write | --check       WRITE SITE: Rev/close/row_id_crosswalk.v1.json
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
BK = Path(__file__).resolve().parents[1]
SRC, OUT = BK / "close" / "reviewed_book_joined.v1.jsonl", BK / "close" / "row_id_crosswalk.v1.json"
REF = re.compile(r"\bW(?:10|[1-9])(?:-\d{1,3})?\b(?:/W(?:10|[1-9])\b)?")
SKIP = ("decision_id", "writer_decision_id", "writer_part")


def build():
    b = SRC.read_bytes()
    rows = [json.loads(x) for x in b.decode("utf-8").split("\n") if x.strip()]
    ids = {r["decision_id"]: "M8-Rev-%03d" % i for i, r in enumerate(rows, 1)}
    refs, table = [], []
    for i, r in enumerate(rows, 1):
        wid = r["writer_decision_id"]
        a, n = wid.split("-")
        table.append({"delivered_id": ids[r["decision_id"]], "part_id": r["decision_id"], "writer_decision_id": wid, "place": i, "span": r["span"],
                      "writer_id_differs": "%s-%03d" % (a, int(n)) != r["decision_id"]})
        for f, v in r.items():
            if f in SKIP:
                continue
            for x in (v if isinstance(v, list) else [v]):
                for m in REF.finditer(x) if isinstance(x, str) else ():
                    t = m.group(0)
                    if "-" in t and t not in ids:
                        raise SystemExit("REFUSED: %s.%s names %s, which is no row" % (r["decision_id"], f, t))
                    refs.append({"row": r["decision_id"], "field": f, "names": t, "delivered_id": ids.get(t),
                                 "proposal": "leave the text; resolve through this table"})
    doc = {"schema": "rev_row_id_crosswalk.v1", "book": "Rev", "source": {"path": "Rev/close/" + SRC.name, "sha256": hashlib.sha256(b).hexdigest()},
           "rule": "a row reference in the text is a part_id (decision_id of rows_v1_final), never a writer_decision_id",
           "counts": {"rows": len(rows), "writer_decision_id_differs": sum(t["writer_id_differs"] for t in table), "references": len(refs)},
           "rows": table, "references": refs}
    return (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8"), doc["counts"]


def main():
    if sys.argv[1:] not in (["--write"], ["--check"]):
        raise SystemExit("usage: --write | --check")
    b, c = build()
    try:
        have = OUT.read_bytes()
    except FileNotFoundError:
        have = None
    print(json.dumps({"sha256": hashlib.sha256(b).hexdigest(), **c}))
    if sys.argv[1] == "--check":
        print("MATCH" if have == b else "MISMATCH")
        return 0 if have == b else 1
    if have is not None and have != b:
        raise SystemExit("REFUSED: %s exists with other bytes" % OUT.name)
    if have is None:
        OUT.write_bytes(b)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
