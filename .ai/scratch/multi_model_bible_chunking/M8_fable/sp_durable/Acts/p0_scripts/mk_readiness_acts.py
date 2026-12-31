"""Build SP/Acts/acts_start_readiness.v1.json, modelled on Rom/p0_scripts/mk_readiness_rom.py (and so on John's record).
Every value is EXTRACTED by code from a pinned carrier; nothing is typed from memory. The grant is read from the
installed launch check (AUTHORITY["Acts"]) and its ledger range measured there; writing to SP refuses until that grant
is installed. Writes create-only.
usage: python -B mk_readiness_acts.py [--out FILE]   (--out outside SP for a dry run; the grant may then be pending)
"""
import argparse
import datetime
import hashlib
import json
import sys
from pathlib import Path

SP = Path(__file__).resolve().parents[2]
M8 = SP.parent
DEFAULT_OUT = SP / "Acts" / "acts_start_readiness.v1.json"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
cls_p, hb_p = SP / "campaign/book_hardness_classification.v1.json", SP / "campaign/hardness_batch_02.json"
pm_p, om_p = SP / "Acts/pmarks_Acts.json", SP / "Acts/web_greek_offset_map.json"
ans_p = SP / "Acts/owner_inputs/owner_answers_2026-12-09.md"
ap = argparse.ArgumentParser()
ap.add_argument("--out")
a = ap.parse_args()
out = Path(a.out).resolve() if a.out else DEFAULT_OUT
into_sp = SP in out.parents
sys.path.insert(0, str(SP / "campaign"))
sys.dont_write_bytecode = True
import _launch_message_check as lmc  # noqa: E402
grant = lmc.AUTHORITY.get("Acts", (None,))[0]
rng = lmc.ledger_range(M8, grant) if grant and hasattr(lmc, "ledger_range") else None
if into_sp and (grant is None or rng is None):
    raise SystemExit("REFUSED: the Acts grant is not installed (or not in the ledger); a dry run must use --out outside SP")

cls_all = json.loads(cls_p.read_text(encoding="utf-8"))
hb_text = hb_p.read_text(encoding="utf-8")
cls_l = [b for b in cls_all["books"] if b.get("book") == "Acts"]
border = [b for b in cls_all["threshold"]["borderline_books"] if b.get("book") == "Acts"]
hb_l = [b for b in json.loads(hb_text)["books"] if b.get("book") == "Acts"]
assert len(cls_l) == len(hb_l) == len(border) == 1, (len(cls_l), len(hb_l), len(border))
cls, hb, border = cls_l[0], hb_l[0], border[0]
book_lines = [i for i, ln in enumerate(hb_text.splitlines(), 1) if ln.strip() == '"book": "Acts",']
assert len(book_lines) == 1
assert cls["scores"] == hb["scores"] and cls["total"] == hb["total"] == border["total"] == 12 and cls["track"] == "HARD"
assert cls["extra_scrutiny_focus"] == hb["extra_scrutiny_focus"]
sev = sorted(k for k, v in cls["scores"].items() if v == 3)
assert len(sev) == cls["severe_axes"] == 3, sev
KIND = {"connections": "CROSS_BOOK", "ecclesial_contestedness": "RECEPTION_TRADITION",
        "translation_difficulty": "ORIGINAL_LANGUAGE_OR_VERSIONAL"}
assert set(sev) == set(KIND), sev           # every severe axis maps to a kind; none is left unmapped
pm, om = json.loads(pm_p.read_text(encoding="utf-8")), json.loads(om_p.read_text(encoding="utf-8"))
kinds = {}
for z in om["zones"]:
    assert z["offset"] == 0
    kinds.setdefault(z["kind"], []).append(z["ref"])
assert set(kinds) == {"web_empty_marker", "absent_in_sbl", "rp_separate_file_only", "rp_alternate_file_differs",
                      "sbl_renumbered"}, sorted(kinds)
assert sorted(kinds["absent_in_sbl"]) == sorted(pm["sbl_absent_verses"])
assert sorted(kinds["web_empty_marker"]) == sorted(pm["web_empty_verse_markers"])
ren = {z["ref"]: z["sbl_ref"] for z in om["zones"] if z["kind"] == "sbl_renumbered"}
assert ren == {k: v["sbl_ref"] for k, v in pm["sbl_renumbered"].items()}
authority = (("%s (ledger lines %d-%d, measured by the installed launch check): the owner's grant for Acts, Mark and "
              "Luke" % ((grant,) + rng)) if grant and rng else
             "PENDING: the Acts grant is not yet installed (dry run only; never written to SP in this state)")
rec = {
    "schema": "m8_acts_start_readiness.v1",
    "built_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "built_by": ("the orchestrator (claude-opus-5-5), Phase 0, before the strategy lane; script "
                 "Acts/p0_scripts/mk_readiness_acts.py, modelled on Rom/p0_scripts/mk_readiness_rom.py"),
    "scope": ("a book-level readiness record for Acts. It stages nothing and settles no boundary. The strategy lane "
              "reads it whole, and _validate_strategy_acts.py reads prepared_scrutiny_targets and decorrelating_kinds "
              "from it."),
    "sources": {
        "classification": {"path": "sp_durable/campaign/book_hardness_classification.v1.json", "sha256": sha(cls_p)},
        "hardness_batch": {"path": "sp_durable/campaign/hardness_batch_02.json", "sha256": sha(hb_p),
                           "entry_book_line": book_lines},
        "pmarks": {"path": "sp_durable/Acts/pmarks_Acts.json", "sha256": sha(pm_p)},
        "offset_map": {"path": "sp_durable/Acts/web_greek_offset_map.json", "sha256": sha(om_p)},
        "owner_answer": {"path": "sp_durable/Acts/owner_inputs/owner_answers_2026-12-09.md", "sha256": sha(ans_p)},
        "launch_check": {"path": "sp_durable/campaign/_launch_message_check.py",
                         "sha256": sha(SP / "campaign/_launch_message_check.py")},
    },
    "already_settled_for_acts": {
        "track": {"value": cls["track"], "total": cls["total"], "severe_axes": cls["severe_axes"],
                  "severe_axis_names": sev, "owner_named": cls["owner_named"], "scores": cls["scores"],
                  "source_batch": cls["source_batch"],
                  "basis": "EXTRACTED from book_hardness_classification.v1.json sha256 %s (equal to the batch entry)"
                           % sha(cls_p)[:16]},
        "borderline": {"total": border["total"], "why_it_falls_where_it_does": border["why_it_falls_where_it_does"],
                       "basis": "EXTRACTED verbatim from the classification's threshold.borderline_books entry"},
        "budget": "OW-28: budgets are tracked and never gate; DEFERRED is never MET",
        "authority": authority,
        "authority_terms": ("every role on claude-opus-5-5 as a recorded grader_fallback (OW-25); no Fable role in this "
                            "book (Revelation's Fable mesh is Revelation's alone); Fable reviews each book at the "
                            "campaign's end (OW-28); at most 2 fix-up rounds (OW-40); at most 3 lanes at a time (OW-31)"),
        "numbering": {
            "identity_throughout": om["identity_throughout"], "ref_offset_zero_throughout": om["ref_offset_zero_throughout"],
            "zones_by_kind": {k: sorted(v) for k, v in sorted(kinds.items())},
            "sbl_renumbered": ren,
            "none_prints": sorted(pm["none_prints_verses"]),
            "statement": ("Acts is NOT identity numbering: every ref is offset zero; the zones above are EXTRACTED from "
                          "web_greek_offset_map.json and cross-checked against pmarks_Acts.json by code. A verse no "
                          "witness prints is no verse of the book; RP's separate-file verse is RP's only; SBLGNT's "
                          "renumbered verse carries the RP verse's words under the SBLGNT ref named."),
        },
        "lens_requirement_under_OW19": {
            "floor": 2,
            "third_lens": ("the strategy's decision, recorded in its section 11 with its reason (OW-19); a third lane "
                           "counts only if it is decorrelated, and a same-family third lane is one correlated voice"),
            "decorrelating_kinds": [KIND[x] for x in ("connections", "ecclesial_contestedness", "translation_difficulty")],
            "kind_basis": [{"kind": KIND[x], "axis": x, "axis_score": cls["scores"][x], "axis_severe": True}
                           for x in ("connections", "ecclesial_contestedness", "translation_difficulty")],
            "unmapped_severe_axes": [],
            "axis_to_kind_mapping_tier": ("INFERRED: the axis-to-kind pairing is the one Romans', John's and 1 "
                                          "Corinthians' readiness records used; no carrier states the mapping. For Acts "
                                          "three axes are severe and all three map to a kind."),
        },
        "prepared_scrutiny_targets": cls["extra_scrutiny_focus"],
        "prepared_scrutiny_targets_basis": "EXTRACTED verbatim from the classification's extra_scrutiny_focus (equal to the batch entry's)",
        "hardness_note": hb["boundary_risk"],
        "hardness_note_basis": "EXTRACTED verbatim from the batch entry's boundary_risk",
        "classification_note": cls.get("note"),
        "hardness_uncertainty": hb["uncertainty"],
        "hardness_uncertainty_status": ("the scorer wrote without the staged substrate; Phase 0 has since staged RP, "
                                        "SBLGNT and WEB and MEASURED the numbering zones above, so each claim in it is "
                                        "for the strategy lane to measure, not to trust"),
    },
    "phase0_state_at_build": ("staging, the mark inventory, acts_lib and the adapter are installed; the device "
                              "inventory (lane D) and the token-portable tool port (lane T2) are next"),
    "rp_sbl_differences_count": pm["tally"]["rp_sbl_difference_verses"],
    "rp_sbl_differences_basis": "EXTRACTED from pmarks_Acts.json tally.rp_sbl_difference_verses",
}
data = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert not out.exists(), "create-only: %s exists" % out
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(data)
print(hashlib.sha256(data).hexdigest(), len(rec["already_settled_for_acts"]["prepared_scrutiny_targets"]),
      "into_sp" if into_sp else "dry_run", authority[:40])
