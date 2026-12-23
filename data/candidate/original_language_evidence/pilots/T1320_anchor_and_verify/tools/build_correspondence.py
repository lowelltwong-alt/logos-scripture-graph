#!/usr/bin/env python3
"""Philemon correspondence records for WEB, BSB and RV1909 (T1320 pilot passage 6).

Two levels, each pointing straight at original-language tokens in BOTH Greek editions:
  verse level  WEB verse -> RP token range and SBLGNT token range
  unit level   WEB M8 unit -> the same unit's lifted RP and SBLGNT ranges
A verse where RP and SBLGNT differ is marked variant_dependent with the differing addresses, so a
reader sees that the correspondence holds per edition, not for "the Greek" in general.
BSB and Reina-Valera 1909 (owner yes 2026-12-23) are attached the same way, straight to the Greek:
verse records, one record per RP/SBLGNT difference point saying which edition the translation renders
(an unreviewed AI reading from correspondence/inputs/, each quoting a phrase the builder finds in the
verse), and reading-unit records that reuse the Greek unit ranges, never the WEB text.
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
READINGS = PILOT / "correspondence" / "inputs" / "Phlm.variant_readings.observed.json"
LIB_TRANSLATIONS = ("bsb", "rv1909")
FOLLOWS = {"rp", "sbl", "neither", "not_diagnostic"}


def jl(p):
    return [json.loads(x) for x in (PILOT / p).read_text(encoding="utf-8").splitlines() if x.strip()]


def diffs():
    tok = jl("crosswalks/Phlm.rp_sbl.token_crosswalk.jsonl")
    diff_by_verse = {}
    for r in tok:
        if r["relation"] != "same_form":
            for a in (r["rp"], r["sbl"]):
                if a:
                    v = a.split(":")[1].split("!")[0]
                    diff_by_verse.setdefault(v, []).append(a)
    return diff_by_verse


def build():
    diff_by_verse = diffs()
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


def build_library(tr: str) -> str:
    """Correspondence for a stored library translation, attached straight to the Greek."""
    diff_by_verse = diffs()
    obs = json.loads(READINGS.read_text(encoding="utf-8"))
    lib = L.library_book(tr, "Phlm")
    rp, sb = L.rp_book("Phlm")["verses"], L.sbl_book("Phlm")["verses"]
    if lib["verses"] != [(c, v) for c, v in sorted(rp)]:
        raise SystemExit(f"{tr}: verse inventory differs from RP; needs a crosswalk, not same-numbering")
    readings = [r for r in obs["readings"] if r["translation"] == tr]
    covered = set()
    for r in readings:
        c, v = (int(x) for x in r["verse"].split(".")[1:])
        if r["follows"] not in FOLLOWS:
            raise SystemExit(f"{tr} {r['verse']}: follows={r['follows']!r}")
        for a in r["rp"] + r["sbl"]:
            if a not in diff_by_verse.get(r["verse"], []):
                raise SystemExit(f"{tr} {r['verse']}: {a} is not an RP/SBLGNT difference point")
            covered.add(a)
        if r["translation_phrase"] and r["translation_phrase"] not in lib["text"][(c, v)]:
            raise SystemExit(f"{tr} {r['verse']}: phrase not found in verse: {r['translation_phrase']!r}")
        if r["follows"] in ("rp", "sbl") and not r["translation_phrase"]:
            raise SystemExit(f"{tr} {r['verse']}: a diagnostic reading must quote its phrase")
    missing = sorted(a for v in diff_by_verse.values() for a in v if a not in covered)
    if missing:
        raise SystemExit(f"{tr}: difference points with no reading: {missing}")
    rows, follows_by_verse = [], {}
    for r in readings:
        if r["follows"] in ("rp", "sbl", "neither"):
            follows_by_verse.setdefault(r["verse"], set()).add(r["follows"])
    for c, v in lib["verses"]:
        ref = f"Phlm.{c}.{v}"
        ev = [L.addr("rp", "Phlm", c, v, 1), L.addr("rp", "Phlm", c, v, len(rp[(c, v)])),
              L.addr("sbl", "Phlm", c, v, 1), L.addr("sbl", "Phlm", c, v, len(sb[(c, v)]))]
        d = sorted(diff_by_verse.get(ref, []))
        fol = sorted(follows_by_verse.get(ref, []))
        rows.append({"id": f"corr:T1320:{tr}:{ref}", "level": "verse", "translation": tr,
                     "translation_lang": lib["lang"], "translation_ref": f"{tr}:{ref}",
                     "translation_text_sha256": lib["sha"][(c, v)], "alignment_type": "one_to_one",
                     "ol_evidence": ev, "editions": ["rp", "sbl"],
                     "variant_dependent": bool(fol), "edition_difference_addresses": d,
                     "edition_followed_at_differences": fol,
                     "method": "same-numbering verse crosswalk (inventories checked equal to RP); "
                               "edition followed taken from the difference-point readings",
                     "confidence": "high" if not d else "medium",
                     "evidence_mode": "observed_source_view", "review_status": "unreviewed",
                     "non_authorizing": True})
    for i, r in enumerate(readings, 1):
        rows.append({"id": f"corr:T1320:{tr}:diff:{r['verse']}:{i:02d}", "level": "edition_difference_point",
                     "translation": tr, "translation_ref": f"{tr}:{r['verse']}",
                     "translation_phrase": r["translation_phrase"], "follows": r["follows"],
                     "difference": r["difference"], "note": r["note"],
                     "ol_evidence": r["rp"] + r["sbl"], "editions": ["rp", "sbl"],
                     "method": "AI reading of the translation against both Greek readings; phrase checked verbatim",
                     "confidence": "medium" if r["follows"] in ("rp", "sbl") else "low",
                     "evidence_mode": "inferred", "review_status": obs["header"]["review_status"],
                     "non_authorizing": True})
    for x in obs["extra_text"]:
        if x["translation"] != tr:
            continue
        c, v = (int(y) for y in x["verse"].split(".")[1:])
        if x["translation_phrase"] not in lib["text"][(c, v)]:
            raise SystemExit(f"{tr} {x['verse']}: extra-text phrase not found")
        rows.append({"id": f"corr:T1320:{tr}:extra:{x['verse']}", "level": "translation_extra_text",
                     "translation": tr, "translation_ref": f"{tr}:{x['verse']}",
                     "translation_phrase": x["translation_phrase"], "relation": x["kind"], "note": x["note"],
                     "ol_evidence": [L.addr("rp", "Phlm", c, v, len(rp[(c, v)])),
                                     L.addr("sbl", "Phlm", c, v, len(sb[(c, v)]))],
                     "ol_evidence_role": "last printed token of the verse in each edition; the extra text "
                                         "has no token in either",
                     "editions": ["rp", "sbl"], "evidence_mode": "observed_source_view",
                     "review_status": "unreviewed_ai_reading", "non_authorizing": True})
    lifts = jl("lifts/Phlm.lift_records.jsonl")
    for lf in lifts:
        if lf["edition"] != "rp":
            continue
        sb_lf = next(x for x in lifts if x["decision_id"] == lf["decision_id"] and x["edition"] == "sbl")
        verses = sorted({x for x in lf["ol_verses"]}, key=lambda s: tuple(int(y) for y in s.split(".")[1:]))
        fol = sorted({f for vv in verses for f in follows_by_verse.get(vv, set())})
        rows.append({"id": f"corr:T1320:{tr}_unit:{lf['decision_id']}", "level": "reading_unit",
                     "translation": tr, "translation_ref": f"{tr}:{verses[0]}-{verses[-1]}",
                     "alignment_type": "one_to_one",
                     "ol_evidence": [lf["ol_first"], lf["ol_last"], sb_lf["ol_first"], sb_lf["ol_last"]],
                     "editions": ["rp", "sbl"], "greek_unit_from": lf["decision_id"],
                     "variant_dependent": bool(fol), "edition_followed_at_differences": fol,
                     "method": "translation verses attached to the Greek unit range directly; the range came "
                               "from an M8 unit but no WEB text or WEB record is used or linked",
                     "confidence": "medium", "evidence_mode": "inferred", "review_status": "unreviewed",
                     "non_authorizing": True})
    return "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows)


def outputs():
    out = {OUT: build()}
    for tr in LIB_TRANSLATIONS:
        out[PILOT / "correspondence" / f"Phlm.{tr}.correspondence.jsonl"] = build_library(tr)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    outs = outputs()
    if a.check:
        ok = all(p.exists() and p.read_text(encoding="utf-8") == t for p, t in outs.items())
        print(json.dumps({"status": "GREEN" if ok else "RED"}))
        return 0 if ok else 1
    counts = {}
    for p, t in outs.items():
        p.parent.mkdir(exist_ok=True)
        p.write_text(t, encoding="utf-8", newline="\n")
        counts[p.name] = t.count("\n")
    print(json.dumps({"status": "GREEN", "records": counts}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
