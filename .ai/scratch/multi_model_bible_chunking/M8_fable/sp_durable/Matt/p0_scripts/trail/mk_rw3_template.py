"""The template for the third writing (E8: the row whole) from the second-writing template, by exact replacements. usage: mk_rw3_template.py SRC DEST (create-only)"""
import re, sys
t = open(sys.argv[1], encoding="utf-8").read()
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:70]); t = t.replace(old, new)
rep("# TRAIL BRIEF, SECOND WRITING:", "# TRAIL BRIEF, THIRD WRITING (THE ROW WHOLE):")
i, j = t.index("## WHY A SECOND WRITING"), t.index("{{EFFICIENCY}}")
t = t[:i] + """## WHY A THIRD WRITING

The stories were written twice from facts that gave the writer's rival only in its first two sentences and the row's reason only in its first three. So the
row's own word on why the rival loses, its condition for changing the break, and its own doubt never reached the writers, and some stories give a
condition or a doubt the row does not give, or leave out the one it does. `N` now carries the row whole: its reason and its strongest rival as they stand now.
Under each decision you find the story as it stands. Check its `would_change_it`, `still_open` and `reason` against `N` and the other facts. Change a field
only where `N` or another fact shows it wrong, or where it leaves out the row's own condition for changing the break or the row's own doubt; otherwise copy
the field and its sources unchanged. Change the `story` only where one of its sentences contradicts the facts. Write every decision, changed or not.
Where a decision carries points, they come from a record reader who graded its reason thin: the `reason` must then give the rival's best case and what
defeats it, and say what the doubt is, from the facts. Answer those points in `points.json`.

""" + t[j:]
rep("- **`points.json`**: one object for the decisions that carry points", "- **`changed.json`**: for every decision you changed, `{\"021\": {\"fields\": [\"would_change_it\"], \"why\": \"<what N or another fact showed>\"}}`.\n- **`points.json`**: one object for the decisions that carry points")
rep('"points_sha256": "<sha256 of points.json>",', '"points_sha256": "<sha256 of points.json>", "changed": {"decisions": 0, "fields": 0}, "changed_sha256": "<sha256 of changed.json>",')
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(t); print("ok", len(t.encode("utf-8")))
