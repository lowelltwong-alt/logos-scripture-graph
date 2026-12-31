#!/usr/bin/env python3
"""Exact-tiling checker: decisions must cover a WEB verse range exactly —
no gaps, no overlaps, no out-of-range verses, canonical order. (WEB numbering;
spans are always WEB.)

Usage: check_tiling.py FILE --range Matt.1.1-Matt.2.23
FILE = part file ({"decisions":[...]}), rows JSONL, or list JSON. Spans read
from each decision's "span" field ("Matt.C.V-Matt.C.V" or single verse;
a leading "web:" prefix is tolerated).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from matt_lib import LAST_VERSE, expand_ref_token


def rows_from(p: Path):
    text = p.read_text(encoding="utf-8-sig")
    if p.suffix == ".jsonl":
        return [json.loads(l) for l in text.splitlines() if l.strip()]
    data = json.loads(text)
    if isinstance(data, dict):
        return data.get("decisions", [v for v in data.values() if isinstance(v, dict)])
    return data


def _bad_ends(tok: str) -> list[str]:
    """Matt T2 logic change: matt_lib.expand_ref_token CLAMPS a range end to real verses, so a span or --range
    written to end at 28:21 or 29:1 would tile silently as if it ended at 28:20. Every written end must name a WEB
    verse (WEB = RP numbering in Matthew); the ends that do not are returned."""
    m = re.match(r"^(?:(?:web|rp|sbl):)?Matt\.(\d+)\.(\d+)(?:-(?:Matt\.)?(\d+)(?:\.(\d+))?)?$", tok.strip())
    if not m:
        return []
    ends = [(int(m.group(1)), int(m.group(2)))]
    if m.group(3) is not None:
        ends.append((ends[0][0], int(m.group(3))) if m.group(4) is None else (int(m.group(3)), int(m.group(4))))
    return ["%d:%d" % e for e in ends if not 1 <= e[1] <= LAST_VERSE.get(e[0], 0)]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file", type=Path)
    ap.add_argument("--range", required=True, dest="rng")
    args = ap.parse_args()
    want = expand_ref_token(args.rng.replace("web:", ""))
    if not want or _bad_ends(args.rng.replace("web:", "")):
        print(json.dumps({"status": "RED", "error": f"bad range {args.rng!r}"}))
        return 1
    problems = []
    seen: list[tuple[int, int]] = []
    prev_last = None
    for row in rows_from(args.file):
        did = row.get("decision_id", "?")
        span = str(row.get("span", "")).replace("web:", "")
        pairs = expand_ref_token(span)
        if not pairs or _bad_ends(span):
            problems.append(f"{did}: unparseable span, or a span end that names no verse, {span!r}")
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
            problems.append(f"{label}: Matt.{c}.{v}")
    print(json.dumps({"file": args.file.name, "range": args.rng,
                      "verses_expected": len(want), "verses_covered": len(set(seen)),
                      "decisions": len([1 for _ in rows_from(args.file)]),
                      "problems": problems,
                      "status": "GREEN" if not problems else "RED"}, indent=1))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
