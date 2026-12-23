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
                Every change the review asks for is made, or the confirm record declines it with a reason.
  G6 target     book_chunks/<Book>/chunks.jsonl does not exist yet.
  G7 lane       the book (and --next-book) belong to the --lane given (A: NT letters, B: Minor Prophets,
                desktop: DESKTOP_TRACK).
  G8 disputes   sp_durable/<Book>/disputes.json is bound to the final rows and has an entry, with positions, a ruling
                and an outcome, for every change the review asked for, every point the readers differ on, every moved
                boundary and every row of low or medium_low confidence. (Owner, 2026-12-14; ordered since OW-17.)
                A ruling's reason must name a verse, run to 12 words or more and not repeat another entry's. That is a
                minimum against box-ticking. It does not show that a reason is true; a reader has to judge that.

Usage:
  python lean_close_book.py --book Rom --lane A --final ROWS.jsonl --reviewed ROWS.jsonl \
      --review REVIEW.json [--confirm CONFIRM.json] [--next-book 2Cor] [--close]
  python lean_close_book.py --refresh-progress     # after merging main into a lane branch

Without --close it only prints the gates. With --close it refuses unless every gate is MET, then writes
book_chunks/<Book>/chunks.jsonl, receipts/<Book>_lean_close.json and updates marathon_progress.yaml.

Record formats (JSON):
  review:  {"book", "writer_model", "reviewer_model", "rows_sha256",
            "rows": [{"decision_id", "verdict": "keep"|"change", "note"}],
            "open_end_rulings": [{"span", "ruling": "accept"|"fix", "reason"}]}
  confirm: {"book", "reviewer_model", "rows_sha256", "checked_decision_ids": [...],
            "declined": [{"decision_id" or "span", "reason"}]  (a change the review asked for and the fix pass did not make),
            "verdict": "pass"|"fail", "open_end_rulings": [...], "note"}
  disputes: {"book", "rows_sha256" (the final rows), "entries": [{"spans": [...], "listed_because": [...],
             "positions": [{"who", "view", "evidence"}], "escalation", "ruling": {"by", "decision", "reason"}, "outcome"}]}
            --draft-disputes writes it with everything already on file; the ruling is left for a person or model to state.
            A position or an escalation nobody recorded is written UNAVAILABLE, never guessed. A ruling's reason may not be.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lean_quality_check as lqc  # noqa: E402

GATES: list[dict] = []

# Owner decision 2026-12-09: two parallel lanes (LEAN_BOOK_PROCESS.v1, "Two lanes").
# Owner decision 2026-12-09 (T970): Heb, Rev, Matt, Mark, Luke and Acts left the cloud lanes. The desktop
# M8 sessions chunk them; each lands on main in its own PR. A lane must not start a DESKTOP_TRACK book.
LANES = {
    "A": ["Rom", "2Cor", "Gal", "Eph", "Phil", "Col", "1Thess", "2Thess", "1Tim", "2Tim", "Titus", "Phlm",
          "Jas", "1Pet", "2Pet", "1John", "2John", "3John", "Jude"],
    "B": ["Hos", "Joel", "Amos", "Obad", "Jonah", "Mic", "Nah", "Hab", "Zeph", "Hag", "Zech", "Mal"],
}
DESKTOP_TRACK = ["Heb", "Rev", "Matt", "Mark", "Luke", "Acts"]


def tracks() -> dict:
    """What --lane accepts. The desktop track has no cursor in marathon_progress.yaml."""
    return {**LANES, "desktop": DESKTOP_TRACK}


LOW_CONFIDENCE = ("low", "medium_low")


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


def owed_disputes(final, reviewed, review, confirm) -> dict:
    """{span: [why the disputes record must cover it]}. Keyed by span, because decision_ids renumber when a unit splits."""
    owed: dict = {}

    def add(span, why):
        if why not in owed.setdefault(span, []):
            owed[span].append(why)

    span_of = {r["decision_id"]: r["span"] for r in reviewed}
    for x in review.get("rows", []):
        if x.get("verdict") == "change":
            add(span_of[x["decision_id"]], "the review asked for a change")
    for x in review.get("open_end_rulings", []):
        if x.get("ruling") == "fix":
            add(x["span"], "the review asked for an open sentence end to be fixed")
    for x in review.get("confirm_list", []):
        add(x.get("span") or span_of[x["decision_id"]], "the readers differ")
    for x in (confirm or {}).get("declined", []):
        add(x.get("span") or span_of[x["decision_id"]], "a requested change was declined")
    old, new = {r["span"] for r in reviewed}, {r["span"] for r in final}
    for s in sorted(old ^ new):
        add(s, "the boundary moved after the review")
    for r in final:
        if r.get("confidence") in LOW_CONFIDENCE:
            add(r["span"], "confidence is " + r["confidence"])
    return owed


def draft_disputes(a) -> dict:
    """The disputes record with everything already on file quoted in place. The ruling is left blank, and blank is refused."""
    final, reviewed = rows_of(a.final), rows_of(a.reviewed)
    review = json.loads(a.review.read_text(encoding="utf-8"))
    confirm = json.loads(a.confirm.read_text(encoding="utf-8")) if a.confirm else None
    before, after = {r["span"]: r for r in reviewed}, {r["span"]: r for r in final}
    entries = []
    for span, why in owed_disputes(final, reviewed, review, confirm).items():
        b, f = before.get(span), after.get(span)
        row = b or f
        positions = [{"who": review.get("writer_model"), "view": row.get("boundary_rationale") or "UNAVAILABLE",
                      "evidence": "rejected: %s" % (row.get("strongest_rejected_alternative") or "UNAVAILABLE")}]
        positions += [{"who": review.get("reviewer_model"), "view": x.get("note") or "UNAVAILABLE", "evidence": "review.json, " + x["decision_id"]}
                      for x in review.get("rows", []) if b and x.get("decision_id") == b["decision_id"]
                      and (x.get("verdict") == "change" or "the readers differ" in why)]
        positions += [{"who": review.get("reviewer_model"), "view": "%s: %s" % (x["ruling"], x.get("reason") or "UNAVAILABLE"), "evidence": "review.json, open end"}
                      for x in review.get("open_end_rulings", []) if x.get("span") == span]
        positions += [{"who": confirm.get("reviewer_model"), "view": "declined: %s" % x.get("reason"), "evidence": "confirm.json"}
                      for x in (confirm or {}).get("declined", []) if span == x.get("span") or (b and x.get("decision_id") == b["decision_id"])]
        if b and f:
            diff = sorted(k for k in set(b) | set(f) if b.get(k) != f.get(k) and k not in ("decision_id", "chunk_index_in_book"))
            outcome = "boundary kept; fields changed: " + ", ".join(diff) if diff else "unchanged"
        else:
            outcome = "this unit was replaced in the final rows" if b else "this unit is new in the final rows"
        entries.append({"spans": [span], "listed_because": why, "positions": positions, "escalation": "",
                        "ruling": {"by": "", "decision": "", "reason": ""}, "outcome": outcome})
    return {"book": a.book, "rows_sha256": sha(a.final), "entries": entries}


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

    def g5_owed():
        # every change the review asks for is made in the final rows, or the confirm record declines it with a reason
        content = lambda r: json.dumps({k: v for k, v in r.items() if k not in ("chunk_index_in_book", "decision_id")},  # noqa: E731
                                       sort_keys=True, ensure_ascii=False)
        kept = {content(r) for r in final}
        unmade = [r for r in reviewed if content(r) in kept]
        owed = [x["decision_id"] for x in review.get("rows", []) if x.get("verdict") == "change"
                and x["decision_id"] in {r["decision_id"] for r in unmade}]
        owed += [x["span"] for x in review.get("open_end_rulings", []) if x.get("ruling") == "fix"
                 and x["span"] in {r["span"] for r in unmade}]
        declined = set()
        if (confirm and confirm.get("book") == a.book and confirm.get("verdict") == "pass" and confirm.get("rows_sha256") == sha(a.final)
                and confirm.get("reviewer_model") and confirm.get("reviewer_model") != review.get("writer_model")):
            declined = {x.get("decision_id") or x.get("span") for x in confirm.get("declined", []) if str(x.get("reason") or "").strip()}
        left = [x for x in owed if x not in declined]
        gate("G5 confirm: every change the review asks for is made, or declined with a reason", not left, left[:5])

    def g7():
        gate("G7 lane: %s is a book of lane %s" % (a.book, a.lane), a.book in tracks().get(a.lane, []))
        if a.next_book:
            gate("G7 lane: next book %s is in lane %s" % (a.next_book, a.lane), a.next_book in tracks().get(a.lane, []))

    def g6():
        gate("G6 target: book_chunks/%s/chunks.jsonl absent" % a.book,
             not (m8 / "book_chunks" / a.book / "chunks.jsonl").exists())

    def g8():
        want = m8 / "sp_durable" / a.book / "disputes.json"
        if not gate("G8 disputes: record saved at sp_durable/%s/disputes.json" % a.book, want.is_file()):
            return
        rec = json.loads(want.read_text(encoding="utf-8"))
        gate("G8 disputes: book matches and bound to the final rows", rec.get("book") == a.book and rec.get("rows_sha256") == sha(a.final))
        owed, covered, blank = owed_disputes(final, reviewed, review, confirm), set(), []
        said = lambda v: isinstance(v, str) and bool(v.strip())  # noqa: E731
        for e in rec.get("entries", []):
            spans, ruling, positions = e.get("spans") or [], e.get("ruling") or {}, e.get("positions") or []
            covered |= set(spans)
            if not (spans and positions and all(said(p.get("who")) and said(p.get("view")) for p in positions)
                    and all(said(ruling.get(k)) for k in ("by", "decision", "reason")) and said(e.get("outcome"))):
                blank.append(spans[:1] or "an entry with no span")
            moved = any("the boundary moved after the review" in owed.get(s, []) for s in spans)
            if len(set(spans) & set(owed)) > 1 and not moved:   # one entry for many disputes would say nothing about each
                blank.append("one entry for %d disputes" % len(set(spans) & set(owed)))
        left = [s for s in owed if s not in covered]
        words = lambda e: re.findall(r"\w+", str((e.get("ruling") or {}).get("reason") or "").lower())  # noqa: E731
        reasons = [(e.get("spans") or ["?"], (e.get("ruling") or {}).get("reason") or "", words(e)) for e in rec.get("entries", [])]
        thin = [s[0] for s, text, w in reasons if len(w) < 12 or not re.search(r"\d+:\d+", text) or "UNAVAILABLE" in text
                or sum([x for x in w if not x.isdigit()] == [x for x in o if not x.isdigit()] for _, _, o in reasons) > 1]
        gate("G8 disputes: an entry for every objection, difference, moved boundary and low-confidence row", not left,
             f"owed={len(owed)} missing={len(left)} {[(s, owed[s][0]) for s in left[:3]]}")
        gate("G8 disputes: every entry states who held what, who ruled, why, and the outcome", not blank, f"incomplete={len(blank)} {blank[:4]}")
        gate("G8 disputes: no thin ruling (12 words or more, names a verse, not copied from another entry)", not thin, f"thin={len(thin)} {thin[:4]}")

    for name, fn in (("G1", g1), ("G2", g2), ("G3", g3), ("G4", g4), ("G5", g5), ("G5 owed changes", g5_owed), ("G6", g6), ("G7", g7),
                     ("G8", g8)):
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
        "disputes_sha256": sha(m8 / "sp_durable" / a.book / "disputes.json"),
        "gates": GATES,
    }
    (receipts / f"{a.book}_lean_close.json").write_text(json.dumps(receipt, indent=1) + "\n", encoding="utf-8", newline="\n")
    refresh_progress(m8, a.lane, a.next_book)


def refresh_progress(m8: Path, lane: str | None = None, next_book: str | None = None) -> None:
    """Rebuild completion in marathon_progress.yaml from the book_chunks folders on disk.

    Deterministic, so after two lane PRs both touch the file, merging main and re-running
    `--refresh-progress` gives the right result whatever order they merged in.
    """
    prog_path = m8 / "marathon_progress.yaml"
    if not prog_path.exists():
        return
    import yaml
    prog = yaml.safe_load(prog_path.read_text(encoding="utf-8")) or {}
    books = prog.setdefault("book_completion", {})
    order = list(lqc.OSIS_TO_USFM)
    for b in order:
        if (m8 / "book_chunks" / b / "chunks.jsonl").is_file():
            entry = books.get(b) or {}
            entry["status"] = "complete"
            if (m8 / "receipts" / f"{b}_lean_close.json").is_file():
                entry["process"] = "lean_v1"
            books[b] = entry
    prog["books_completed"] = sum(1 for v in prog["book_completion"].values() if (v or {}).get("status") == "complete")
    lanes = prog.setdefault("lanes", {k: {"books": v, "current_book": None} for k, v in LANES.items()})
    for k, v in LANES.items():
        lanes.setdefault(k, {"books": v, "current_book": None})["books"] = v
    if lane in LANES and next_book:
        lanes[lane]["current_book"] = next_book
    for k in lanes:
        cur = lanes[k].get("current_book")
        if cur and (m8 / "book_chunks" / cur / "chunks.jsonl").is_file():
            lanes[k]["current_book"] = next((b for b in LANES[k] if not (m8 / "book_chunks" / b / "chunks.jsonl").is_file()), None)
    # older tools read current_book as one book name: keep it as lane A's cursor (lane B's once A is done)
    prog["current_book"] = next((v["current_book"] for k, v in sorted(lanes.items()) if v.get("current_book")),
                                prog.get("current_book"))
    prog_path.write_text(yaml.safe_dump(prog, sort_keys=False, allow_unicode=True), encoding="utf-8", newline="\n")
    sync_manifest_count(m8, prog["books_completed"])


def sync_manifest_count(m8: Path, books_completed: int) -> None:
    """Keep model_manifest.yaml's top-level books_completed equal to the progress count.

    The T464 docket check fails when the manifest and progress disagree. Only that one
    line is rewritten, so the rest of the manifest keeps its bytes and comments.
    """
    man_path = m8 / "model_manifest.yaml"
    if not man_path.exists():
        return
    text = man_path.read_text(encoding="utf-8")
    new, n = re.subn(r"(?m)^books_completed: \d+$", f"books_completed: {books_completed}", text, count=1)
    if n and new != text:
        man_path.write_text(new, encoding="utf-8", newline="\n")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--book")
    ap.add_argument("--lane", choices=sorted(tracks()))
    ap.add_argument("--final", type=Path)
    ap.add_argument("--reviewed", type=Path)
    ap.add_argument("--review", type=Path)
    ap.add_argument("--refresh-progress", action="store_true",
                    help="only rebuild marathon_progress.yaml from book_chunks (use after merging main)")
    ap.add_argument("--confirm", type=Path)
    ap.add_argument("--next-book")
    ap.add_argument("--close", action="store_true")
    ap.add_argument("--draft-disputes", action="store_true",
                    help="write sp_durable/<Book>/disputes.json from the records on file, rulings left blank; closes nothing")
    ap.add_argument("--m8-root", type=Path, default=lqc.M8)
    a = ap.parse_args(argv)
    if a.refresh_progress:
        refresh_progress(a.m8_root)
        print("marathon_progress.yaml refreshed from book_chunks")
        return 0
    missing = [n for n in ("book", "lane", "final", "reviewed", "review") if getattr(a, n) is None]
    if missing:
        ap.error("required: " + ", ".join("--" + n for n in missing))
    if a.draft_disputes:
        out = a.m8_root / "sp_durable" / a.book / "disputes.json"
        if out.exists():
            print(f"REFUSED: {out} exists; nothing written.")
            return 1
        rec = draft_disputes(a)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"drafted {len(rec['entries'])} entries in {out}; state each ruling before closing")
        return 0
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
