#!/usr/bin/env python3
"""Revelation merged-close LAST PAIR params (a4), built from merged_params.v1.json and the Fable boss ruling rev_merged_close_boss_mb2_a1
(Rev/merged_close/boss_mb2_e1/ruling.json, ruling A4_AFTER_FIXES, section a4). Create-only; --check rebuilds in memory.
The a4 task is the a3 task with its section "RE-CHECK (boss ruling rev_merged_close_boss_mb_a1)" replaced by the boss's task_addendum_text,
so the addendum is v1's addendum followed by that text word for word. Fills and pins are the boss's a4.per_lane_fill and
a4.pins_the_new_briefs_must_add, with the values the boss left to the orchestrator measured (see FILL_BASIS).
The frozen landed-outputs manifest stays the copy a3 was given (ed859c897e5c...): the live manifest now carries the a3 lanes' and the
boss's receipt outcomes, which the boss's what_a4_must_not_be_told forbids; no kit tool regenerates the frozen copy, it is pinned by digest.
usage: python -B gen_merged_params_v4_rev.py --draft OUTDIR | --write | --check
WRITE SITES: Rev/close/merged_params.v4.json, Rev/review/task_MERGED_rev_addendum_a4.md"""
import argparse, hashlib, json, sys
from pathlib import Path
SP = Path(__file__).resolve().parents[2]; BK = SP / "Rev"
V1, RUL = BK / "close/merged_params.v1.json", BK / "merged_close/boss_mb2_e1/ruling.json"
RUL_SHA = "3547bcd23915"
OUT, ADD = BK / "close/merged_params.v4.json", BK / "review/task_MERGED_rev_addendum_a4.md"
SIX = ["final_message.md", "postcheck.json", "final_check.json", "items_20_23.json", "named_questions.json", "lane_meta.json"]
REC = "SP\\Rev\\scholar_record\\REV_SCHOLAR_RECORD.v1.md"
UNITS = {"A": [("1:8", "667-1003"), ("11:1–2", "8182-8380"), ("22:8–9", "19025-19251"), ("22:18–20", "19655-19896"), ("22:21", "19897-20037"), ("6:1–2", "21567-21730")],
         "B": [("2:1–7", "1232-1662"), ("11:15–19", "8679-9071"), ("12:7–12", "9072-9494"), ("20:11–15", "17524-17659"), ("11:14", "22977-23131"), ("17:1–6", "23337-23518")]}
ITEM_FORM = ("Write `item` as an integer for items 1 to 25 and as a string for an addendum: on the dry report made after the a3 files were landed, "
             "the close tool read DUE_AT_CLOSE_ACT entries written as integers and entries written as 'item N' alike, so either form is accepted.")
FILL_BASIS = {"ITEM20_UNITS line ranges": "measured in REV_SCHOLAR_RECORD.v1.md 5b5f950bcd45: each unit's one entry in section 3, heading to the line before the next heading",
              "SCHOLAR_LICENCE_LINES": "measured: '## 8. Licence and attribution' at line 31208, '## 9.' at 31234",
              "CLOSE_TOOL_LINES": "measured in campaign/_close_book.py 26316e7c3d64: lane_map_of 356, carrier_gates 364-399, gate_item 400, due_at_close 406-411, lane_gates 452-532, receipt 840-922 (its two receipt gates end at 922)",
              "OLD_SCHOLAR_RECORD": "the .pre_ copy replace_exact kept when the record was regenerated; sha256 measured d47124951aa1e7ae...",
              "ITEM_FORM": "measured on Rev/close/dry_report_a3_landed/gates.json: one lane wrote integers, the other 'item N'; only the item-20 entry, typed in words, was left untyped",
              "ledger ranges": "measured in ERROR_PATTERN_LEDGER.v1.md effb9fef8872: OW-42 heading at 3974; OW-44 heading at 4132, next heading (OW-48) at 4165"}
def build():
    rb = RUL.read_bytes(); assert hashlib.sha256(rb).hexdigest()[:12] == RUL_SHA, "boss ruling moved"
    p = json.loads(V1.read_text(encoding="utf-8")); r = json.loads(rb.decode("utf-8")); a4 = r["a4"]
    assert r.get("ruling") == "A4_AFTER_FIXES" or "A4_AFTER_FIXES" in json.dumps(r.get("ruling")), "not the A4_AFTER_FIXES ruling"
    boss = a4["task_addendum_text"]
    assert boss == (BK / "merged_close/boss_mb2_e1/task_addendum_a4.md").read_text(encoding="utf-8"), "filed addendum differs from the ruling"
    add = (SP / p["task_addendum"]).read_text(encoding="utf-8").rstrip("\n") + "\n\n" + boss.rstrip("\n") + "\n"
    p["attempt_suffix"] = "a4"; p["task_addendum"] = "Rev/review/task_MERGED_rev_addendum_a4.md"
    p["reissue_of"] = {"params": "Rev/close/merged_params.v1.json", "ordered_by": "Rev/merged_close/boss_mb2_e1/ruling.json (rev_merged_close_boss_mb2_a1, claude-fable-5-2): A4_AFTER_FIXES",
                       "supersedes": "Rev/close/merged_params.v3.json (a3, landed at Rev/merged_close/lane_a_e3 and lane_b_e3)",
                       "coordinator": "a4 is the last pair on the coordinator's authority; if a4 still cannot meet the close tool's gates, the book goes to Lowell (no a5)",
                       "boss_text_changed": "none: the boss's task_addendum_text follows v1's addendum word for word",
                       "frozen_manifest": "Rev/close/rev_landed_outputs_manifest.frozen_for_merged_lanes.v1.json kept as a3 had it (see the docstring of gen_merged_params_v4_rev.py)"}
    p["task_fill_extra"] = dict(p["task_fill_extra"], **{
        "NEW_DRY_DIR": "SP\\Rev\\close\\dry_report_a3_landed",
        "SCHOLAR_LICENCE_LINES": "lines 31208-31233 of %s, section 8, Licence and attribution" % REC,
        "OLD_SCHOLAR_RECORD": REC + ".pre_d47124951aa1",
        "CARRIER_REV": "SP\\Rev\\close\\grader_models_rev.v5.json",
        "CLOSE_TOOL_LINES": "SP\\campaign\\_close_book.py lines 356-411 (lane_map_of, carrier_gates, gate_item, due_at_close), 452-532 (lane_gates) and 840-922 (the completion receipt and its two receipt gates)",
        "LANDED_ROWS": "SP\\Rev\\writer_landed\\W3\\W3_rows.jsonl and SP\\Rev\\writer_landed\\W5\\W5_rows.jsonl",
        "ITEM_FORM": ITEM_FORM})
    fill = a4["per_lane_fill"]
    p["lane_fill"] = {L: {"OWN_EARLIER_DIR": "SP\\Rev\\merged_close\\lane_%s_e3" % L.lower(), "READ_ROWS": fill[L]["READ_ROWS"],
                          "ITEM20_UNITS": "; ".join("Revelation %s (lines %s of %s)" % (u, ln, REC) for u, ln in UNITS[L])} for L in ("A", "B")}
    for L in ("A", "B"):
        assert all(("Revelation " + u) in fill[L]["ITEM20_UNITS"] or u in fill[L]["ITEM20_UNITS"] for u, _ in UNITS[L]), "units differ from the ruling"
    p["lane_fill_basis"] = dict(FILL_BASIS, ruling="a4.per_lane_fill of the boss ruling; OWN_EARLIER_DIR is the directory the suffix-aware landing tool installed each lane's a3 files in")
    p["lane_pins"] = {L: [["Rev/merged_close/lane_%s_e3/%s" % (L.lower(), f), "READ, read-only, through scripts of yours",
                           "your own earlier %s, as landed (lane %s, a3)" % (f, L)] for f in SIX] for L in ("A", "B")}
    widen = {"Rev/review/landed/fixup_W3_changes.json": "READ by script", "Rev/review/landed/fixup_W5_changes.json": "READ by script",
             "Rev/review/coverage/ruling_WBQ2.json": "READ by script", "Rev/review/landed/ruling_PB2_W5.json": "READ by script"}
    for f, use in widen.items():
        hit = [x for x in p["pins"] if x[0] == f]; assert len(hit) == 1, f; hit[0][1] = use
    p["pins"] = p["pins"] + [
        ["campaign/_close_book.py", "READ lines 356-411, 452-532 and 840-922 only", "the close tool's rule on your files (gate_item, due_at_close, the lane gates) and the lines that read the Revelation carrier and write the receipt's fallback, shape and weakness texts"],
        ["Rev/close/close_params.v1.json", "READ by key: constants.UNMET_TYPES, constants.DUE_AT_CLOSE, constants.CARRIER_REL and constants.CARRIER_FACTS only", "the constants those lines read"],
        ["Rev/close/grader_models_rev.v5.json", "READ by key: ow13_grader_model, declared_fallback_model, fallback_in_force, downgrade_statement, downgrade_statement_sha256, grader_fallback_block, book_close_lane_models.Rev, and in book_close_shapes.Rev only shape, directive, transcript_audit, granted_by, weakness_statement and weakness_statement_sha256; no other key", "the Revelation carrier the close tool reads for this book: the keys named are the ones it reads"],
        ["Rev/close/lane_views_a4/gates.lane_view.json", "READ by script", "lane view of the gates of the dry report made after every fix and after the a3 files were landed"],
        ["Rev/close/lane_views_a4/dry_report.lane_view.json", "READ by key", "lane view of that dry report"],
        ["Rev/close/lane_views_a4/Rev_completion.preview.lane_view.json", "READ by key", "lane view of that dry report's preview of the completion receipt"],
        ["Rev/deliverables/Rev_atlas_dimensions.v1.jsonl", "READ by script", "the atlas dimensions file in force"],
        ["Rev/fable_end_review/Rev_fable_end_packet.v1.json", "READ by script", "the end-review packet in force"],
        ["Rev/scholar_record/book_params.v1.json", "READ by key", "the scholar record's parameters"],
        ["Rev/scholar_record/REV_SCHOLAR_RECORD.v1.md.pre_d47124951aa1", "READ by script, and only after RD-2 a to d", "the record you graded at a3, kept byte for byte"],
        ["Rev/writer_landed/W3/W3_rows.jsonl", "READ by script", "writer W3's landed rows (RD-2 b, c)"],
        ["Rev/writer_landed/W3/W3_rows_fx1.jsonl", "READ by script", "writer W3's fix-up rows (RD-2 b, c)"],
        ["Rev/writer_landed/W5/W5_rows.jsonl", "READ by script", "writer W5's landed rows (RD-2 b, c)"],
        ["Rev/writer_landed/W5/W5_rows_fx1.jsonl", "READ by script", "writer W5's fix-up rows (RD-2 b, c)"],
        ["Rev/review/landed/lens_L3_A.json", "READ by script, finding ids and row ids only", "lens L3, reader A (RD-2 d)"],
        ["Rev/review/landed/lens_L3_B.json", "READ by script, finding ids and row ids only", "lens L3, reader B (RD-2 d)"],
        ["../ERROR_PATTERN_LEDGER.v1.md", "READ lines 3974-4012 and 4132-4164 only", "OW-42 and OW-44, the owner's words the receipt cites (RD-3)"]]
    paths = [x[0] for x in p["pins"]]; assert len(paths) == len(set(paths)), "a pin is listed twice"
    for x in p["pins"] + p["lane_pins"]["A"] + p["lane_pins"]["B"]:
        assert (SP / x[0]).is_file(), "pinned file missing: " + x[0]
    return p, add
def main():
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--draft"); g.add_argument("--write", action="store_true"); g.add_argument("--check", action="store_true")
    a = ap.parse_args(); p, add = build(); js = json.dumps(p, ensure_ascii=False, indent=1) + "\n"
    if a.check:
        ok = OUT.read_text(encoding="utf-8") == js and ADD.read_text(encoding="utf-8") == add
        print("MATCH" if ok else "MISMATCH"); sys.exit(0 if ok else 1)
    if a.draft:
        d = Path(a.draft); (d / OUT.name).write_text(js, encoding="utf-8", newline="\n"); (d / ADD.name).write_text(add, encoding="utf-8", newline="\n"); print("draft", d); return
    for path, text in ((ADD, add), (OUT, js)):
        with open(path, "x", encoding="utf-8", newline="\n") as fh: fh.write(text)
    print("written", OUT.name, ADD.name)
if __name__ == "__main__": main()
