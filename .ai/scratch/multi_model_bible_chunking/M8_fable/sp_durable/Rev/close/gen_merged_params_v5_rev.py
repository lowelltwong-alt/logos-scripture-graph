#!/usr/bin/env python3
"""Revelation merged-close NARROW re-check params (a5): item 21 only. Built from merged_params.v4.json; NOT LAUNCHED until Lowell rules
(coordinator 12:25Z: build ready, measure, project; launch nothing). After a4 both lanes found item 21 not fit for one cause: gen_method_v11.py
pinned the routed list as it stood before DF-5. The coordinator installed the one-line fix 12:18-12:21Z (gen_method_v11.py 149846d4882a;
v11.md unchanged 842929c86f82). a5 re-grades item 21 and copies every other a4 entry byte for byte.
usage: python -B gen_merged_params_v5_rev.py --draft OUTDIR | --write | --check
WRITE SITES: Rev/close/merged_params.v5.json, Rev/review/task_MERGED_rev_addendum_a5.md"""
import argparse, hashlib, json, sys
from pathlib import Path
SP = Path(__file__).resolve().parents[2]; BK = SP / "Rev"; M8 = SP.parent
V4, V4_SHA, ADD4 = BK / "close/merged_params.v4.json", "169b162d7c12", BK / "review/task_MERGED_rev_addendum_a4.md"
OUT, ADD = BK / "close/merged_params.v5.json", BK / "review/task_MERGED_rev_addendum_a5.md"
SIX = ["final_message.md", "postcheck.json", "final_check.json", "items_20_23.json", "named_questions.json", "lane_meta.json"]
FIXED = {"../gen_method_v11.py": "149846d4882a", "../BIBLE_CHUNKING_METHOD.v11.md": "842929c86f82"}
A5 = """## A5 NARROW RE-CHECK (item 21 only; this section governs where it differs from anything above)

Since your a4 run one input of item 21 changed and nothing else: `gen_method_v11.py` now reads the routed list as it stood when v11 was written, `Rev/fable_end_review/routed_items.v1.jsonl.pre_ee226dca6da1`, which is kept and must never be moved. `BIBLE_CHUNKING_METHOD.v11.md` is byte-unchanged.

1. Re-grade item 21 only. Run, from the M8 folder named in the pins, `gen_method_v11.py --check`, `check_method_record.py` and `check_method_record.py --selftest`, and judge item 21 on their output and on v11's text exactly as item 21 asks. `check_method_record.py` writes its own record beside v11: run it on a copy in your OUT (copy v1 to v11 and the tools there, as your a4 run did) so that you write nothing outside OUT.
2. For every other item, entry, residual, row reading, named question and count, copy your own a4 file in OWN_EARLIER_DIR byte for byte. Do not re-read rows, re-run any other tool, or re-grade anything else; a5 adds no new finding outside item 21.
3. Write the same six files. Each may differ from your a4 file only in: the item 21 entries; a verdict, a close-gate entry or a residual that follows from item 21 alone; and the attempt and execution ids. In lane_meta.json add `a5_changes`: every JSON path you changed, with its before and after value and the reason.
4. If anything other than item 21 now reads differently to you, do not change it: name it in unresolved_uncertainty.
5. Budget: this is a narrow pass. Stop when the six files are written; do not read files the steps above do not need."""
def build():
    b = V4.read_bytes(); assert hashlib.sha256(b).hexdigest()[:12] == V4_SHA, "merged_params.v4.json moved"
    for rel, want in FIXED.items(): assert hashlib.sha256((SP / rel).read_bytes()).hexdigest()[:12] == want, rel
    assert (BK / "fable_end_review/routed_items.v1.jsonl.pre_ee226dca6da1").is_file()
    p = json.loads(b); p["attempt_suffix"] = "a5"; p["task_addendum"] = str(ADD.relative_to(SP)).replace("\\", "/")
    p["reissue_of"] = {"attempt": "a4", "why": "item 21 alone was not fit in both a4 lanes, for one measured cause the coordinator's install has since fixed",
                       "scope": "item 21 only; every other a4 entry copied byte for byte", "ordered_by": "PENDING Lowell (coordinator recommends; launch nothing before)"}
    for L, l in (("A", "a"), ("B", "b")):
        p["lane_fill"][L]["OWN_EARLIER_DIR"] = "SP\\Rev\\merged_close\\lane_%s_e4" % l
        p["lane_pins"][L] = [["Rev/merged_close/lane_%s_e4/%s" % (l, f), "READ, read-only, to copy byte for byte", "your own a4 %s, as landed (lane %s, a4)" % (f, L)] for f in SIX]
    have = {x[0] for x in p["pins"]}
    for x in [["../gen_method_v11.py", "RUN with --check (from the M8 folder)", "the v11 generator as installed 12:18-12:21Z (item 21)"],
              ["../method_version_engine.py", "used by the generator; do not edit", "the generator's engine (item 21)"],
              ["../check_method_record.py", "RUN on a copy in your OUT, and with --selftest", "the method-record checker (item 21)"],
              ["../BIBLE_CHUNKING_METHOD.v11.md", "READ by script; copy with v1-v10 into OUT for the checker", "method record v11 (item 21)"],
              ["Rev/fable_end_review/routed_items.v1.jsonl.pre_ee226dca6da1", "READ by script only", "the routed list v11 was written from (item 21)"]] + \
             [["../BIBLE_CHUNKING_METHOD.v%d.md" % n, "COPY only, for the checker", "earlier method record v%d" % n] for n in range(1, 11)]:
        if x[0] not in have: p["pins"].append(x)
    assert len({x[0] for x in p["pins"]}) == len(p["pins"]) and all((SP / x[0]).is_file() for x in p["pins"] + p["lane_pins"]["A"] + p["lane_pins"]["B"])
    add = ADD4.read_text(encoding="utf-8").rstrip("\n") + "\n\n" + A5 + "\n"
    return (json.dumps(p, ensure_ascii=False, indent=1) + "\n").encode("utf-8"), add.encode("utf-8")
a = argparse.ArgumentParser(); g = a.add_mutually_exclusive_group(required=True); g.add_argument("--draft"); g.add_argument("--write", action="store_true"); g.add_argument("--check", action="store_true"); a = a.parse_args()
pb, ab = build()
if a.draft:
    d = Path(a.draft); (d / "merged_params.v5.json").write_bytes(pb); (d / "task_MERGED_rev_addendum_a5.md").write_bytes(ab)
elif a.write:
    for f, bb in ((OUT, pb), (ADD, ab)):
        if f.exists(): sys.exit("REFUSED: exists " + str(f))
    OUT.write_bytes(pb); ADD.write_bytes(ab)
else:
    ok = OUT.read_bytes() == pb and ADD.read_bytes() == ab; print("MATCH" if ok else "DIFFER"); sys.exit(0 if ok else 1)
print("params", hashlib.sha256(pb).hexdigest()[:12], "addendum", hashlib.sha256(ab).hexdigest()[:12], "pins", len(json.loads(pb)["pins"]))
