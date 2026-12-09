#!/usr/bin/env python3
"""Bind the hand classes of John's corpus-wide sweep to one corpus: the hand record campaign/_cwo_parity.py reads (lists adapter).

The orchestrator classes nothing here. Each order's hit list comes from a run of the installed sweep over the corpus. Each hit's
class comes, by exact match on (order, row, field, text or match), from the last installed coverage report
(review/cwo_john_post_fixup3_report.v1.json, dispositions INFERRED by the readers named there) or, for a hit whose text a later
fix-up moved, from the supplement record (close/cwo_hand_supplement.v1.json), which transcribes a boss lane's reading of that exact
hit (REPORTED). A hit with no class, or with a class outside CLEARS, stays residual. Book-specific port of
campaign/close_kit/gen_cwo_hand_record.py, whose review-record form John's reports do not have.

usage (from SP): python -B John/close/gen_cwo_hand_record_john.py --corpus rows_v1_final.jsonl [--check]
"""
import argparse
import collections
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BK.parent / "campaign"))
from _cwo_parity import hits_digest  # noqa: E402

REPORT = "review/cwo_john_post_fixup3_report.v1.json"
SUPP = "close/cwo_hand_supplement.v1.json"
OUT = "close/cwo_hand_record.v1.json"
CLEARS = ("kept", "kept_context_moved", "not_defect", "not_defect_kept_context_moved", "not_defect_recorded")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
key = lambda o, h: (o, h["row"], h["field"], h.get("text") if "text" in h else (h.get("match"), h.get("context")))  # noqa: E731


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", required=True)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    K = json.loads((BK / "close" / "close_params.v1.json").read_text(encoding="utf-8"))["constants"]["CWO"]
    with tempfile.TemporaryDirectory() as t:
        out = Path(t) / "sweep.json"
        r = subprocess.run([sys.executable, "-B", str(BK / K["sweep_tool"]), a.corpus, "--out", str(out)], capture_output=True, cwd=str(BK))
        if r.returncode:
            raise SystemExit("REFUSED: the sweep failed: %s" % r.stderr.decode("utf-8", "replace")[-300:])
        sweep = json.loads(out.read_text(encoding="utf-8"))
    rep_b, sup_b = (BK / REPORT).read_bytes(), (BK / SUPP).read_bytes()
    rep, sup = json.loads(rep_b), json.loads(sup_b)
    if sup.get("book") != "John":
        raise SystemExit("REFUSED: the supplement names another book (E-65)")
    cls = {key(o, h): (h.get("disposition"), "report") for o, v in rep["orders"].items() for h in v.get("hits") or []}
    for h in sup["hits"]:
        k = key(h["order"], h)
        if k in cls:
            raise SystemExit("REFUSED: the supplement re-classes a hit the report already classes")
        cls[k] = (h["class"], "supplement")
    orders = {}
    for o, _ in K["counters"]:
        hits = sweep[o]
        got = [cls.get(key(o, h)) for h in hits]
        tally = collections.Counter(c[0] for c in got if c)
        cleared = sum(1 for c in got if c and c[0] in CLEARS)
        orders[o] = {"order": o, "hits": len(hits), "hits_sha256": hits_digest(hits), "joined": sum(1 for c in got if c),
                     "from_supplement": sum(1 for c in got if c and c[1] == "supplement"),
                     "classes": dict(sorted(tally.items())), "residual": len(hits) - cleared}
    doc = {"schema": "m8_cwo_hand_record.v1", "book": "John", "corpus": a.corpus, "corpus_sha256": sha((BK / a.corpus).read_bytes()),
           "tier": "MEASURED (the sweep, the exact-match joins and the digests); INFERRED or REPORTED (the classes, from the records named here)",
           "classes_from": [{"path": REPORT, "sha256": sha(rep_b)}, {"path": SUPP, "sha256": sha(sup_b)}],
           "clearing_classes": sorted(CLEARS), "orders": orders}
    data = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    target = BK / OUT
    if a.check:
        print("MATCH" if target.is_file() and target.read_bytes() == data else "DIFFERS")
        return
    if target.exists() and target.read_bytes() != data:
        raise SystemExit("REFUSED: %s exists with other bytes" % OUT)
    target.write_bytes(data)
    print(json.dumps({"sha256": sha(data), "residual": {k: v["residual"] for k, v in orders.items() if v["hits"]}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
