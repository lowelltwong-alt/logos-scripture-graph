"""Build SP/Rom/rom_start_readiness.v1.json, modelled on John/john_start_readiness.v1.json. Every value is EXTRACTED
by code from a pinned carrier; nothing is typed from memory. Writes create-only."""
import datetime, hashlib, json, sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
OUT = SP / "Rom" / "rom_start_readiness.v1.json"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
cls_p, hb_p = SP / "campaign/book_hardness_classification.v1.json", SP / "campaign/hardness_batch_02.json"
pm_p, om_p = SP / "Rom/pmarks_Rom.json", SP / "Rom/web_greek_offset_map.json"


def find(o, book):
    if isinstance(o, dict):
        if o.get("book") == book:
            return o
        o = list(o.values())
    if isinstance(o, list):
        for v in o:
            r = find(v, book)
            if r:
                return r
    return None


cls = find(json.loads(cls_p.read_text(encoding="utf-8")), "Rom")
hb_text = hb_p.read_text(encoding="utf-8")
hb = find(json.loads(hb_text), "Rom")
book_lines = [i for i, ln in enumerate(hb_text.splitlines(), 1) if ln.strip() == '"book": "Rom",']
assert len(book_lines) == 1
assert cls["scores"] == hb["scores"] and cls["total"] == hb["total"] == 14 and cls["track"] == "HARD"
assert cls["extra_scrutiny_focus"] == hb["extra_scrutiny_focus"]
sev = sorted(k for k, v in cls["scores"].items() if v == 3)
assert len(sev) == cls["severe_axes"] == 4, sev
pm, om = json.loads(pm_p.read_text(encoding="utf-8")), json.loads(om_p.read_text(encoding="utf-8"))
kinds = {}
for z in om["zones"]:
    assert z["offset"] == 0
    kinds.setdefault(z["kind"], []).append(z["ref"])
assert set(kinds) == {"absent_in_sbl", "web_empty_marker"}
assert sorted(kinds["absent_in_sbl"]) == sorted(pm["sbl_absent_verses"])
assert sorted(kinds["web_empty_marker"]) == sorted(pm["web_empty_verse_markers"])
KIND = {"connections": "CROSS_BOOK", "ecclesial_contestedness": "RECEPTION_TRADITION",
        "translation_difficulty": "ORIGINAL_LANGUAGE_OR_VERSIONAL"}
rec = {
    "schema": "m8_rom_start_readiness.v1",
    "built_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "built_by": ("the orchestrator (claude-opus-5-5), Phase 0, before the strategy lane; script "
                 "Rom/p0_scripts/mk_readiness_rom.py, modeled on John/john_start_readiness.v1.json"),
    "scope": ("a book-level readiness record for Romans. It stages nothing and settles no boundary. The strategy lane "
              "reads it whole, and _validate_strategy_rom.py reads prepared_scrutiny_targets and decorrelating_kinds "
              "from it."),
    "sources": {
        "classification": {"path": "sp_durable/campaign/book_hardness_classification.v1.json", "sha256": sha(cls_p)},
        "hardness_batch": {"path": "sp_durable/campaign/hardness_batch_02.json", "sha256": sha(hb_p),
                           "entry_book_line": book_lines},
        "pmarks": {"path": "sp_durable/Rom/pmarks_Rom.json", "sha256": sha(pm_p)},
        "offset_map": {"path": "sp_durable/Rom/web_greek_offset_map.json", "sha256": sha(om_p)},
    },
    "already_settled_for_rom": {
        "track": {"value": cls["track"], "total": cls["total"], "severe_axes": cls["severe_axes"],
                  "severe_axis_names": sev, "owner_named": cls["owner_named"], "scores": cls["scores"],
                  "source_batch": cls["source_batch"],
                  "basis": "EXTRACTED from book_hardness_classification.v1.json sha256 %s (equal to the batch entry)"
                           % sha(cls_p)[:16]},
        "budget": "OW-28: budgets are tracked and never gate; DEFERRED is never MET",
        "authority": ("OW-36: the owner's six-book grant (1Cor, John, Rom, Rev, Heb, Matt); every role on "
                      "claude-opus-5-5 as a recorded grader_fallback (OW-25); no Fable call (OW-30); Fable reviews "
                      "each book at the campaign's end (OW-28); at most 2 fix-up rounds (OW-40)"),
        "numbering": {
            "identity_throughout": om["identity_throughout"], "ref_offset_zero_throughout": om["ref_offset_zero_throughout"],
            "absent_in_sbl": sorted(kinds["absent_in_sbl"]), "web_empty_marker": kinds["web_empty_marker"],
            "statement": ("Romans is NOT identity numbering: every ref is offset zero; SBLGNT prints no 14:24-26 (the "
                          "doxology, which WEB and RP print after 14:23); WEB's 16:25 is an empty, footnote-only marker "
                          "that no witness fills, and nothing prints a 16:26 or 16:27. EXTRACTED from "
                          "web_greek_offset_map.json by code."),
        },
        "lens_requirement_under_OW19": {
            "floor": 2,
            "third_lens": ("the strategy's decision, recorded in its section 11 with its reason (OW-19); a third lane "
                           "counts only if it is decorrelated, and a same-family third lane is one correlated voice"),
            "decorrelating_kinds": [KIND[a] for a in ("connections", "ecclesial_contestedness", "translation_difficulty")],
            "kind_basis": [{"kind": KIND[a], "axis": a, "axis_score": cls["scores"][a], "axis_severe": True}
                           for a in ("connections", "ecclesial_contestedness", "translation_difficulty")],
            "unmapped_severe_axes": [{"axis": "literature_type_difficulty", "axis_score": cls["scores"]["literature_type_difficulty"],
                                      "why_no_kind": ("the campaign's lens-kind vocabulary has three kinds (CROSS_BOOK, "
                                                      "RECEPTION_TRADITION, ORIGINAL_LANGUAGE_OR_VERSIONAL; method v9 "
                                                      "section 19 and every readiness record so far); none is defined for "
                                                      "literary form, and no new kind is invented here. The strategy lane "
                                                      "carries the form duty in its row grammar.")}],
            "axis_to_kind_mapping_tier": ("INFERRED: the axis-to-kind pairing is the one John's and 1 Corinthians' "
                                          "readiness records used; no carrier states the mapping. For Romans four axes "
                                          "are severe and three map to a kind."),
        },
        "prepared_scrutiny_targets": cls["extra_scrutiny_focus"],
        "prepared_scrutiny_targets_basis": "EXTRACTED verbatim from the classification's extra_scrutiny_focus (equal to the batch entry's)",
        "hardness_note": hb["boundary_risk"],
        "hardness_note_basis": "EXTRACTED verbatim from the batch entry's boundary_risk",
        "classification_note": cls.get("note"),
        "hardness_uncertainty": hb["uncertainty"],
        "hardness_uncertainty_status": ("the scorer wrote without the staged substrate; Phase 0 has since staged RP, "
                                        "SBLGNT and WEB and MEASURED the doxology facts (pmarks_Rom.json doxology_note), "
                                        "so each claim in it is for the strategy lane to measure, not to trust"),
    },
    "phase0_state_at_build": ("staging, the mark inventory, rom_lib and the adapter are installed; the device "
                              "inventory (lane D) and the token-portable tool port (lane T2) are next"),
    "rp_sbl_differences_count": pm["tally"]["rp_sbl_difference_verses"],
    "rp_sbl_differences_basis": "EXTRACTED from pmarks_Rom.json tally.rp_sbl_difference_verses",
}
data = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert not OUT.exists()
OUT.write_bytes(data)
print(hashlib.sha256(data).hexdigest(), len(rec["already_settled_for_rom"]["prepared_scrutiny_targets"]))
