#!/usr/bin/env python3
"""Exact-tiling checker: decisions must cover a WEB verse range exactly —
no gaps, no overlaps, no out-of-range verses, canonical order. (WEB numbering;
spans are always WEB.)

Usage: check_tiling.py FILE --range Rev.1.1-Rev.2.29
FILE = part file ({"decisions":[...]}), rows JSONL, or list JSON. Spans read
from each decision's "span" field ("Rev.C.V-Rev.C.V" or single verse;
a leading "web:" prefix is tolerated).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rev_lib import LAST_VERSE, expand_ref_token
import re


def _span_ends(span: str) -> list[tuple[int, int]]:
    """Rev T2 logic change: the start and end verses a span names as written. expand_ref_token clamps a range end to
    the last real verse, so a span written to end at 12:18 would silently tile to 12:17; 12:18 is SBLGNT's alone
    and names no WEB verse."""
    m = re.match(r"^(?:(?:web|rp|sbl):)?Rev\.(\d+)\.(\d+)(?:-(?:Rev\.)?(\d+)(?:\.(\d+))?)?$", span.strip())
    if not m:
        return []
    c1, v1 = int(m.group(1)), int(m.group(2))
    if m.group(3) is None:
        return [(c1, v1)]
    c2, v2 = (c1, int(m.group(3))) if m.group(4) is None else (int(m.group(3)), int(m.group(4)))
    return [(c1, v1), (c2, v2)]


def rows_from(p: Path):
    text = p.read_text(encoding="utf-8-sig")
    if p.suffix == ".jsonl":
        return [json.loads(l) for l in text.splitlines() if l.strip()]
    data = json.loads(text)
    if isinstance(data, dict):
        return data.get("decisions", [v for v in data.values() if isinstance(v, dict)])
    return data


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file", type=Path)
    ap.add_argument("--range", required=True, dest="rng")
    args = ap.parse_args()
    want = expand_ref_token(args.rng.replace("web:", ""))
    if not want or any(not 1 <= v <= LAST_VERSE.get(c, 0) for c, v in _span_ends(args.rng.replace("web:", ""))):   # Rev TB ruling (TA1 D2): a --range end that names no WEB verse is refused, not clamped
        print(json.dumps({"status": "RED", "error": f"bad range {args.rng!r}"}))
        return 1
    problems = []
    seen: list[tuple[int, int]] = []
    prev_last = None
    for row in rows_from(args.file):
        did = row.get("decision_id", "?")
        span = str(row.get("span", "")).replace("web:", "")
        pairs = expand_ref_token(span)
        if pairs and any(not 1 <= v <= LAST_VERSE.get(c, 0) for c, v in _span_ends(span)):   # Rev T2 logic change
            problems.append(f"{did}: span {span!r} names a verse WEB does not print (past its chapter's last WEB verse; 12:18 is SBLGNT's alone)")
            continue
        if not pairs:
            problems.append(f"{did}: unparseable span {span!r}")
            continue
        if prev_last is not None and pairs[0] <= prev_last:
            problems.append(f"{did}: out of canonical order or overlaps previous "
                            f"(starts {pairs[0]}, previous ended {prev_last})")
        prev_last = pairs[-1]
        seen.extend(pairs)
    dup = sorted({p for p in seen if seen.count(p) > 1})
    missing = sorted(set(want) - set(seen))
    outside = sorted(set(seen) - set(want))
    for label, items in (("overlap", dup), ("gap", missing), ("outside_range", outside)):
        for c, v in items[:20]:
            problems.append(f"{label}: Rev.{c}.{v}")
    print(json.dumps({"file": args.file.name, "range": args.rng,
                      "verses_expected": len(want), "verses_covered": len(set(seen)),
                      "decisions": len([1 for _ in rows_from(args.file)]),
                      "problems": problems,
                      "status": "GREEN" if not problems else "RED"}, indent=1))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
