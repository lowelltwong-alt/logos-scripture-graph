#!/usr/bin/env python3
"""Compare blind original-language units with lifted M8 units (T1320 calibration).

Inputs: calibration/units/*.jsonl (blind readers), lifts/*.jsonl (M8 lifted, primary edition only:
oshb for Hebrew, rp for Greek). A seam is the token address where a unit starts (passage starts
excluded). Readers wrote addresses as "<ed>:<Book>.<c>.<v>.<nn>"; the brief never defined the "!"
separator, so this tool converts "X.c.v.nn" to "X.c.v!nn" and records that it did (brief defect).

For each passage it reports:
  m8_seams                 M8 seams inside the passage
  reader_seams[r]          each blind reader's seams
  reader_agreement         seams both readers placed (noise baseline for the readers themselves)
  m8_supported             M8 seams at least one reader also placed
  m8_unsupported           M8 seams no reader placed (candidate translation influence, or grain)
  m8_moved                 unsupported M8 seams where both readers place a seam within 2 verses
  consensus_missing_in_m8  seams both readers placed and M8 did not (finer grain or missed seam)
Writes calibration/comparison.json. Usage: python -I tools/compare_calibration.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ol_lib as L  # noqa: E402
import validate_pilot as V  # noqa: E402

PILOT = Path(__file__).resolve().parents[1]
PASSAGES = {  # primary-edition passage bounds used in the briefs
    "Gen": ("oshb", (1, 1), (2, 25)), "Ps": ("oshb", (51, 1), (51, 21)), "Dan": ("oshb", (2, 1), (2, 49)),
    "Joel": ("oshb", (3, 1), (4, 21)), "Rom": ("rp", (14, 23), (16, 24)), "Phlm": ("rp", (1, 1), (1, 25)),
}
DOT = re.compile(r"^((?:oshb|rp|sbl):[1-3]?[A-Za-z]+\.\d+\.\d+)\.(\d{2,3})$")


def norm(a: str) -> tuple[str, bool]:
    m = DOT.match(a)
    return (f"{m.group(1)}!{m.group(2)}", True) if m else (a, False)


def cv_of(a):
    _, _, c, v, n = L.parse_addr(a)
    return c, v, n


def in_passage(book, a):
    ed, b, c, v, n = L.parse_addr(a)
    _, lo, hi = PASSAGES[book]
    return lo <= (c, v) <= hi


def is_start(book, a):
    ed, lo = PASSAGES[book][0], PASSAGES[book][1]
    return a == L.addr(ed, book, lo[0], lo[1], 1)


def verse_distance(book, a, b):
    ed = PASSAGES[book][0]
    order = sorted(L.edition_book(ed, book)["verses"])
    pa, pb = order.index(cv_of(a)[:2]), order.index(cv_of(b)[:2])
    return abs(pa - pb)


def main():
    readers, converted, tiling = {}, 0, {}
    for p in sorted((PILOT / "calibration/units").glob("*.jsonl")):
        name = p.stem
        units = []
        for line in p.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            u = json.loads(line)
            for k in ("first", "last"):
                u[k], c = norm(u[k]); converted += c
            units.append(u)
        readers[name] = units
    out = {"schema": "t1320_calibration_comparison.v1", "address_format_converted": converted,
           "address_format_note": "readers used '.nn' for the token number; the brief did not define '!nn'",
           "tiling": {}, "passages": {}}
    for name, units in readers.items():
        for book, (ed, lo, hi) in PASSAGES.items():
            us = [u for u in units if u["first"].startswith(f"{ed}:{book}.") and in_passage(book, u["first"])]
            if not us:
                continue
            verses = [list(cv) for cv in sorted(L.edition_book(ed, book)["verses"]) if lo <= cv <= hi]
            k, e = V.check_tiling({"edition": ed, "book": book, "verses": verses,
                                   "units": [{"first": u["first"], "last": u["last"]} for u in us]})
            out["tiling"][f"{name}:{book}"] = {"tokens": k, "errors": len(e), "status": V.status(k, e)}
    for book, (ed, lo, hi) in PASSAGES.items():
        lifts = [r for r in V.load_jsonl(PILOT / f"lifts/{book}.lift_records.jsonl") if r["edition"] == ed]
        m8 = sorted({r["ol_first"] for r in lifts if r["ol_first"] and in_passage(book, r["ol_first"])
                     and not is_start(book, r["ol_first"])}, key=lambda a: cv_of(a))
        rs = {}
        for name, units in readers.items():
            seams = sorted({u["first"] for u in units if u["first"].startswith(f"{ed}:{book}.")
                            and in_passage(book, u["first"]) and not is_start(book, u["first"])}, key=lambda a: cv_of(a))
            if seams or any(u["first"].startswith(f"{ed}:{book}.") for u in units):
                rs[name] = seams
        if len(rs) < 2:
            continue
        names = sorted(rs)
        both = sorted(set(rs[names[0]]) & set(rs[names[1]]), key=lambda a: cv_of(a))
        anyr = set().union(*rs.values())
        supported = [s for s in m8 if s in anyr]
        unsupported = [s for s in m8 if s not in anyr]
        moved = [s for s in unsupported
                 if all(any(verse_distance(book, s, x) <= 2 for x in rs[n]) for n in names)]
        cons_missing = [s for s in both if s not in m8]
        union_r = set(rs[names[0]]) | set(rs[names[1]])
        out["passages"][book] = {
            "edition": ed, "m8_seams": m8, "reader_seams": rs,
            "reader_agreement": {"both": len(both), "union": len(union_r),
                                 "ratio": round(len(both) / len(union_r), 3) if union_r else None},
            "m8_supported": supported, "m8_unsupported": unsupported, "m8_moved": moved,
            "consensus_missing_in_m8": cons_missing,
            "subverse_seams": {n: [s for s in rs[n] if cv_of(s)[2] != 1] for n in names},
        }
    tot = lambda k: sum(len(v[k]) for v in out["passages"].values())
    out["totals"] = {"m8_seams": tot("m8_seams"), "m8_supported": tot("m8_supported"),
                     "m8_unsupported": tot("m8_unsupported"), "m8_moved": tot("m8_moved"),
                     "consensus_missing_in_m8": tot("consensus_missing_in_m8")}
    (PILOT / "calibration/comparison.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"status": "GREEN", "totals": out["totals"], "converted": converted,
                      "tiling_red": [k for k, v in out["tiling"].items() if v["status"] != "GREEN"]}))


if __name__ == "__main__":
    main()
