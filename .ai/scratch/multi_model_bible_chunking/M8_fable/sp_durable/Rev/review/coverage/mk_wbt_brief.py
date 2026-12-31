"""mk_wbt_brief.py: the brief of WBT, the whole-book ruling's last job: for each hard passage whose record lacks it, what would change the decision. Governance, strategy, layer and Greek rules stay byte for byte from the WBQ1 template."""
import hashlib, json, re
from pathlib import Path
H = Path(__file__).resolve().parent; SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); t = (SP / "Rev/phase0_lanes/BRIEF_WBQ1.template.md").read_text(encoding="utf-8")
def cut(t, a, b, new):
    i = t.index(a); j = t.index(b, i + 1); return t[:i] + new + t[j:]
P = json.loads((H / "WBT/packets.json").read_text(encoding="utf-8")); ids = list(P["passages"]); n = len(ids)
t = t.replace("rev_review_wbq1_a1", "rev_review_wbt_a1").replace("ruling_WBQ1.json", "ruling_WBT.json").replace('"lane":"WBQ1"', '"lane":"WBT"')
t = cut(t, "# WHOLE-BOOK RULING", "\n\nRESEARCH", "# WHOLE-BOOK RULING, LAST JOB: what would change each hard decision, Revelation (M8_fable, Revelation review round)")
t = t.replace("and rule on open questions about proposed reading-unit boundaries.", "and say what would change %d hard decisions about proposed reading-unit boundaries." % n)
t = cut(t, "You are the BOSS for one share", "You authored none of the rows", "You are the BOSS for one share of the whole-book ruling. The boundaries are decided, by the judges of the ten parts and by the earlier jobs of the whole-book ruling. The book keeps a record of its hard decisions, so that a later reader, or a later attempt at dividing this book, can see why each was made and pick it up. For %d hard passages that record does not say what would change the decision. You supply that sentence for each, and nothing else. " % n)
t = cut(t, '**"It stands as it is" is a full answer.**', "**Your reading is measured.**", '**Say it as it is.** Where nothing you can name would move the decision, say so and why. Where the decision is close, say how close. A sentence that would fit any passage ("new evidence", "a different reading of the text") is worth nothing: name the finding, the measurement, the ruling or the reading, and the verse it would stand at.\n\n')
t = cut(t, "**The order of work, and why.**", "{{EFFICIENCY}}", """**The order of work, and why.** Take the passages in the order of the packets. For each: read the row or rows, the rival set aside and what the record holds; look at the Greek of the seam yourself; ask what the decision rests on, and so what would have to be otherwise for the rival to win. Write the answer in plain words, for a reader who has not seen the packets. Save after each packet.

""")
t = cut(t, "The reading packets (the questions,", "\n\n**FORBIDDEN:**", "The reading packets (for each hard passage the row's edges and reasons, the rival it sets aside, and what the record holds of the reviewers' and judges' views), the draft rows of the book, the strategy, its plan, TOOLKIT.md, the witness, mark and inventory files and the tools. You never see the campaign's cycle state or any transcript.")
i = t.index("**The word-study extracts**"); j = t.index("## The rows", i); t = t[:i] + "**No word-study extract is pinned for you.** You read the Greek in the two witness files; a grammatical label you give is your own reading and is INFERRED.\n\n" + t[j:]
t = cut(t, "## The rows", "## THE STRATEGY'S BINDING SECTIONS", """## The passages

The rows are the DRAFT BOOK: the ten parts with every correction of the earlier jobs applied, pinned as `SP\\Rev\\review\\coverage\\WBT\\draft_book.jsonl`. Cite a passage by its VERSES in every sentence a reader will see.

Your passages, in order: %s. **Answer every one of them.**

""" % ", ".join("%s (%s)" % (k, " and ".join(s.replace("Rev.", "").replace(".", ":") for s in P["passages"][k])) for k in ids))
t = cut(t, "- A question that names a seam", "- Re-measure by script", "- The answer follows from what the decision rests on. If the row rests on a speech formula, a later attempt needs to know what would weaken that; if it rests on the plan's default for a series member, say which rule would have to change.\n- Three kinds of thing can change a decision: a fact of the text that turns out otherwise (name the verse and the witness), a rule of the strategy or a class ruling that is changed (name it), and a judgement of weight that another careful reader could make differently (say what they would weigh more). Say which kind yours is.\n")
t = cut(t, "- A correction is exact:", "- A boundary you judge wrong", "- You correct nothing. A fault you come upon goes to `for_end_review` with the verse and the field.\n")
t = t.replace("in no correction: the orchestrator stops", "nowhere else: the orchestrator stops")
t = cut(t, "- Test your corrections together", "\n\n", "- You change no row, so you run neither the validator nor the suite.")
t = t.replace("After each of the two steps of a question", "After each packet").replace("Keep to roughly 34 tool calls: one for each packet, one save after each step", "Keep to roughly 24 tool calls: one for each packet, one save after each packet")
i = t.index('{"attempt_id":"rev_review_wbt_a1"'); j = t.index("\n```", i)
t = t[:i] + '''{"attempt_id":"rev_review_wbt_a1","execution_id":"<the execution named at the top of this brief>","book":"Rev","lane":"WBT",
 "rows_files":[{"path":"<SP-relative path, forward slashes>","sha256":"<the digest you hashed>"}],
 "answers":[{"id":"<T..>","verses":"<C:V-C:V>","the_decision_rests_on":"<one sentence>","what_would_change_it":"<one to three plain sentences that name the finding, rule or weighing and the verse>","kind":["a fact of the text | a rule | a judgement of weight"],"how_close":"close | fairly clear | clear","what_the_rival_would_need":"<one sentence>","evidence":["<byte-cited>"]}],
 "boundary_changes":[{"boundary":"<C:V/C:V>","from":"...","to":"...","why":"..."}],
 "for_end_review":[{"row_id":"<id>","verses":"<C:V-C:V>","what":"...","why":"..."}],
 "greek_collation":{"strings_checked":0,"all_found":true,"method":"..."},
 "summary":"<4 to 8 plain sentences>",
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],"e19_selfreport":"...","limit":"one BOSS statement of what would change settled decisions; candidate-only, non-authorizing research"}''' + t[j:]
i = t.index("the answer to each question in one line"); j = t.index("`tool_runs` (tool, args, rc, result)", i); t = t[:i] + "how many passages were answered, how many are close, and any boundary you judge wrong; " + t[j:]
p = H / "BRIEF_WBT.template.md"; p.write_bytes(t.encode("utf-8")); print(p.name, n, "passages", len(t), hashlib.sha256(t.encode()).hexdigest()[:12], "leftovers:", sorted(set(re.findall(r"WBQ\d|corrections? you|Your questions[^.]*", t))))
