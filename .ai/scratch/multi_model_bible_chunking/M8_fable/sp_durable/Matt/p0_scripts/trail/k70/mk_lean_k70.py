"""The kit of the record reader K70 (the coordinating session's answers R205 B and R206, 2026-12-22T17:19:07Z): one fresh Sonnet reader of decision M8-Matt-034 alone, as the record now
stands (its entry came after the 26 readers read the record; frozen in decision_trail/readers/entry_freeze_034_070_164.v1.json). At most 50,000 characters, the passage text
included; few files, each read once and whole; all grades saved in one write. Derived from the filed K53-K69 kit, changing only what the current record needs:
 BRIEF_LEAN.v5.template.md   <- v4: rc_view.v3.py -> rc_view.v5.py (rows b8, change list and log b1-b8), dump_share.v3.py -> dump_share.v4.py, one write at the end;
 dump_share.v4.py            <- v3: the viewer v5, the share from lean_reading_plan.k70.v1.json;
 build_lean_launch.v6.py     <- v5: lane K70 only; rows b8, FIX_LIST/LOG b1-b8, every routed_items file (v1, addenda 1-6), greek_disagreements.v5, viewer v5, dump v4, template v5.
usage: mk_lean_k70.py SP_MATT OUTDIR   (create-only; writes the three files into OUTDIR)"""
import sys
from pathlib import Path
B, O = Path(sys.argv[1]), Path(sys.argv[2])
def make(src, dst, reps):
    t = (B / src).read_text(encoding="utf-8")
    for old, new, n in reps:
        assert t.count(old) == n, (dst, old[:70], t.count(old), n); t = t.replace(old, new)
    (O / dst).open("x", encoding="utf-8", newline="\n").write(t); print(dst, "ok")
make("review/BRIEF_LEAN.v4.template.md", "BRIEF_LEAN.v5.template.md", [
    ("rc_view.v3.py", "rc_view.v5.py", 10),("dump_share.v3.py", "dump_share.v4.py", 1),
    ("Write your deliverable in as few writes as you can; save it midway only if your context runs low.", "Write your deliverable in one write, at the end.", 1)])
make("p0_scripts/trail/dump_share.v3.py", "dump_share.v4.py", [
    ('"""v3 (mk_lean_v3.py): reads plan v3, lanes K50-K68', '"""v4 (mk_lean_k70.py): reads plan k70 and the viewer v5 (rows b8), lane K70 alone. v3 (mk_lean_v3.py): read plan v3, lanes K50-K68', 1),
    ('V = HERE / "rc_view.v3.py"', 'V = HERE / "rc_view.v5.py"', 1), ('"decision_trail/readers/lean_reading_plan.v3.json"', '"decision_trail/readers/lean_reading_plan.k70.v1.json"', 1)])
ER = '("Matt/fable_end_review/routed_items.v1.jsonl", "sent on to the end review"), ("Matt/fable_end_review/routed_items.addendum_1.jsonl", "sent on, second list"), ("Matt/fable_end_review/routed_items.addendum_2.jsonl", "sent on, third list"),'
ER6 = '("Matt/fable_end_review/routed_items.v1.jsonl", "sent on to the end review"), ' + " ".join('("Matt/fable_end_review/routed_items.addendum_%d.jsonl", "sent on, list %d"),' % (k, k + 1) for k in range(1, 7))
make("review/build_lean_launch.v5.py", "build_lean_launch.v6.py", [
    ('"""v5 (mk_build_v5.py): also K69,', '"""v6 (mk_lean_k70.py): K70 alone, decision 034 as the record now stands (R205 B, R206; rows b8, viewer v5, every addendum). v5 (mk_build_v5.py): also K69,', 1),
    ('choices=["K%d" % n for n in range(53, 70)]', 'choices=["K70"]', 1), ('"Matt/decision_trail/readers/lean_reading_plan.v3.json"', '"Matt/decision_trail/readers/lean_reading_plan.k70.v1.json"', 1),
    ('"Matt/review/r1/rows_fixed.b6.jsonl"', '"Matt/review/r1/rows_fixed.b8.jsonl"', 2), ('"Matt/review/r1/FIX_LIST.b1-b6.json"', '"Matt/review/r1/FIX_LIST.b1-b8.json"', 1), ('"Matt/review/r1/FIX_LOG.b1-b6.json"', '"Matt/review/r1/FIX_LOG.b1-b8.json"', 1),
    (ER, ER6, 1), ('"Matt/decision_trail/greek_disagreements.v2.json"', '"Matt/decision_trail/greek_disagreements.v5.json"', 2),
    ('"Matt/p0_scripts/trail/rc_view.v3.py"', '"Matt/p0_scripts/trail/rc_view.v5.py"', 1), ('"Matt/p0_scripts/trail/dump_share.v3.py"', '"Matt/p0_scripts/trail/dump_share.v4.py"', 1),
    ('"BRIEF_LEAN.v4.template.md"', '"BRIEF_LEAN.v5.template.md"', 1)])
