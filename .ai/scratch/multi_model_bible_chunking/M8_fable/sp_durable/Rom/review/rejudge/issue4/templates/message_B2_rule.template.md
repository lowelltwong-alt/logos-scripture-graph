The measurement shows that you had every line. Now rule, and save it as `{{OUT}}\ruling.json`. Do not look for any earlier ruling: if one exists, you get it afterwards.

1. **Every passage** ({{PASSAGES}}): is its opening right, is its close right, and is every sentence of its reason, its evidence and its other way true, by the Greek files? Say `keep`, `correct` (with the exact old and new text for one field), or `boundary` (it should open or close elsewhere).
2. **Every place where your own division differs from these passages:** which is better, and why. You may keep yours or give it up, but give the reason from the text. Do not count how many people held each view.
3. **Every finding of both reviewers** ({{N_FINDINGS}}): is it right; does the present wording already answer it; if not, what should be done.
4. **Every doubt that a reviewer wrote down:** answer it, or say what would be needed to answer it.

Facts are checked against these files, by a script of your own in `{{OUT}}\work\`: `{{RP}}`, `{{SBL}}`{{LEX}}. No source here may support a claim about what a church or a tradition teaches: such a claim is cut or labelled as having no source, never supported from memory. No divided reading decides a boundary. You change no passage: a change is written down with its reason and decided later.

{"passages": [{"id": "", "verses": "", "verdict": "keep | correct | boundary", "opens_right": "", "closes_right": "", "false_sentences": [], "corrections": [{"field": "", "old": "", "new": "", "why": ""}], "other_way_weighed": ""}], "differences_from_my_division": [{"place": "", "mine": "", "theirs": "", "ruling": "", "why": "", "call": "clear | leaning | very close"}], "findings": [{"id": "", "right": "yes | partly | no", "already_answered": "yes | no", "ruling": "", "why": ""}], "doubts": [{"from": "", "answer": ""}], "not_read_whole": [], "could_not_check": []}

Save after every three passages. When all is saved, stop and give in at most ten lines: the sha256, the count of each verdict, every `boundary`, and anything under `not_read_whole`.
