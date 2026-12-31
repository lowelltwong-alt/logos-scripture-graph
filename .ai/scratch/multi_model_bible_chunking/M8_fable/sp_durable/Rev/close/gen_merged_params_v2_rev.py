#!/usr/bin/env python3
"""Revelation merged-close REISSUE params (a2), built from merged_params.v1.json and the boss ruling
rev_merged_close_boss_mb_a1 (Rev/merged_close/boss_mb_e1/ruling.json, reissue section). Create-only; --check rebuilds in memory.
usage: python -B gen_merged_params_v2_rev.py --draft OUTDIR | --write | --check
WRITE SITES: Rev/close/merged_params.v2.json, Rev/review/task_MERGED_rev_addendum_a2.md"""
import argparse, json, sys
from pathlib import Path
SP = Path(__file__).resolve().parents[2]; BK = SP / "Rev"
V1, RUL = BK / "close/merged_params.v1.json", BK / "merged_close/boss_mb_e1/ruling.json"
OUT, ADD = BK / "close/merged_params.v2.json", BK / "review/task_MERGED_rev_addendum_a2.md"
SIX = ["final_message.md", "postcheck.json", "final_check.json", "items_20_23.json", "named_questions.json", "lane_meta.json"]
def build():
    p = json.loads(V1.read_text(encoding="utf-8")); r = json.loads(RUL.read_text(encoding="utf-8"))["reissue"]
    v1_add = (SP / p["task_addendum"]).read_text(encoding="utf-8")
    add = v1_add.rstrip("\n") + "\n\n" + (BK / "merged_close/boss_mb_e1/task_addendum_text.md").read_text(encoding="utf-8").rstrip("\n") + "\n"
    p["attempt_suffix"] = "a2"; p["task_addendum"] = "Rev/review/task_MERGED_rev_addendum_a2.md"
    p["reissue_of"] = {"params": "Rev/close/merged_params.v1.json", "ordered_by": "Rev/merged_close/boss_mb_e1/ruling.json (rev_merged_close_boss_mb_a1, claude-fable-5-2): REISSUE_THE_PAIR"}
    p["task_fill_extra"] = dict(p["task_fill_extra"], **{
        "README_CHANGE_RECORD": "SP\\Rev\\close\\readme_count_fix.v1.json",
        "README_PRE_PATH": "SP\\Rev\\deliverables\\README.md.pre_768fe06efe13",
        "NEW_DRY_DIR": "SP\\Rev\\close\\dry_report_after_readme_fix",
        "SCHOLAR_LICENCE_LINES": "lines 31042-31067 of SP\\Rev\\scholar_record\\REV_SCHOLAR_RECORD.v1.md, section 8, Licence and attribution"})
    fill = r["per_lane_fill"]
    p["lane_fill"] = {L: {"J2_DELTA_ROWS": fill[L]["J2_DELTA_ROWS"], "ITEM20_DELTA_RANGES": fill[L]["ITEM20_DELTA_RANGES"],
                          "OWN_EARLIER_DIR": "SP\\Rev\\merged_close\\lane_%s_e1" % L.lower()} for L in ("A", "B")}
    p["lane_fill_basis"] = fill.get("basis")
    p["lane_pins"] = {L: [["Rev/merged_close/lane_%s_e1/%s" % (L.lower(), f), "READ, read-only, through scripts of yours",
                           "your own earlier %s, as landed (lane %s, first attempt)" % (f, L)] for f in SIX] for L in ("A", "B")}
    p["pins"] = p["pins"] + [
        ["campaign/_close_book.py", "READ lines 392-402 and 444-524 only", "the close tool's rule on your files: gate_item, due_at_close and the lane gates"],
        ["Rev/close/close_params.v1.json", "READ by key: constants.UNMET_TYPES and constants.DUE_AT_CLOSE only", "the constants that rule reads"],
        ["Rev/deliverables/README.md.pre_768fe06efe13", "READ in full", "the README bytes as D2 landed them, before the correction"],
        ["Rev/close/readme_count_fix.v1.json", "READ in full", "the record of the README correction"],
        ["Rev/close/dry_report_after_readme_fix/gates.json", "READ by script", "the gates of the dry report made after the correction"],
        ["Rev/close/dry_report_after_readme_fix/dry_report.json", "READ by key", "that dry report"],
        ["Rev/close/dry_report_after_readme_fix/Rev_completion.preview.json", "READ by key", "that dry report's preview of the completion receipt"],
        ["Rev/deliverables/Rev_atlas_dimensions.v1.jsonl", "READ by script", "the atlas dimensions file in force"]]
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
