#!/usr/bin/env python3
"""Parameters of the two blind merged close lanes of Revelation (campaign/close_kit/make_merged_lanes.py), measured from what is installed.

Ported 2026-12-22 by CK1 (rev_close_kit_build_ck1_a1#e1) from Rom/close/gen_merged_params_rom.py, by reading. Every pin, ruling, named
row and question is Revelation's own. What differs beyond the book's facts:
  * EACH LANE'S OWN MODEL (OW-44 point 1): `lane_models` and `lane_roles` are copied from Rev/close/lane_params.v1.json (MERGED_A on
    claude-fable-5-2, MERGED_B on claude-opus-5-5); --verify refuses an installed parameter file whose lane models differ from them.
    `lane_roles` is read by the additive patch to make_merged_lanes.py (shared_tool_patches); without it the shared tool writes
    "on Opus as a recorded grader_fallback (OW-25)" for both lanes, which is false for lane A.
  * NAMED ROWS are measured, not listed: every final row whose span the two first lenses did not both read as it now stands (its
    span changed after the lenses), and every final row a fix-up round rebuilt (its span is in the round's id_map).
  * ITEM25_ROWS (J2) are the rows the fix-up rounds rebuilt and the rows the late changes touched.
Run after D1, D2, D3 and D5 are installed and the method record has moved. A pin whose file is not there yet, and a text that rests on a
lane's result, is PENDING and is named with the step of INSTALL_PLAN.md that fills it. While anything is PENDING only --draft works.
The texts that depend on D3 and D5 come from Rev/close/merged_texts.v1.json, which the orchestrator writes at step 9:
{"item21": text, "item23_tail": text}.
usage: python -B gen_merged_params_rev.py --method-version N --draft | --write | --check | --verify
WRITE SITE: Rev/close/merged_params.v1.json
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
BK = Path(__file__).resolve().parents[1]
SP = BK.parent
sys.path.insert(0, str(SP / "campaign" / "close_kit"))
import ruling_duties  # noqa: E402

OUT = BK / "close" / "merged_params.v1.json"
LP = BK / "close" / "lane_params.v1.json"
FIXUPS = ["Rev/review/landed/fixup_W3_changes.json", "Rev/review/landed/fixup_W5_changes.json"]
LATE = "Rev/close/reviewed_book_changes.v1.json"
# Q3, answered 2026-12-22T05:59Z ("Q3 pin in Rev merged params"): five files task_MERGED.md tells the lanes to read, which no kit pin gave them.
DRY = "Rev/close/dry_report_for_merged_lanes"
# sentences the duty finder catches that lay no duty on the close lanes; sha256 prefix -> why. Empty: the finder's one sentence is a duty.
NO_DUTY = {}
# sentences that DO lay a duty on the merged pair; sha256 prefix -> what carries it. RULED 2026-12-22 (the coordinating session; applied by
# the CK1B boss). E7 is Rev/review/landed/ruling_PB2_W5.json /unresolved_uncertainty/1: no blind lens read W5-001 or W5-002.
DUTY = {"f498c99689fc": "DUTY, carried: W5-001 and W5-002 are named rows, so both merged lanes read them whole; they stand in ITEM25_ROWS (J2); "
                        "and NQ-10 has each lane, blind to the other, confirm their prose on the witness bytes. The pair, one Fable and one "
                        "Opus lane, is the blind confirmation that OW-19 and OW-44 point 1 set as the floor; the readers of the record are not blind"}
DUTY_ROWS = ["W5-001", "W5-002"]
QUESTIONS = [
    "**NQ-1 the last rung.** Compare `rows_v1_final.jsonl` with `close\\reviewed_book_joined.v1.jsonl` by script, field by field, and that file "
    "with the ten accepted part files and the changes file its manifest names. What differs? Do the two manifests say exactly that?",
    "**NQ-2 the BOSS record.** It was joined by a script from installed rulings. Take three of its 26 conditions, one part ruling (R-W1 to R-W10), "
    "one whole-book question (R-Q1 to R-Q10) and R-LATE, and test them on the rows yourself. Does the record claim more than a transcription and "
    "a measurement can carry?",
    "**NQ-3 the repairs.** For each row in the item-25 list, does the row now say what the fix-up round or the whole-book ruling ordered, and is "
    "the new sentence true? The blind confirmation (WBF) refuted one late change on its first round: is the corrected text the one in the final rows?",
    "**NQ-4 the numbering of 12:18.** SBLGNT alone numbers a 12:18; RP and the WEB set its words at the head of 13:1, and every span is on the WEB "
    "face. Does every row that touches 12:17 to 13:1 state the same witness facts as the witness files and the verse inventory?",
    "**NQ-5 row references in the text.** Sample five entries of `close\\row_id_crosswalk.v1.json`. Does each reference resolve to the row it means?",
    "**NQ-6 the routed items.** Re-count three sources against `fable_end_review\\routed_items.v1.jsonl`. Is one lost or doubled? Is the item on "
    "the seven paragraph marks with no conclusion (REV-FE-ORCH-01) still true of the rows?",
    "**NQ-7 models.** The writers, lenses L1, L2O and L3 and the fix-ups ran on claude-opus-5-5; lenses L1F and L2, every ruling and the one blind "
    "confirmation ran on claude-fable-5-2; close lanes D1 and D2 on claude-opus-5-5, D3 and D5 on claude-fable-5-2; merged lane A on "
    "claude-fable-5-2 and lane B on claude-opus-5-5. Does every record you are pinned to say so: the BOSS record, the frozen landed-outputs "
    "manifest, the lanes' landed files? Name any pinned record that says one model ran every lane, and answer UNAVAILABLE where no pinned "
    "record gives a lane's model. You read no receipts file.",
    "**NQ-8 the wording classes.** The class ruling (WBC) and its follow-up say how many listed statements were kept, had their side words "
    "swapped, or were rewritten. Re-count them on the final rows by script. Does any row still carry wording the ruling ordered changed?",
    "**NQ-9 the decision trail.** `disputes.json` is this book's record of its disputes, and `decision_trail\\index\\decision_index_Rev.v1.jsonl` "
    "its decision index. Learn the shape of each by script; do not print either whole. Take three entries of the disputes record, one of them "
    "the entry with the longest record. Follow each to the lens finding, the ruling and the change it names, in the files you are pinned to. "
    "Does the record say what those files say, with the model and role of each voice, and is what was not recorded said to be UNAVAILABLE? "
    "Does the index reach every one of your mandatory rows, and does each such line lead to the ruling that decided the row? Name every row "
    "the index does not reach and every entry that says more than its sources.",
    "**NQ-10 the two rows no blind lens read.** The second ruling on part 5 (`review\\landed\\ruling_PB2_W5.json`, under `unresolved_uncertainty`) "
    "records that W5-001 and W5-002 were written by the fix-up round after the lenses had run, so that no blind lens read them and the ruling "
    "lane was their only reviewer in that round. You and the other lane, each blind to the other, are their blind confirmation; the ruling's "
    "view of them is not yours to adopt. Read both rows whole, with the row before W5-001 and the row after W5-002. For each row, by script "
    "extract from the witness files: does the witness show each edge where the row puts it? Does every quotation stand in the witness it is "
    "attributed to? Does the stated confidence follow from the stated grounds? Does any sentence give as measured what is judged? Answer for "
    "each row `confirmed` or `not_confirmed`, with the bytes that show it, and class the answer by what a reader of the row would be misled about."]


def pins(v):
    P = [("Rev/rows_v1_final.jsonl", "READ by line", "the corpus being closed: 95 rows, row id `decision_id`. Compute its sha256 yourself", "0"),
         ("Rev/rows_v1_final.manifest.json", "READ", "what the final file is built from, and its change rule", "0"),
         ("Rev/rows_v1_final.jsonl.validator_report.json", "READ by key", "the suite's report on the corpus", "0"),
         ("Rev/close/reviewed_book_joined.v1.jsonl", "READ by script", "the source of the final file (NQ-1)", "0"),
         ("Rev/close/reviewed_book_joined.v1.manifest.json", "READ", "the ten part files and the changes file of the join (NQ-1)", "0"),
         (LATE, "READ by script", "every field the whole-book rulings changed, once (NQ-1, NQ-3)", "0"),
         ("Rev/review/rev_boss_audit.v1.json", "READ by key", "the one BOSS record (NQ-2)", "0"),
         ("Rev/close/support_sample.v1.json", "READ", "the item-1 sample: audit each sampled row on the corpus bytes", "9"),
         ("Rev/close/row_id_crosswalk.v1.json", "READ by script", "part ids, delivered ids and in-row references (NQ-5)", "0"),
         ("Rev/cwo/cwo_parity.rows_v1_final.json", "READ", "the class-order parity record", "0"),
         (FIXUPS[0], "READ by key", "the fix-up round of W3 (NQ-3)", "0"),
         (FIXUPS[1], "READ by key", "the fix-up round of W5 (NQ-3)", "0"),
         ("Rev/review/coverage/confirm_WBF.json", "READ by key", "the blind confirmation of the late changes, first round (NQ-3)", "0"),
         ("Rev/review/coverage/confirm_WBF_followup.json", "READ by key", "its follow-up (NQ-3)", "0"),
         ("Rev/deliverables/method_change_proposals.Rev.adjudicated.jsonl", "READ by script", "the proposals with their verdicts (item 23)", "9"),
         ("Rev/close/method_proposals_shared_append.v1.json", "READ", "the act that appended them to the shared log (item 23)", "9"),
         ("Rev/deliverables/gen_proposals_adjudicated.py", "RUN with `--check`", "the generator of the adjudicated file (item 23) (Q3, 2026-12-22)", "9"),
         ("Rev/rev_device_inventory.json", "READ by key", "devices, attribution lines", "0"),
         ("Rev/book_strategy_Rev.md", "READ the sections your rows need", "the rules the rows were written under", "0"),
         ("Rev/verse_inventory.json", "READ by key", "the verse inventory on the WEB face (NQ-4)", "0"),
         ("Rev/Rev_rp.txt", "READ by script", "primary Greek witness", "0"), ("Rev/Rev_sbl.txt", "READ by script", "secondary Greek witness", "0"),
         ("Rev/Rev_web_clean.txt", "READ by script", "English witness", "0"), ("Rev/pmarks_Rev.json", "READ by script", "paragraph marks and variant sites", "0"),
         ("Rev/fable_end_review/routed_items.v1.jsonl", "READ by line", "every item sent to the end review (NQ-6)", "0"),
         ("Rev/disputes.json", "READ by script", "the disputes record of this book (NQ-9)", "0"),
         ("Rev/decision_trail/index/decision_index_Rev.v1.jsonl", "READ by script", "the decision index of this book (NQ-9)", "0"),
         ("Rev/close/rev_landed_outputs_manifest.frozen_for_merged_lanes.v1.json", "READ by script", "landed outputs, frozen for you", "10"),
         ("Rev/close/close_lane_output_repin.v1.json", "READ in full", "why nine close-lane outputs in force differ from their landed bytes (Fix A, 2026-12-22)", "10"),
         ("Rev/scholar_record/REV_SCHOLAR_RECORD.v1.md", "READ ONLY the line ranges your items name", "the scholar record", "7"),
         ("Rev/scholar_record/gen_scholar_record.py", "RUN with `--check`", "its generator", "7"),
         ("Rev/scholar_record/check_scholar_record.py", "RUN with `--check`", "its checker", "7"),
         ("Rev/scholar_record/scholar_record_check.v1.json", "READ", "the checker's record", "7"),
         ("Rev/deliverables/README.md", "READ in full", "what D2 delivered", "7"),
         ("Rev/deliverables/atlas_candidate_feed_rows.jsonl", "READ by script", "the item-22 feed", "7"),
         ("Rev/deliverables/gen_atlas_rows.py", "RUN with `--check`", "its generator", "7"),
         ("Rev/deliverables/gen_sidecars.py", "RUN with `--check`", "the sidecar generator", "7"),
         ("Rev/deliverables/check_atlas_rows.py", "RUN with `--out-root` set to `work\\atlas` in your OUT", "the item-22 checker (Q3, 2026-12-22)", "7"),
         ("Rev/sidecar_src_rev.jsonl", "READ by script", "the sidecars", "7"),
         ("Rev/close/landed/D3_e1/method_change_proposals.Rev.candidate.jsonl", "READ in full", "the proposals as D3 wrote them", "7"),
         ("Rev/close/landed/D5_e1/method_change_adjudications.Rev.v1.json", "READ by script", "the adjudication", "8"),
         ("../BIBLE_CHUNKING_METHOD.v%d.md" % v, "READ the sections your items name", "the method record after this book", "9"),
         ("../method_change_proposals.v1.jsonl", "READ by script, the rows of this book only", "the shared proposals log", "9"),
         ("../CAMPAIGN_CLOSE_GATE.v1.md", "READ the items you grade", "the close gate", "0"),
         ("campaign/grader_models.v4.json", "READ by key", "the grader carrier v4: the declared fallback model and the owner's words (Q3, 2026-12-22)", "0"),
         ("campaign/_transcript_coverage_census.py", "RUN without `--write` (it then writes nothing)", "the census tool: per_book.Rev (Q3, 2026-12-22)", "0"),
         (DRY + "/dry_report.json", "READ by key", "the close tool's dry report (Q3, 2026-12-22)", "10"),
         (DRY + "/gates.json", "READ by script", "the gates of that dry report (Q3, 2026-12-22)", "10")]
    lp = json.loads(LP.read_text(encoding="utf-8"))
    return P + [(r, "READ when a row, proposal or claim names it", "a ruling in force", "0") for r in lp["rulings"]], lp


def jl(rel):
    return [json.loads(x) for x in (SP / rel).read_text(encoding="utf-8").split("\n") if x.strip()]


def measured_rows():
    rows = jl("Rev/rows_v1_final.jsonl")
    by_span = {r["span"]: r["decision_id"] for r in rows}
    ids = [r["decision_id"] for r in rows]
    rebuilt = set()
    for rel in FIXUPS:
        for m in json.loads((SP / rel).read_text(encoding="utf-8"))["id_map"]:
            if m.get("span") in by_span:
                rebuilt.add(by_span[m["span"]])
    late = {c["row_id"] for c in json.loads((SP / LATE).read_text(encoding="utf-8"))["changes"]}
    late_in = {x for x in late if x in ids}
    try:
        moved = set(json.loads((BK / "close" / "support_sample.v1.json").read_text(encoding="utf-8"))["rows_outside_span_changed_after_the_lenses"])
    except FileNotFoundError:
        moved = None
    order = {x: i for i, x in enumerate(ids)}
    srt = lambda s: sorted(s, key=order.get)  # noqa: E731
    return {"rebuilt": srt(rebuilt), "late": srt(late_in), "late_ids_not_final": sorted(late - late_in),
            "moved": srt(moved) if moved is not None else None}


def build(v):
    waiting, out = [], []
    P, lp = pins(v)
    for rel, use, what, step in P:
        try:
            (SP / rel).read_bytes()
        except FileNotFoundError:
            waiting.append({"pin": rel, "filled_at_step": step})
        out.append([rel, use, what])
    try:
        texts = json.loads((BK / "close" / "merged_texts.v1.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        texts = {}
    for k in ("item21", "item23_tail"):
        if not texts.get(k):
            waiting.append({"text": k, "filled_at_step": "9", "file": "Rev/close/merged_texts.v1.json"})
    m = measured_rows()
    if m["moved"] is None:
        waiting.append({"named_rows": "rows whose span changed after the lenses", "needs": "Rev/close/support_sample.v1.json", "filled_at_step": "9"})
    named = sorted(set(m["rebuilt"]) | set(m["moved"] or []), key=lambda x: (int(x.split("-")[0][1:]), int(x.split("-")[1])))
    repaired = sorted(set(m["rebuilt"]) | set(m["late"]), key=lambda x: (int(x.split("-")[0][1:]), int(x.split("-")[1])))
    said, _ = ruling_duties.found(BK / "review", "rev", lp["rulings"])
    carried = {**NO_DUTY, **DUTY}
    entered = [{**x, "carried_by": carried[x["sha256"][:12]]} for x in said if x["sha256"][:12] in carried]
    if not set(DUTY_ROWS) <= set(repaired) or not set(DUTY_ROWS) <= set(named):
        raise SystemExit("REFUSED: the duty rows %s are not all among the named rows and the item-25 rows" % ", ".join(DUTY_ROWS))
    open_duties = ruling_duties.refusals(BK / "review", "rev", {"read_every_row": False, "ruling_duties": entered, "ruling_files": lp["rulings"]})
    lm = {k[-1]: lp["lane_models"][k] for k in ("MERGED_A", "MERGED_B")}
    doc = {"schema": "m8_merged_lane_params.v1", "book": "Rev", "book_lower": "rev", "book_upper": "REV", "attempt_prefix": "rev",
           "named_rows": named, "named_rows_basis": {"rebuilt_by_a_fixup_round": m["rebuilt"], "span_changed_after_the_lenses": m["moved"]},
           "extra_per_lane": 6, "units_per_lane": 6, "ids_per_lane": 5,
           "scholar_record": "Rev/scholar_record/REV_SCHOLAR_RECORD.v1.md", "unit_regex": "^### Revelation ", "unit_stop_regex": "^## ",
           "feed": "Rev/deliverables/atlas_candidate_feed_rows.jsonl", "feed_id_key": "chunk_decision_id",
           "budget": "About 90 tool calls; stop and report at 140.",
           "work": "this lane grades the close of the book in one pass and changes no file of the book",
           "item21": texts.get("item21") or "PENDING", "item23_tail": texts.get("item23_tail") or "PENDING", "book_questions": QUESTIONS,
           "pins": out, "read_every_row": False,
           "read_every_row_basis": ("MEASURED: campaign/close_kit/ruling_duties.py over the %d ruling files finds %d sentences that name the merged "
                                    "or blind close lanes. The named rows hold every row a fix-up round rebuilt and every row whose span changed "
                                    "after the two first lenses read it; the low rows join them in make_merged_lanes.py." % (len(lp["rulings"]), len(said))),
           "ruling_duties": entered, "ruling_files": lp["rulings"], "source_receipts_rel": "Rev/review/rev_review_attempt_receipts.jsonl",
           "lane_models": {L: {"model": e["model"], "agent_model": e["agent_model"]} for L, e in lm.items()},
           "lane_roles": {L: ("blind merged-verdict close grader, lane %s (postcheck, final check, items 20-23, named questions), on %s %s. "
                              "Changes no file of the book. Writes in OUT only" % (L, e["model"], e["role_text"])) for L, e in lm.items()},
           "task_addendum": "Rev/review/task_MERGED_rev_addendum.md",
           "task_fill_extra": {"ITEM25_ROWS": ", ".join(repaired), "DUE_ITEMS": "1, 14, 16, 18, 19 and 25",
                               "LANE_A_MODEL": lm["A"]["model"], "LANE_B_MODEL": lm["B"]["model"]}}
    return doc, waiting, open_duties, m


def verify():
    """Refuse an installed merged parameter file whose lane models differ from the lane parameters."""
    lp = json.loads(LP.read_text(encoding="utf-8"))["lane_models"]
    doc = json.loads(OUT.read_text(encoding="utf-8"))
    bad = [L for L in ("A", "B") if (doc.get("lane_models") or {}).get(L, {}).get("model") != lp["MERGED_" + L]["model"]
           or (doc.get("lane_models") or {}).get(L, {}).get("agent_model") != lp["MERGED_" + L]["agent_model"]
           or lp["MERGED_" + L]["model"] not in str((doc.get("lane_roles") or {}).get(L, ""))]
    if bad:
        raise SystemExit("REFUSED: merged lane(s) %s carry a model other than Rev/close/lane_params.v1.json gives" % ", ".join(bad))
    print("VERIFIED: lane A %s, lane B %s" % (doc["lane_models"]["A"]["model"], doc["lane_models"]["B"]["model"]))
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--method-version", type=int)
    g = ap.add_mutually_exclusive_group(required=True)
    for x in ("--draft", "--write", "--check", "--verify"):
        g.add_argument(x, action="store_true")
    a = ap.parse_args()
    if a.verify:
        return verify()
    if a.method_version is None:
        raise SystemExit("REFUSED: --method-version N is required")
    doc, waiting, duties, m = build(a.method_version)
    b = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    print(json.dumps({"sha256": hashlib.sha256(b).hexdigest(), "pins": len(doc["pins"]), "named_rows": len(doc["named_rows"]),
                      "item25_rows": len(doc["task_fill_extra"]["ITEM25_ROWS"].split(", ")) if doc["task_fill_extra"]["ITEM25_ROWS"] else 0,
                      "late_ids_not_final": m["late_ids_not_final"][:5], "pending": waiting, "open_ruling_duties": duties}, ensure_ascii=False))
    if a.draft:
        return 0
    if waiting or duties:
        raise SystemExit("REFUSED: %d inputs are PENDING and %d ruling duties are open" % (len(waiting), len(duties)))
    if a.check:
        ok = OUT.read_bytes() == b
        print("MATCH" if ok else "MISMATCH")
        return 0 if ok else 1
    with open(OUT, "xb") as fh:
        fh.write(b)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
