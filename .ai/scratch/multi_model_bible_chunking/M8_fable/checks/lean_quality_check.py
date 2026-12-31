#!/usr/bin/env python3
"""Lean per-book mechanical quality check for M8 chunk files (LEAN_BOOK_PROCESS.v1).

Reads the immutable WEB USFM zip under data/raw/bible/eng-web/usfm/ (read-only)
and, for each closed book under book_chunks/<Book>/chunks.jsonl, checks:

  1. coverage  - spans tile the book's WEB verses exactly once, in order (hard).
  2. open_end  - a chunk (other than the last) ends on a WEB verse whose text does not
                 end with . ? ! (after closing quotes/brackets). Such a cut may split an
                 English sentence or a quotation from its introduction. It is allowed only
                 when the row says so: a `continuation` field or the word "continuation"
                 in boundary_rationale / device_notes. Unflagged open ends are reported as
                 findings for the independent reviewer (soft; --strict makes them fail).

This is a WEB-English heuristic. It does not judge Hebrew cola or Greek clauses;
the independent full-read review does that.

Usage:
  python lean_quality_check.py                 # all books with a chunks.jsonl
  python lean_quality_check.py --book John     # one book
  python lean_quality_check.py --strict        # open ends fail too
  python lean_quality_check.py --json out.json # machine-readable report
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

M8 = Path(__file__).resolve().parents[1]
ROOT = Path(__file__).resolve().parents[5]
WEB_ZIP = ROOT / "data" / "raw" / "bible" / "eng-web" / "usfm" / "eng-web_usfm.zip"

OSIS_TO_USFM = {
    "Gen": "GEN", "Exod": "EXO", "Lev": "LEV", "Num": "NUM", "Deut": "DEU", "Josh": "JOS",
    "Judg": "JDG", "Ruth": "RUT", "1Sam": "1SA", "2Sam": "2SA", "1Kgs": "1KI", "2Kgs": "2KI",
    "1Chr": "1CH", "2Chr": "2CH", "Ezra": "EZR", "Neh": "NEH", "Esth": "EST", "Job": "JOB",
    "Ps": "PSA", "Prov": "PRO", "Eccl": "ECC", "Song": "SNG", "Isa": "ISA", "Jer": "JER",
    "Lam": "LAM", "Ezek": "EZK", "Dan": "DAN", "Hos": "HOS", "Joel": "JOL", "Amos": "AMO",
    "Obad": "OBA", "Jonah": "JON", "Mic": "MIC", "Nah": "NAM", "Hab": "HAB", "Zeph": "ZEP",
    "Hag": "HAG", "Zech": "ZEC", "Mal": "MAL", "Matt": "MAT", "Mark": "MRK", "Luke": "LUK",
    "John": "JHN", "Acts": "ACT", "Rom": "ROM", "1Cor": "1CO", "2Cor": "2CO", "Gal": "GAL",
    "Eph": "EPH", "Phil": "PHP", "Col": "COL", "1Thess": "1TH", "2Thess": "2TH", "1Tim": "1TI",
    "2Tim": "2TI", "Titus": "TIT", "Phlm": "PHM", "Heb": "HEB", "Jas": "JAS", "1Pet": "1PE",
    "2Pet": "2PE", "1John": "1JN", "2John": "2JN", "3John": "3JN", "Jude": "JUD", "Rev": "REV",
}
SPAN_RE = re.compile(r"^([1-4]?[A-Za-z]+)\.(\d+)\.(\d+)-([1-4]?[A-Za-z]+)\.(\d+)\.(\d+)$")
# Paragraph-level markers whose line content is not running verse text.
NON_TEXT_LINE = re.compile(r"^\\(id|ide|h|toc\d|mt\d?|ms\d?|mr|s\d?|sr|r|d|sp|qa|cl|rem)\b")
CLOSERS = " \u201d\u2019\"')]\u00bb"


def web_verses(usfm_code: str) -> dict[tuple[int, int], str]:
    with zipfile.ZipFile(WEB_ZIP) as z:
        names = [n for n in z.namelist() if Path(n).name[3:6] == usfm_code and n.endswith(".usfm")]
        if len(names) != 1:
            raise SystemExit(f"expected one WEB USFM file for {usfm_code}, found {names}")
        text = z.read(names[0]).decode("utf-8")
    text = re.sub(r"\\f .*?\\f\*", "", text, flags=re.S)
    text = re.sub(r"\\x .*?\\x\*", "", text, flags=re.S)
    verses: dict[tuple[int, int], str] = {}
    chapter, current = 0, None
    for line in text.split("\n"):
        m = re.match(r"\\c (\d+)", line)
        if m:
            chapter, current = int(m.group(1)), None
            continue
        if NON_TEXT_LINE.match(line):
            continue
        for part in re.split(r"(\\v \d+[a-z]?\s)", line):
            mv = re.match(r"\\v (\d+)", part)
            if mv:
                current = (chapter, int(mv.group(1)))
                verses[current] = ""
                continue
            if current:
                cleaned = re.sub(r"\|[^\\]*?(?=\\)", "", part)      # word-level attributes
                cleaned = re.sub(r"\\[a-z0-9]+\*?", "", cleaned)    # character markers
                verses[current] += " " + cleaned
    return {k: " ".join(v.split()) for k, v in verses.items()}


def flagged_continuation(row: dict) -> bool:
    if row.get("continuation"):
        return True
    blob = " ".join(str(row.get(k) or "") for k in ("boundary_rationale", "device_notes"))
    return "continuation" in blob.lower()


def check_book(book: str) -> dict:
    rows = [json.loads(l) for l in (M8 / "book_chunks" / book / "chunks.jsonl").open(encoding="utf-8") if l.strip()]
    return check_rows(book, rows)


def check_rows(book: str, rows: list[dict]) -> dict:
    verses = web_verses(OSIS_TO_USFM[book])
    keys = list(verses)
    pos = {k: i for i, k in enumerate(keys)}
    covered, open_ends, errors = [], [], []
    for i, row in enumerate(rows):
        m = SPAN_RE.fullmatch(row.get("span", ""))
        if not m or m.group(1) != book or m.group(4) != book:
            errors.append(f"bad span {row.get('span')!r}")
            continue
        a, b = (int(m.group(2)), int(m.group(3))), (int(m.group(5)), int(m.group(6)))
        if a not in pos or b not in pos:
            errors.append(f"span outside WEB versification {row['span']}")
            continue
        covered += keys[pos[a]: pos[b] + 1]
        tail = verses[b].rstrip(CLOSERS)
        if i < len(rows) - 1 and tail and tail[-1] not in ".?!" and not flagged_continuation(row):
            open_ends.append({"span": row["span"], "decision_id": row.get("decision_id"),
                              "ends_with": verses[b][-60:]})
    # WEB numbers five verses that carry no words (Luke 17:36, Acts 8:37, 15:34, 24:7, Romans 16:25). A span may take one in
    # or leave it out; every verse that has words must still be covered exactly once, in order.
    taken = set(covered)
    coverage_ok = not errors and covered == [k for k in keys if verses[k] or k in taken]
    return {"book": book, "chunks": len(rows), "web_verses": len(keys), "coverage_ok": coverage_ok,
            "errors": errors, "open_ends": open_ends}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--book")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--json", type=Path)
    args = ap.parse_args()
    books = [args.book] if args.book else [b for b in OSIS_TO_USFM if (M8 / "book_chunks" / b / "chunks.jsonl").is_file()]
    reports = [check_book(b) for b in books]
    failed = False
    for r in reports:
        status = "OK" if r["coverage_ok"] else "COVERAGE-FAIL"
        print(f"{r['book']:6} {status:13} chunks={r['chunks']:4} verses={r['web_verses']:5} unflagged_open_ends={len(r['open_ends'])}")
        for e in r["errors"][:5]:
            print(f"       error: {e}")
        for o in r["open_ends"]:
            print(f"       open end {o['span']}: ...{o['ends_with']}")
        failed |= not r["coverage_ok"] or (args.strict and bool(r["open_ends"]))
    total = sum(r["chunks"] for r in reports)
    opens = sum(len(r["open_ends"]) for r in reports)
    print(f"books={len(reports)} chunks={total} unflagged_open_ends={opens}")
    if args.json:
        args.json.write_text(json.dumps(reports, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
