"""Build the one review.json the lean closer reads from TWO blind full-read records, without judging anything.
Neither reader's file is changed; the output records both digests. Rules (coordinating session, 2026-12-14):
  - a row is "change" if either reader says change;
  - every row where the readers differ goes on confirm_list: a different verdict, or both "change" with different
    "proposed" spans (a reader that proposes nothing counts as different from one that does);
  - an open sentence end is "accept" only if BOTH readers accept it with a reason; otherwise "fix", and on the list.
Refused, with nothing written: wrong book; a record not bound to these rows; a row with no verdict, two verdicts or an
unknown id; a "change" with no note; the same model twice, or the writer's model; an existing output.
--check-final ROWS reports the rows still owed a change: lean_close_book.py G5 passes when the final rows equal the
reviewed rows even if the review asks for changes. Exit 3 when the final rows are unchanged and any change is owed.
usage: merge_reviews.py --book Heb --writer-model M --rows ROWS --a FILE --b FILE --out FILE [--check-final ROWS]"""
import argparse, hashlib, json, sys
from pathlib import Path


def die(m):
    raise SystemExit("merge_reviews: REFUSED: " + m)


def load(p, book, rows_sha, ids, writer):
    b = Path(p).read_bytes(); r = json.loads(b.decode("utf-8")); n = Path(p).name
    if r.get("book") != book: die("%s is for %r" % (n, r.get("book")))
    if r.get("rows_sha256") != rows_sha: die("%s is not bound to these rows" % n)
    m = r.get("reviewer_model")
    if not m or m == writer: die("%s: reviewer model %r is missing or the writer's" % (n, m))
    v = {}
    for x in r.get("rows", []):
        d = x.get("decision_id")
        if d in v or d not in ids or x.get("verdict") not in ("keep", "change"): die("%s: bad or repeated row %r" % (n, d))
        if x["verdict"] == "change" and not str(x.get("note") or "").strip(): die("%s: change with no note on %r" % (n, d))
        v[d] = x
    if set(v) != set(ids): die("%s: %d rows have no verdict" % (n, len(set(ids) - set(v))))
    ends = {}
    for x in r.get("open_end_rulings", []):
        if x.get("span") in ends or x.get("ruling") not in ("accept", "fix"): die("%s: bad or repeated ruling %r" % (n, x.get("span")))
        ends[x["span"]] = x
    return {"model": m, "sha": hashlib.sha256(b).hexdigest(), "name": n, "v": v, "ends": ends}


def merge(book, writer, rows_path, fa, fb):
    raw = Path(rows_path).read_bytes(); rows = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]
    ids = [r["decision_id"] for r in rows]; rs = hashlib.sha256(raw).hexdigest()
    if len(set(ids)) != len(ids): die("rows repeat a decision_id")
    A, B = load(fa, book, rs, ids, writer), load(fb, book, rs, ids, writer)
    if A["model"] == B["model"]: die("both records name %s" % A["model"])
    out, conf = [], []
    for d in ids:
        x, y = A["v"][d], B["v"][d]; vs = (x["verdict"], y["verdict"])
        note = " || ".join("%s: %s: %s" % (R["model"], z["verdict"], str(z.get("note") or "").strip() or "no note") for R, z in ((A, x), (B, y)))
        out.append({"decision_id": d, "verdict": "change" if "change" in vs else "keep", "note": note})
        if vs[0] != vs[1]: conf.append({"decision_id": d, "why": "verdicts differ", A["model"]: vs[0], B["model"]: vs[1]})
        elif vs[0] == "change" and (x.get("proposed") or None) != (y.get("proposed") or None):
            conf.append({"decision_id": d, "why": "both change, proposals differ", A["model"]: x.get("proposed"), B["model"]: y.get("proposed")})
    ends = []
    for s in sorted(set(A["ends"]) | set(B["ends"])):
        e = [R["ends"].get(s) or {} for R in (A, B)]
        ok = all(z.get("ruling") == "accept" and str(z.get("reason") or "").strip() for z in e)
        why = " || ".join("%s: %s: %s" % (R["model"], z.get("ruling", "no ruling"), z.get("reason") or "no reason") for R, z in zip((A, B), e))
        ends.append({"span": s, "ruling": "accept" if ok else "fix", "reason": why})
        if not ok and not all(z.get("ruling") == "fix" for z in e): conf.append({"span": s, "why": "open-end rulings differ or lack a reason"})
    return {"book": book, "writer_model": writer, "reviewer_model": "%s + %s" % (A["model"], B["model"]), "rows_sha256": rs, "rows": out,
            "open_end_rulings": ends, "confirm_list": conf, "merged_by": "merge_reviews.py (mechanical; no judgement)",
            "sources": [{"file": R["name"], "reviewer_model": R["model"], "sha256": R["sha"]} for R in (A, B)]}


def main(argv=None):
    ap = argparse.ArgumentParser()
    for n in ("--book", "--writer-model", "--rows", "--a", "--b", "--out"): ap.add_argument(n, required=True)
    ap.add_argument("--check-final"); a = ap.parse_args(argv)
    m = merge(a.book, a.writer_model, a.rows, a.a, a.b)
    b = (json.dumps(m, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    try:
        with open(a.out, "xb") as fh: fh.write(b)
    except FileExistsError:
        if Path(a.out).read_bytes() != b: die("%s exists with different bytes" % a.out)
    ch = [r["decision_id"] for r in m["rows"] if r["verdict"] == "change"]
    print(json.dumps({"rows": len(m["rows"]), "change": len(ch), "confirm_list": len(m["confirm_list"]), "open_ends_to_fix": sum(e["ruling"] == "fix" for e in m["open_end_rulings"]),
                      "sha256": hashlib.sha256(b).hexdigest()}))
    if a.check_final:
        same = Path(a.check_final).read_bytes() == Path(a.rows).read_bytes()
        if same and (ch or any(e["ruling"] == "fix" for e in m["open_end_rulings"])):
            print("OWED: the final rows equal the reviewed rows, but the review asks for changes"); return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
