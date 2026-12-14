"""Tests for the M8 lean per-book process tools (T680)."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
CHECKS = ROOT / ".ai" / "scratch" / "multi_model_bible_chunking" / "M8_fable" / "checks"
RUTH = CHECKS.parent / "book_chunks" / "Ruth" / "chunks.jsonl"


def _load(name: str):
    sys.path.insert(0, str(CHECKS))
    spec = importlib.util.spec_from_file_location(name, CHECKS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


lqc = _load("lean_quality_check")
lcb = _load("lean_close_book")
lcb.LANES["T"] = ["Ruth", "1Sam"]  # test-only lane holding the fixture book

pytestmark = pytest.mark.skipif(not (RUTH.is_file() and lqc.WEB_ZIP.is_file()), reason="needs Ruth chunks and WEB zip")


def _rows():
    return [json.loads(l) for l in RUTH.open(encoding="utf-8") if l.strip()]


def _write_rows(path: Path, rows) -> Path:
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8", newline="\n")
    return path


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _review(rows, reviewed: Path, **over):
    rec = {"book": "Ruth", "writer_model": "writer-x", "reviewer_model": "reviewer-y",
           "rows_sha256": _sha(reviewed),
           "rows": [{"decision_id": r["decision_id"], "verdict": "keep", "note": ""} for r in rows],
           "open_end_rulings": []}
    rec.update(over)
    return rec


def _run(tmp_path, final, reviewed, review, confirm=None, close=False):
    return _run_lane(tmp_path, final, reviewed, review, confirm, close)


def _run_lane(tmp_path, final, reviewed, review, confirm=None, close=False):
    (tmp_path / "m8").mkdir(exist_ok=True)
    rp = tmp_path / "review.json"
    rp.write_text(json.dumps(review), encoding="utf-8")
    argv = ["--book", "Ruth", "--lane", "T", "--final", str(final), "--reviewed", str(reviewed), "--review", str(rp),
            "--m8-root", str(tmp_path / "m8"), "--next-book", "1Sam"]
    if confirm is not None:
        cp = tmp_path / "confirm.json"
        cp.write_text(json.dumps(confirm), encoding="utf-8")
        argv += ["--confirm", str(cp)]
    _rule_disputes(tmp_path / "m8", argv)
    if close:
        argv.append("--close")
    return lcb.main(argv)


def _rule_disputes(m8, argv):
    """Save a complete disputes record (G8, T971), so that each refusal below still comes from the gate under test."""
    path = m8 / "sp_durable" / "Ruth" / "disputes.json"
    path.unlink(missing_ok=True)
    assert lcb.main(argv + ["--draft-disputes"]) == 0
    rec = json.loads(path.read_text(encoding="utf-8"))
    for n, e in enumerate(rec["entries"]):
        seam = e["spans"][0].split("-")[-1].removeprefix("Ruth.").replace(".", ":")
        e["ruling"] = {"by": "checker", "decision": "stands",
                       "reason": f"The scene closes at {seam}, entry{'abcdefghijklmnopqrstuvwxyz'[n]}, and the rival break would split one speech in two"}
    path.write_text(json.dumps(rec), encoding="utf-8")


def test_quality_check_ruth_is_clean():
    rep = lqc.check_rows("Ruth", _rows())
    assert rep["coverage_ok"] and rep["web_verses"] == 85 and rep["open_ends"] == []


def test_quality_check_detects_gap_and_overlap():
    rows = _rows()
    assert not lqc.check_rows("Ruth", rows[1:])["coverage_ok"]
    assert not lqc.check_rows("Ruth", rows + rows[-1:])["coverage_ok"]


def test_close_happy_path_writes_book(tmp_path):
    rows = _rows()
    p = _write_rows(tmp_path / "rows.jsonl", rows)
    assert _run(tmp_path, p, p, _review(rows, p), close=True) == 0
    out = tmp_path / "m8" / "book_chunks" / "Ruth" / "chunks.jsonl"
    assert out.read_bytes() == p.read_bytes()
    receipt = json.loads((tmp_path / "m8" / "receipts" / "Ruth_lean_close.json").read_text())
    assert receipt["process"] == "LEAN_BOOK_PROCESS.v1" and all(g["status"] == "MET" for g in receipt["gates"])
    # a second close of the same book is refused (G6)
    assert _run(tmp_path, p, p, _review(rows, p), close=True) == 1


def test_close_refuses_same_model_review(tmp_path):
    rows = _rows()
    p = _write_rows(tmp_path / "rows.jsonl", rows)
    assert _run(tmp_path, p, p, _review(rows, p, reviewer_model="writer-x"), close=True) == 1
    assert not (tmp_path / "m8" / "book_chunks").exists()


def test_close_refuses_partial_review(tmp_path):
    rows = _rows()
    p = _write_rows(tmp_path / "rows.jsonl", rows)
    rec = _review(rows, p)
    rec["rows"] = rec["rows"][:-1]
    assert _run(tmp_path, p, p, rec) == 1


def test_changed_rows_need_confirm_covering_neighbours(tmp_path):
    rows = _rows()
    reviewed = _write_rows(tmp_path / "reviewed.jsonl", rows)
    final_rows = [dict(r) for r in rows]
    final_rows[5]["boundary_rationale"] = "corrected wording"
    final = _write_rows(tmp_path / "final.jsonl", final_rows)
    review = _review(rows, reviewed)
    assert _run(tmp_path, final, reviewed, review) == 1  # no confirm
    ids = [r["decision_id"] for r in final_rows]
    confirm = {"book": "Ruth", "reviewer_model": "reviewer-z", "rows_sha256": _sha(final),
               "checked_decision_ids": ids[5:6], "verdict": "pass"}
    assert _run(tmp_path, final, reviewed, review, confirm) == 1  # neighbours missing
    confirm["checked_decision_ids"] = ids[4:7]
    assert _run(tmp_path, final, reviewed, review, confirm) == 0


def test_open_end_needs_ruling(tmp_path):
    rows = _rows()
    # merge nothing; split row 0 at a verse whose WEB text ends without a stop to create an open end
    verses = lqc.web_verses("RUT")
    keys = list(verses)
    open_key = next(k for k in keys[:-1] if verses[k].rstrip(lqc.CLOSERS)[-1:] not in ".?!")
    i = keys.index(open_key)
    cuts = [(keys[0], open_key), (keys[i + 1], keys[-1])]
    synth = []
    for n, (a, b) in enumerate(cuts, 1):
        r = dict(rows[0])
        r.update(span=f"Ruth.{a[0]}.{a[1]}-Ruth.{b[0]}.{b[1]}", chunk_index_in_book=n, decision_id=f"T-{n}",
                 boundary_rationale="test", device_notes="")
        synth.append(r)
    p = _write_rows(tmp_path / "rows.jsonl", synth)
    rec = _review(synth, p)
    assert _run(tmp_path, p, p, rec) == 1
    rec["open_end_rulings"] = [{"span": synth[0]["span"], "ruling": "accept", "reason": "speech intro kept with its frame"}]
    assert _run(tmp_path, p, p, rec) == 0


def test_lanes_cover_every_open_book_exactly_once():
    real = {k: v for k, v in lcb.LANES.items() if k in ("A", "B")}
    books = real["A"] + real["B"]
    assert len(books) == len(set(books))
    assert set(books) <= set(lqc.OSIS_TO_USFM)
    assert real["A"][0] == "Rom" and real["B"][0] == "Hos"


def test_close_refuses_book_outside_lane(tmp_path):
    rows = _rows()
    p = _write_rows(tmp_path / "rows.jsonl", rows)
    rp = tmp_path / "review.json"
    rp.write_text(json.dumps(_review(rows, p)), encoding="utf-8")
    (tmp_path / "m8").mkdir()
    argv = ["--book", "Ruth", "--lane", "A", "--final", str(p), "--reviewed", str(p), "--review", str(rp),
            "--m8-root", str(tmp_path / "m8")]
    _rule_disputes(tmp_path / "m8", argv)
    assert lcb.main(argv + ["--close"]) == 1
    assert [g["gate"] for g in lcb.GATES if g["status"] != "MET"] == ["G7 lane: Ruth is a book of lane A"]
    assert not (tmp_path / "m8" / "book_chunks").exists()


def test_refresh_progress_is_order_independent(tmp_path):
    m8 = tmp_path / "m8"
    for b in ("Ruth", "Hos"):
        (m8 / "book_chunks" / b).mkdir(parents=True)
        (m8 / "book_chunks" / b / "chunks.jsonl").write_text("{}\n", encoding="utf-8")
    (m8 / "marathon_progress.yaml").write_text(
        "model_id: M8_fable\nbooks_completed: 1\nbook_completion:\n  Ruth:\n    status: complete\ncurrent_book: Rom\n",
        encoding="utf-8")
    assert lcb.main(["--refresh-progress", "--m8-root", str(m8)]) == 0
    import yaml
    prog = yaml.safe_load((m8 / "marathon_progress.yaml").read_text(encoding="utf-8"))
    assert prog["books_completed"] == 2
    assert list(prog["book_completion"]) == ["Ruth", "Hos"]
    assert prog["lanes"]["A"]["books"][0] == "Rom" and prog["lanes"]["B"]["books"][0] == "Hos"


def test_refresh_progress_keeps_model_manifest_count_in_step(tmp_path):
    """T900: the T464 docket fails when model_manifest and progress disagree on books_completed."""
    m8 = tmp_path / "m8"
    for b in ("Ruth", "Hos"):
        (m8 / "book_chunks" / b).mkdir(parents=True)
        (m8 / "book_chunks" / b / "chunks.jsonl").write_text("{}\n", encoding="utf-8")
    (m8 / "marathon_progress.yaml").write_text(
        "model_id: M8_fable\nbooks_completed: 1\nbook_completion:\n  Ruth:\n    status: complete\n", encoding="utf-8")
    manifest = "model_id: M8_fable\n# kept comment\nbooks_completed: 1\nbooks_total: 66\nnested:\n  books_completed: 9\n"
    (m8 / "model_manifest.yaml").write_text(manifest, encoding="utf-8")
    assert lcb.main(["--refresh-progress", "--m8-root", str(m8)]) == 0
    assert (m8 / "model_manifest.yaml").read_text(encoding="utf-8") == manifest.replace(
        "\nbooks_completed: 1\n", "\nbooks_completed: 2\n")
