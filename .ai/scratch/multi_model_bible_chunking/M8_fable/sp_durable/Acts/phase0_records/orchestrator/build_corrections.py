"""Build Acts/toolkit_review/toolkit_corrections.v1.json from the installed review records (no retyped text).

usage: python -B build_corrections.py OUT_JSON
- every exact correction of K1 (k1_e1), K2 (k2_e1) and K1C (k1c_e1) is copied as recorded; a defect carried by two
  records must carry the same find and replace in both, or nothing is written;
- each find must occur exactly once in the installed TOOLKIT.md, or nothing is written;
- K1C-D2 (a judgement) becomes one tier note, written by the orchestrator, which the generator prints after the
  scrutiny targets; the plan's own wording stays verbatim (the selfcheck asserts it).
"""
import hashlib
import json
import sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
R = SP / "Acts" / "toolkit_review"
RECS = (R / "k1_e1" / "toolkit_review_k1.json", R / "k2_e1" / "toolkit_review_k2.json",
        R / "k1c_e1" / "toolkit_review_k1c.json")
TIER_NOTE = ("Tier note (review K1C-D2): in the two dispositions above for 16:6-7 and 26:28, each word difference is "
             "MEASURED by measure_a2_acts.py, but its grammatical description (a participle against a finite verb; "
             "an infinitive) is the author's reading, INFERRED, as grammatical claims are treated elsewhere in this "
             "toolkit. The plan's wording is kept verbatim here; the label is queued for Fable's end review "
             "(OW-28, OW-40).")


def main():
    tk = (SP / "Acts" / "tools" / "TOOLKIT.md").read_text(encoding="utf-8")
    by_id, sources = {}, []
    for p in RECS:
        raw = p.read_bytes()
        sources.append({"record": str(p.relative_to(SP)).replace("\\", "/"), "sha256": hashlib.sha256(raw).hexdigest()})
        for d in json.loads(raw.decode("utf-8")).get("defects") or []:
            ec = d.get("exact_correction")
            if not ec:
                continue
            row = {"id": d["id"], "find": ec["find"], "replace": ec["replace"]}
            old = by_id.get(d["id"])
            if old and (old["find"], old["replace"]) != (row["find"], row["replace"]):
                raise SystemExit("build_corrections: %s differs between records" % d["id"])
            by_id.setdefault(d["id"], dict(row, records=[]))["records"].append(sources[-1]["record"])
    for cid, row in by_id.items():
        n = tk.count(row["find"])
        if n != 1:
            raise SystemExit("build_corrections: %s find occurs %d times in TOOLKIT.md" % (cid, n))
    doc = {"book": "Acts", "applies_to": "Acts/tools/TOOLKIT.md, by Acts/tools/gen_toolkit_acts.py",
           "rule": "each find must occur exactly once in the generated text; replacements apply in this order",
           "sources": sources, "corrections": list(by_id.values()),
           "notes": [{"id": "K1C-D2", "after": "scrutiny_targets", "text": TIER_NOTE}]}
    body = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
    Path(sys.argv[1]).write_bytes(body.encode("utf-8"))
    print(json.dumps({"out": sys.argv[1], "corrections": [c["id"] for c in doc["corrections"]],
                      "sha256": hashlib.sha256(body.encode("utf-8")).hexdigest()}))


if __name__ == "__main__":
    main()
