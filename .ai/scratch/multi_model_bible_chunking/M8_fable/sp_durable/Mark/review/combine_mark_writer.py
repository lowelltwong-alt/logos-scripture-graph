"""Combine Mark's landed writer parts into one book file (the Romans/John shape): only chunk_index_in_book changes.
Each part is pinned to the digest in its own landing row of mark_writer_attempt_receipts.jsonl, never typed here. Checks
order, coverage against the WEB inventory of mark_lib, that no part join falls inside a parent, and that no row holds
both 16:8 and 16:9. Every field but chunk_index_in_book is proved equal after the write.
Writes OUTDIR/draft_rows_combined.jsonl and .report.json, create-only, LF only, nothing else. --upto Wn is for tests.
usage: combine_mark_writer.py SP OUTDIR [--upto W6]"""
import argparse, collections, hashlib, json, sys
from pathlib import Path
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def die(m): raise SystemExit("combine: REFUSED: " + m)


def cv(r): return tuple(int(x) for x in r.split(".")[1:])


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("sp"); ap.add_argument("out"); ap.add_argument("--upto", default="W11")
    a = ap.parse_args(); bk = Path(a.sp) / "Mark"; sys.path.insert(0, str(bk / "tools")); sys.dont_write_bytecode = True
    import mark_lib
    plan = json.loads((bk / "strategy_plan_Mark.json").read_text(encoding="utf-8"))
    parts = [p["id"] for p in plan["parts"]]; parts = parts[:parts.index(a.upto) + 1]
    land = {}
    for x in (bk / "mark_writer_attempt_receipts.jsonl").read_text(encoding="utf-8").split("\n"):
        r = json.loads(x) if x.strip() else {}
        if r.get("record_kind") == "completion" and str(r.get("outcome")).startswith("COMPLETED"):
            for f, h in r["outputs"].items(): land.setdefault(f, []).append(h)
    rows, inputs = [], []
    for p in parts:
        h = land.get(p + "_rows.jsonl") or []
        if len(h) != 1: die("%s has %d landing digests" % (p, len(h)))
        b = (bk / "writer" / (p + "_rows.jsonl")).read_bytes()
        if sha(b) != h[0]: die("%s is not at its landing digest" % p)
        if b"\r" in b or not b.endswith(b"\n"): die("%s: CR bytes or no final newline" % p)
        rr = [json.loads(x) for x in b.decode("utf-8").split("\n") if x]
        for r in rr:
            if r.get("writer_part") != p: die("%s says writer_part %r" % (r.get("decision_id"), r.get("writer_part")))
        rows += [(p, r) for r in rr]; inputs.append({"part": p, "sha256": h[0], "rows": len(rr)})
    web = sorted(mark_lib.load_witnesses()["web"]); last = cv("Mark." + plan["parts"][len(parts) - 1]["end"].replace(":", "."))
    want, got, joins, prob = [v for v in web if v <= last], [], [], []
    for i, (p, r) in enumerate(rows):
        s, e = (cv(x) for x in r["span"].split("-")); vs = [v for v in web if s <= v <= e]; got += vs
        if not vs or vs[0] != s or vs[-1] != e: prob.append("%s names a verse the WEB lacks" % r["decision_id"])
        if (16, 8) in vs and (16, 9) in vs: prob.append("%s joins 16:8 and 16:9" % r["decision_id"])
        if i and rows[i - 1][0] != p:
            q = rows[i - 1][1]; joins.append({"before": q["decision_id"], "after": r["decision_id"], "at": r["span"].split("-")[0]})
            if q["parent_collection"] == r["parent_collection"]: prob.append("part join inside parent at " + r["span"])
    if got != want: prob.append("the rows do not tile the book in order")
    ids = [r["decision_id"] for _, r in rows]
    if len(set(ids)) != len(ids): prob.append("a decision_id repeats")
    if prob: die("; ".join(prob))
    out = [{**r, "chunk_index_in_book": n} for n, (_, r) in enumerate(rows, 1)]
    data = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out).encode("utf-8")
    back = [json.loads(x) for x in data.decode("utf-8").split("\n") if x]; k = "chunk_index_in_book"
    if [{f: v for f, v in r.items() if f != k} for r in back] != [{f: v for f, v in r.items() if f != k} for _, r in rows]: die("another field changed")
    o = Path(a.out); o.mkdir(parents=True, exist_ok=True)
    rep = {"schema": "m8_combined_writer_rows.v1", "book": "Mark", "rows": len(out), "verses": len(got), "inputs": inputs, "joins": joins,
           "confidence_spread": dict(collections.Counter(r["confidence"] for r in out)), "output_sha256": sha(data), "changed_field": k + " only",
           "limit": "proves coverage, order and form, not the quality of any seam"}
    with open(o / "draft_rows_combined.jsonl", "xb") as fh: fh.write(data)
    with open(o / "draft_rows_combined.report.json", "xb") as fh: fh.write((json.dumps(rep, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(json.dumps({q: rep[q] for q in ("rows", "verses", "confidence_spread", "output_sha256")}))


main()
