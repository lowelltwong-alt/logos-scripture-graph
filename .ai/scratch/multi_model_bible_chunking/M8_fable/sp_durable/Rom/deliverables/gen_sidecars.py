#!/usr/bin/env python3
"""Build one book's low-confidence sidecar and its derivation record. Book-agnostic: see the parameter file.

One sidecar row per final row whose confidence is in `select_confidence`, carrying writer_decision_id, decision_id and
chunk_decision_id, and six non-empty fields: concern_type, why_low_confidence, why_frontier_review_needed,
possible_downstream_risk, suggested_reviewer, proposed_atlas_action. Every why_low_confidence is unique.

Nothing is written by hand. Five fields are the atlas row's own values, rebuilt here by the atlas generator (imported
from the file beside this one) and refused if the atlas file on disk differs. why_frontier_review_needed is a sentence
TRANSCRIBED from the row's own prose that why_low_confidence does not already carry, taken from the first field in the
parameter file's `frontier_fields` that has one; else a COMPOSED sentence of measured facts, labelled composed.

Usage: gen_sidecars.py [--params FILE] [--book-root DIR] [--out-root DIR] [--check]
       --check  rebuilds, compares bytes, writes nothing; the last line is MATCH (exit 0) or DIFFERS (exit 1)
No clock, no randomness, no directory scan.
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIDE_FIELDS = ("concern_type", "why_low_confidence", "why_frontier_review_needed", "possible_downstream_risk",
               "suggested_reviewer", "proposed_atlas_action")


def load_generator():
    spec = importlib.util.spec_from_file_location("atlas_rows_generator", str(HERE / "gen_atlas_rows.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def build(gen, params, book_root, out_root):
    feed, dims, rows = gen.build(params, book_root)
    if (out_root / params["outputs"]["feed"]).read_bytes() != gen.dump(feed):
        raise SystemExit("REFUSED: the atlas rows on disk differ from a rebuild; run gen_atlas_rows.py first")
    by_cid = {params["chunk_id_format"] % r["chunk_index_in_book"]: r for r in rows}
    unit = {d["chunk_decision_id"]: d for d in dims if d["record"] == "unit"}
    q = params["prose"]
    prose, is_rival = gen.Prose(q), re.compile(q["rival_pattern"], re.I)
    side, deriv = [], []
    for f in feed:
        r, u = by_cid[f["chunk_decision_id"]], unit[f["chunk_decision_id"]]
        why, m, dep = f["why_low_confidence"], u["measured"], u["dependency"]
        frontier, src, tier = None, None, "COMPOSED"
        for field, prefix in q["frontier_fields"]:
            got, _st = prose.choose(r, [[field, len(prose.rank)]], 1, re.split(r"(?<=[.;])\s+", why), is_rival)
            if got and got[0][1] not in why:
                frontier, src, tier = prefix + got[0][1], field, "TRANSCRIBED"
                break
        if not frontier:
            con = m["contested_between_blind_lanes"]
            frontier = ("Composed from measured facts: %s is recorded at %s confidence, %s on record and still open name "
                        "it, and the two blind lanes %s on whether it holds a defect." % (
                            f["span"], f["confidence"], gen.plural(len(dep["open_questions_naming_this_unit"]), "question"),
                            "differ" if con["one_lane_alone_raised_a_defect"] else "do not differ"))
        row = {"writer_decision_id": r["writer_decision_id"], "decision_id": r["decision_id"],
               "chunk_decision_id": f["chunk_decision_id"], "span": f["span"], "confidence": f["confidence"],
               "concern_type": f["concern_type"], "why_low_confidence": why, "why_frontier_review_needed": frontier,
               "possible_downstream_risk": f["possible_downstream_risk"], "suggested_reviewer": f["suggested_reviewer"],
               "proposed_atlas_action": f["proposed_atlas_action"]}
        empty = [k for k in SIDE_FIELDS if not str(row[k] or "").strip()]
        if empty:
            raise SystemExit("REFUSED: %s has empty %s" % (r["writer_decision_id"], empty))
        side.append(row)
        deriv.append({
            "schema": params["schemas"]["derivation"], "writer_decision_id": r["writer_decision_id"],
            "decision_id": r["decision_id"], "chunk_decision_id": f["chunk_decision_id"], "span": f["span"],
            "why_low_confidence": {"tier": "COMPOSED" if u["derivation"]["composed_not_transcribed"] else "TRANSCRIBED",
                                   "taken_from": "the atlas row, which takes it from the row's own prose",
                                   "atlas_derivation": u["derivation"], "sha256": gen.sha(why.encode("utf-8"))},
            "why_frontier_review_needed": {"tier": tier, "row_field": src, "sha256": gen.sha(frontier.encode("utf-8")),
                                           "rule": "the best-placed sentence that can travel and is not already in "
                                                   "why_low_confidence, from the first listed field that has one; else "
                                                   "composed from measured facts"},
            "concern_type": {"tier": "MEASURED, by the generator's fixed order of concerns over the atlas unit record",
                             "inputs": {
                                 "verses_absent_from_the_secondary_witness": m["witness_relation"]["verses_absent_from_the_secondary_witness"],
                                 "one_lane_alone_raised_a_defect": m["contested_between_blind_lanes"]["one_lane_alone_raised_a_defect"],
                                 "open_routed_items": dep["open_routed_items_naming_this_unit"],
                                 "onset_seam_evidence_on_both_faces": m["seam_evidence"]["onset"]["evidence_on_both_faces"]}},
            "possible_downstream_risk": {"tier": "COMPOSED from the atlas unit record's dependency block", "classes": dep["classes"]},
            "suggested_reviewer": {"tier": "ASSIGNED_BY_RULE", "rule": "human_owner where the unit holds verses the secondary "
                                   "witness does not print; convergence where one blind lane alone raised a defect or an open "
                                   "routed item names the unit; otherwise literary_form_reviewer"},
            "proposed_atlas_action": {"tier": "CONSTANT", "value": f["proposed_atlas_action"]}})
    whys = [s["why_low_confidence"] for s in side]
    if len(set(whys)) != len(whys):
        raise SystemExit("REFUSED: why_low_confidence is not unique across the sidecar")
    want = sorted(r["decision_id"] for r in rows if r["confidence"] in params["select_confidence"])
    if sorted(s["decision_id"] for s in side) != want or len({s["writer_decision_id"] for s in side}) != len(want):
        raise SystemExit("REFUSED: the sidecar rows are not exactly the selected rows, once each")
    return side, deriv


def main():
    gen = load_generator()
    params, book_root, out_root = gen.arguments(sys.argv)
    side, deriv = build(gen, params, book_root, out_root)
    check = "--check" in sys.argv
    if not check:
        print("rows %d  why_frontier_review_needed %s  unique %d" % (
            len(side), json.dumps(gen.tally("%s/%s" % (d["why_frontier_review_needed"]["tier"],
                                                       d["why_frontier_review_needed"]["row_field"]) for d in deriv)),
            len({s["why_frontier_review_needed"] for s in side})))
    sys.exit(gen.settle([(out_root / params["outputs"]["sidecar"], gen.dump(side)),
                         (out_root / params["outputs"]["derivation"], gen.dump(deriv))], check))


if __name__ == "__main__":
    main()
