"""mk_wbq_briefs.py: brief templates for the two runs of the whole-book ruling on open questions, WBQ1 (Q1-Q4) and WBQ2 (Q5-Q9), made from the landed-form WBN9 template: governance, strategy, layer rules and Greek rules stay byte for byte; only the job changes."""
import hashlib, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); T = (SP / "Rev/phase0_lanes/BRIEF_WBN9.template.md").read_text(encoding="utf-8")
def cut(t, a, b, new):
    i = t.index(a); j = t.index(b, i + 1); return t[:i] + new + t[j:]
for name, qs, parts, budget in (("WBQ1", "Q1 to Q4", ("W3", "W6", "W7"), 34), ("WBQ2", "Q5 to Q10", ("W4", "W6", "W8"), 38)):
    n = name.lower(); t = T.replace("rev_review_wbn9_a1", "rev_review_%s_a1" % n).replace("notes_WBN9.json", "ruling_%s.json" % name)
    pk = json.loads((H / name / "packets.json").read_text(encoding="utf-8"))["packets"]; q = list(dict.fromkeys(p["question"] for p in pk))
    t = cut(t, "# WHOLE-BOOK RULING", "\n\nRESEARCH", "# WHOLE-BOOK RULING, SECOND JOB: the open questions %s, Revelation (M8_fable, Revelation review round)" % qs)
    t = t.replace("and rule on review findings about proposed reading-unit boundaries.", "and rule on open questions about proposed reading-unit boundaries.")
    i = t.index("You are the BOSS for one share"); j = t.index("You authored none of the rows", i)
    t = t[:i] + "You are the BOSS for one share of the whole-book ruling. Every part of Revelation has been reviewed by four reviewers and ruled by its own boss. Some questions were left open because one part could not answer them: they concern the whole book, or the strategy speaks two ways, or two rulings must be brought together. You answer the questions of your packets, each once, and no others. " + t[j:]
    t = cut(t, '**"Nothing changes" is a full answer.**', "**Your reading is measured.**", '**"It stands as it is" is a full answer.** Do not look for something to correct in order to have a result; do not pass over a real problem because the row was accepted.\n\n')
    t = cut(t, "**The order of work, and why.**", "{{EFFICIENCY}}", "**The order of work, and why.** For each question, in the order of the packets: (1) open its `_1_rows` packet or packets: the question, the strategy lines it turns on and the rows whole. Form your own view from the text and save it, with your confidence, before you go on. (2) Only then open its `_2_statements` packet or packets: what every reviewer and judge wrote about the place, word for word. Say what changed in your view and why, or that nothing did; rule; save; go to the next question. A statement may speak of an earlier version of a row: judge the row as printed in your packet.\n\n")
    t = cut(t, "The reading packets (the accepted rows,", "\n\n**FORBIDDEN:**", "The reading packets (the questions, the strategy lines, the rows, and what the reviewers and judges wrote), the draft rows of the book, the strategy, its plan, TOOLKIT.md, the witness, mark and inventory files and the tools. You never see the campaign's cycle state or any transcript.")
    t = t.replace("**The word-study extracts** of part 9 are pinned above", "**The word-study extracts** of parts %s are pinned above" % ", ".join(p[1:] for p in parts))
    t = cut(t, "## The passages", "## THE STRATEGY'S BINDING SECTIONS", """## The rows

The rows you rule on are the DRAFT BOOK: the accepted rows of the ten parts with the late corrections already applied. A part that has a late correction is pinned as `SP\\Rev\\review\\coverage\\%s\\draft_W<n>_rows.jsonl`; every other part is pinned as `SP\\Rev\\review\\accepted\\W<n>_rows.jsonl`. The packets print the rows from these files. Cite a passage by its VERSES; use the row ids printed in the packets in every correction. Run tools on private copies in `work\\`.

Your questions, in order: %s. **Answer every one of them.**

""" % (name, ", ".join(q)))
    t = cut(t, "- Take every note that reports a problem", "- Re-measure by script", "- A question that names a seam asks for the seam as such: give the strongest case for a boundary there and the strongest case against, from the Greek and the devices, then decide. The rows' present division is a fact about the draft and no argument.\n- A general rule you state is tested on every place in your packets that it covers; say which places it covers and whether each one follows it. A rule that is right in one place and wrong in another is not the rule.\n")
    t = t.replace("a note is REPORTED to you until you measure it.", "a statement is REPORTED to you until you measure it.")
    t = t.replace("occurs exactly once in the ACCEPTED row's current value", "occurs exactly once in the DRAFT row's current value").replace("Where a note touches one, say so", "Where a statement touches one, say so").replace("on a private copy of each accepted row file", "on a private copy of each draft row file")
    t = t.replace("A boundary a note puts in doubt gets the strongest case on each side before your decision. ", "")
    t = t.replace("After each of the two steps of a passage", "After each of the two steps of a question").replace("Keep to roughly 46 tool calls", "Keep to roughly %d tool calls" % budget)
    i = t.index('{"attempt_id":"rev_review_%s_a1"' % n); j = t.index("\n```", i)
    t = t[:i] + '''{"attempt_id":"rev_review_%s_a1","execution_id":"<the execution named at the top of this brief>","book":"Rev","lane":"%s",
 "rows_files":[{"path":"<SP-relative path, forward slashes>","sha256":"<the digest you hashed>"}],
 "answers":[{"question":"<Q..>","view_before_the_statements":{"answer":"...","confidence":"high | medium | low","why":"..."},"what_the_statements_changed":"...","case_for":"...","case_against":"...","ruling":"<two to six plain sentences a reader can follow without the packets>","general_rule":"<one sentence, or null>","places_tested":[{"verses":"<C:V-C:V>","follows_the_rule":"yes | no","note":"..."}],"what_would_change_it":"...","evidence":["<byte-cited>"]}],
 "corrections_on_draft":[{"n":1,"part":"<W..>","row_id":"<row id>","field":"<field>","old":"...","new":"...","question":"<Q..>","reason":"..."}],
 "boundary_changes":[{"boundary":"<C:V/C:V>","from":"...","to":"...","why":"..."}],
 "for_the_next_strategy":[{"question":"<Q..>","line":"<the strategy line or section>","say_instead":"..."}],
 "for_end_review":[{"row_id":"<id>","verses":"<C:V-C:V>","what":"...","why":"...","question":"<Q..>"}],
 "draft_rows_sha256_after":{"<W..>":"<64 hex, only for a part you correct>"},
 "greek_collation":{"strings_checked":0,"all_found":true,"method":"..."},
 "summary":"<4 to 8 plain sentences>",
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],"e19_selfreport":"...","limit":"one BOSS ruling on open questions; candidate-only, non-authorizing research"}''' % (n, name) + t[j:]
    i = t.index("the counts of passages, problems found in the notes"); j = t.index("`tool_runs` (tool, args, rc, result)", i); t = t[:i] + "the answer to each question in one line, with the counts of corrections, boundary changes, strategy lines and end-review items; " + t[j:]
    left = sorted(set(re.findall(r"WBN\d*|part 9\b|W9\b|step notes|\bnotes you read\b", t))); p = H / ("BRIEF_%s.template.md" % name); p.write_bytes(t.encode("utf-8")); print(p.name, len(t), hashlib.sha256(t.encode()).hexdigest()[:12], "leftovers of the model brief:", left)
