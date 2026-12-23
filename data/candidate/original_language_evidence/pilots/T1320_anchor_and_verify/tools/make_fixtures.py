#!/usr/bin/env python3
"""Write the 13 planted-failure fixtures (T1310 report section 10). Each must make its check RED.

Fixtures are generated from the real pilot artifacts, then one fault is planted. No source text.
Usage: python -I tools/make_fixtures.py
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ol_lib as L  # noqa: E402

PILOT = Path(__file__).resolve().parents[1]
FX = PILOT / "fixtures"


def jl(p):
    return [json.loads(x) for x in (PILOT / p).read_text(encoding="utf-8").splitlines() if x.strip()]


def write(name, check, inp, why):
    FX.mkdir(exist_ok=True)
    (FX / name).write_text(json.dumps({"check": check, "expect": "RED", "why": why, "input": inp},
                                      ensure_ascii=False, indent=1, sort_keys=True) + "\n",
                           encoding="utf-8", newline="\n")


def main():
    gen_anchor = jl("anchors/Gen.oshb.tokens.jsonl")[0]
    write("F01_unresolved_address.json", "addresses",
          [dict(gen_anchor, address="oshb:Gen.2.4!40")],
          "Gen 2:4 has fewer than 40 words in OSHB; the address must not resolve.")

    joel = jl("crosswalks/web_Joel.oshb.verse_crosswalk.jsonl")
    bad = copy.deepcopy(joel)
    for r in bad:
        if r.get("web") == "Joel.3.1":
            r["target"] = ["Joel.3.1"]
            r["segments"] = [{"mt": "Joel.3.1", "from": 1, "to": len(L.oshb_book("Joel")["verses"][(3, 1)]),
                              "full_verse": True}]
            r["relation"] = "one_to_one"
    write("F02_joel_wrong_chapter.json", "crosswalk", {"book": "Joel", "rows": bad},
          "WEB Joel 3:1 is MT 4:1; mapping it to MT 3:1 must fail.")

    ps = jl("crosswalks/web_Ps.oshb.verse_crosswalk.jsonl")
    bad = copy.deepcopy(ps)
    mt51 = L.oshb_book("Ps")["verses"]
    for r in bad:
        w = r.get("web") or ""
        if w.startswith("Ps.51.") and not w.endswith("title"):
            v = int(w.split(".")[2])
            r["target"] = [f"Ps.51.{v}"]
            r["segments"] = [{"mt": f"Ps.51.{v}", "from": 1, "to": len(mt51[(51, v)]), "full_verse": True}]
            r["relation"] = "one_to_one"
    bad = [r for r in bad if r.get("web") != "Ps.51.title"]
    write("F03_ps51_no_title_offset.json", "crosswalk", {"book": "Ps", "rows": bad},
          "Ps 51 MT numbers the two-verse title; lifting without the offset must fail.")

    dan = [r for r in jl("lifts/Dan.lift_records.jsonl") if r["web_span"] == "Dan.2.1-Dan.2.4"][0]
    write("F04_dan_2_4_single_language.json", "language", [dict(dan, languages=["hbo"])],
          "Dan 2:4 switches from Hebrew to Aramaic at word 5; a Hebrew-only label must fail.")

    sbl_tok = [r for r in jl("anchors/Rom.sbl.tokens.jsonl") if r["address"].startswith("sbl:Rom.16.24!")][0]
    write("F05_sbl_token_under_rp_address.json", "addresses",
          [dict(sbl_tok, address="rp:Rom.16.25!01")],
          "RP prints no Rom 16:25 and the hash is an SBLGNT word; the address must not resolve.")

    write("F06_spanish_via_web_only.json", "correspondence",
          [{"id": "corr:fixture:rv1909:Phlm.1.1", "translation": "rv1909", "ol_evidence": [],
            "evidence": ["web:Phlm.1.1", "web_unit:M8-Phlm-001"]}],
          "A Spanish record whose only evidence is a WEB unit is transitive equivalence; it must fail.")

    toks = jl("anchors/Ps.oshb.tokens.jsonl")
    v1 = [t["address"] for t in toks if t["address"].startswith("oshb:Ps.51.3!")]
    write("F07_annotation_gap_dropped_from_tiling.json", "tiling",
          {"edition": "oshb", "book": "Ps", "verses": [[51, 3]], "units": [{"tokens": v1[:-1]}]},
          "Dropping a token (as if missing morphology meant missing text) leaves it uncovered; must fail.")

    write("F08_absent_verse_as_text.json", "absence",
          [{"edition": "sbl", "book": "Rom", "verse": [14, 24], "asserts_text": True,
            "relation": "one_to_one"}],
          "SBLGNT prints no Rom 14:24; asserting text there must fail.")

    v = [t["address"] for t in jl("anchors/Phlm.rp.tokens.jsonl") if t["address"].startswith("rp:Phlm.1.1!")]
    write("F09_overlap_and_gap.json", "tiling",
          {"edition": "rp", "book": "Phlm", "verses": [[1, 1]],
           "units": [{"tokens": v[:5]}, {"tokens": v[4:-1]}]},
          "Token 5 covered twice and the last token uncovered; must fail.")

    lift = jl("lifts/Gen.lift_records.jsonl")[0]
    write("F10_invented_legacy_rationale.json", "legacy",
          [dict(lift, legacy_rationale="The writer chose this break because of the Hebrew waw-consecutive chain.")],
          "A rationale that is not the M8 row's own text must fail (never manufacture history).")

    write("F11_m9_in_blind_brief.json", "blind_brief",
          {"text": "Segment Joel 3 from the Hebrew. For reference, M9 placed a unit break at 3:9.",
           "forbidden_spans": []},
          "A blind brief that mentions M9's decisions must fail.")

    rec = json.loads((PILOT / "build_receipt.json").read_text(encoding="utf-8"))
    pins = {"inputs": {"oshb:Gen": dict(rec["inputs"]["oshb:Gen"], sha256="0" * 64)}}
    write("F12_edition_sha_drift.json", "edition_pins", pins,
          "An edition whose sha256 differs from its pin must fail.")

    write("F13_zero_items.json", "zero_items", [],
          "A check that compares nothing must report RED, never GREEN.")
    write("F14_slot_pair_across_verses.json", "token_slots",
          [{"relation": "different_form_same_slot", "rp": "rp:Rom.2.16!17", "sbl": "sbl:Rom.2.17!01"}],
          "Positional pairing across a verse line (RP Rom 2:16 last word with SBLGNT Rom 2:17 first "
          "word) is not a shared slot and must fail. Found by Codex review on PR 254.")
    print(json.dumps({"status": "GREEN", "fixtures": len(list(FX.glob('F*.json')))}))


if __name__ == "__main__":
    main()
