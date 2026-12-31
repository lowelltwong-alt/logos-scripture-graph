#!/usr/bin/env python3
"""Close gate item 1 for Romans: the rows lens L1 read and left without a defect, and every fifth of them, for the merged lanes to audit.
campaign/close_kit/build_lf_support_sample.py refuses Romans, because it wants primary finals with a support or challenge verdict; the
Romans lens reports have findings instead. FRAME: a final row whose span L1 reviewed as it now stands, with no L1 finding of kind DEFECT on
it. SAMPLE: every fifth row of the id-sorted frame, from the first (the rule of gate item 1). The audit is the merged lanes' work, not this tool's.
usage: python -B gen_support_sample_rom.py --write | --check       WRITE SITE: Rom/close/support_sample.v1.json
"""
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
BK = Path(__file__).resolve().parents[1]
OUT = BK / "close" / "support_sample.v1.json"


def build():
    cb = (BK / "rows_v1_final.jsonl").read_bytes()
    rows = [json.loads(x) for x in cb.decode("utf-8").split("\n") if x.strip()]
    read, defect, lenses = {}, set(), []
    for i in range(1, 10):
        p = BK / "review" / "landed" / ("lens_L1_W%d.json" % i)
        b = p.read_bytes()
        d = json.loads(b.decode("utf-8"))
        w = {r["decision_id"]: r["span"] for r in map(json.loads, (x for x in (BK / "writer" / ("W%d_rows.jsonl" % i)).read_text(encoding="utf-8").split("\n") if x.strip()))}
        lenses.append({"path": "Rom/review/landed/" + p.name, "sha256": hashlib.sha256(b).hexdigest()})
        for r in d["rows_checked"]:
            read[w[r["row_id"]]] = r["row_id"]
        defect |= {w[f["row_id"]] for f in d["findings"] if f["kind"] == "DEFECT" and f["row_id"] in w}
    moved = [r["decision_id"] for r in rows if r["span"] not in read]
    frame = sorted(r["decision_id"] for r in rows if r["span"] in read and r["span"] not in defect)
    # the merged close lanes audited the sample before Lowell's joins of 2026-12-22, so it is drawn from the rows as they stood then; a row a join retired or changed drops out
    own = json.loads((BK / "review" / "owner_joins" / "owner_joins.v1.json").read_text(encoding="utf-8"))["parts"].values()
    was = {x["row_id"]: x["before"]["span"] for v in own for x in v["rows_replaced"]}
    was.update({v["row_removed"]["decision_id"]: v["row_removed"]["span"] for v in own})
    then = sorted([i for i in frame if i not in was] + [i for i, sp in was.items() if sp in read and sp not in defect])
    dropped = [i for i in then[::5] if i in was]
    sample = [i for i in then[::5] if i not in was]
    return {"schema": "rom_support_sample.v1", "book": "Rom", "frame_object": "final rows whose span lens L1 read, with no L1 DEFECT on the row",
            "rule": "every 5th of the id-sorted frame, starting at the first, on the 86 rows the close lanes audited; rows that Lowell's joins of 2026-12-22 retired or changed drop out", "tier": "MEASURED", "corpus": {"path": "Rom/rows_v1_final.jsonl",
            "sha256": hashlib.sha256(cb).hexdigest(), "rows": len(rows)}, "lens_reports": lenses,
            "rows_outside_span_changed_after_the_lens": moved, "rows_outside_l1_defect": sorted(r["decision_id"] for r in rows if r["span"] in defect),
            "frame_size": len(frame), "sample_size": len(sample), "sample": sample, "dropped_by_the_joins": dropped, "frame": frame}


def main():
    if sys.argv[1:] not in (["--write"], ["--check"]):
        raise SystemExit("usage: --write | --check")
    doc = build()
    b = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    try:
        have = OUT.read_bytes()
    except FileNotFoundError:
        have = None
    print(json.dumps({k: doc[k] for k in ("frame_size", "sample_size", "sample", "rows_outside_span_changed_after_the_lens")}))
    if sys.argv[1] == "--check":
        print("MATCH" if have == b else "MISMATCH")
        return 0 if have == b else 1
    if have is not None and have != b:
        raise SystemExit("REFUSED: %s exists with other bytes" % OUT.name)
    if have is None:
        OUT.write_bytes(b)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
