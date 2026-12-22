#!/usr/bin/env python3
"""Philemon correspondence records for WEB (T1320 pilot passage 6).

Two levels, each pointing straight at original-language tokens in BOTH Greek editions:
  verse level  WEB verse -> RP token range and SBLGNT token range
  unit level   WEB M8 unit -> the same unit's lifted RP and SBLGNT ranges
A verse where RP and SBLGNT differ is marked variant_dependent with the differing addresses, so a
reader sees that the correspondence holds per edition, not for "the Greek" in general.
No translation-to-translation link is written. Usage: python -I tools/build_correspondence.py [--check]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ol_lib as L  # noqa: E402

PILOT = Path(__file__).resolve().parents[1]
OUT = PILOT / "correspondence" / "Phlm.web.correspondence.jsonl"


def jl(p):
    return [json.loads(x) for x in (PILOT / p).read_text(encoding="utf-8").splitlines() if x.strip()]


def build():
    tok = jl("crosswalks/Phlm.rp_sbl.token_crosswalk.jsonl")
    diff_by_verse = {}
    for r in tok:
        if r["relation"] != "same_form":
            for a in (r["rp"], r["sbl"]):
                if a:
                    v = a.split(":")[1].split("!")[0]
                    diff_by_verse.setdefault(v, []).append(a)
    rows = []
    rp, sb = L.rp_book("Phlm")["verses"], L.sbl_book("Phlm")["verses"]
    for c, v in L.web_book("Phlm")["verses"]:
        ref = f"Phlm.{c}.{v}"
        ev = [L.addr("rp", "Phlm", c, v, 1), L.addr("rp", "Phlm", c, v, len(rp[(c, v)])),
              L.addr("sbl", "Phlm", c, v, 1), L.addr("sbl", "Phlm", c, v, len(sb[(c, v)]))]
        d = sorted(diff_by_verse.get(ref, []))
        rows.append({"id": f"corr:T1320:web:{ref}", "level": "verse", "translation": "web",
                     "translation_ref": f"web:{ref}", "alignment_type": "one_to_one",
                     "ol_evidence": ev, "editions": ["rp", "sbl"],
                     "variant_dependent": bool(d), "edition_difference_addresses": d,
                     "method": "same-numbering verse crosswalk; both editions print the verse",
                     "confidence": "high" if not d else "medium",
                     "evidence_mode": "observed_source_view", "review_status": "unreviewed",
                     "non_authorizing": True})
    for lf in jl("lifts/Phlm.lift_records.jsonl"):
        if lf["edition"] != "rp":
            continue
        sb_lf = next(x for x in jl("lifts/Phlm.lift_records.jsonl")
                     if x["decision_id"] == lf["decision_id"] and x["edition"] == "sbl")
        rows.append({"id": f"corr:T1320:web_unit:{lf['decision_id']}", "level": "reading_unit",
                     "translation": "web", "translation_ref": f"web_unit:{lf['decision_id']}:{lf['web_span']}",
                     "alignment_type": "one_to_one",
                     "ol_evidence": [lf["ol_first"], lf["ol_last"], sb_lf["ol_first"], sb_lf["ol_last"]],
                     "editions": ["rp", "sbl"], "lift_status": lf["lift_status"],
                     "method": "WEB unit lifted through the verse crosswalk (inherits WEB verse edges)",
                     "confidence": "medium", "evidence_mode": "inferred", "review_status": "unreviewed",
                     "non_authorizing": True})
    return "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    t = build()
    if a.check:
        ok = OUT.exists() and OUT.read_text(encoding="utf-8") == t
        print(json.dumps({"status": "GREEN" if ok else "RED"}))
        return 0 if ok else 1
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(t, encoding="utf-8", newline="\n")
    print(json.dumps({"status": "GREEN", "records": t.count("\n")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
