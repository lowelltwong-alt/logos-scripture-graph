#!/usr/bin/env python3
"""Close gate item 1 for Revelation: the final rows both first lenses read and left without a defect, and every fifth of them, for
the merged lanes to audit.

Ported 2026-12-22 by CK1 (rev_close_kit_build_ck1_a1#e1) from Rom/close/gen_support_sample_rom.py, by reading. Revelation has two
first lenses per part, L1 (claude-opus-5-5) and L1F (claude-fable-5-2), on ten parts; their reports carry rows_checked and findings
of kind DEFECT. Each report names the rows file it read (rows_file.path); a row id is turned into a
span through that file, so a row whose span changed after the lenses falls out of the frame.
FRAME: a final row whose span BOTH first lenses read as it now stands, with no DEFECT finding of either lens on it.
SAMPLE: every fifth row of the id-sorted frame, from the first (the rule of gate item 1). RULED 2026-12-22 (the coordinating session; applied by
the CK1B boss): the frame is the rows BOTH first lenses read. The record also counts the frame under L1 alone and lists, by id and with the
lens findings that exclude it, each row L1 alone would keep: those rows stand outside the frame. The audit is the merged
lanes' work, not this tool's. usage: python -B gen_support_sample_rev.py --write | --check   WRITE SITE: Rev/close/support_sample.v1.json
"""
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
BK = Path(__file__).resolve().parents[1]
SP = BK.parent
OUT = BK / "close" / "support_sample.v1.json"
LENSES, PARTS = ("L1", "L1F"), range(1, 11)


def sp_rel(path):
    p = str(path).replace("\\", "/")
    if "sp_durable/" in p:
        return p[p.index("sp_durable/") + len("sp_durable/"):]
    if p.startswith("Rev/"):
        return p
    raise SystemExit("REFUSED: a lens report names a rows file outside sp_durable: %s" % p)


def build():
    cb = (BK / "rows_v1_final.jsonl").read_bytes()
    rows = [json.loads(x) for x in cb.decode("utf-8").split("\n") if x.strip()]
    read = {L: set() for L in LENSES}
    defect = {L: set() for L in LENSES}
    why = {}
    reports = []
    for L in LENSES:
        for i in PARTS:
            p = BK / "review" / "landed" / ("lens_%s_W%d.json" % (L, i))
            b = p.read_bytes()
            d = json.loads(b.decode("utf-8"))
            if d.get("lane") != L or d.get("part") != "W%d" % i:
                raise SystemExit("REFUSED: %s is not lens %s on part W%d" % (p.name, L, i))
            rf = sp_rel(d["rows_file"]["path"])
            rb = (SP / rf).read_bytes()
            if hashlib.sha256(rb).hexdigest() != d["rows_file"]["sha256"]:
                raise SystemExit("REFUSED: %s is not at the digest %s names" % (rf, p.name))
            span = {r["decision_id"]: r["span"] for r in (json.loads(x) for x in rb.decode("utf-8").split("\n") if x.strip())}
            reports.append({"path": "Rev/review/landed/" + p.name, "sha256": hashlib.sha256(b).hexdigest(), "rows_file": rf})
            for r in d["rows_checked"]:
                read[L].add(span[r["row_id"]])
            for f in d["findings"]:
                if f.get("kind") == "DEFECT" and f.get("row_id") in span:
                    defect[L].add(span[f["row_id"]])
                    why.setdefault(span[f["row_id"]], []).append("%s %s" % (L, f.get("id") or f.get("finding_id") or "W%d finding" % i))
    both = read["L1"] & read["L1F"]
    bad = defect["L1"] | defect["L1F"]
    frame = sorted(r["decision_id"] for r in rows if r["span"] in both and r["span"] not in bad)
    frame_l1 = sorted(r["decision_id"] for r in rows if r["span"] in read["L1"] and r["span"] not in defect["L1"])
    l1_only = [{"row_id": r["decision_id"], "span": r["span"],
                "reason": ("a DEFECT finding stands on this row: " + ", ".join(sorted(why[r["span"]])))
                if r["span"] in bad else "the second first lens (L1F) did not read this span as it now stands"}
               for r in rows if r["decision_id"] in set(frame_l1) - set(frame)]
    return {"schema": "rev_support_sample.v1", "book": "Rev",
            "frame_object": "final rows whose span both first lenses (L1, L1F) read, with no DEFECT of either lens on the row",
            "rule": "every 5th of the id-sorted frame, starting at the first", "tier": "MEASURED",
            "corpus": {"path": "Rev/rows_v1_final.jsonl", "sha256": hashlib.sha256(cb).hexdigest(), "rows": len(rows)},
            "lens_reports": reports,
            "rows_outside_span_changed_after_the_lenses": sorted(r["decision_id"] for r in rows if r["span"] not in both),
            "rows_outside_lens_defect": sorted(r["decision_id"] for r in rows if r["span"] in bad),
            "frame_size_l1_alone": len(frame_l1), "rows_l1_alone_would_keep_outside_the_frame": l1_only,
            "frame_size": len(frame), "sample_size": len(frame[::5]), "sample": frame[::5],
            "frame": frame}


def main():
    if sys.argv[1:] not in (["--write"], ["--check"]):
        raise SystemExit("usage: --write | --check")
    doc = build()
    b = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    try:
        have = OUT.read_bytes()
    except FileNotFoundError:
        have = None
    print(json.dumps({k: doc[k] for k in ("frame_size", "frame_size_l1_alone", "sample_size", "sample",
                                          "rows_outside_span_changed_after_the_lenses")}))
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
