"""Make Acts' record-check brief template from Mark's (Mark/review/BRIEF_RECORD.template.md, read only) by exact substitutions, each found exactly once.
usage (from SP): port_brief.py OUT.md"""
import hashlib, re, sys
from pathlib import Path
src = Path("Mark/review/BRIEF_RECORD.template.md"); s = src.read_text(encoding="utf-8"); h = hashlib.sha256(src.read_bytes()).hexdigest()
WHO = """The writer is the Opus model (claude-opus-5-5) that divided the book. The Fable reader (claude-fable-5-2) and the Sonnet reader (claude-sonnet-5-5) each read the whole book without sight of the other, and each marked its own divisions on bare text before it was shown our rows.
One judge, a Fable model (claude-fable-5-2), ruled on the place 21:39/21:40 (M8-Acts-120 and M8-Acts-121). The confirm readers, Sonnet models, checked the fields the fix round changed, and at follow-up sittings the corrected wording.
The stories were written by the Opus model that ran the work. No one has ruled above the readers on any other place: what is sent on goes to a Fable review at the end of the campaign."""
FACTS = """## ACTS' FACTS YOU NEED

1. RP (Robinson-Pierpont) is the primary Greek witness. SBLGNT is the second and must be disclosed where the two differ and it bears on an edge. Verse numbers follow the World English Bible. Where an edition does not print a verse, your files say so.
2. In your files both Greek texts stand in small letters. A capital in a word the record quotes is not a fault.
3. Low confidence, honestly held, is not a fault. A difference between your own cut and the passage is not a fault either; if the text plainly supports other edges, say so under `boundary_wrong`.
4. "UNAVAILABLE" under what would change a decision means that nobody said. That is an honest answer, not a fault.
5. The book plan is not in your files: a statement that rests on the plan goes into `not_checked`. A claim about the whole book (only, first, every, a count) is settled with the word lookup: look for every form of the word, in both editions. The lookup prints each word as its edition prints it, capitals included.
"""
SUBS = [
    ("are the reasons for Mark's hard decisions real?", "are the reasons for Acts' hard decisions real?"),
    ("Mark was divided into {{N_ROWS}} passages.", "Acts was divided into {{N_ROWS}} passages."),
    (s[s.index("The writer is the Opus model that divided the book."):s.index("\n\n## THE CHECK")], WHO),
    ("**First** read `SP\\Mark\\book_strategy_Mark.md` sections 3 and 5 to 7 (the plan's rules; a decision may rest on one), then `Q_marks.md`, the table of every first mark.", "**First** read `Q_marks.md`, the table of every first mark."),
    ("`python -B SP\\Mark\\review\\word_lookup.py {{WORDS}}` with `verse 4:12` (every word of a verse, both editions), `word G3466` (every verse of Mark where a word stands)", "`python -B SP\\Acts\\review\\word_lookup.py {{WORDS}}` with `verse 18:5` (every word of a verse, both editions), `word G2718` (every verse of Acts where a word stands)"),
    (s[s.index("## MARK'S FACTS YOU NEED"):s.index("## THE FILES YOU WRITE")], FACTS + "\n"),
    ("`ruling/by`, `outcome`, `still_open`, `would_change_it` or `story`.", "`ruling/by`, `outcome`, `still_open`, `would_change_it`, `story`, `about`, `positions`, `before_after` or `end_review_items`."),
    ("Run `python -B SP\\Mark\\review\\assemble_record_check.py", "Run `python -B SP\\Acts\\fix_pass\\tools\\assemble_record_check_acts.py"),
    ('"words_not_true": [0], "page_faults": 0, ', '"words_not_true": [0], '),
    ('"boundary_wrong": ["..."], "word_lookups": 0, ', '"boundary_wrong": ["..."], '),
]
for old, new in SUBS:
    n = s.count(old); assert n == 1, (n, old[:70]); s = s.replace(old, new)
assert s.count("Mark.C.V") == 4; s = s.replace("Mark.C.V", "Acts.C.V")
s = s.replace("# RECORD CHECK BRIEF:", "<!-- made from Mark/review/BRIEF_RECORD.template.md sha256 %s by Acts/fix_pass/tools/port_brief.py -->\n# RECORD CHECK BRIEF:" % h, 1)
left = [w for w in ("Mark", "16:9", "page_faults") if w in s.split("-->", 1)[1]]; assert not left, left
assert s.count("{{WORDS}}") == 1 and s.count("SP\\Acts\\review\\word_lookup.py") == 1
assert "\r" not in s; Path(sys.argv[1]).write_bytes(s.encode("utf-8")); print("written", len(s), hashlib.sha256(s.encode("utf-8")).hexdigest()[:12], "slots", sorted(set(re.findall(r"\{\{[A-Z_0-9]+\}\}", s))))
