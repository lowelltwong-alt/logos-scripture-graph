"""The lean closer refuses a dropped review change, and a book with no usable record of its disputes (T971)."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
import types
from pathlib import Path

import pytest

CHECKS = Path(__file__).resolve().parents[1] / ".ai/scratch/multi_model_bible_chunking/M8_fable/checks"
OWED = "G5 confirm: every change the review asks for is made, or declined with a reason"
G8 = "G8 disputes: "
SAVED = G8 + "record saved at sp_durable/Heb/disputes.json"
BOUND = G8 + "book matches and bound to the final rows"
COVERS = G8 + "an entry for every objection, difference, moved boundary and low-confidence row"
STATES = G8 + "every entry states who held what, who ruled, why, and the outcome"
THIN = G8 + "no thin ruling (12 words or more, names a verse, not copied from another entry)"


@pytest.fixture
def closer(monkeypatch):
    # coverage and open sentence ends (G2, G3) need the Bible text and are not under test here
    stub = types.ModuleType("lean_quality_check")
    stub.M8 = Path(".")
    stub.check_rows = lambda book, rows: {"coverage_ok": True, "errors": [], "web_verses": 0, "open_ends": []}
    monkeypatch.setitem(sys.modules, "lean_quality_check", stub)
    spec = importlib.util.spec_from_file_location("lean_close_book_under_test", CHECKS / "lean_close_book.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def make_rows(**notes):
    return [{"decision_id": f"d{i}", "book": "Heb", "chunk_index_in_book": i, "span": f"s{i}", "note": notes.get(f"d{i}", "first")}
            for i in (1, 2, 3)]


def reason(n):
    word = ("shepherd", "altar", "harvest", "covenant", "lamp", "gate")[n]
    return f"At 3:{n + 1} the word {word} opens a new sentence, and the rival break splits its one clause in two"


def ruled(record):
    for n, e in enumerate(record["entries"]):
        e["ruling"] = {"by": "checker", "decision": "stands", "reason": reason(n)}
    return record


def unmet(mod, tmp_path, final, reviewed, change=("d2",), fix_spans=(), declined=None, confirm=True, confirmer="checker",
          confirm_list=(), disputes=ruled):
    """The unmet gates. DISPUTES edits the drafted record before it is saved; None saves no record."""
    def put(name, rows):
        path = tmp_path / name
        path.write_bytes("".join(json.dumps(r) + "\n" for r in rows).encode("utf-8"))
        return path

    tmp_path.mkdir(exist_ok=True)
    fin, rev = put("final.jsonl", final), put("reviewed.jsonl", reviewed)
    digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
    review = tmp_path / "review.json"
    review.write_text(json.dumps({
        "book": "Heb", "writer_model": "writer", "reviewer_model": "reader", "rows_sha256": digest(rev),
        "rows": [{"decision_id": r["decision_id"], "verdict": "change" if r["decision_id"] in change else "keep"} for r in reviewed],
        "confirm_list": [{"decision_id": d, "why": "verdicts differ"} for d in confirm_list],
        "open_end_rulings": [{"span": s, "ruling": "fix", "reason": "x"} for s in fix_spans]}), encoding="utf-8")
    conf = None
    if confirm:
        conf = tmp_path / "confirm.json"
        conf.write_text(json.dumps({
            "book": "Heb", "reviewer_model": confirmer, "rows_sha256": digest(fin), "verdict": "pass",
            "checked_decision_ids": [r["decision_id"] for r in final], "declined": declined or []}), encoding="utf-8")
    args = argparse.Namespace(book="Heb", lane="desktop", final=fin, reviewed=rev, review=review, confirm=conf, next_book=None)
    if disputes:
        out = tmp_path / "sp_durable/Heb/disputes.json"
        out.parent.mkdir(parents=True)
        out.write_text(json.dumps(disputes(mod.draft_disputes(args))), encoding="utf-8")
    mod.GATES.clear()
    mod.evaluate(args, tmp_path)
    return [g["gate"] for g in mod.GATES if g["status"] != "MET"]


def test_change_that_was_made_passes(closer, tmp_path):
    assert unmet(closer, tmp_path, make_rows(d2="fixed"), make_rows()) == []


def test_nothing_fixed_and_no_confirm_is_refused(closer, tmp_path):
    # the hole: identical rows needed no confirm, so a requested change could be dropped in silence
    assert unmet(closer, tmp_path, make_rows(), make_rows(), confirm=False) == [OWED]


def test_one_change_made_and_one_dropped_is_refused(closer, tmp_path):
    assert unmet(closer, tmp_path, make_rows(d2="fixed"), make_rows(), change=("d2", "d3")) == [OWED]


def test_open_sentence_end_marked_fix_but_untouched_is_refused(closer, tmp_path):
    assert unmet(closer, tmp_path, make_rows(d2="fixed"), make_rows(), fix_spans=("s1",)) == [OWED]


def test_renumbering_a_row_is_not_a_fix(closer, tmp_path):
    final = make_rows()
    final[1]["decision_id"] = "d2b"
    assert OWED in unmet(closer, tmp_path, final, make_rows())


@pytest.mark.parametrize("reason, confirmer, refused", [
    ("the Greek supports the row as written", "checker", False),
    ("   ", "checker", True),
    ("the Greek supports the row as written", "writer", True),
])
def test_declined_change_needs_a_reason_from_someone_other_than_the_writer(closer, tmp_path, reason, confirmer, refused):
    got = unmet(closer, tmp_path, make_rows(d2="fixed"), make_rows(), change=("d2", "d3"),
                declined=[{"decision_id": "d3", "reason": reason}], confirmer=confirmer)
    assert (OWED in got) is refused


def test_no_disputes_record_is_refused(closer, tmp_path):
    # 26 books closed this way: the record was promised once per batch and nothing checked it
    assert unmet(closer, tmp_path, make_rows(d2="fixed"), make_rows(), disputes=None) == [SAVED]


def test_the_draft_alone_is_refused_because_no_ruling_is_stated(closer, tmp_path):
    assert unmet(closer, tmp_path, make_rows(d2="fixed"), make_rows(), disputes=lambda r: r) == [STATES, THIN]


def test_a_record_for_other_rows_is_refused(closer, tmp_path):
    assert unmet(closer, tmp_path, make_rows(d2="fixed"), make_rows(), disputes=lambda r: {**ruled(r), "rows_sha256": "0" * 64}) == [BOUND]


@pytest.mark.parametrize("why", ["objection", "open end", "readers differ", "low", "medium_low", "moved"])
def test_every_kind_of_hard_decision_needs_its_own_entry(closer, tmp_path, why):
    final, reviewed, kw = make_rows(d2="fixed"), make_rows(), {}
    if why == "open end":
        final, kw["fix_spans"] = make_rows(d2="fixed", d3="fixed"), ("s3",)
    elif why == "readers differ":
        kw["confirm_list"] = ("d3",)
    elif why in ("low", "medium_low"):
        final[2]["confidence"] = reviewed[2]["confidence"] = why
    elif why == "moved":
        final[2]["span"] = "s3-moved"
    span = {"objection": "s2", "moved": "s3-moved"}.get(why, "s3")
    drop = lambda r: {**ruled(r), "entries": [e for e in r["entries"] if e["spans"] != [span]]}  # noqa: E731
    assert unmet(closer, tmp_path / "a", final, reviewed, **kw) == []
    assert unmet(closer, tmp_path / "b", final, reviewed, disputes=drop, **kw) == [COVERS]


@pytest.mark.parametrize("text", [
    "Upheld at 3:1.",  # too short to say what defeats the rival
    "The reader is right and the boundary stands because the text clearly supports it as it was written",  # names no verse
    "UNAVAILABLE: nobody recorded why the boss ruled this way on the boundary at 3:4 in this book",
])
def test_a_thin_ruling_is_refused(closer, tmp_path, text):
    def thin(record):
        ruled(record)["entries"][0]["ruling"]["reason"] = text
        return record
    assert unmet(closer, tmp_path, make_rows(d2="fixed"), make_rows(), disputes=thin) == [THIN]


def test_one_reason_copied_with_only_the_verse_changed_is_refused(closer, tmp_path):
    def copied(record):
        for n, e in enumerate(ruled(record)["entries"]):
            e["ruling"]["reason"] = reason(0).replace("3:1", f"3:{n + 7}")
        return record
    assert unmet(closer, tmp_path, make_rows(d2="fixed", d3="fixed"), make_rows(), change=("d2", "d3"), disputes=copied) == [THIN]


def test_one_entry_for_several_disputes_is_refused(closer, tmp_path):
    def lump(record):
        first = ruled(record)["entries"][0]
        return {**record, "entries": [{**first, "spans": [s for e in record["entries"] for s in e["spans"]]}]}
    assert unmet(closer, tmp_path, make_rows(d2="fixed", d3="fixed"), make_rows(), change=("d2", "d3"), disputes=lump) == [STATES]


def test_the_draft_quotes_the_objection_and_never_overwrites(closer, tmp_path):
    unmet(closer, tmp_path, make_rows(d2="fixed"), make_rows())
    record = json.loads((tmp_path / "sp_durable/Heb/disputes.json").read_text(encoding="utf-8"))
    assert [p["who"] for p in record["entries"][0]["positions"]] == ["writer", "reader"]
    assert record["entries"][0]["outcome"] == "boundary kept; fields changed: note"
    argv = ["--book", "Heb", "--lane", "desktop", "--m8-root", str(tmp_path), "--draft-disputes"]
    for flag, name in (("--final", "final.jsonl"), ("--reviewed", "reviewed.jsonl"), ("--review", "review.json"), ("--confirm", "confirm.json")):
        argv += [flag, str(tmp_path / name)]
    assert closer.main(argv) == 1


def test_the_writer_cannot_confirm_its_own_fixes(closer, tmp_path):
    assert unmet(closer, tmp_path, make_rows(d2="fixed"), make_rows(), confirmer="writer") == ["G5 confirm: reviewer differs from writer"]


def test_desktop_books_are_accepted_only_on_the_desktop_track(closer):
    assert closer.tracks()["desktop"] == closer.DESKTOP_TRACK
    assert not set(closer.DESKTOP_TRACK) & {b for books in closer.LANES.values() for b in books}
