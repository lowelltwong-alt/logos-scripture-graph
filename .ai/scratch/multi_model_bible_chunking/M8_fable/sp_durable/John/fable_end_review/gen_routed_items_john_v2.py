#!/usr/bin/env python3
"""Write John's fable_end_review/routed_items.v1.jsonl: every ruling routed to the end review, plus the TF-5 arm-b items.

Part 1 is campaign/close_kit/gen_routed_items.items() over the rulings that close/lane_params.v1.json lists (r1-r3,
the primary-round routing and the boss-round routing), byte-for-byte what that tool writes. Part 2 is the 18
CWO-JOHN-05b arm-b items, which no ruling record carries; they are sliced from review/cwo_john_tf5_sweep_report.v1.json
exactly as the first generator (fable_end_review/gen_routed_items.py, the r1/r2 version) sliced them. This version
replaces that one because the list it wrote predates r3, S2-03's decision-text route and PR-01..PR-16.

usage (from SP): python -B John/fable_end_review/gen_routed_items_john_v2.py [--check | --expect-before SHA]
"""
import argparse
import hashlib
import json
import sys
from collections import OrderedDict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BK = Path(__file__).resolve().parents[1]
SP = BK.parent
sys.path.insert(0, str(SP / "campaign" / "close_kit"))
import gen_routed_items as g  # noqa: E402

sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
TF5 = BK / "review" / "cwo_john_tf5_sweep_report.v1.json"
TARGET = BK / "fable_end_review" / "routed_items.v1.jsonl"


def build():
    p = json.loads((BK / "close" / "lane_params.v1.json").read_text(encoding="utf-8"))
    items = g.items("John", p["rulings"])
    tb = TF5.read_bytes()
    by = OrderedDict()
    for h in json.loads(tb)["orders"]["CWO-JOHN-05b"]:
        by.setdefault(h["row"][-6:], []).append(h)
    for row, hs in by.items():
        items.append({"schema": "m8_fable_end_review_item.v1", "book": "John", "id": "CWO-JOHN-05b:" + row,
                      "from": "cwo_john_tf5_sweep_report (arm b released; S2-03)", "ruling": "adopt",
                      "decision": "Open question(s) disclosed in %s before FIXUP-2 removed the pipeline wording; the "
                                  "questions stay on this list unchanged." % row,
                      "order": None, "hits": [{"field": h["field"], "match": h["match"], "context": h["context"]}
                                             for h in hs],
                      "source": "review/%s sha256 %s" % (TF5.name, sha(tb)), "status": g.STATUS})
    ids = [i["id"] for i in items]
    if len(set(ids)) != len(ids):
        raise SystemExit("REFUSED: item ids repeat")
    return "".join(json.dumps(i, ensure_ascii=False) + "\n" for i in items).encode("utf-8"), ids


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--expect-before")
    ap.add_argument("--out", help="write here instead of the target (staging)")
    a = ap.parse_args()
    data, ids = build()
    if a.check:
        print("MATCH" if TARGET.is_file() and TARGET.read_bytes() == data else "DIFFERS")
        return
    if a.out:
        Path(a.out).write_bytes(data)
    else:
        if TARGET.exists() and TARGET.read_bytes() != data and sha(TARGET.read_bytes()) != a.expect_before:
            raise SystemExit("REFUSED: the target exists with other bytes and --expect-before does not name them")
        TARGET.write_bytes(data)
    print(json.dumps({"items": len(ids), "sha256": sha(data), "ids": ids}, ensure_ascii=False))


if __name__ == "__main__":
    main()
