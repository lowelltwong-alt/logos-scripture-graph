"""Make the template for the second writing of Matthew's stories from the first one, by exact replacements. usage: mk_rw_template.py SRC DEST (create-only)"""
import sys
t = open(sys.argv[1], encoding="utf-8").read()
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:70]); t = t.replace(old, new)
rep("# TRAIL BRIEF: the story of each hard decision in Matthew (M8_fable, lean process)", "# TRAIL BRIEF, SECOND WRITING: the story of each hard decision in Matthew (M8_fable, lean process)")
rep("and change no boundary. This brief is binding.\n", """and change no boundary. This brief is binding.

## WHY A SECOND WRITING

The first stories were checked by fresh readers against the readers' own records. Every reason held, but many stories and entries were wrong or left
something out, and most of it was faults that repeat: the facts file had left out questions placed beside a passage's edge, had given settled items as
still open, had credited every item sent on to our side, and had dropped what a confirm reader drew inside a passage. The facts have been rebuilt.
Write each story anew from the facts as they stand now. Under each decision you will find the earlier story and the points the record readers raised
about it. The earlier story is not a source: take nothing from it that the facts do not bear out. Each point is a claim to check, not an order: check it
against the facts, follow it where the facts bear it out, and say so in `points.json` (see WHAT TO WRITE).
""")
rep("10. Never let a disputed doctrine carry a reason. The reason is what Matthew's text does.", """10. Never let a disputed doctrine carry a reason. The reason is what Matthew's text does.

The five faults the record readers found most often. Each is now a rule:

11. **Everything still open, and nothing settled.** `still_open` names every question under `Q`, `S3` and `F3`, in your own English, and says who sent it.
    An item under `Q0` was sent on and later settled: it is not open. Say it is settled if you mention it at all.
12. **The writer's condition, as the writer gave it.** What would change the break is what the writer, a reader or the judge said would change it. The case
    for the rival is not the condition for changing the break. Do not turn one into the other.
13. **Unsure, very close and close are three different words.** Use the word the fact uses, and only for the reader whose fact it is.
14. **The confirm reader's own division.** What it drew before it saw our rows (`C1`), including any start it put inside the passage, and what it said
    after reading (`C2`), are two things. A start it drew inside the passage is a place where it divided otherwise: tell it.
15. **The judge's acts are the judge's.** Say what the judge did or asked only from a `J` fact or a fact that names the judge. A question the judge sent on
    is the judge's question, not ours.""")
rep("- **What is not recorded, say so.**", """- **`points.json`**: one object for the decisions that carry points, keyed like the stories:
  `{"021": [{"point": 1, "answer": "followed|in part|not followed", "record": "<the fact ids and what they say>"}]}`, one entry for each point, in the
  order given. "Not followed" and "in part" need the fact that shows the point wrong.
- **What is not recorded, say so.**""")
rep('"sentences_listed_and_left": 0,', '"sentences_listed_and_left": 0, "points": {"followed": 0, "in part": 0, "not followed": 0}, "points_sha256": "<sha256 of points.json>",')
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(t); print("ok", len(t.encode("utf-8")))
