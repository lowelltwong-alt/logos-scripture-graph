#!/usr/bin/env python3
"""Lean book close for M8 (LEAN_BOOK_PROCESS.v1). Replaces sp_durable/campaign/_close_book.py for new books.

Gates (all must be MET; a gate that cannot be evaluated is UNMET):
  G1 rows       final rows parse, are all this book, chunk_index_in_book is 1..N, decision_id unique.
  G2 coverage   final rows tile the book's WEB verses exactly once, in order (lean_quality_check).
  G3 open ends  every chunk that ends on an open sentence is flagged as a continuation in the row,
                or the review/confirm record accepts it with a reason.
  G4 review     an independent full-read review: reviewer model differs from the writer model,
                the record is bound to the reviewed rows' sha256, and it gives a verdict for every row.
  G5 confirm    if the final rows differ from the reviewed rows: a confirm record bound to the final
                rows' sha256 checked every changed row and its neighbours and says "pass".
  G6 target     book_chunks/<Book>/chunks.jsonl does not exist yet.

Usage:
  python lean_close_book.py --book Rom --final ROWS.jsonl --reviewed ROWS.jsonl \
      --review REVIEW.json [--confirm CONFIRM.json] [--next-book 1Cor] [--close]

Without --close it only prints the gates. With --close it refuses unless every gate is MET, then writes
book_chunks/<Book>/chunks.jsonl, receipts/<Book>_lean_close.json and updates marathon_progress.yaml.

Record formats (JSON):
  review:  {"book", "writer_model", "reviewer_model", "rows_sha256",
            "rows": [{"decision_id", "verdict": "keep"|"change", "note"}],
            "open_end_rulings": [{"span", "ruling": "accept"|"fix", "reason"}]}
  confirm: {"book", "reviewer_model", "rows_sha256", "checked_decision_ids": [...],
            "verdict": "pass"|"fail", "open_end_rulings": [...], "note"}
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lean_quality_check as lqc  # noqa: E402

GATES: list[dict] = []


def gate(name: str, ok: bool, detail: str = "") -> bool:
    GATES.append({"gate": name, "status": "MET" if ok else "UNMET", "detail": str(detail)[:300]})
    return ok


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows_of(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.open(encoding="utf-8") if l.strip()]


def guarded(name, fn):
    try:
        fn()
    except Exception as e:  # an unevaluable gate is UNMET, never skipped
        gate(name, False, f"{type(e).__name__}: {e}")


def evaluate(a, m8: Path) -> None:
    final, reviewed = rows_of(a.final), rows_of(a.reviewed)
    review = json.loads(a.review.read_text(encoding="utf-8"))
    confirm = json.loads(a.confirm.read_text(encoding="utf-8")) if a.confirm else None

    def g1():
        ids = [r.get("decision_id") for r in final]
        gate("G1 rows: every row is this book", all(r.get("book") == a.book for r in final), len(final))
        gate("G1 rows: chunk_index_in_book is 1..N",
             [r.get("chunk_index_in_book") for r in final] == list(range(1, len(final) + 1)))
        gate("G1 rows: decision_id present and unique", all(ids) and len(set(ids)) == len(ids))

    report = {}

    def g2():
        report.update(lqc.check_rows(a.book, final))
        gate("G2 coverage: exact ordered WEB verse coverage", report["coverage_ok"],
             report["errors"][:3] or f"{report['web_verses']} verses")

    def g3():
        accepted = {x["span"] for rec in (review, confirm) if rec
                    for x in rec.get("open_end_rulings", []) if x.get("ruling") == "accept" and x.get("reason")}
        left = [o["span"] for o in report.get("open_ends", []) if o["span"] not in accepted]
        gate("G3 open ends: each is flagged as continuation or accepted with a reason", not left, left[:8])

    def g4():
        gate("G4 review: book matches", review.get("book") == a.book)
        gate("G4 review: reviewer model differs from writer model",
             bool(review.get("reviewer_model")) and review.get("reviewer_model") != review.get("writer_model"),
             f"{review.get('writer_model')} / {review.get('reviewer_model')}")
        gate("G4 review: bound to the reviewed rows", review.get("rows_sha256") == sha(a.reviewed))
        want = {r["decision_id"] for r in reviewed}
        got = {x.get("decision_id") for x in review.get("rows", []) if x.get("verdict") in ("keep", "change")}
        gate("G4 review: a verdict for every reviewed row", want == got, f"missing={sorted(want - got)[:5]}")

    def g5():
        if sha(a.final) == sha(a.reviewed):
            gate("G5 confirm: final rows are the reviewed rows (no confirm needed)", True)
            return
        if not gate("G5 confirm: confirm record present for changed rows", confirm is not None):
            return
        old = {r["span"]: r for r in reviewed}
        changed = [i for i, r in enumerate(final) if old.get(r["span"]) != r]
        need = {final[j]["decision_id"] for i in changed for j in (i - 1, i, i + 1) if 0 <= j < len(final)}
        checked = set(confirm.get("checked_decision_ids", []))
        gate("G5 confirm: book matches and verdict is pass", confirm.get("book") == a.book and confirm.get("verdict") == "pass")
        gate("G5 confirm: bound to the final rows", confirm.get("rows_sha256") == sha(a.final))
        gate("G5 confirm: reviewer differs from writer",
             bool(confirm.get("reviewer_model")) and confirm.get("reviewer_model") != review.get("writer_model"))
        gate("G5 confirm: every changed row and its neighbours checked", need <= checked,
             f"changed={len(changed)} unchecked={sorted(need - checked)[:5]}")

    def g6():
        gate("G6 target: book_chunks/%s/chunks.jsonl absent" % a.book,
             not (m8 / "book_chunks" / a.book / "chunks.jsonl").exists())

    for name, fn in (("G1", g1), ("G2", g2), ("G3", g3), ("G4", g4), ("G5", g5), ("G6", g6)):
        guarded(name + ": evaluable", fn)


def close(a, m8: Path) -> None:
    out = m8 / "book_chunks" / a.book / "chunks.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    data = a.final.read_bytes().replace(b"\r\n", b"\n")
    if not data.endswith(b"\n"):
        data += b"\n"
    out.write_bytes(data)
    receipts = m8 / "receipts"
    receipts.mkdir(exist_ok=True)
    receipt = {
        "schema": "m8_lean_close_receipt.v1", "book": a.book, "process": "LEAN_BOOK_PROCESS.v1",
        "closed_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "chunks_sha256": hashlib.sha256(data).hexdigest(), "reviewed_rows_sha256": sha(a.reviewed),
        "review_sha256": sha(a.review), "confirm_sha256": sha(a.confirm) if a.confirm else None,
        "gates": GATES,
    }
    (receipts / f"{a.book}_lean_close.json").write_text(json.dumps(receipt, indent=1) + "\n", encoding="utf-8")
    prog_path = m8 / "marathon_progress.yaml"
    if prog_path.exists():
        import yaml
        prog = yaml.safe_load(prog_path.read_text(encoding="utf-8")) or {}
        books = prog.setdefault("book_completion", {})
        books[a.book] = {"status": "complete", "process": "lean_v1"}
        prog["books_completed"] = sum(1 for v in books.values() if (v or {}).get("status") == "complete")
        if a.next_book:
            prog["current_book"] = a.next_book
        prog_path.write_text(yaml.safe_dump(prog, sort_keys=False, allow_unicode=True), encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--book", required=True)
    ap.add_argument("--final", type=Path, required=True)
    ap.add_argument("--reviewed", type=Path, required=True)
    ap.add_argument("--review", type=Path, required=True)
    ap.add_argument("--confirm", type=Path)
    ap.add_argument("--next-book")
    ap.add_argument("--close", action="store_true")
    ap.add_argument("--m8-root", type=Path, default=lqc.M8)
    a = ap.parse_args(argv)
    GATES.clear()
    evaluate(a, a.m8_root)
    unmet = [g for g in GATES if g["status"] != "MET"]
    for g in GATES:
        print(f"{g['status']:5}  {g['gate']}" + (f"  ({g['detail']})" if g["detail"] and g["status"] != "MET" else ""))
    print(f"{len(GATES) - len(unmet)}/{len(GATES)} gates MET")
    if not a.close:
        return 1 if unmet else 0
    if unmet:
        print("REFUSED: not every gate is MET; nothing written.")
        return 1
    close(a, a.m8_root)
    print(f"CLOSED {a.book}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
