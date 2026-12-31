"""Two additions to the third-writing template. usage: mk_rw3_add.py SRC DEST (create-only)"""
import sys
t = open(sys.argv[1], encoding="utf-8").read()
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:70]); t = t.replace(old, new)
rep("from the facts. Answer those points in `points.json`.\n", """from the facts. Answer those points in `points.json`; where no decision of yours carries points, write `points.json` as `{}`.

To keep the packet readable, a decision that carries no points leaves out the text (`T`) and the readers' and the confirm reader's divisions and reviews
(`S1`, `S2`, `F1`, `F2`, `C1`, `C2`). Keep every sentence that cites them, with its sources unchanged, unless `N` or another fact in the packet contradicts
it, and add no new sentence that rests on them. The form check still knows them.
""")
rep("    for the rival is not the condition for changing the break. Do not turn one into the other.", "    for the rival is not the condition for changing the break. Do not turn one into the other. `N` now holds the writer's reason and rival whole: where\n    it says why the rival loses, or what would make the writer cut elsewhere, that is the writer's condition, and it belongs in `would_change_it` with `N` cited.")
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(t); print("ok", len(t.encode("utf-8")))
