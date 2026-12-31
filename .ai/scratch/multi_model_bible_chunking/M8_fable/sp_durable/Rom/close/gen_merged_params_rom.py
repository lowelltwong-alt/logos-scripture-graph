#!/usr/bin/env python3
"""Parameters of the two blind merged close lanes of Romans (campaign/close_kit/make_merged_lanes.py), measured from what is installed.

Run after D1, D2, D3 and D5 are installed and the method record has moved. A pin whose file is not there yet, and a text that rests on a
lane's result, is PENDING and is named with the step that fills it. While anything is PENDING only --draft works; --write refuses.
The texts that depend on D3 and D5 come from Rom/close/merged_texts.v1.json, which the orchestrator writes at step 4:
{"item21": text, "item23_tail": text}. usage: python -B gen_merged_params_rom.py --method-version N --draft | --write | --check
WRITE SITE: Rom/close/merged_params.v1.json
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
L = "Rom/review/landed/"
RULINGS = [L + "ruling_%s.json" % x for x in ["PB2_W1", "PB_W2", "PB2_W3"] + ["PB_W%d" % i for i in range(4, 9)] + ["PB2_W9", "TB_BOOK",
           "TB_BOOK_N3_amendment", "TB_BOOK_NG2_amendment", "BB_BOOK", "BB_BOOK_BQ6_amendment"]]
# rows the rulings or the fix-ups rebuilt, the doxology zone, 16:20, and the rows the whole-book ruling changed
NAMED = ["W1-002", "W1-008", "W2-007", "W3-001", "W3-003", "W3-008", "W3-009", "W4-004", "W4-005", "W4-006", "W6-001", "W7-001", "W7-003", "W7-004", "W7-006",
         "W8-005", "W8-006", "W8-007", "W9-002", "W9-004", "W9-005", "W9-006", "W9-007"]
# sentences the duty finder catches that lay no duty on the close lanes; sha256 prefix -> why
NO_DUTY = {"852d2515a9a4": "it states a limit of the first lens round (one blind lane on one model family) and orders nothing of the close lanes; "
                           "lens L2 read every part after it"}
QUESTIONS = [
    "**NQ-1 the last rung.** Compare `rows_v1_final.jsonl` with `close\\reviewed_book_joined.v1.jsonl` by script, field by field, and that file with "
    "the nine part files its manifest names. What differs? Do the two manifests say exactly that?",
    "**NQ-2 the BOSS record.** It was joined by a script from installed rulings. Take three conditions, one part, R-TB and one of R-BQ1 to R-BQ8, "
    "and test them on the rows yourself. Does the record claim more than a transcription and a measurement can carry?",
    "**NQ-3 the byte fixes.** For each row in the item-25 list, does the row now say what the ruling ordered, and is the new sentence true?",
    "**NQ-4 the doxology zone and 16:20.** Do W8-005, W8-006, W8-007, W9-005, W9-006 and W9-007 state the same witness facts as the witness files?",
    "**NQ-5 row references in the text.** Sample five entries of `close\\row_id_crosswalk.v1.json`. Does each reference resolve to the row it means?",
    "**NQ-6 the parsing product.** Some rows said no morphology layer is staged; the whole-book ruling (BQ6) and its amendment rewrote those sentences. Does any "
    "row still say it of the book as it stands now? Does the method record hold the fact that the product came after the writers' rows?",
    "**NQ-7 the routed items.** Re-count three sources against `fable_end_review\\routed_items.v2.jsonl`. Is one lost or doubled?",
    "**NQ-8 models.** Lens L2 and the BOSS rulings ran on claude-fable-5-2, the rest on claude-opus-5-5. Does every record of the close say so?",
    "**NQ-9 the decision trail.** Take three entries of `deliverables\\disputes\\ROMANS_DISPUTES.v1.md`, one of them the hardest. Follow each to the lens finding, the "
    "ruling and the change it names. Does the record say what those files say, with the model and role of each voice, and mark what was not recorded as "
    "UNAVAILABLE? Does `review\\boundary_trail_index.v1.json` hold a seam marked SEAM_CHANGED or SPAN_QUESTIONED that the record leaves out? A fresh reader found false "
    "sentences in entries 2, 3, 4 and 26 of the first text, and the orchestrator applied its exact corrections by script: test at least two of those against the files they name.",
    "**NQ-10 the late corrections.** `review\\byte_fix\\OT_SOURCE_fix.json` and `OT_SOURCE_fix2.json` changed 31 sentences in 28 rows after the whole-book ruling, "
    "because they said that a text is staged nowhere when it is staged for another book. Two blind lanes confirmed them. Is each change in the final rows, and did "
    "nothing else change? Does any row still make a false statement about what the campaign holds?"]


def pins(v):
    P = [("Rom/rows_v1_final.jsonl", "READ by line", "the corpus being closed: 86 rows, row id `decision_id`. Compute its sha256 yourself", "2"),
         ("Rom/rows_v1_final.manifest.json", "READ", "what the final file is built from, and its change rule", "2"),
         ("Rom/rows_v1_final.jsonl.validator_report.json", "READ by key", "the suite's report on the corpus", "2"),
         ("Rom/close/reviewed_book_joined.v1.jsonl", "READ by script", "the source of the final file (NQ-1)", "2"),
         ("Rom/close/reviewed_book_joined.v1.manifest.json", "READ", "the nine part files and the one field the join changed (NQ-1)", "2"),
         ("Rom/review/rom_boss_audit.v1.json", "READ by key", "the one BOSS record (NQ-2)", "1"),
         ("Rom/close/support_sample.v1.json", "READ", "the item-1 sample: audit each sampled row on the corpus bytes", "2"),
         ("Rom/close/row_id_crosswalk.v1.json", "READ by script", "part ids, delivered ids and in-row references (NQ-5)", "2"),
         ("Rom/cwo/cwo_parity.rows_v1_final.json", "READ", "the class-order parity record", "2"),
         ("Rom/phase0_landed/TF4/confirm_tf4.json", "READ by key", "the blind confirming lane of the byte fixes (NQ-3)", "1"),
         ("Rom/review/byte_fix/W4_fix.v2.json", "READ", "the second byte fix of W4 (NQ-3)", "1"),
         ("Rom/review/byte_fix/OT_SOURCE_fix.json", "READ", "the first late correction (NQ-10)", "1"),
         ("Rom/review/byte_fix/OT_SOURCE_fix2.json", "READ", "the second late correction (NQ-10)", "1"),
         ("Rom/close/landed/TF5_e1/confirm_tf5.json", "READ by key", "the blind confirming lane of the first (NQ-10)", "1"),
         ("Rom/close/landed/TF6_e1/confirm_tf6.json", "READ by key", "the blind confirming lane of the second (NQ-10)", "1"),
         ("Rom/close/ot_source_fix_chain_receipt.v1.json", "READ", "how both were carried into the final rows (NQ-10)", "1"),
         ("Rom/close/landed/DRC_e1/disputes_reading.v1.json", "READ by key", "the fresh reader's corrections to the disputes record (NQ-9)", "1"),
         ("Rom/deliverables/method_change_proposals.Rom.adjudicated.jsonl", "READ by script", "the proposals with their verdicts (item 23)", "4"),
         ("Rom/close/method_proposals_shared_append.v1.json", "READ", "the act that appended them to the shared log (item 23)", "4"),
         ("Rom/rom_device_inventory.json", "READ by key", "devices, attribution lines", "1"),
         ("Rom/book_strategy_Rom.md", "READ the sections your rows need", "the rules the rows were written under", "1"),
         ("Rom/Rom_rp.txt", "READ by script", "primary Greek witness", "1"), ("Rom/Rom_sbl.txt", "READ by script", "secondary Greek witness", "1"),
         ("Rom/Rom_web_clean.txt", "READ by script", "English witness", "1"), ("Rom/pmarks_Rom.json", "READ by script", "paragraph marks and variant sites", "1"),
         ("Rom/fable_end_review/routed_items.v2.jsonl", "READ by line", "every item sent to the end review (NQ-7)", "1"),
         ("Rom/fable_end_review/gen_routed_items_rom_v2.py", "READ", "how the items were counted (NQ-7)", "1"),
         ("Rom/deliverables/disputes/ROMANS_DISPUTES.v1.md", "READ", "the disputes record in plain English (NQ-9)", "1"),
         ("Rom/review/boundary_trail_index.v1.json", "READ through scripts", "every seam with its findings and rulings (NQ-9)", "1"),
         ("Rom/close/rom_landed_outputs_manifest.frozen_for_merged_lanes.v1.json", "READ by script", "landed outputs, frozen for you", "4"),
         ("Rom/scholar_record/ROM_SCHOLAR_RECORD.v1.md", "READ ONLY the line ranges your items name", "the scholar record", "3"),
         ("Rom/scholar_record/gen_scholar_record.py", "RUN with `--check`", "its generator", "3"),
         ("Rom/scholar_record/check_scholar_record.py", "RUN with `--check`", "its checker", "3"),
         ("Rom/scholar_record/scholar_record_check.v1.json", "READ", "the checker's record", "3"),
         ("Rom/deliverables/README.md", "READ in full", "what D2 delivered", "3"),
         ("Rom/deliverables/atlas_candidate_feed_rows.jsonl", "READ by script", "the item-22 feed", "3"),
         ("Rom/deliverables/gen_atlas_rows.py", "RUN with `--check`", "its generator", "3"),
         ("Rom/deliverables/gen_sidecars.py", "RUN with `--check`", "the sidecar generator", "3"),
         ("Rom/sidecar_src_rom.jsonl", "READ by script", "the sidecars", "3"),
         ("Rom/close/landed/D3_e1/method_change_proposals.Rom.candidate.jsonl", "READ in full", "the proposals as D3 wrote them", "3"),
         ("Rom/close/landed/D5_e1/method_change_adjudications.Rom.v1.json", "READ by script", "the adjudication", "4"),
         ("../BIBLE_CHUNKING_METHOD.v%d.md" % v, "READ the sections your items name", "the method record after this book", "4"),
         ("../method_change_proposals.v1.jsonl", "READ by script, the rows of this book only", "the shared proposals log", "4"),
         ("../CAMPAIGN_CLOSE_GATE.v1.md", "READ the items you grade", "the close gate", "1")]
    return P + [(r, "READ when a row, proposal or claim names it", "a ruling in force", "1") for r in RULINGS]


def build(v):
    waiting, out = [], []
    for rel, use, what, step in pins(v):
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
            waiting.append({"text": k, "filled_at_step": "4", "file": "Rom/close/merged_texts.v1.json"})
    base = {"read_every_row": False, "ruling_duties": [], "ruling_files": RULINGS}
    said, _ = ruling_duties.found(BK / "review", "rom", RULINGS)
    entered = [{**x, "carried_by": NO_DUTY[x["sha256"][:12]]} for x in said if x["sha256"][:12] in NO_DUTY]
    open_duties = ruling_duties.refusals(BK / "review", "rom", {**base, "ruling_duties": entered})
    bb, am = (json.loads((SP / L / n).read_text(encoding="utf-8")) for n in ("ruling_BB_BOOK.json", "ruling_BB_BOOK_BQ6_amendment.json"))
    fixed = sorted({c["row_id"] for c in bb["row_changes_requested"] + am["row_changes_requested"]})
    doc = {"schema": "m8_merged_lane_params.v1", "book": "Rom", "book_lower": "rom", "book_upper": "ROM", "attempt_prefix": "rom",
           "named_rows": NAMED, "extra_per_lane": 6, "units_per_lane": 6, "ids_per_lane": 5,
           "scholar_record": "Rom/scholar_record/ROM_SCHOLAR_RECORD.v1.md", "unit_regex": "^### Romans ", "unit_stop_regex": "^## ",
           "feed": "Rom/deliverables/atlas_candidate_feed_rows.jsonl", "feed_id_key": "chunk_decision_id",
           "budget": "About 90 tool calls; stop and report at 140.",
           "work": "this lane grades the close of the book in one pass and changes no file of the book",
           "item21": texts.get("item21") or "PENDING", "item23_tail": texts.get("item23_tail") or "PENDING", "book_questions": QUESTIONS,
           "pins": out, "read_every_row": False,
           "read_every_row_basis": "MEASURED: campaign/close_kit/ruling_duties.py over the %d ruling files finds %d sentences that name the merged or "
                                   "blind close lanes. The two blind lenses each checked all 89 writer rows (rows_checked of the 18 lens files). "
                                   "Wording changed after that in most rows, by ruling, and six rows have new spans: no blind lens read those texts whole. "
                                   "The part rulings worked from narrow inputs, and the whole-book ruling says it read two rows whole, the seam accounts of "
                                   "sixteen and scan hits in all 86. So the named rows hold every row with a new span and the rows rewritten most."
                                   % (len(RULINGS), len(said)),
           "ruling_duties": entered, "ruling_files": RULINGS, "source_receipts_rel": "Rom/rom_review_attempt_receipts.jsonl",
           "task_addendum": "Rom/review/task_MERGED_rom_addendum.md", "task_fill_extra": {"ITEM25_ROWS": ", ".join(fixed), "DUE_ITEMS": "1, 14, 16, 18, 19 and 25"}}
    return doc, waiting, open_duties


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--method-version", type=int, required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    for x in ("--draft", "--write", "--check"):
        g.add_argument(x, action="store_true")
    a = ap.parse_args()
    doc, waiting, duties = build(a.method_version)
    b = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    print(json.dumps({"sha256": hashlib.sha256(b).hexdigest(), "pins": len(doc["pins"]), "pending": waiting, "open_ruling_duties": duties}, ensure_ascii=False))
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
