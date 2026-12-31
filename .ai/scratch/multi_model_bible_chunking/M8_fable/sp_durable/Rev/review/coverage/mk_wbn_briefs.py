"""Brief templates WBN5, WBN6, WBN8, WBN9, WBN10 from BRIEF_PBRW2.template.md: a Fable boss reads, passage by passage, the step notes the first judge was not shown."""
import json
from pathlib import Path
H = Path(__file__).resolve().parent; base = (H.parent / "makeup_split/BRIEF_PBRW2.template.md").read_text(encoding="utf-8")
def tpl(name, parts):
    b = base; pk = json.loads((H / name / "packets.json").read_text(encoding="utf-8")); att = "rev_review_%s_a1" % name.lower(); pt = " and ".join(p.replace("W", "") for p in parts); Pn = ("part " if len(parts) == 1 else "parts ") + pt; out = "notes_%s.json" % name; n = len(pk["rows"])
    def sub(a, z, k=1):
        nonlocal b
        assert b.count(a) == k, (name, b.count(a), a[:80]); b = b.replace(a, z)
    def cut(a, z, new):
        nonlocal b
        i = b.index(a); j = b.index(z, i); b = b[:i] + new + b[j:]
    b = b.replace("rev_review_pbr_w2_a1", att).replace("ruling_PBRW2.json", out)
    cut("# MAKE-UP BOSS RULING BRIEF", "\n", "# WHOLE-BOOK RULING, FIRST JOB: the notes the first judge did not see, Revelation %s (M8_fable, Revelation review round)" % Pn)
    cut("You are the BOSS for a make-up ruling.", "You authored none of the rows", "You are the BOSS for one share of the whole-book ruling. Four reviewers checked every passage of %s in steps and wrote a note for each step; the first boss of the part ruled on their findings, but its tools had not shown it all of those notes, so a problem that stands only in a note may have been passed over. You read those notes against the text as it was accepted, and say for each passage whether anything changes. " % Pn)
    cut("**Two steps.**", "**Your reading is measured.**", "**\"Nothing changes\" is a full answer.** Most notes record that a check passed. Do not look for something to correct in order to have a result; do not pass over a real problem because the row was accepted.\n\n")
    cut("**The order of work, and why.**", "\n", "**The order of work, and why.** For each passage, in book order: (1) open its `_1_row_and_notes` packet: the accepted row (or rows) over those verses, every field, and then every note the first judge was not shown; decide what in the notes reports a problem, whether it is still true of the accepted text, and whether a boundary is in doubt; save that; (2) only then open its `_2_first_ruling` packet: the findings filed on the passage with the first judge's reasons, and the points it settled between the two Greek reviewers; say for each problem whether it was handled there, and for each settled point whether the notes you read change it; save, and go to the next passage. A note may speak of an earlier version of the row (parts 3 and 5 were partly rewritten after it): judge the accepted text.")
    cut(" The one exception is the ruling applier", " From your own scripts you may IMPORT", "")
    cut("The reading packets (the rows and", "\n", "The reading packets (the accepted rows, the unseen notes and the first judge's reasons, passage by passage), the reviewers' files as landed, the strategy, its plan, TOOLKIT.md, the witness, mark and inventory files and the tools. You never see the cross-book lens, any byte-fix record, the campaign's cycle state or any transcript.")
    b = b.replace("of parts W4 and W2 are pinned above", "of %s are pinned above" % Pn)
    cut("## Your round", "## The rows, your part and its edges", "")
    cut("## The rows, your part and its edges", "## THE STRATEGY'S BINDING SECTIONS", "## The passages\n\n" + "\n".join("- `SP\\Rev\\review\\accepted\\%s_rows.jsonl` (digest in PINNED INPUTS): the accepted rows of part %s." % (p, p[1:]) for p in parts) + "\n\nYour packets are named by the landed row ids, in book order: " + ", ".join("`%s`" % r for r in pk["rows"]) + ". **Cover every one of them. There is no sampling.** The accepted row ids are the ones printed inside the packets; use those in every correction. Read in the packets; run tools on private copies of the row files in `work\\`.\n\n")
    cut("## Ruling discipline", "## LAYER RULES", """## Ruling discipline

- Take every note that reports a problem, a doubt, a miscount, a missing disclosure, a stronger tier than its evidence, or a boundary that could stand elsewhere. For each: is it true on the bytes, is it still true of the accepted text, and was it handled? A note that says a check passed needs no entry of its own.
- Re-measure by script, against the witness and mark files, every byte fact a decision of yours relies on: a note is REPORTED to you until you measure it.
- The reviewers are decorrelated voices, not a vote: decide on the bytes and the binding strategy, never by count (strategy §11).
- A correction is exact: (`row_id`, `field`, `old`, `new`), where `old` occurs exactly once in the ACCEPTED row's current value of `field` (a string field) or equals the whole current JSON value (any other field). It is for a byte, tier, disclosure or rule error you have re-measured, and it is as small as it can be. A grammatical label is the row's own reading and is INFERRED (§8 rule 3). Wording that changes no fact goes to `for_end_review`, never to a correction (OW-40).
- A boundary you judge wrong goes in `boundary_changes` with its reasons and in no correction: the orchestrator stops and takes it to the campaign's coordinator.
- Nothing here adjudicates a divided reading, selects a textual reading or tradition, identifies a figure (§8 rule 5), moves a seam on an allusion (§8 rule 8), or states what a church, teacher or tradition holds. Where a note touches one, say so and route it to `for_end_review`.
- Test your corrections together on a private copy of each accepted row file: each `old` occurs once, they apply in order, and `_validate_writer_part_rev.py` and `run_validator_suite.py` stay GREEN on the copy. With no correction, run neither.

""")
    cut("## Verdicts:", "## EVERY GREEK STRING", "")
    cut("After each of the two steps of a passage, append its finished records", "as JSON lines", "After each of the two steps of a passage, append its finished records ")
    cut("Keep to roughly 60 tool calls", "Report exactly", "Keep to roughly %d tool calls: one for each packet, one save after each step, and a few scripts of your own in `work\\` for the byte tests, whose output is a summary and not a dump. " % (4 * n + 14))
    cut("```\n{\"attempt_id\"", "## YOUR FINAL MESSAGE", """```
{"attempt_id":"%s","execution_id":"<the execution named at the top of this brief>","book":"Rev","lane":"%s","parts":[%s],
 "rows_files":[{"path":"<SP-relative path, forward slashes>","sha256":"<the digest you hashed>"}],
 "passages":[{"packet_row":"<landed row id>","verses":"<C:V-C:V>","problems":[{"note":"<reviewer, step>","what":"...","true_on_the_bytes":"yes | no | partly","still_true_of_the_accepted_text":"yes | no | partly","handled_by":"<finding id, settled point, or null>","outcome":"nothing_changes | correction | for_end_review | boundary","why":"..."}],"boundaries_in_doubt_before_the_ruling":["<C:V/C:V: why>"],"conclusion":"<one or two plain sentences>"}],
 "settled_points":[{"point":"<finding ids, or the point in words>","row_id":"<id>","after_reading_the_notes":"stands | changes","why":"..."}],
 "corrections_on_accepted":[{"n":1,"part":"<W..>","row_id":"<accepted row id>","field":"<field>","old":"...","new":"...","from":["<reviewer, step>"],"reason":"..."}],
 "boundary_changes":[{"boundary":"<C:V/C:V>","from":"...","to":"...","why":"..."}],
 "for_end_review":[{"row_id":"<id>","verses":"<C:V-C:V>","what":"...","why":"...","from":["<reviewer, step>"]}],
 "accepted_rows_sha256_after":{"<W..>":"<64 hex, only for a part you correct>"},
 "summary":"<4 to 8 plain sentences>",
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],"e19_selfreport":"...","limit":"one BOSS reading of notes; candidate-only, non-authorizing research"}
```

""" % (att, name, ",".join('"%s"' % p for p in parts)))
    cut("`verdict`; the counts of corrections, orders, dismissals and end-review items; `expected_rows_sha256_after`;", " `tool_runs`", "the counts of passages, problems found in the notes, problems not handled before, settled points that change, corrections, boundary changes and end-review items;")
    cut("- For EVERY boundary at the edges of your rows", "\n", "- A boundary a note puts in doubt gets the strongest case on each side before your decision. Where the LAYER RULES or the strategy speak of an end-review list, your list is `for_end_review`.")
    left = [w for w in ("PBR-", "W2-003", "2:12", "STEP TWO", "FIXUP", "W4", "make-up", "first ruling fresh") if w in b]; print(name, len(b), "characters; left over:", [(w, b[max(0, b.index(w) - 60):b.index(w) + 50].replace("\n", " ")) for w in left])
    (H / ("BRIEF_%s.template.md" % name)).write_text(b, encoding="utf-8", newline="\n")
for a in (("WBN5", ("W3", "W5")), ("WBN6", ("W6",)), ("WBN8", ("W8",)), ("WBN9", ("W9",)), ("WBN10", ("W10",))): tpl(*a)
